"""Schema + builder helpers for the PharmaBot pharmacy dataset.

The dataset is written in these `dataset_src/batch*.py` files as compact Python
records, then expanded by `scripts/build_dataset.py` into the single shipped
dataset at `data/pharmacy_dataset.json` (plus a flat CSV mirror).

Why compact source + a build step instead of hand-written JSON?
  * It is far easier to review and extend 160 drugs as Python than as JSON.
  * The build step validates every record, fills defaults, normalises casing,
    derives the disease -> drug index and the pairwise interaction table, and
    fails loudly on a typo in a field name.
  * The shipped artefact stays a single plain dataset file, which is what the
    bot actually reads at runtime.

PROVENANCE / HONESTY NOTE (read this before the viva):
These records are an *educational summary* of well-established, textbook-level
drug information (indications, class, common adverse effects, major
interactions, label-level dosing ranges, pregnancy category, storage). They are
compiled from standard pharmacology references and the publicly published
package-insert content for each molecule. They are NOT a verbatim copy of any
single manufacturer's label, and they are NOT a substitute for the current
approved label in your country. `scripts/verify_against_openfda.py` is provided
so you can spot-check molecules against the official FDA label API when you have
internet - that is a verification tool, not a second training dataset.
"""

SEVERITY = ("minor", "moderate", "major", "contraindicated")

# Every section the bot can retrieve and cite. The key is the field name in a
# record; the value is the human-readable section title shown in a citation.
SECTIONS = {
    "uses": "Uses (indications)",
    "treats": "Conditions treated",
    "moa": "Mechanism of action",
    "cls": "Drug class",
    "adult": "Adult dosage (label)",
    "ped": "Paediatric dosage (label)",
    "maxd": "Maximum daily dose",
    "forms": "Dosage forms and strengths",
    "se_common": "Common side effects",
    "se_serious": "Serious side effects",
    "contra": "Contraindications",
    "warn": "Warnings and precautions",
    "boxed": "Boxed warning",
    "inter": "Drug interactions",
    "food": "Food and alcohol interactions",
    "preg": "Pregnancy",
    "lact": "Breastfeeding",
    "organ": "Kidney / liver adjustment",
    "store": "Storage",
    "od": "Overdose and antidote",
    "monitor": "Monitoring",
    "counsel": "Patient counselling",
    "price": "Approximate price (India)",
}

# Sections that must be present and non-empty for a record to be accepted.
REQUIRED = ("name", "cls", "uses", "treats", "adult", "se_common", "contra", "warn")

_RECORDS = []


def D(slug, name, **kw):
    """Declare one medicine record. Unknown keys raise, so typos cannot slip in."""
    allowed = set(SECTIONS) | {
        "name", "slug", "atc", "rx", "sched", "alias", "brands_in", "brands_gl",
        "otc_note", "pregnancy_category", "controlled",
    }
    bad = set(kw) - allowed
    if bad:
        raise KeyError(f"{slug}: unknown field(s) {sorted(bad)}")
    rec = {"slug": slug, "name": name}
    rec.update(kw)
    _RECORDS.append(rec)
    return rec


def records():
    return _RECORDS
