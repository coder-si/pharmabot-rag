"""STEP 1 - Build the single shipped dataset from dataset_src/*.py.

    python scripts/build_dataset.py

Outputs (all inside data/):
    pharmacy_dataset.json   the one dataset the bot reads at runtime
    pharmacy_dataset.csv    flat mirror for inspection / submission
    disease_index.json      condition -> medicines (reverse lookup)
    interactions.json       pairwise drug-drug interaction table
    dataset_report.txt      counts and completeness, for the report
"""
import csv, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "dataset_src"
DATA = ROOT / "data"
sys.path.insert(0, str(SRC))

import _schema  # noqa: E402
from _schema import REQUIRED, SECTIONS  # noqa: E402

for f in sorted(SRC.glob("batch*.py")):
    __import__(f.stem)

RAW = _schema.records()


def norm_sev(s):
    s = (s or "moderate").strip().lower()
    return s if s in ("minor", "moderate", "major", "contraindicated") else "moderate"


def build():
    DATA.mkdir(exist_ok=True)
    drugs, problems = [], []
    for r in RAW:
        missing = [k for k in REQUIRED if not r.get(k)]
        if missing:
            problems.append(f"{r['slug']}: missing {missing}")
        inter = [{"with": a, "effect": b, "severity": norm_sev(c)} for a, b, c in r.get("inter", [])]
        d = {
            "id": f"D{len(drugs)+1:03d}",
            "slug": r["slug"],
            "name": r["name"],
            "drug_class": r.get("cls", ""),
            "atc_code": r.get("atc", ""),
            "prescription_required": bool(r.get("rx", True)),
            "schedule_india": r.get("sched", ""),
            "controlled": bool(r.get("controlled", False)),
            "aliases": sorted({a.lower() for a in r.get("alias", [])}),
            "brand_names_india": r.get("brands_in", []),
            "brand_names_global": r.get("brands_gl", []),
            "treats": r.get("treats", []),
            "pregnancy_category": r.get("pregnancy_category", ""),
            "interactions": inter,
            "sections": {},
        }
        # Every retrievable/citable section, in a stable order.
        for key, title in SECTIONS.items():
            if key in ("inter",):
                continue
            v = r.get(key)
            if not v:
                continue
            if isinstance(v, (list, tuple)):
                text = "; ".join(str(x) for x in v)
            else:
                text = str(v)
            text = " ".join(text.split())
            if text:
                d["sections"][title] = text
        if inter:
            d["sections"][SECTIONS["inter"]] = "; ".join(
                f"{i['with']} ({i['severity']}): {i['effect']}" for i in inter)
        drugs.append(d)

    # ---- disease -> drugs reverse index -------------------------------------
    # The raw `treats` strings are written per medicine, so the same condition
    # appears in several near-identical forms: "Typhoid fever", "Typhoid fever
    # (where sensitive)", "Typhoid (as an option)". Left alone, a reverse lookup
    # returns three lists of one medicine each instead of one list of five. So
    # each condition is reduced to a canonical key and the lists are merged,
    # keeping the clearest surface form as the display name.
    import re as _re

    QUALIFIERS = _re.compile(
        r"\s*\((?:[^)]*(?:option|alternative|second-line|adjunct|where|if|with|as|off-label|"
        r"selected|minor|specialist|largely|treatment and|and)[^)]*)\)", _re.I)
    TRIM = _re.compile(r"\b(treatment|prophylaxis|prevention|management|therapy|symptom control|"
                       r"adjunct|maintenance)\b", _re.I)

    def canon(cond):
        c = QUALIFIERS.sub("", cond).strip()
        key = c.lower()
        key = _re.sub(r"\([^)]*\)", " ", key)
        key = TRIM.sub(" ", key)
        key = _re.sub(r"\b(and|or|the|of|in|for|with|a|an)\b", " ", key)
        key = _re.sub(r"[^a-z0-9 ]+", " ", key)
        words = sorted(set(w for w in key.split() if len(w) > 2))
        return " ".join(words) or c.lower(), c

    buckets = {}
    for d in drugs:
        for cond in d["treats"]:
            key, display = canon(cond.strip())
            b = buckets.setdefault(key, {"display": display, "drugs": {}})
            # Prefer the shortest, cleanest surface form as the display name.
            if len(display) < len(b["display"]):
                b["display"] = display
            b["drugs"][d["slug"]] = {"slug": d["slug"], "name": d["name"],
                                     "drug_class": d["drug_class"]}
    disease = {b["display"]: list(b["drugs"].values()) for b in buckets.values()}
    disease = dict(sorted(disease.items(), key=lambda kv: kv[0].lower()))

    # ---- pairwise interaction table -----------------------------------------
    pairs = []
    for d in drugs:
        for i in d["interactions"]:
            pairs.append({"drug": d["name"], "drug_slug": d["slug"], "interacts_with": i["with"],
                          "severity": i["severity"], "effect": i["effect"]})

    (DATA / "pharmacy_dataset.json").write_text(json.dumps(
        {"meta": {
            "name": "PharmaBot Pharmacy Knowledge Base",
            "version": "1.0",
            "records": len(drugs),
            "sections_per_record": sorted(SECTIONS.values()),
            "provenance": "Educational summary of well-established drug information compiled from "
                          "standard pharmacology references and publicly published package-insert "
                          "content. Not a verbatim copy of any single manufacturer's label and not "
                          "a substitute for the current approved label. For education only.",
            "region_focus": "India (brand names, schedules, approximate prices, local practice notes)",
        }, "drugs": drugs}, indent=1, ensure_ascii=False), encoding="utf-8")

    (DATA / "disease_index.json").write_text(json.dumps(disease, indent=1, ensure_ascii=False),
                                             encoding="utf-8")
    (DATA / "interactions.json").write_text(json.dumps(pairs, indent=1, ensure_ascii=False),
                                            encoding="utf-8")

    # ---- flat CSV mirror ----------------------------------------------------
    cols = ["id", "slug", "name", "drug_class", "atc_code", "prescription_required",
            "schedule_india", "aliases", "brand_names_india", "brand_names_global", "treats",
            "pregnancy_category"] + sorted(SECTIONS.values())
    with open(DATA / "pharmacy_dataset.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for d in drugs:
            row = {k: d.get(k) for k in cols}
            for k in ("aliases", "brand_names_india", "brand_names_global", "treats"):
                row[k] = " | ".join(d.get(k, []))
            for title in SECTIONS.values():
                row[title] = d["sections"].get(title, "")
            w.writerow(row)

    # ---- report -------------------------------------------------------------
    total_words = sum(len(t.split()) for d in drugs for t in d["sections"].values())
    fill = {t: sum(1 for d in drugs if t in d["sections"]) for t in sorted(SECTIONS.values())}
    lines = [
        "PharmaBot dataset build report",
        "=" * 50,
        f"medicines           : {len(drugs)}",
        f"total sections      : {sum(len(d['sections']) for d in drugs)}",
        f"total words         : {total_words:,}",
        f"distinct conditions : {len(disease)}",
        f"interaction pairs   : {len(pairs)}",
        f"brand names (India) : {sum(len(d['brand_names_india']) for d in drugs)}",
        "",
        "Section completeness (how many of the records carry each section):",
    ]
    for t, n in fill.items():
        lines.append(f"  {t:<34} {n:>4}/{len(drugs)}  {100*n/len(drugs):5.1f}%")
    if problems:
        lines += ["", "VALIDATION PROBLEMS:"] + [f"  {p}" for p in problems]
    else:
        lines += ["", "Validation: all records carry every required field."]
    (DATA / "dataset_report.txt").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))
    if problems:
        raise SystemExit("dataset validation failed")


if __name__ == "__main__":
    build()
