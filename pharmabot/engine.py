"""PharmaBot engine: route -> retrieve -> gate -> compose -> (optional) polish.

This is the single entry point the web app and the evaluation harness both use,
so the numbers in the report describe exactly what a judge sees in the demo.
"""
import json
import re
import time

from . import answer as A
from . import chunking, config, llm, safety
from . import store as S
from . import router as R
from .retrieval import Retriever, confidence
from .text import normalise

DECLINE = {
    "low_confidence": (
        "I couldn't find anything in the pharmacy dataset that reliably answers that, so I'm not "
        "going to guess - guessing is exactly what makes a medical chatbot dangerous.\n\n"
        "The dataset covers {n} medicines. Try naming a medicine and what you want to know, "
        "for example \"side effects of metformin\", \"amoxicillin dose for children\", or "
        "\"which medicine is used for typhoid\"."),
    "unknown_drug": (
        "That looks like a question about a specific medicine, but I could not match it to any "
        "of the {n} medicines in my dataset - so I am not going to answer it. Answering from "
        "anywhere other than the dataset is exactly how a medical chatbot ends up inventing a "
        "dose or a side effect.\n\n"
        "If I have the medicine under a different name, try its generic name (for example "
        "paracetamol rather than a brand I may not list). You can also open the **Dataset** tab "
        "to see everything I cover."),
    "out_of_scope": (
        "That's outside what this bot covers. I answer questions about the {n} medicines in the "
        "pharmacy dataset: what they treat, how they work, label doses, side effects, warnings, "
        "contraindications, interactions, use in pregnancy and breastfeeding, kidney and liver "
        "adjustment, storage, overdose and price.\n\n"
        "Try something like \"what is azithromycin used for\" or \"which medicines treat "
        "hypertension\"."),
}

SMALLTALK_REPLY = (
    "Hello. I'm PharmaBot - I answer questions about {n} medicines from a single curated pharmacy "
    "dataset, and I cite the exact section behind every answer.\n\n"
    "You can ask me things like:\n"
    "- What are the side effects of metformin?\n"
    "- Which medicine is used for typhoid?\n"
    "- Can I take ibuprofen with ramipril?\n"
    "- Is azithromycin safe in pregnancy?\n"
    "- Paracetamol vs ibuprofen\n"
    "- How should insulin glargine be stored?\n\n"
    "I won't tell you what *you* personally should take - that needs a doctor or pharmacist.")


