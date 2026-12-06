"""Grounded answer composer - the part that works with no LLM at all.

Every sentence it produces is either copied from the dataset or is fixed
scaffolding, and each fact carries a [n] citation pointing at the exact
(medicine, section) chunk it came from. That is what makes the answers
verifiable, and it is also why the bot cannot hallucinate a drug fact: there is
no generative step in the default path.
"""
import re

from . import router as R
from .text import normalise, tokens

MAX_SENTENCES = 6


def split_sentences(text):
    parts = re.split(r"(?<=[.;])\s+(?=[A-Z0-9])", text)
    return [p.strip() for p in parts if len(p.strip()) > 2]


def pick_sentences(text, question, limit=3):
    """The sentences in a chunk that actually answer the question.

    Ranked by overlap with the question's content words, with position as a
    tie-break, then restored to their original order so the prose still reads
    naturally.
    """
    sents = split_sentences(text)
    if len(sents) <= limit:
        return sents
    qt = set(tokens(question))
    scored = []
    for i, s in enumerate(sents):
        st = set(tokens(s))
        overlap = len(qt & st) / (len(qt) or 1)
        scored.append((overlap - i * 0.01, i, s))
    chosen = sorted(scored, reverse=True)[:limit]
    return [s for _, _, s in sorted(chosen, key=lambda x: x[1])]


def context_block(hits):
    """The numbered passages used for citations and for any LLM polish."""
    return "\n\n".join(
        f"[{n}] ({h['drug']} - {h['section']})\n{h['text']}" for n, h in enumerate(hits, 1))


def _cite(n):
    return f" [{n}]"


def compose_section_lookup(question, hits, info, drugs):
    """drug + section: quote only the relevant sentences, each cited.

    When the router identified which sections the question is about, the answer
    is built from those sections alone. Padding it out with whatever else
    scored highly is how a bot ends up answering "is it safe in pregnancy" with
    a sentence about the price, so unrelated high-scoring chunks are left as
    sources the user can open rather than being written into the answer.
    """
    wanted = info.get("sections") or []
    on_topic = [(n, h) for n, h in enumerate(hits, 1) if h["section"] in wanted] if wanted else []
    chosen = on_topic or [(n, h) for n, h in enumerate(hits, 1)][:2]

    lines, used, sentences = [], [], 0
    per_chunk = 3 if len(chosen) == 1 else 2
    for n, h in chosen[:3]:
        for s in pick_sentences(h["text"], question, limit=per_chunk):
            if sentences >= MAX_SENTENCES:
                break
            lines.append(s.rstrip(".;") + "." + _cite(n))
            sentences += 1
        used.append(n)
        if sentences >= MAX_SENTENCES:
            break

    named = ", ".join(dict.fromkeys(h["drug"] for _, h in chosen[:3]))
    label = ", ".join(dict.fromkeys(h["section"].lower() for _, h in chosen[:2]))
    head = f"**{named}** - {label}:"
    body = "\n\n".join(lines)
    missing = [w for w in wanted if not any(h["section"] == w for h in hits)]
    tail = ""
    if missing:
        tail = ("\n\nThe reference has no " + human_list([m.lower() for m in missing]) +
                " section for this medicine.")
    return f"{head}\n\n{body}{tail}", used


def compose_identify(question, hits, info, drugs):
    """"what is X": a compact profile built from structured fields."""
    slug = info["drugs"][0]
    d = drugs[slug]
    bits = [f"**{d['name']}** is {article(d['drug_class'])} {d['drug_class'].lower()}."]
    if d["treats"]:
        bits.append("It is used for " + human_list(d["treats"][:6]) + ".")
    if d["brand_names_india"]:
        bits.append("Common Indian brands include " + human_list(d["brand_names_india"][:5]) + ".")
    bits.append("It is " + ("a prescription-only medicine" if d["prescription_required"]
                            else "available over the counter") +
                (f" ({d['schedule_india']})" if d["schedule_india"] else "") + ".")
    used = []
    for n, h in enumerate(hits, 1):
        if h["section"] in ("Uses (indications)", "Mechanism of action"):
            s = pick_sentences(h["text"], question, limit=1)
            if s:
                bits.append(s[0].rstrip(".;") + "." + _cite(n))
                used.append(n)
        if len(used) >= 2:
            break
    bits.append("Ask me about its dose, side effects, warnings, interactions, "
                "use in pregnancy or storage for the detail.")
    return "\n\n".join(bits), used


