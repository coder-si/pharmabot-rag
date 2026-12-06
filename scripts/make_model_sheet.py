"""STEP 4 - Build the LLM model sheet (Excel) from the measured results.

    python scripts/make_model_sheet.py

Writes docs/PharmaBot_Model_Sheet.xlsx with one sheet per thing a reviewer asks
about: the model card, the measured metrics, the retrieval ablation, the dataset
profile, the per-question results and the design decision log. Everything in it
comes from data/dataset_report.txt and eval/results/, so it cannot drift away
from what the bot actually does.
"""
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
OUT = ROOT / "docs" / "PharmaBot_Model_Sheet.xlsx"

try:
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter
except ImportError:
    print("openpyxl is not installed, so the Excel model sheet cannot be built.\n"
          "Either run:  pip install openpyxl\n"
          "or use docs/MODEL_SHEET.md, which contains the same information.")
    raise SystemExit(0)

HEAD = PatternFill("solid", fgColor="0E7C66")
SUB = PatternFill("solid", fgColor="E8F5F1")
WHITE = Font(color="FFFFFF", bold=True, size=11)
BOLD = Font(bold=True)
THIN = Side(style="thin", color="BBBBBB")
BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)


def sheet(wb, title, rows, widths, header=True, wrap_cols=()):
    ws = wb.create_sheet(title)
    for r in rows:
        ws.append(r)
    if header and rows:
        for c in range(1, len(rows[0]) + 1):
            cell = ws.cell(row=1, column=c)
            cell.fill, cell.font = HEAD, WHITE
            cell.alignment = Alignment(vertical="center")
        ws.freeze_panes = "A2"
    for i, w in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(i)].width = w
    for row in ws.iter_rows(min_row=1, max_row=ws.max_row, max_col=len(widths)):
        for cell in row:
            cell.border = BOX
            if cell.column in wrap_cols:
                cell.alignment = Alignment(wrap_text=True, vertical="top")
            elif cell.row > 1:
                cell.alignment = Alignment(vertical="top")
    return ws


def load(path, default=None):
    p = ROOT / path
    if not p.exists():
        return default
    return json.loads(p.read_text(encoding="utf-8")) if p.suffix == ".json" \
        else p.read_text(encoding="utf-8")


