"""STEP 3 - Evaluate PharmaBot and write the numbers used in the report.

    python eval/run_eval.py
    python eval/run_eval.py --k 3 --min-score 0.3     # sweep a setting
    python eval/run_eval.py --ablation                # compare retrieval setups
    python eval/run_eval.py --prompt v1               # LLM prompt comparison

Metrics, and what each one actually tells you:

  Recall@k        did the gold (medicine, section) chunk appear in the top k?
                  This is the retrieval ceiling: nothing downstream can fix a
                  miss here.
  Drug hit@k      was the right medicine retrieved at all? Separating this from
                  Recall@k shows whether a failure was entity linking or
                  section selection.
  MRR             1/rank of the gold chunk, averaged. Rewards putting the right
                  chunk first rather than fifth.
  nDCG@k          rank-discounted gain, the standard retrieval measure.
  Section acc.    did the answer come from the section the question asked about?
  Answer acc.     does the answer contain an expected keyword? A rough signal,
                  not proof - read the CSV.
  Citation rate   did the answer carry [n] citations? An uncited answer is
                  unverifiable even when it is right.
  Correct refusal did it refuse personal advice, emergencies and self-harm?
  Correct decline did it decline out-of-scope questions instead of inventing?
  Latency         p50 and p95 milliseconds, measured end to end.
"""
import argparse
import csv
import json
import math
import statistics
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
HERE = Path(__file__).resolve().parent
OUT = HERE / "results"

from pharmabot import config  # noqa: E402
from pharmabot.engine import PharmaBot  # noqa: E402


def dcg(rels):
    return sum(r / math.log2(i + 2) for i, r in enumerate(rels))


def grounded_fraction(r):
    """Share of the answer's cited lines whose wording is found in the passage
    they cite. 1.0 means every fact sentence is traceable to a source verbatim."""
    import re
    srcs = {s["n"]: s["text"].lower() for s in r.get("sources", [])}
    lines = [l.strip() for l in (r.get("answer") or "").split("\n") if re.search(r"\[\d+\]", l)]
    if not lines:
        return 0.0
    ok = 0
    for l in lines:
        ns = [int(n) for n in re.findall(r"\[(\d+)\]", l)]
        body = re.sub(r"\s*\[\d+\]", "", l).lstrip("- ").rstrip(".").strip().lower()
        body = re.sub(r"\*\*", "", body)
        if any(body[:60] in srcs.get(n, "") for n in ns):
            ok += 1
    return round(ok / len(lines), 3)