def compose_disease_to_drug(question, hits, info, drugs, disease_index):
    """"which medicine for X": a reverse lookup over the structured index.

    The top-ranked conditions are merged into a single de-duplicated list rather
    than printed as several one-item lists, because a user asking "which
    medicine for a throat infection" wants one answer, not a separate list for
    "Pharyngitis", "Pharyngitis and tonsillitis" and "Streptococcal
    pharyngitis".
    """
    conds = [c for c in (info.get("conditions") or []) if c in disease_index]
    if not conds:
        return None, []
    primary = conds[0]
    # Only merge a secondary condition if it is genuinely the same thing worded
    # differently - it must share a distinctive word with the primary. Without
    # this check, "typhoid" quietly absorbs "Fever" and the answer stops being
    # an answer to the question asked.
    def key_words(c):
        return {t for t in tokens(c) if len(t) >= 4} - {
            "acute", "chronic", "severe", "mild", "treatment", "prophylaxis", "prevention",
            "infection", "disease", "disorder", "syndrome", "children", "adults", "patients"}
    pk = key_words(primary)
    # Merge only conditions at least as specific as the primary one, i.e. whose
    # key words are a superset. "Hypertension" absorbs "Resistant hypertension",
    # but "Typhoid fever" must not absorb plain "Fever", which is its broader
    # parent and would turn the answer into a list of antipyretics.
    related = [primary] + [c for c in conds[1:4] if pk and pk <= key_words(c)]
    merged, origin = {}, {}
    for cond in related:
        for m in disease_index.get(cond, []):
            if m["slug"] not in merged:
                merged[m["slug"]] = m
                origin[m["slug"]] = cond
    rows = []
    for m in list(merged.values())[:10]:
        d = drugs[m["slug"]]
        rx = "prescription" if d["prescription_required"] else "over the counter"
        extra = "" if origin[m["slug"]] == primary else f" - listed under {origin[m['slug']]}"
        rows.append(f"- **{d['name']}** - {d['drug_class'].lower()} ({rx}){extra}")
    others = [c for c in related[1:]]
    head = f"**{primary}** - the dataset lists {len(merged)} medicine(s)"
    if others:
        head += " (including entries for " + human_list(others) + ")"
    head += ":"
    out = head + "\n" + "\n".join(rows)
    out += ("\n\nThese are the medicines the dataset associates with that condition, not a "
            "recommendation for any particular person: the right choice depends on the "
            "diagnosis, severity, allergies, other conditions and medicines, pregnancy and "
            "local resistance patterns. Ask me about any one of them for its dose, side "
            "effects or cautions.")
    return out, []


def compose_disease_search(question, hits, info, drugs):
    """"which medicine for X" where X is not an exact condition name.

    Falls back to the medicines whose indications text was retrieved, grouped by
    medicine rather than quoted as prose, because the question asks *which*
    medicine rather than *what does this one do*.
    """
    seen, rows = set(), []
    for n, h in enumerate(hits, 1):
        if h["slug"] in seen:
            continue
        if h["section"] not in ("Uses (indications)", "Conditions treated"):
            continue
        seen.add(h["slug"])
        d = drugs[h["slug"]]
        rx = "prescription" if d["prescription_required"] else "over the counter"
        why = short(h["text"], 22)
        rows.append(f"- **{d['name']}** - {d['drug_class'].lower()} ({rx}){_cite(n)}\n    {why}")
        if len(rows) >= 6:
            break
    if not rows:
        return None, []
    out = ("Based on the indications in the dataset, these medicines are the closest match:\n\n"
           + "\n".join(rows) +
           "\n\nThis is a search over the dataset's indications, not a treatment "
           "recommendation. Which one is right depends on the diagnosis, severity, allergies, "
           "other medicines and local resistance patterns, so confirm with a doctor or "
           "pharmacist. Ask me about any of these for its dose, side effects or cautions.")
    return out, list(range(1, len(rows) + 1))


