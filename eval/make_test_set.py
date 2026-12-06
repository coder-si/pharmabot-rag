"""Build the evaluation test set.

Two kinds of question, which is deliberate:

  * MACHINE-GENERATED, with gold labels taken straight from the dataset. A
    question like "What are the common side effects of metformin?" has an
    unambiguous gold answer - the (metformin, Common side effects) chunk - and
    generating these from the dataset means the gold labels cannot drift from
    what the bot is searching, and there are enough of them for the retrieval
    metrics to mean something.
  * HAND-WRITTEN, in test_set_manual.json. These are the cases that actually
    decide whether the bot is usable: misspellings, Indian brand names,
    Hinglish, condition lookups, interactions, comparisons, and the negatives
    it must refuse or decline.

Run:  python eval/make_test_set.py
"""
import json
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "data" / "pharmacy_dataset.json").read_text(encoding="utf-8"))
HERE = Path(__file__).resolve().parent

# How each section is asked about in a natural question, and which words a
# correct answer should contain. The keyword list is a rough correctness signal,
# not proof - the harness says so in its output.
TEMPLATES = {
    "Common side effects": ["What are the common side effects of {d}?",
                            "side effects of {d}", "What problems can {d} cause?"],
    "Uses (indications)": ["What is {d} used for?", "{d} uses",
                           "Why is {d} prescribed?"],
    "Adult dosage (label)": ["What is the usual adult dose of {d} on the label?",
                             "{d} adult dosage", "How often is {d} taken?"],
    "Paediatric dosage (label)": ["What does the label say about {d} dosing in children?",
                                  "{d} dose for children"],
    "Contraindications": ["Who should not take {d}?", "contraindications of {d}"],
    "Warnings and precautions": ["What are the warnings for {d}?",
                                 "What precautions apply to {d}?"],
    "Drug interactions": ["Which medicines interact with {d}?", "{d} drug interactions"],
    "Pregnancy": ["Is {d} safe in pregnancy?", "{d} in pregnancy"],
    "Breastfeeding": ["Can {d} be used while breastfeeding?", "{d} and breastfeeding"],
    "Storage": ["How should {d} be stored?", "{d} storage instructions"],
    "Mechanism of action": ["How does {d} work?", "mechanism of action of {d}"],
    "Overdose and antidote": ["What happens in {d} overdose?", "antidote for {d}"],
    "Maximum daily dose": ["What is the maximum daily dose of {d}?"],
    "Kidney / liver adjustment": ["Does {d} need a dose change in kidney disease?",
                                  "{d} in liver impairment"],
    "Monitoring": ["What monitoring is needed on {d}?", "{d} blood tests"],
    "Serious side effects": ["What are the serious side effects of {d}?"],
    "Boxed warning": ["What is the boxed warning for {d}?"],
    "Drug class": ["What class of drug is {d}?"],
    "Approximate price (India)": ["How much does {d} cost in India?"],
    "Patient counselling": ["What advice should a patient on {d} be given?"],
    "Food and alcohol interactions": ["Should {d} be taken with food?",
                                      "Can you drink alcohol on {d}?"],
}


def short_name(name):
    """A name a person would actually type.

    "Paracetamol (Acetaminophen)" -> "Paracetamol", but "Regular (soluble) human
    insulin" must not become "Regular", so a too-short or too-generic head is
    rejected in favour of the full name.
    """
    head = name.split(" (")[0].split(" + ")[0].strip()
    generic = {"regular", "oral", "iron", "zinc", "vitamin"}
    if len(head) < 6 or head.lower() in generic:
        return re.sub(r"\s*\([^)]*\)", "", name).strip()
    return head


def main(per_section=4, seed=7):
    rnd = random.Random(seed)
    tests, tid = [], 0
    drugs = DATA["drugs"]
    for section, templates in TEMPLATES.items():
        having = [d for d in drugs if section in d["sections"]]
        if not having:
            continue
        rnd.shuffle(having)
        for d in having[:per_section]:
            tid += 1
            tmpl = templates[tid % len(templates)]
            # Keywords: the most distinctive words of the gold section, which a
            # correct answer is very likely to contain.
            words = [w.strip(".,;:()").lower() for w in d["sections"][section].split()]
            keys = [w for w in words if len(w) > 6][:6] or words[:4]
            tests.append({
                "id": f"G{tid:03d}", "source": "generated", "type": "answerable",
                "question": tmpl.format(d=short_name(d["name"])),
                "gold_drug": d["slug"], "gold_section": section,
                "keywords": keys[:4],
                "expect_status": "answered",
            })
    manual = json.loads((HERE / "test_set_manual.json").read_text(encoding="utf-8"))
    tests.extend(manual)
    out = HERE / "test_set.json"
    out.write_text(json.dumps(tests, indent=1, ensure_ascii=False), encoding="utf-8")
    kinds = {}
    for t in tests:
        kinds[t["type"]] = kinds.get(t["type"], 0) + 1
    print(f"{len(tests)} test questions written to {out.name}")
    for kind, n in sorted(kinds.items()):
        print(f"  {kind:<22} {n}")


if __name__ == "__main__":
    main()