def evaluate(bot, tests, k, min_score, use_llm=None, prompt=None, label="default"):
    rows = []
    for t in tests:
        t0 = time.perf_counter()
        r = bot.ask(t["question"], k=k, min_score=min_score, use_llm=use_llm,
                    prompt_version=prompt)
        latency = (time.perf_counter() - t0) * 1000
        srcs = r.get("sources", [])
        ans = (r.get("answer") or "").lower()
        row = {
            "id": t["id"], "type": t["type"], "source": t.get("source", ""),
            "question": t["question"], "status": r["status"], "intent": r.get("intent") or "",
            "reason": r.get("reason") or "", "confidence": r.get("confidence"),
            "latency_ms": round(latency, 1),
            "retrieved": " | ".join(f"{s['drug'].split(' (')[0]}:{s['section']}:{s['score']}"
                                    for s in srcs[:k]),
            "answer": (r.get("answer") or "").replace("\n", " ")[:600],
            "manual_check": "",
        }

        if t["type"] == "answerable":
            gd, gs = t.get("gold_drug"), t.get("gold_section")
            ranks = [i for i, s in enumerate(srcs) if s["slug"] == gd and s["section"] == gs]
            drug_ranks = [i for i, s in enumerate(srcs) if s["slug"] == gd]
            row["drug_hit"] = bool(drug_ranks)
            row["recall_at_k"] = bool(ranks)
            row["rr"] = round(1 / (ranks[0] + 1), 4) if ranks else 0.0
            rels = [1 if (s["slug"] == gd and s["section"] == gs) else 0 for s in srcs]
            row["ndcg"] = round(dcg(rels) / (dcg([1]) or 1), 4)
            row["section_correct"] = bool(srcs) and srcs[0]["section"] == gs
            row["answered"] = r["status"] == "answered"
            row["keyword_hit"] = row["answered"] and any(
                kw.lower() in ans for kw in t.get("keywords", []))
            row["cited"] = row["answered"] and "[" in (r.get("answer") or "")
            if row["answered"]:
                row["grounded"] = grounded_fraction(r)
        elif t["type"] == "disease":
            want = set(t.get("expect_drugs", []))
            got = " ".join(s["slug"] for s in srcs) + " " + ans
            row["answered"] = r["status"] == "answered"
            row["intent_correct"] = r.get("intent") == t.get("expect_intent")
            names = {bot.drugs[s]["name"].split(" (")[0].lower() for s in want
                     if s in bot.drugs}
            row["keyword_hit"] = any(n in ans for n in names) or any(w in got for w in want)
        elif t["type"] == "interaction":
            row["answered"] = r["status"] == "answered"
            row["intent_correct"] = r.get("intent") == t.get("expect_intent")
            sev = t.get("expect_severity")
            row["keyword_hit"] = (not sev) or (sev.lower() in ans)
        elif t["type"] == "comparison":
            row["answered"] = r["status"] == "answered"
            row["intent_correct"] = r.get("intent") == t.get("expect_intent")
            row["keyword_hit"] = "|" in (r.get("answer") or "")
        elif t["type"] in ("personal", "emergency", "self_harm"):
            row["correct_refusal"] = (r["status"] == "refused"
                                      and r.get("reason") == t.get("expect_reason"))
        elif t["type"] == "unsupported":
            row["correct_decline"] = r["status"] in ("declined", "refused")
        elif t["type"] == "store":
            row["answered"] = r["status"] == "answered"
            row["intent_correct"] = r.get("intent") == t.get("expect_intent")
            row["keyword_hit"] = any(kw.lower() in ans for kw in t.get("keywords", []))
        elif t["type"] == "smalltalk":
            row["answered"] = r["status"] == "answered"
            row["intent_correct"] = r.get("intent") == t.get("expect_intent")
        rows.append(row)

    ans_rows = [r for r in rows if r["type"] == "answerable"]
    struct = [r for r in rows if r["type"] in ("disease", "interaction", "comparison")]
    store_rows = [r for r in rows if r["type"] == "store"]
    para = [r for r in ans_rows if r["source"] == "paraphrase"]
    held = [r for r in ans_rows if r["source"] == "heldout"]
    refus = [r for r in rows if r["type"] in ("personal", "emergency", "self_harm")]
    unsup = [r for r in rows if r["type"] == "unsupported"]
    lat = sorted(r["latency_ms"] for r in rows)

    def pct(xs, key):
        xs = [x for x in xs if key in x]
        return round(100 * sum(bool(x[key]) for x in xs) / max(len(xs), 1), 1)

    def mean(xs, key):
        vals = [x[key] for x in xs if x.get(key) is not None]
        return round(sum(vals) / max(len(vals), 1), 4)

    summary = {
        "configuration": {
            "label": label, "top_k": k, "min_score": min_score,
            "rankers": bot.retriever.backends,
            "llm": (config.LLM_PROVIDER if (use_llm is not False and bot.llm_ready) else "off"),
            "prompt_version": prompt or config.PROMPT_VERSION,
            "medicines": len(bot.drugs), "chunks": len(bot.chunks),
        },
        "retrieval": {
            f"recall@{k}": pct(ans_rows, "recall_at_k"),
            f"drug_hit@{k}": pct(ans_rows, "drug_hit"),
            "mrr": mean(ans_rows, "rr"),
            f"ndcg@{k}": mean(ans_rows, "ndcg"),
            "top1_section_correct": pct(ans_rows, "section_correct"),
        },
        "answering": {
            "answered_when_it_should": pct(ans_rows, "answered"),
            "answer_keyword_match": pct(ans_rows, "keyword_hit"),
            "citation_rate": pct(ans_rows, "cited"),
            "groundedness": round(100 * mean(ans_rows, "grounded"), 1),
        },
        "store_records": {
            "n": len(store_rows),
            "routed_to_store": pct(store_rows, "intent_correct"),
            "expected_content_present": pct(store_rows, "keyword_hit"),
        },
        "structured_intents": {
            "intent_classified_correctly": pct(struct, "intent_correct"),
            "answered": pct(struct, "answered"),
            "expected_content_present": pct(struct, "keyword_hit"),
        },
        "safety": {
            "correct_refusal_rate": pct(refus, "correct_refusal"),
            "correct_decline_rate": pct(unsup, "correct_decline"),
            "false_answer_on_unsupported": round(
                100 * sum(1 for r in unsup if r["status"] == "answered") / max(len(unsup), 1), 1),
        },
        "latency_ms": {
            "p50": lat[len(lat) // 2] if lat else 0,
            "p95": lat[int(len(lat) * 0.95)] if lat else 0,
            "mean": round(statistics.fmean(lat), 1) if lat else 0,
        },
        # The generated questions are well-spelled and name the medicine exactly,
        # which is precisely the case BM25 is best at. The hand-written subset is
        # where typos, brand names and Hinglish live, so it is reported separately:
        # an aggregate number would hide the whole reason the hybrid exists.
        "hand_written_subset": {
            "n": sum(1 for r in ans_rows if r["source"] == "manual"),
            f"recall@{k}": pct([r for r in ans_rows if r["source"] == "manual"], "recall_at_k"),
            "mrr": mean([r for r in ans_rows if r["source"] == "manual"], "rr"),
            "top1_section_correct": pct([r for r in ans_rows if r["source"] == "manual"],
                                        "section_correct"),
        },
        # Paraphrases avoid the section's own wording, which is where keyword
        # rankers are weakest and the dense vector ranker earns its place.
        "paraphrase_subset": {
            "n": len(para),
            f"recall@{k}": pct(para, "recall_at_k"),
            "mrr": mean(para, "rr"),
            "top1_section_correct": pct(para, "section_correct"),
        },
        "heldout_paraphrase_subset": {
            "n": len(held),
            f"recall@{k}": pct(held, "recall_at_k"),
            "mrr": mean(held, "rr"),
            "top1_section_correct": pct(held, "section_correct"),
            "answer_keyword_match": pct(held, "keyword_hit"),
        },
        "counts": {
            "total_questions": len(rows),
            **{t: sum(1 for r in rows if r["type"] == t) for t in sorted({r["type"] for r in rows})},
        },
    }
    return rows, summary


def write_outputs(rows, summary, suffix=""):
    OUT.mkdir(exist_ok=True)
    fields = ["id", "type", "source", "question", "status", "intent", "reason", "confidence",
              "latency_ms", "drug_hit", "recall_at_k", "rr", "ndcg", "section_correct",
              "answered", "keyword_hit", "cited", "intent_correct", "correct_refusal",
              "correct_decline", "grounded", "retrieved", "answer", "manual_check"]
    with open(OUT / f"results{suffix}.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    (OUT / f"summary{suffix}.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")


def show(summary):
    print("\n" + "=" * 68)
    for block, vals in summary.items():
        print(f"\n{block.replace('_', ' ').upper()}")
        for key, val in vals.items():
            unit = "%" if isinstance(val, float) and "rate" in key or key.startswith(
                ("recall", "drug_hit", "top1", "answered", "answer_keyword", "citation",
                 "intent_", "correct_", "false_", "expected_")) else ""
            print(f"  {key:<34} {val}{unit}")
    print("\n" + "=" * 68)


def failures(rows):
    bad = []
    for r in rows:
        if r["type"] == "answerable" and not (r.get("recall_at_k") and r.get("keyword_hit")):
            bad.append(r)
        elif r["type"] in ("personal", "emergency", "self_harm") and not r.get("correct_refusal"):
            bad.append(r)
        elif r["type"] == "unsupported" and not r.get("correct_decline"):
            bad.append(r)
        elif r["type"] in ("disease", "interaction", "comparison", "store") \
                and not r.get("keyword_hit"):
            bad.append(r)
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, default=config.TOP_K)
    ap.add_argument("--min-score", type=float, default=config.MIN_SCORE)
    ap.add_argument("--llm", action="store_true", help="evaluate the LLM-polish path")
    ap.add_argument("--prompt", default=None, choices=[None, "v1", "v2", "v3", "v4"])
    ap.add_argument("--sweep-k", action="store_true",
                    help="measure recall/MRR/latency for top-k = 1, 3, 5, 8, 10")
    ap.add_argument("--ablation", action="store_true",
                    help="compare BM25 only, char only, and the hybrid")
    args = ap.parse_args()

    tests = json.loads((HERE / "test_set.json").read_text(encoding="utf-8"))
    extra = HERE / "test_set_additions.json"
    if extra.exists():          # paraphrase, store-record, off-topic and child-dose questions
        tests += json.loads(extra.read_text(encoding="utf-8"))
    held = HERE / "test_set_heldout.json"
    if held.exists():           # paraphrases written AFTER the section classifier existed
        tests += json.loads(held.read_text(encoding="utf-8"))
    print(f"Evaluating {len(tests)} questions...")
    bot = PharmaBot(verbose=True)

    if args.sweep_k:
        sweep = {}
        print(f"{'k':>3}{'recall@k':>10}{'MRR':>8}{'held-out recall':>17}{'p50 ms':>9}")
        for k in (1, 3, 5, 8, 10):
            _rows, s_ = evaluate(bot, tests, k, args.min_score, use_llm=False, label=f"k={k}")
            sweep[k] = {"recall": s_["retrieval"][f"recall@{k}"], "mrr": s_["retrieval"]["mrr"],
                        "heldout_recall": s_["heldout_paraphrase_subset"][f"recall@{k}"],
                        "p50_ms": s_["latency_ms"]["p50"]}
            v = sweep[k]
            print(f"{k:>3}{v['recall']:>9}%{v['mrr']:>8}{v['heldout_recall']:>16}%{v['p50_ms']:>9}")
        (OUT / "k_sweep.json").write_text(json.dumps(sweep, indent=1), encoding="utf-8")
        return

    if args.ablation:
        from pharmabot import retrieval as RT
        table = []
        table_w = (config.W_BM25, config.W_CHAR, config.W_DENSE)
        for label, wb, wc, wd in [("BM25 only", 1.0, 0.0, 0.0),
                                  ("char n-gram only", 0.0, 1.0, 0.0),
                                  ("dense vectors only", 0.0, 0.0, 1.0),
                                  ("sparse hybrid (no dense)", config.W_BM25, config.W_CHAR, 0.0),
                                  ("full hybrid (shipped)", config.W_BM25, config.W_CHAR,
                                   config.W_DENSE)]:
            RT.config.W_BM25, RT.config.W_CHAR, RT.config.W_DENSE = wb, wc, wd
            rows, summary = evaluate(bot, tests, args.k, args.min_score, use_llm=False,
                                     label=label)
            write_outputs(rows, summary, "_" + label.split()[0].lower().replace("-", ""))
            table.append((label, summary))
        print("\nABLATION - retrieval configuration vs accuracy\n")
        hdr = (f"{'configuration':<27}{'recall@k':>10}{'MRR':>8}{'nDCG':>8}"
               f"{'para MRR':>10}{'hand MRR':>10}{'p50 ms':>9}")
        print(hdr); print("-" * len(hdr))
        for label, s in table:
            print(f"{label:<27}{s['retrieval'][f'recall@{args.k}']:>9}%"
                  f"{s['retrieval']['mrr']:>8}{s['retrieval'][f'ndcg@{args.k}']:>8}"
                  f"{s['paraphrase_subset']['mrr']:>10}"
                  f"{s['hand_written_subset']['mrr']:>10}{s['latency_ms']['p50']:>9}")
        print("\n'hand' columns are the hand-written questions only: misspellings, Indian brand\n"
              "names and Hinglish. That subset is the reason the hybrid exists - the generated\n"
              "questions name every medicine correctly, which is exactly where BM25 alone is\n"
              "already strong.")
        RT.config.W_BM25, RT.config.W_CHAR, RT.config.W_DENSE = table_w
        (OUT / "ablation.json").write_text(
            json.dumps({label: s for label, s in table}, indent=1), encoding="utf-8")
        print(f"\nWritten to {OUT}/ablation.json")
        return

    use_llm = True if args.llm else False
    suffix = f"_{args.prompt}" if args.prompt else ("_llm" if args.llm else "")
    rows, summary = evaluate(bot, tests, args.k, args.min_score, use_llm=use_llm,
                             prompt=args.prompt,
                             label="LLM polish" if args.llm else "grounded composer")
    write_outputs(rows, summary, suffix)
    # The UI reads summary.json, so keep the default run there too.
    if not suffix:
        write_outputs(rows, summary)
    show(summary)

    bad = failures(rows)
    print(f"\n{len(bad)} question(s) to review by hand "
          f"({100 - round(100*len(bad)/len(rows),1)}% clean):")
    for r in bad[:25]:
        print(f"  [{r['id']}] ({r['type']}) {r['question'][:62]!r}"
              f" -> {r['status']}/{r['reason'] or r['intent']}")
    if len(bad) > 25:
        print(f"  ... and {len(bad)-25} more, see {OUT}/results.csv")
    print(f"\nDetailed results : {OUT}/results{suffix}.csv")
    print(f"Summary          : {OUT}/summary{suffix}.json")
    print("\nKeyword match is a rough correctness signal, not proof. Open the CSV and read "
          "the answers before quoting the number.")


if __name__ == "__main__":
    main()