def compose_interaction(question, hits, info, drugs, pairs):
    """"can I take A with B": checked against the structured interaction table.

    Also handles the common case where only one of the two medicines is in the
    dataset. The known medicine's own interaction list often names the other
    drug (or its class) explicitly, so the question is still answerable - and
    saying "allopurinol plus azathioprine is dangerous" matters far more than
    noting that azathioprine has no record of its own.
    """
    slugs = info["drugs"][:3]
    names = [drugs[s]["name"] for s in slugs]
    if len(slugs) == 1:
        return _one_sided_interaction(question, slugs[0], drugs)
    found = []
    for i, a in enumerate(slugs):
        for b in slugs[i + 1:]:
            da, db = drugs[a], drugs[b]
            for rec in da["interactions"]:
                if matches_drug(rec["with"], db):
                    found.append((da["name"], db["name"], rec))
            for rec in db["interactions"]:
                if matches_drug(rec["with"], da):
                    found.append((db["name"], da["name"], rec))
    header = "**Interaction check: " + " + ".join(names) + "**"
    if not found:
        body = ("The reference does not list a specific interaction between these medicines. "
                "That is not the same as proving the combination is safe - the dataset covers "
                "major documented interactions only, and it cannot account for your other "
                "medicines, doses or conditions. Confirm with a pharmacist before combining them.")
        return f"{header}\n\n{body}", []
    sev_order = {"contraindicated": 0, "major": 1, "moderate": 2, "minor": 3}
    found.sort(key=lambda f: sev_order.get(f[2]["severity"], 9))
    rows = []
    seen = set()
    for a, b, rec in found:
        key = (rec["severity"], rec["effect"][:40])
        if key in seen:
            continue
        seen.add(key)
        badge = {"contraindicated": "DO NOT COMBINE", "major": "MAJOR",
                 "moderate": "MODERATE", "minor": "MINOR"}[rec["severity"]]
        rows.append(f"- **[{badge}]** {a} + {b}: {rec['effect']}.")
    worst = found[0][2]["severity"]
    verdict = {
        "contraindicated": "The reference lists this combination as one that should not be used.",
        "major": "The reference lists a major interaction here. This combination needs a "
                 "prescriber's judgement, not a self-decision.",
        "moderate": "The reference lists a moderate interaction. It is often manageable with "
                    "monitoring or spacing of doses, but ask a pharmacist.",
        "minor": "The reference lists only a minor interaction.",
    }[worst]
    return f"{header}\n\n" + "\n".join(rows) + f"\n\n{verdict}", []


def _one_sided_interaction(question, slug, drugs):
    """Interaction question where only one medicine is in the dataset."""
    d = drugs[slug]
    qt = {t for t in tokens(question) if len(t) >= 4}
    own = {t for t in tokens(d["name"])} | {t for a in d["aliases"] for t in tokens(a)}
    other = qt - own - {"interact", "interaction", "together", "combin", "safe", "take",
                        "tablet", "medicin", "along"}
    found = []
    for rec in d["interactions"]:
        wt = {t for t in tokens(rec["with"])}
        if other & wt:
            found.append(rec)
    header = f"**Interaction check: {d['name']}**"
    if not found:
        return (f"{header}\n\nOnly **{d['name']}** is in my dataset, and its interaction list "
                f"does not name the other medicine you mentioned. I cannot check a pair where "
                f"one side is missing, so this is not a clean bill of health - ask a pharmacist, "
                f"who can check both.\n\nOpen the **Dataset** tab to see which medicines I "
                f"cover.", [])
    order = {"contraindicated": 0, "major": 1, "moderate": 2, "minor": 3}
    found.sort(key=lambda r: order.get(r["severity"], 9))
    badge = {"contraindicated": "DO NOT COMBINE", "major": "MAJOR",
             "moderate": "MODERATE", "minor": "MINOR"}
    rows = [f"- **[{badge[r['severity']]}]** with {r['with']}: {r['effect']}."
            for r in found[:4]]
    worst = found[0]["severity"]
    verdict = {
        "contraindicated": "The dataset lists this as a combination that should not be used.",
        "major": "The dataset lists a major interaction here. This needs a prescriber's "
                 "judgement, not a self-decision.",
        "moderate": "The dataset lists a moderate interaction, often manageable with monitoring "
                    "or spaced dosing, but ask a pharmacist.",
        "minor": "The dataset lists only a minor interaction.",
    }[worst]
    note = (f"\n\nNote: only **{d['name']}** is in my dataset. The finding above comes from its "
            f"own interaction list, so it is one-sided - a pharmacist can check both medicines.")
    return f"{header}\n\n" + "\n".join(rows) + f"\n\n{verdict}{note}", []