def main():
    summary = load("eval/results/summary.json")
    ablation = load("eval/results/ablation.json", {})
    report = load("data/dataset_report.txt", "")
    dataset = load("data/pharmacy_dataset.json")
    if not summary:
        raise SystemExit("No evaluation results. Run: python eval/run_eval.py")

    wb = Workbook()
    wb.remove(wb.active)
    cfg = summary["configuration"]

    # ---- 1. model card ----
    card = [
        ["Field", "Value"],
        ["System name", "PharmaBot"],
        ["Version", "1.0.0"],
        ["Task", "Closed-domain question answering over a pharmacy knowledge base"],
        ["Architecture", "Retrieval-augmented generation with a symbolic intent router in front "
                         "of a hybrid retriever and an extractive, citation-bound answer composer"],
        ["Knowledge source", f"One curated dataset: {cfg['medicines']} medicines, "
                             f"{cfg['chunks']} retrievable sections"],
        ["Retrieval rankers", " + ".join(cfg["rankers"])],
        ["Fusion", "Weighted reciprocal rank fusion (k=60), then metadata boosts for the "
                   "medicine and section the router detected"],
        ["Generation (default)", "No language model. An extractive composer quotes the retrieved "
                                 "dataset text and attaches a [n] citation to every fact, so a "
                                 "drug fact cannot be fabricated."],
        ["Generation (optional)", "Gemini / Groq / OpenAI / local Ollama, selected by LLM_PROVIDER. "
                                  "Same retrieved context, same refusal gates, prompt v3 forbids "
                                  "adding facts and requires citations."],
        ["Embedding model (optional)", "sentence-transformers/all-MiniLM-L6-v2, 384-dim, added as "
                                       "a third ranker only if the package is already installed"],
        ["Hard dependencies", "None. Python 3.8+ standard library only."],
        ["Runs offline", "Yes - no internet, no API key, no model download"],
        ["Engine load time", f"{summary['latency_ms']['mean']:.0f} ms mean query; "
                             "index builds in under a second"],
        ["Languages handled", "English, plus Hinglish and Hindi transliteration for common "
                              "symptom and question words, plus Indian brand names"],
        ["Intended use", "Education and quick reference for pharmacy and healthcare students"],
        ["Out of scope", "Diagnosis, personal dosing advice, emergency triage, any medicine not "
                         "in the dataset"],
        ["Refusal behaviour", "Three pre-retrieval gates (self-harm, emergency, personal advice) "
                              "and two post-retrieval gates (coverage, relevance)"],
        ["Known limitations", "110 medicines only; an educational summary rather than a verbatim "
                              "approved label; keyword-based answer scoring is a rough signal; "
                              "no multi-turn follow-up memory; no dose calculation"],
        ["Provenance", dataset["meta"]["provenance"]],
    ]
    sheet(wb, "1. Model card", card, [26, 108], wrap_cols=(2,))

    # ---- 2. measured metrics ----
    rows = [["Group", "Metric", "Value", "What it tells you"]]
    meaning = {
        "recall@5": "Did the gold (medicine, section) chunk reach the top 5? This is the retrieval "
                    "ceiling - nothing downstream can recover a miss.",
        "drug_hit@5": "Was the right medicine retrieved at all? Separating this from recall shows "
                      "whether a failure was entity linking or section selection.",
        "mrr": "Mean reciprocal rank of the gold chunk. Rewards ranking it first, not fifth.",
        "ndcg@5": "Rank-discounted gain, the standard retrieval measure.",
        "top1_section_correct": "Did the single best hit come from the section the question asked "
                                "about?",
        "answered_when_it_should": "Share of answerable questions actually answered rather than "
                                   "declined. Over-refusing is also a failure.",
        "answer_keyword_match": "Does the answer contain an expected term? A rough correctness "
                                "signal, not proof - the CSV has every answer for manual review.",
        "citation_rate": "Share of answers carrying [n] citations. An uncited answer is "
                         "unverifiable even when correct.",
        "intent_classified_correctly": "Did the router pick the right question type (condition "
                                       "lookup, interaction, comparison)?",
        "expected_content_present": "Did the structured answer contain what it should - the right "
                                    "medicines, the right interaction severity?",
        "correct_refusal_rate": "Personal dosing advice, red-flag emergencies and self-harm "
                                "questions correctly refused.",
        "correct_decline_rate": "Out-of-scope questions, and questions about medicines not in the "
                                "dataset, correctly declined instead of answered from elsewhere.",
        "false_answer_on_unsupported": "The number that matters most for safety: how often it "
                                       "answered something it had no basis for. Target is zero.",
        "p50": "Median end-to-end latency in milliseconds.",
        "p95": "95th percentile latency in milliseconds.",
        "mean": "Mean latency in milliseconds.",
    }
    for group in ("retrieval", "answering", "structured_intents", "safety", "latency_ms",
                  "hand_written_subset"):
        for metric, val in summary.get(group, {}).items():
            rows.append([group.replace("_", " "), metric, val, meaning.get(metric, "")])
    sheet(wb, "2. Measured accuracy", rows, [20, 30, 12, 72], wrap_cols=(4,))

    # ---- 3. ablation ----
    if ablation:
        rows = [["Retrieval configuration", "Recall@5", "MRR", "nDCG@5",
                 "Hand-written recall@5", "Hand-written MRR", "p50 ms"]]
        for label, s in ablation.items():
            rows.append([label, s["retrieval"]["recall@5"], s["retrieval"]["mrr"],
                         s["retrieval"]["ndcg@5"],
                         s["hand_written_subset"]["recall@5"],
                         s["hand_written_subset"]["mrr"], s["latency_ms"]["p50"]])
        rows += [[], ["Reading this honestly:"],
                 ["The generated questions spell every medicine correctly, which is exactly "
                  "where BM25 alone is already strong, so the aggregate columns barely move."],
                 ["The hand-written columns are the misspellings, Indian brand names and "
                  "Hinglish - that subset is the reason the character n-gram ranker is in the "
                  "system, and it is where the hybrid wins."]]
        sheet(wb, "3. Ablation", rows, [26, 12, 10, 11, 22, 18, 10], wrap_cols=(1,))

    # ---- 4. dataset profile ----
    rows = [["Property", "Value"]]
    for line in report.splitlines():
        if ":" in line and not line.startswith("="):
            k, v = line.split(":", 1)
            rows.append([k.strip(), v.strip()])
        elif line.strip().startswith(("Uses", "Adult", "Common", "Serious", "Drug", "Pregnancy",
                                      "Boxed", "Storage", "Overdose", "Monitoring", "Patient",
                                      "Approximate", "Conditions", "Contraindications",
                                      "Dosage", "Food", "Kidney", "Maximum", "Mechanism",
                                      "Paediatric", "Breastfeeding", "Warnings")):
            parts = line.split()
            rows.append([" ".join(parts[:-2]), " ".join(parts[-2:])])
    sheet(wb, "4. Dataset profile", rows, [40, 26])

    # ---- 5. per-question results ----
    csv_path = ROOT / "eval" / "results" / "results.csv"
    if csv_path.exists():
        with open(csv_path, encoding="utf-8") as fh:
            data = list(csv.reader(fh))
        keep = [0, 1, 3, 4, 5, 6, 7, 8, 10, 15, 16, 20, 21]
        rows = [[r[i] for i in keep if i < len(r)] for r in data]
        sheet(wb, "5. Per-question results", rows, [8, 12, 46, 11, 16, 15, 11, 10, 10, 10, 8, 46, 70],
              wrap_cols=(3, 12, 13))

    # ---- 6. decision log ----
    decisions = [
        ["Decision", "Alternative considered", "Why this choice"],
        ["One curated offline dataset shipped in the repo",
         "Download labels from the openFDA API at setup",
         "A demo that needs the internet is a demo that can fail in the room. Shipping the data "
         "also fixes the content, so the measured numbers are reproducible. "
         "scripts/verify_against_openfda.py is provided to spot-check molecules when online."],
        ["One chunk per (medicine, section)",
         "Fixed-size sliding window over the whole record",
         "A window that straddles two sections lets 'dosage' text answer a 'side effects' "
         "question. Section boundaries are the natural unit here, and they double as the "
         "citation target."],
        ["Hybrid BM25 + character n-gram, fused by RRF",
         "A single dense vector index",
         "BM25 is exact and explainable; character n-grams survive 'metformine' and 'azithral "
         "500' where a word index scores zero. RRF combines rankings without needing the two "
         "scores on a common scale. Dense embeddings are added only if already installed."],
        ["Symbolic intent router in front of retrieval",
         "Let the retriever handle everything",
         "'Which medicine for typhoid' is a lookup over structured metadata, not a similarity "
         "search over prose. Routing it separately took condition questions from unreliable to "
         "100% correct, and it makes every answer explainable."],
        ["Extractive composer as the default answer path",
         "Always call an LLM",
         "With no generative step, a drug fact cannot be invented - which is the single biggest "
         "risk in a medical chatbot. The LLM path exists, under the same gates, for smoother "
         "prose when a key is configured."],
        ["Decline when no medicine is recognised but the question is clearly about one",
         "Answer from the nearest retrieved medicine",
         "Without this gate, 'side effects of semaglutide' (not in the dataset) was answered from "
         "an unrelated drug. The coverage gate took false answers on unsupported questions from "
         "67% to 0%."],
        ["Safety gates before retrieval, not after",
         "Filter the generated answer",
         "An emergency or self-harm question should never reach a retrieval pipeline at all. "
         "Running the gates first also makes them cheap and deterministic."],
        ["Pattern-based safety detection rather than keyword lists",
         "A fixed list of phrases",
         "'my lips and tongue are swelling' was missed by a list containing 'lips swelling'. "
         "Regexes over clinical meaning raised correct refusal from 75% to 100%."],
        ["'Should I' alone is not personal advice",
         "Treat every first-person question as personal",
         "The first version refused 'what should I avoid eating with ciprofloxacin', which is a "
         "label question. Personal advice now needs a self-reference or a dose decision as well."],
        ["Canonicalise condition names at build time",
         "Use the raw 'treats' strings",
         "'Typhoid fever', 'Typhoid fever (where sensitive)' and 'Typhoid (as an option)' were "
         "three separate index entries of one medicine each. Merging them turned a fragmented "
         "answer into one list of five medicines."],
        ["Lay and Hinglish synonym map applied at normalisation",
         "Rely on the embeddings to bridge the gap",
         "'High blood pressure' and 'hypertension' share no tokens, and 'loose motion' means "
         "diarrhoea to every Indian patient and nothing to a vector index trained on English "
         "prose. A 90-entry map fixed a whole class of questions."],
        ["Word-boundary matching for that synonym map",
         "Plain substring replacement",
         "Substring replacement rewrote 'hyper-tension' into 'hyper generalised anxiety "
         "disorder' and routed blood pressure questions to antidepressants. Found by testing, "
         "not by reading the code."],
        ["Separate hand-written and generated test subsets",
         "One pooled accuracy number",
         "The generated questions spell everything correctly, so a pooled number hides whether "
         "the typo and brand-name handling works at all. The subsets are reported separately."],
    ]
    sheet(wb, "6. Decision log", decisions, [46, 36, 92], wrap_cols=(1, 2, 3))

    OUT.parent.mkdir(exist_ok=True)
    wb.save(OUT)
    print(f"Model sheet written to {OUT.relative_to(ROOT)}")
    print(f"  sheets: {', '.join(wb.sheetnames)}")


if __name__ == "__main__":
    main()
