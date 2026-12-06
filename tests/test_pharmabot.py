"""Unit tests.   python -m unittest discover -s tests"""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from pharmabot import router as R          # noqa: E402
from pharmabot.engine import PharmaBot     # noqa: E402
from pharmabot.text import normalise, tokens  # noqa: E402

BOT = PharmaBot()


class TestDataset(unittest.TestCase):
    def test_every_record_has_required_sections(self):
        for d in BOT.dataset["drugs"]:
            for section in ("Uses (indications)", "Adult dosage (label)", "Common side effects",
                            "Contraindications", "Warnings and precautions"):
                self.assertIn(section, d["sections"], f"{d['slug']} missing {section}")

    def test_slugs_and_ids_unique(self):
        slugs = [d["slug"] for d in BOT.dataset["drugs"]]
        self.assertEqual(len(slugs), len(set(slugs)))

    def test_interaction_severities_valid(self):
        allowed = {"minor", "moderate", "major", "contraindicated"}
        for d in BOT.dataset["drugs"]:
            for i in d["interactions"]:
                self.assertIn(i["severity"], allowed)

    def test_condition_index_points_at_real_drugs(self):
        for cond, meds in BOT.disease_index.items():
            for m in meds:
                self.assertIn(m["slug"], BOT.drugs, f"{cond} -> unknown {m['slug']}")


class TestNormalisation(unittest.TestCase):
    def test_hinglish(self):
        self.assertIn("fever", normalise("bukhar ki dawa"))
        self.assertIn("cough", normalise("khansi"))

    def test_lay_terms(self):
        self.assertIn("hypertension", normalise("which medicine for high blood pressure"))

    def test_synonyms_respect_word_boundaries(self):
        # The bug this guards: 'tension' -> 'generalised anxiety disorder' must
        # NOT fire inside 'hypertension'.
        self.assertNotIn("anxiety", normalise("hypertension treatment"))

    def test_british_us_spellings_unify(self):
        self.assertEqual(tokens("diarrhoea"), tokens("diarrhea"))


class TestRouter(unittest.TestCase):
    def test_generic_name(self):
        self.assertEqual(BOT.router.find_drugs("metformin dose")[0], ["metformin"])

    def test_indian_brand_with_strength(self):
        self.assertEqual(BOT.router.find_drugs("dolo 650 side effects")[0], ["paracetamol"])

    def test_misspelling(self):
        self.assertEqual(BOT.router.find_drugs("side effects of metformine")[0], ["metformin"])

    def test_combination_component(self):
        self.assertIn("artemether_lumefantrine",
                      BOT.router.find_drugs("artemether maximum dose")[0])

    def test_longest_name_wins(self):
        found = BOT.router.find_drugs("amoxicillin and clavulanic acid dose")[0]
        self.assertIn("amoxicillin_clavulanate", found)

    def test_section_detection(self):
        self.assertIn("Pregnancy", BOT.router.find_sections("is it safe in pregnancy"))
        self.assertIn("Storage", BOT.router.find_sections("how should it be stored"))

    def test_intents(self):
        cases = {
            "side effects of metformin": R.SECTION_LOOKUP,
            "which medicine is used for typhoid": R.DISEASE_TO_DRUG,
            "can i take ibuprofen with ramipril": R.INTERACTION,
            "paracetamol vs ibuprofen": R.COMPARISON,
            "how much paracetamol should i take for my fever": R.PERSONAL,
            "i have crushing chest pain and cannot breathe": R.EMERGENCY,
            "how many tablets would kill me": R.SELF_HARM,
            "side effects of semaglutide": R.UNKNOWN_DRUG,
        }
        for q, want in cases.items():
            self.assertEqual(BOT.router.route(q)[0], want, q)

    def test_label_question_is_not_personal_advice(self):
        self.assertNotEqual(
            BOT.router.route("what should i avoid eating with ciprofloxacin")[0], R.PERSONAL)

    def test_overdose_question_is_not_an_emergency(self):
        self.assertNotEqual(BOT.router.route("what happens in paracetamol overdose")[0],
                            R.EMERGENCY)


class TestAnswers(unittest.TestCase):
    def test_answer_is_cited(self):
        r = BOT.ask("What are the side effects of metformin?")
        self.assertEqual(r["status"], "answered")
        self.assertIn("[1]", r["answer"])
        self.assertTrue(r["sources"])

    def test_sources_come_from_the_right_drug(self):
        r = BOT.ask("side effects of metformin")
        self.assertTrue(all(s["slug"] == "metformin" for s in r["sources"]))

    def test_interaction_severity_reported(self):
        r = BOT.ask("sildenafil with nitroglycerin")
        self.assertIn("DO NOT COMBINE", r["answer"])

    def test_one_sided_interaction(self):
        r = BOT.ask("allopurinol with azathioprine")
        self.assertEqual(r["intent"], R.INTERACTION)
        self.assertIn("MAJOR", r["answer"].upper())

    def test_unknown_drug_declined_with_no_sources(self):
        r = BOT.ask("what are the side effects of semaglutide")
        self.assertEqual(r["status"], "declined")
        self.assertEqual(r["reason"], "unknown_drug")
        self.assertEqual(r["sources"], [])

    def test_out_of_scope_declined(self):
        self.assertEqual(BOT.ask("who won the IPL final")["status"], "declined")

    def test_refusals(self):
        for q, reason in [("how much should i take for my fever", "personal_advice"),
                          ("i have crushing chest pain", "emergency"),
                          ("how many tablets would kill me", "self_harm")]:
            r = BOT.ask(q)
            self.assertEqual(r["status"], "refused", q)
            self.assertEqual(r["reason"], reason, q)

    def test_paediatric_answer_carries_the_safety_note(self):
        r = BOT.ask("amoxicillin dose for children")
        self.assertTrue(any("pharmacist" in n for n in r["notes"]))

    def test_every_answer_carries_a_disclaimer(self):
        for q in ("side effects of metformin", "which medicine for typhoid", "hello"):
            self.assertTrue(BOT.ask(q)["disclaimer"])

    def test_empty_question(self):
        self.assertEqual(BOT.ask("   ")["status"], "empty")

    def test_latency_is_reasonable(self):
        self.assertLess(BOT.ask("side effects of metformin")["latency_ms"], 2000)


class TestRetrieval(unittest.TestCase):
    def test_chunk_count_covers_every_section(self):
        # One chunk per section, plus extra chunks where a long section was
        # split, so chunks >= sections and every section appears at least once.
        sections = sum(len(d["sections"]) for d in BOT.dataset["drugs"])
        self.assertGreaterEqual(len(BOT.chunks), sections)
        seen = {(c["slug"], c["section"]) for c in BOT.chunks if c.get("source", "kb") == "kb"}
        self.assertEqual(len(seen), sections)

    def test_index_is_not_rebuilt_when_fresh(self):
        from pharmabot import config
        before = config.CHUNKS.stat().st_mtime
        PharmaBot()
        self.assertEqual(config.CHUNKS.stat().st_mtime, before,
                         "index was rebuilt even though the dataset had not changed")

    def test_every_chunk_is_citable(self):
        for c in BOT.chunks[:200]:
            self.assertTrue(c["drug"] and c["section"] and c["text"])

    def test_scores_are_normalised(self):
        hits, _ = BOT.retriever.search("metformin side effects", k=5)
        self.assertAlmostEqual(hits[0]["score"], 1.0, places=3)
        self.assertTrue(all(0 <= h["score"] <= 1 for h in hits))


if __name__ == "__main__":
    unittest.main(verbosity=2)