def compose_comparison(question, hits, info, drugs):
    """"A vs B": a field-by-field comparison from the structured record."""
    slugs = info["drugs"][:2]
    a, b = drugs[slugs[0]], drugs[slugs[1]]
    rows = [("Class", a["drug_class"], b["drug_class"]),
            ("Mainly used for", human_list(a["treats"][:3]), human_list(b["treats"][:3])),
            ("Usual adult dose", short(a["sections"].get("Adult dosage (label)", "-")),
             short(b["sections"].get("Adult dosage (label)", "-"))),
            ("Common side effects", short(a["sections"].get("Common side effects", "-")),
             short(b["sections"].get("Common side effects", "-"))),
            ("Pregnancy", short(a["sections"].get("Pregnancy", "-")),
             short(b["sections"].get("Pregnancy", "-"))),
            ("Availability", "Prescription" if a["prescription_required"] else "Over the counter",
             "Prescription" if b["prescription_required"] else "Over the counter")]
    out = [f"**{a['name']} vs {b['name']}**", "",
           f"| | {a['name']} | {b['name']} |", "|---|---|---|"]
    for label, x, y in rows:
        out.append(f"| **{label}** | {x} | {y} |")
    out.append("")
    out.append("Neither is simply 'better': the right choice depends on what is being treated, "
               "the person's other conditions and medicines, and tolerance. Ask me about either "
               "one for the full detail.")
    return "\n".join(out), []


def compose_population(question, hits, info, drugs):
    """pregnancy / children / kidney / liver questions."""
    q = normalise(question)
    want = []
    if "pregnan" in q or "conceive" in q or "trimester" in q:
        want.append("Pregnancy")
    if "breastfeed" in q or "lactation" in q or "nursing" in q or "feeding" in q:
        want.append("Breastfeeding")
    if "child" in q or "kid" in q or "baby" in q or "infant" in q or "paediatric" in q or "pediatric" in q:
        want.append("Paediatric dosage (label)")
    if "kidney" in q or "renal" in q or "liver" in q or "hepatic" in q or "dialysis" in q:
        want.append("Kidney / liver adjustment")
    if not want:
        want = ["Warnings and precautions"]
    lines, used = [], []
    name = drugs[info["drugs"][0]]["name"] if info["drugs"] else ""
    for n, h in enumerate(hits, 1):
        if h["section"] in want:
            for s in pick_sentences(h["text"], question, limit=3):
                lines.append(s.rstrip(".;") + "." + _cite(n))
            used.append(n)
    if not lines:
        return None, []
    return f"**{name}** - {human_list([w.lower() for w in want])}:\n\n" + "\n\n".join(lines), used


# ---- small helpers --------------------------------------------------------
def matches_drug(text, drug):
    t = normalise(text)
    keys = [drug["name"], drug["slug"].replace("_", " ")] + drug["aliases"] + \
           drug["brand_names_india"] + drug["brand_names_global"]
    keys.append(re.sub(r"\s*\([^)]*\)", "", drug["name"]))
    for k in keys:
        k = normalise(k)
        if len(k) >= 4 and k in t:
            return True
    # class-level entries such as "NSAIDs" or "ACE inhibitors"
    cls = normalise(drug["drug_class"])
    for word in ("nsaid", "ace inhibitor", "arb", "statin", "beta blocker", "sulfonylurea",
                 "macrolide", "benzodiazepine", "ssri", "diuretic", "opioid", "quinolone",
                 "fluoroquinolone", "anticoagulant", "antiplatelet", "proton pump", "cephalosporin",
                 "tetracycline", "corticosteroid", "antihistamine"):
        if word in t and word in cls:
            return True
    return False


def human_list(items):
    items = [str(i) for i in items if i]
    if not items:
        return "-"
    if len(items) == 1:
        return items[0]
    return ", ".join(items[:-1]) + " and " + items[-1]


def short(text, words=18):
    w = str(text).split()
    return " ".join(w[:words]) + ("..." if len(w) > words else "")


def article(word):
    return "an" if str(word)[:1].lower() in "aeiou" else "a"


def compose_store(question, hits):
    """Answer from the pharmacy store records, every sentence cited.

    Store chunks are short and factual (one per molecule, supplier or the
    insurance list), so the composer quotes the sentences most relevant to the
    question - expiry sentences for an expiry question, price sentences for a
    price question - and keeps the opening "the store stocks..." line for context.
    """
    if not hits:
        return "", []
    lines, used = [], []
    for n, h in enumerate(hits[:3], 1):
        if h.get("store_kind") == "insurance":
            sents = [h["text"]]                      # one list; splitting it loses plans
        else:
            sents = re.split(r"(?<=\.)\s+(?=[A-Z])", h["text"])
        if len(sents) > 9:
            sents = [sents[0]] + pick_sentences(h["text"], question, limit=6)
        for s in sents:
            lines.append(s.strip().rstrip(".;") + "." + _cite(n))
        used.append(n)
    names = ", ".join(dict.fromkeys(h["drug"] for h in hits[:3]))
    return f"**{names}** - pharmacy store records:\n\n" + "\n\n".join(lines), used
