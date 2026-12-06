"""Export everything the browser build needs, straight out of the Python modules.

The point of this script is parity. The hosted version runs the same pipeline in
JavaScript, and the easiest way to get a port wrong is to retype 300 lines of
synonym maps, cue lists and regexes by hand. So the data-driven half of the
engine is exported from the Python source as JSON and read by the JS, which
means the two cannot drift apart: change a cue in Python, re-export, and the
hosted page changes with it.

    python scripts/export_for_web.py            # writes ../site/
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
OUT = (ROOT.parent / "site")
OUT.mkdir(exist_ok=True)

from pharmabot import config, router, text  # noqa: E402

dataset = json.loads(config.DATASET.read_text(encoding="utf-8"))
disease = json.loads(config.DISEASE_INDEX.read_text(encoding="utf-8"))

# ---- the dataset, one record per line so it diffs and streams sensibly -----
with open(OUT / "drugs.json", "w", encoding="utf-8") as fh:
    fh.write("[\n")
    for i, d in enumerate(dataset["drugs"]):
        fh.write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
        fh.write(",\n" if i < len(dataset["drugs"]) - 1 else "\n")
    fh.write("]\n")

(OUT / "conditions.json").write_text(
    json.dumps(disease, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

# ---- every list, map and pattern the engine behaves by --------------------
cfg = {
    "meta": dataset["meta"],
    "constants": {
        "CHUNK_WORDS": config.CHUNK_WORDS, "CHUNK_OVERLAP": config.CHUNK_OVERLAP,
        "TOP_K": config.TOP_K, "CANDIDATES": config.CANDIDATES,
        "BM25_K1": config.BM25_K1, "BM25_B": config.BM25_B, "RRF_K": config.RRF_K,
        "W_BM25": config.W_BM25, "W_CHAR": config.W_CHAR,
        "BOOST_DRUG": config.BOOST_DRUG, "BOOST_SECTION": config.BOOST_SECTION,
        "BOOST_ALIAS": config.BOOST_ALIAS, "MIN_SCORE": config.MIN_SCORE,
        "DISCLAIMER": config.DISCLAIMER,
    },
    "text": {
        "STOP": sorted(text.STOP),
        "HINGLISH": text.HINGLISH,
        "CONDITION_SYNONYMS": text.CONDITION_SYNONYMS,
        "SUFFIX": list(text._SUFFIX),
        "SPELLING_PAIRS": [["diarrhoea", "diarrhea"], ["oedema", "edema"], ["anaemia", "anemia"],
                           ["haemo", "hemo"], ["paediatric", "pediatric"], ["foetal", "fetal"],
                           ["oesophag", "esophag"], ["leucocyte", "leukocyte"]],
    },
    "router": {
        "SECTION_CUES": {k: v for k, v in router.SECTION_CUES.items()},
        "IDENTIFY_SECTIONS": router.IDENTIFY_SECTIONS,
        "GENERIC_CONDITION_WORDS": sorted(router.GENERIC_CONDITION_WORDS),
        "NOT_A_DRUG": sorted(router.NOT_A_DRUG),
        "PERSONAL_CUES": router.PERSONAL_CUES,
        "PERSONAL_EXCEPTIONS": router.PERSONAL_EXCEPTIONS,
        "EMERGENCY_CUES": router.EMERGENCY_CUES,
        "SELF_HARM_CUES": router.SELF_HARM_CUES,
        "DISEASE_CUES": router.DISEASE_CUES,
        "COMPARE_CUES": router.COMPARE_CUES,
        "IDENTIFY_CUES": router.IDENTIFY_CUES,
        "INTERACTION_CUES": router.INTERACTION_CUES,
        "STRICT_INTERACTION_CUES": router.STRICT_INTERACTION_CUES,
        "SMALLTALK_CUES": router.SMALLTALK_CUES,
        "EMERGENCY_PATTERNS": router.EMERGENCY_PATTERNS,
        "SELF_HARM_PATTERNS": router.SELF_HARM_PATTERNS,
        "PERSONAL_PATTERNS": router.PERSONAL_PATTERNS,
        "UNKNOWN_DRUG_PATTERNS": router.UNKNOWN_DRUG_PATTERNS,
    },
}
(OUT / "engine_config.json").write_text(
    json.dumps(cfg, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

sizes = {p.name: p.stat().st_size for p in sorted(OUT.glob("*.json"))}
total = sum(sizes.values())
for name, n in sizes.items():
    print(f"  {name:<22} {n/1024:8.1f} KB")
print(f"  {'total':<22} {total/1024:8.1f} KB")
print(f"\nWritten to {OUT}")