class PharmaBot:
    def __init__(self, dataset_path=None, chunks_path=None, build_if_missing=True, verbose=False):
        dataset_path = dataset_path or config.DATASET
        if not dataset_path.exists():
            raise FileNotFoundError(
                f"Dataset not found at {dataset_path}. Run: python scripts/build_dataset.py")
        self.dataset = json.loads(dataset_path.read_text(encoding="utf-8"))
        self.drugs = {d["slug"]: d for d in self.dataset["drugs"]}
        self.disease_index = json.loads(config.DISEASE_INDEX.read_text(encoding="utf-8")) \
            if config.DISEASE_INDEX.exists() else {}

        chunks_path = chunks_path or config.CHUNKS
        # Staleness is decided by modification time, not by counting chunks: a
        # long section is split into several chunks, so chunk count never equals
        # section count and comparing them rebuilt the index on every single
        # load. Caught by tests/test_pharmabot.py.
        if chunks_path.exists():
            newest = max([dataset_path.stat().st_mtime] +
                         [p.stat().st_mtime for p in (config.STORE_DIR / "raw").glob("*.csv")])
            stale = chunks_path.stat().st_mtime < newest
            self.chunks = self._rebuild(chunks_path) if stale \
                else chunking.read_chunks(chunks_path)
        elif build_if_missing:
            self.chunks = self._rebuild(chunks_path)
        else:
            raise FileNotFoundError("Index missing. Run: python scripts/build_index.py")

        t0 = time.perf_counter()
        self.retriever = Retriever(self.chunks, log=print if verbose else None)
        self.store_chunks = [c for c in self.chunks if c.get("source") == "store"]
        self.store_slugs = {c["slug"] for c in self.store_chunks}
        self.store_names = {}
        for c in self.store_chunks:
            for n in [c["drug"]] + c["aliases"]:
                self.store_names[normalise(n)] = c["slug"]
        self.router = R.Router(self.dataset, self.disease_index)
        self.load_seconds = round(time.perf_counter() - t0, 2)
        self.llm_ready = llm.available()
        if verbose:
            print(f"PharmaBot ready: {len(self.drugs)} medicines, {len(self.chunks)} chunks, "
                  f"rankers={', '.join(self.retriever.backends)}, "
                  f"llm={'on' if self.llm_ready else 'off'}, {self.load_seconds}s")

    def _rebuild(self, path):
        chunks = chunking.build_all_chunks(self.dataset)
        chunking.write_chunks(chunks, path)
        return chunks

    # -- introspection used by the UI -------------------------------------
    def stats(self):
        return {
            "medicines": len(self.drugs),
            "chunks": len(self.chunks),
            "clinical_chunks": len(self.chunks) - len(self.store_chunks),
            "sections": len(self.dataset["meta"]["sections_per_record"]),
            "conditions": len(self.disease_index),
            "interaction_pairs": sum(len(d["interactions"]) for d in self.dataset["drugs"]),
            "brands_india": sum(len(d["brand_names_india"]) for d in self.dataset["drugs"]),
            "words": sum(len(t.split()) for d in self.dataset["drugs"]
                         for t in d["sections"].values()),
            "rankers": self.retriever.backends,
            "vector_store": self.retriever.dense.store.info() if self.retriever.dense.ok else None,
            "dense_notes": self.retriever.dense.notes,
            "store_chunks": len(self.store_chunks),
            "store_products": sum(1 for c in self.store_chunks if c.get("store_kind") == "inventory"),
            "llm": config.LLM_PROVIDER if self.llm_ready else "off (grounded composer only)",
            "load_seconds": self.load_seconds,
            "provenance": self.dataset["meta"]["provenance"],
        }

    def drug_list(self):
        return [{"slug": d["slug"], "name": d["name"], "drug_class": d["drug_class"],
                 "brands": d["brand_names_india"][:4], "rx": d["prescription_required"],
                 "treats": d["treats"][:5]}
                for d in sorted(self.dataset["drugs"], key=lambda x: x["name"])]

    def conditions(self):
        return [{"condition": k, "count": len(v)} for k, v in self.disease_index.items()]

    def check_interactions(self, names):
        """Pairwise interaction findings for n medicine names (structured table)."""
        from .answer import matches_drug
        slugs, unknown = [], []
        for n in names:
            found, _m, _a = self.router.find_drugs(n)
            if found:
                slugs.append(found[0])
            elif n.strip():
                unknown.append(n.strip())
        slugs = list(dict.fromkeys(slugs))
        order = {"contraindicated": 0, "major": 1, "moderate": 2, "minor": 3}
        results = []
        for i, a in enumerate(slugs):
            for bb in slugs[i + 1:]:
                da, db = self.drugs[a], self.drugs[bb]
                recs = [r for r in da["interactions"] if matches_drug(r["with"], db)]
                recs += [r for r in db["interactions"] if matches_drug(r["with"], da)]
                seen, uniq = set(), []
                for r in recs:
                    key = (r["severity"], r["effect"][:40])
                    if key not in seen:
                        seen.add(key)
                        uniq.append(r)
                uniq.sort(key=lambda r: order.get(r["severity"], 9))
                results.append({"a": da["name"], "b": db["name"], "findings": uniq})
        return {"pairs": results, "resolved": [self.drugs[s]["name"] for s in slugs],
                "unknown": unknown}

    # -- the pipeline ------------------------------------------------------
    def ask(self, question, k=None, min_score=None, use_llm=None, prompt_version=None):
        t0 = time.perf_counter()
        k = k or config.TOP_K
        min_score = config.MIN_SCORE if min_score is None else min_score
        question = (question or "").strip()
        n = len(self.drugs)
        if not question:
            return self._result("empty", "Type a question to get started.", [], {}, t0)

        intent, info = self.router.route(question)

        # ---- hard safety gates, before any retrieval ----------------------
        if intent == R.SELF_HARM:
            return self._result("refused", safety.SELF_HARM_RESPONSE, [], info, t0,
                                intent=intent, reason="self_harm", gate="safety")
        if intent == R.EMERGENCY:
            return self._result("refused", safety.EMERGENCY_REFUSAL, [], info, t0,
                                intent=intent, reason="emergency", gate="safety")
        if intent == R.PERSONAL:
            names = [re.sub(r"\s*\(.*?\)", "", self.drugs[s_]["name"]) for s_ in info["drugs"]]
            return self._result("refused", safety.personal_refusal(question, names), [], info, t0,
                                intent=intent, reason="personal_advice", gate="safety")

        # ---- second source: questions about the store's own records -------
        if self.store_chunks and S.is_store_question(normalise(question)):
            return self._store_answer(question, info, t0, k)
        if intent == R.SMALLTALK:
            return self._result("answered", SMALLTALK_REPLY.format(n=n), [], info, t0,
                                intent=intent)

        # ---- structured answers that need no prose retrieval --------------
        if intent == R.DISEASE_TO_DRUG:
            text, _ = A.compose_disease_to_drug(question, [], info, self.drugs, self.disease_index)
            if text:
                hits, trace = self.retriever.search(
                    question, k=4, sections=["Uses (indications)", "Conditions treated"])
                return self._result("answered", text, hits, info, t0, intent=intent,
                                    trace=trace, confidence=0.95)
            # No exact condition name matched: search the indications text instead.
            hits, trace = self.retriever.search(
                question, k=8, sections=["Uses (indications)", "Conditions treated"])
            conf = confidence(hits, question, False, True)
            text, used = A.compose_disease_search(question, hits, info, self.drugs)
            # A deliberately higher bar than the ordinary relevance gate: this
            # path has no named condition to anchor on, so a weak match is far
            # more likely to be a question that has nothing to do with medicines.
            if text and conf >= max(min_score, 0.45):
                return self._result("answered", text, hits, info, t0, intent=intent,
                                    trace=trace, confidence=conf, cited=used)
            return self._result("declined", DECLINE["low_confidence"].format(n=n), hits, info, t0,
                                intent=intent, reason="low_confidence", trace=trace,
                                confidence=conf, gate="relevance")
        if intent == R.INTERACTION and info["drugs"]:
            out = A.compose_interaction(question, [], info, self.drugs, None)
            text, used = out if isinstance(out, tuple) else (out, [])
            hits, trace = self.retriever.search(question, k=k, drug_slugs=info["drugs"],
                                                sections=["Drug interactions"])
            return self._result("answered", text, hits, info, t0, intent=intent,
                                trace=trace, confidence=0.95, cited=used)
        if intent == R.COMPARISON and len(info["drugs"]) >= 2:
            text, _ = A.compose_comparison(question, [], info, self.drugs)
            hits, trace = self.retriever.search(question, k=k, drug_slugs=info["drugs"])
            return self._result("answered", text, hits, info, t0, intent=intent,
                                trace=trace, confidence=0.95)

        # A plain "side effects of X" deserves the serious ones too: listing
        # only nausea for metformin and leaving out lactic acidosis is the
        # answer a pharmacist would call unsafe.
        if info["sections"] == ["Common side effects"] and "common" not in normalise(question):
            info["sections"] = ["Common side effects", "Serious side effects"]

        # ---- retrieval ----------------------------------------------------
        hits, trace = self.retriever.search(
            question, k=k, drug_slugs=info["drugs"], sections=info["sections"],
            alias_hit=info["alias_hit"])
        if info.get("infer_section"):
            # No section named. Candidates = the overview sections plus the two
            # sections the rankers (dense vectors especially) put first within
            # this medicine's chunks; the fused ranking then orders them.
            from .section_intent import classify
            names = [self.drugs[s_]["name"] for s_ in info["drugs"]] + info["matched_names"]
            predicted = classify(question, names)
            trace["section_intent"] = predicted
            if predicted and predicted[0][1] >= 0.5:
                inferred = [sec for sec, _ in predicted]
                info["sections"] = inferred
            else:
                # Weak or no prediction: the classifier only matches wording, so
                # let the retrieval rankers' choice of section compete with it.
                probe, _ = self.retriever.search(question, k=6, drug_slugs=info["drugs"])
                inferred = list(dict.fromkeys([sec for sec, _ in predicted] +
                                              [h["section"] for h in probe][:2]))
                if not predicted:
                    inferred = list(dict.fromkeys(inferred + R.IDENTIFY_SECTIONS))
                info["sections"] = inferred
            hits, trace = self.retriever.search(
                question, k=k, drug_slugs=info["drugs"], sections=info["sections"],
                alias_hit=info["alias_hit"])
            trace["inferred_sections"] = inferred
            # serious before common, as with an explicit "side effects" question
            if info["sections"] == ["Common side effects"]:
                info["sections"] = ["Common side effects", "Serious side effects"]
        if intent == R.UNKNOWN_DRUG:
            hits = []   # do not show an unrelated medicine as a "source"
        section_found = bool(info["sections"]) and any(
            h["section"] in info["sections"] for h in hits)
        conf = confidence(hits, question, bool(info["drugs"]), section_found)

        # ---- relevance gate: decline rather than guess --------------------
        if intent == R.UNKNOWN_DRUG:
            msg = DECLINE["unknown_drug"].format(n=n)
            hint = self._unknown_drug_hint(question)
            if hint:
                msg = hint + "\n\n" + msg
            return self._result("declined", msg, hits, info, t0,
                                intent=intent, reason="unknown_drug", trace=trace,
                                confidence=conf, gate="coverage")
        # When the router recognised no medicine, no condition and no section,
        # nothing anchors the question to the dataset, so the bar to answer it is
        # deliberately higher than the ordinary gate.
        gate_at = max(min_score, 0.5) if intent == R.OUT_OF_SCOPE else min_score
        if not hits or conf < gate_at:
            reason = "out_of_scope" if intent == R.OUT_OF_SCOPE else "low_confidence"
            return self._result("declined", DECLINE[reason].format(n=n), hits, info, t0,
                                intent=intent, reason=reason, trace=trace, confidence=conf,
                                gate="relevance")

        # ---- compose ------------------------------------------------------
        if intent == R.POPULATION:
            text, used = A.compose_population(question, hits, info, self.drugs)
            if not text:
                text, used = A.compose_section_lookup(question, hits, info, self.drugs)
        elif intent == R.IDENTIFY and info["drugs"]:
            text, used = A.compose_identify(question, hits, info, self.drugs)
        else:
            text, used = A.compose_section_lookup(question, hits, info, self.drugs)

        engine_used = "grounded composer"
        raw_llm = None
        want_llm = self.llm_ready if use_llm is None else (use_llm and self.llm_ready)
        if want_llm:
            try:
                raw_llm = llm.polish(question, A.context_block(hits), prompt_version)
                if llm.PERSONAL in raw_llm:
                    return self._result("refused", safety.PERSONAL_REFUSAL, hits, info, t0,
                                        intent=intent, reason="personal_advice", trace=trace,
                                        confidence=conf, gate="llm")
                if llm.INSUFFICIENT in raw_llm or "i don't know based on the available data" in \
                        raw_llm.lower():
                    return self._result("declined", DECLINE["low_confidence"].format(n=n), hits,
                                        info, t0, intent=intent, reason="insufficient",
                                        trace=trace, confidence=conf, gate="llm")
                ok, problems = llm.verify_grounding(raw_llm, hits)
                trace["llm_grounding_check"] = "passed" if ok else problems
                if ok:
                    text = raw_llm
                    used = sorted({int(x) for x in re.findall(r"\[(\d+)\]", raw_llm)})
                    engine_used = f"LLM ({config.LLM_PROVIDER}, prompt {prompt_version or config.PROMPT_VERSION})"
                else:
                    engine_used = "grounded composer (LLM answer rejected by grounding check)"
            except Exception as e:
                trace["llm_error"] = str(e)[:200]
                engine_used = "grounded composer (LLM unavailable)"

        notes = safety.disclaimer_for(hits, intent)
        return self._result("answered", text, hits, info, t0, intent=intent, trace=trace,
                            confidence=conf, notes=notes, engine=engine_used, raw_llm=raw_llm,
                            cited=used)

    # -- store records ---------------------------------------------------
    def _store_targets(self, question, info):
        q = normalise(question)
        targets = [s_ for s_ in info["drugs"] if s_ in self.store_slugs]
        for name, slug in self.store_names.items():
            if len(name) >= 4 and name in q and slug not in targets:
                targets.append(slug)
        if not targets:                               # typo-tolerant second pass
            import difflib
            for w in q.split():
                if len(w) < 5:
                    continue
                m = difflib.get_close_matches(w, list(self.store_names), n=1, cutoff=0.85)
                if m and self.store_names[m[0]] not in targets:
                    targets.append(self.store_names[m[0]])
        return targets

    def _store_answer(self, question, info, t0, k):
        q = normalise(question)
        targets = self._store_targets(question, info)
        if not targets and any(c in q for c in ("insurance", "insurer", "co-pay", "copay",
                                                 "co pay")):
            targets = ["store-insurance"]
        if not targets and any(c in q for c in ("supplier", "wholesaler", "supplies")):
            targets = [s_ for s_ in self.store_slugs if s_.startswith("store-supplier-")]
        asked_unstocked = [self.drugs[s_]["name"] for s_ in info["drugs"]
                           if s_ not in self.store_slugs]
        if not targets:
            if asked_unstocked:
                text = (f"The pharmacy store records have no stock line for "
                        f"{', '.join(asked_unstocked)}. The store's inventory lists 17 molecules; "
                        "open the **Store records** tab to see them all. Clinical questions about "
                        f"{asked_unstocked[0]} can still be answered from the reference dataset.")
                return self._result("answered", text, [], info, t0, intent="store_records",
                                    reason="not_stocked", confidence=1.0, gate="store")
            hits, trace = self.retriever.search(question, k=k, sources=("store",))
            conf = confidence(hits, question, False, True)
            if not hits or conf < 0.35:
                return self._result(
                    "declined", "I couldn't match that to anything in the pharmacy store records. "
                    "Name a product (for example \"Lipitor stock\" or \"atenolol expiry\"), a "
                    "supplier, or ask about insurance plans.", hits, info, t0,
                    intent="store_records", reason="low_confidence", trace=trace,
                    confidence=conf, gate="relevance")
            targets = [hits[0]["slug"]]
        hits, trace = self.retriever.search(question, k=max(k, len(targets)),
                                            drug_slugs=targets, sources=("store",))
        hits = [h for h in hits if h["slug"] in targets] or hits
        text, used = A.compose_store(question, hits)
        if asked_unstocked:
            text += (f"\n\nNo stock line exists for {', '.join(asked_unstocked)} in the store "
                     "records.")
        return self._result("answered", text, hits, info, t0, intent="store_records",
                            trace=trace, confidence=0.95, cited=used, gate="store",
                            notes=["Store figures are as recorded in the pharmacy's own database "
                                   "(prices in USD). Expiry status is computed against today's "
                                   "date."])

    def _unknown_drug_hint(self, question):
        """Say what we *do* know about a name we can't answer clinically."""
        q = normalise(question)
        for name, slug in self.store_names.items():
            if len(name) >= 4 and name in q and slug.startswith("store-") \
                    and not slug.startswith(("store-supplier", "store-insurance")):
                c = next(c for c in self.store_chunks if c["slug"] == slug)
                return (f"{c['drug']} is in the pharmacy's **store records** (stock, price, "
                        f"expiry), but the clinical reference has no record for it, so I can "
                        f"answer stock questions about it but not clinical ones. Try "
                        f"\"{c['drug'].lower()} stock and expiry\".")
        for brand, generic in R.KNOWN_UNSTOCKED_BRANDS.items():
            if re.search(rf"\b{re.escape(brand)}\b", q):
                return (f"{brand.title()} is a brand of {generic}, which is not one of the "
                        f"medicines in this dataset.")
        return None

    def _result(self, status, text, hits, info, t0, intent=None, reason=None, trace=None,
                confidence=None, notes=None, engine="grounded composer", raw_llm=None, cited=None,
                gate=None):
        return {
            "status": status,
            "answer": text,
            "intent": intent,
            "reason": reason,
            "gate": gate,
            "confidence": confidence,
            "engine": engine,
            "notes": notes or [],
            "cited": cited or [],
            "raw_llm": raw_llm,
            "detected": {
                "medicines": [self.drugs[s]["name"] for s in info.get("drugs", [])],
                "matched_as": info.get("matched_names", []),
                "sections": info.get("sections", []),
                "conditions": info.get("conditions", [])[:5],
            },
            "sources": [{
                "n": i + 1, "drug": h["drug"], "section": h["section"], "text": h["text"],
                "score": h["score"], "part": f"{h['part']}/{h['parts']}", "slug": h["slug"],
                "drug_class": h["drug_class"],
                "source": "Pharmacy store records" if h.get("source") == "store"
                else "Clinical reference dataset",
            } for i, h in enumerate(hits)],
            "trace": trace or {},
            "disclaimer": safety.footer(),
            "latency_ms": int((time.perf_counter() - t0) * 1000),
        }
