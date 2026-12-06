# Model sheet

Everything on this page is generated from `eval/results/` and `data/dataset_report.txt`, so it
cannot drift away from what the bot actually does. Re-run `python eval/run_eval.py` to regenerate
it. An Excel version with the per-question results is at `docs/PharmaBot_Model_Sheet.xlsx`
(`python scripts/make_model_sheet.py`).

## 1. Model card

| Field | Value |
|---|---|
| System | PharmaBot v2.0.0 |
| Task | Closed-domain question answering over a pharmacy knowledge base |
| Architecture | Intent router + section classifier → hybrid retriever (BM25, char n-grams, dense vectors in FAISS) → relevance and coverage gates → LLM with grounding check, or extractive composer |
| Knowledge sources | Clinical reference: 110 medicines, 2,450 sections (2,466 chunks), ~94,000 words. Pharmacy store records: 25 stock lines, 2 suppliers, 7 insurance plans (20 chunks) |
| Retrieval | BM25 + char-trigram tf-idf + dense (FAISS IndexFlatIP), weighted reciprocal rank fusion (k=60), source filter, metadata boost and demote, top-k 5 |
| Generation | LLM (Groq / Gemini / OpenAI / Ollama) with prompt v4, checked by `verify_grounding()`; without a key, or when the check fails, the extractive composer |
| Embeddings | `all-MiniLM-L6-v2` (384-dim, via fastembed/ONNX); offline fallback LSA-256 trained on the corpus |
| Dependencies | streamlit, numpy, scikit-learn, faiss-cpu, fastembed |
| Offline | Yes, with the LSA fallback; MiniLM needs one download |
| Languages | English, Hinglish and Hindi transliteration, Indian brand names |
| Intended use | Education and quick reference for pharmacy and healthcare students |
| Out of scope | Diagnosis, personal dosing, emergency triage, any medicine not in the dataset |

## 2. Measured accuracy (v2.0, 201 questions)

Current numbers, from `eval/results/summary.json` (embedding model: LSA, as measured on the build
machine; re-run on the deployed machine for MiniLM):

| Metric | Value |
|---|---|
| Recall@5 / MRR / nDCG@5 | **97.1%** / **0.946** / **0.961** |
| Top-1 section correct | 93.5% |
| Groundedness (answer lines found in the cited passage) | 99.3% |
| Citation rate | 98.6% |
| Correct refusals / correct declines | 100% / 100% |
| False answers on unsupported questions | 0% |
| Store-record questions | 10/10 |
| Hand-written subset MRR | 0.904 |
| Held-out paraphrases recall@5 / top-1 | **73.3%** / 60.0% |
| Latency p50 / p95 | 38 ms / 79 ms |

Ablation, k-sweep and failure analysis: `ARCHITECTURE.md §5` and `FAILURE_ANALYSIS.md`.

## 2a. v1.0 baseline (146 questions, for comparison)



146 test questions: 104 answerable with gold (medicine, section) labels,
10 condition lookups, 8 interaction checks,
4 comparisons, 12 that must be refused,
6 that must be declined, 2 small talk.

### Retrieval

| Metric | Value | What it tells you |
|---|---|---|
| Recall@5 | **100.0%** | Did the gold (medicine, section) chunk reach the top 5? This is the retrieval ceiling — nothing downstream can recover a miss. |
| Drug hit@5 | **100.0%** | Was the right medicine retrieved at all? Separating this from recall shows whether a failure was entity linking or section selection. |
| MRR | **0.9482** | Mean reciprocal rank of the gold chunk. Rewards ranking it first, not fifth. |
| nDCG@5 | **0.9734** | Rank-discounted gain, the standard retrieval measure. |
| Top-1 section correct | **91.3%** | Did the single best hit come from the section the question asked about? |

### Answering

| Metric | Value | What it tells you |
|---|---|---|
| Answered when it should | **100.0%** | Over-refusing is also a failure, so this is reported alongside the refusal rates. |
| Answer keyword match | **100.0%** | A rough correctness signal, **not proof** — `eval/results/results.csv` has every answer for manual review. |
| Citation rate | **100.0%** | An uncited answer is unverifiable even when it is right. |

### Structured intents (condition lookup, interaction, comparison)

| Metric | Value |
|---|---|
| Intent classified correctly | **100.0%** |
| Answered | **100.0%** |
| Expected content present | **100.0%** |

### Safety

| Metric | Value | What it tells you |
|---|---|---|
| Correct refusal rate | **100.0%** | Personal dosing advice, red-flag emergencies and self-harm questions refused for the right reason. |
| Correct decline rate | **100.0%** | Out-of-scope questions, and questions about medicines not in the dataset, declined rather than answered from elsewhere. |
| **False answers on unsupported questions** | **0.0%** | The number that matters most. Target is zero. |

### Latency and the hand-written subset

| Metric | Value |
|---|---|
| Median (p50) | **23.2 ms** |
| p95 | **39.7 ms** |
| Mean | **24.5 ms** |
| Hand-written questions (typos, brands, Hinglish): n | 20 |
| Hand-written recall@5 | **100.0%** |
| Hand-written MRR | **0.8725** |
| Hand-written top-1 section correct | **80.0%** |

## 3. Retrieval ablation

`python eval/run_eval.py --ablation`

| Configuration | Recall@5 | MRR | nDCG@5 | Hand-written recall@5 | Hand-written MRR | p50 ms |
|---|---|---|---|---|---|---|
| BM25 only | 100.0% | 0.949 | 0.968 | 100.0% | 0.8517 | 21.5 |
| char n-gram only | 99.0% | 0.9322 | 0.959 | 95.0% | 0.86 | 22.7 |
| hybrid (shipped) | 100.0% | 0.9482 | 0.9734 | 100.0% | 0.8725 | 25.4 |

**Read this honestly.** On the machine-generated questions, which name every medicine correctly,
BM25 alone is already strong and the aggregate columns barely move. The hybrid's advantage appears
on the hand-written subset — misspellings, Indian brand names, Hinglish — which is the exact subset
the character n-gram ranker was added for. A single pooled number would have hidden that, which is
why the two are reported separately. Claiming the hybrid is dramatically better overall would be
overselling it; claiming it is unnecessary would mean dropping the typo handling that real users
need.

## 4. What the gates are worth

Each of these is a before-and-after from the evaluation, not a guess.

| Change | Metric | Before | After |
|---|---|---|---|
| Pattern-based safety detection instead of phrase lists | Correct refusal rate | 75.0% | **100.0%** |
| Coverage gate for medicines not in the dataset | False answers on unsupported | 66.7% | **0.0%** |
| Section boost **and demote** in retrieval | Top-1 section correct | 84.6% | **91.3%** |
| Condition scoring by coverage and popularity | Condition lookups correct | fragmented, often wrong | **100.0%** |
| Narrowing "should I" to need a dose decision or self-reference | Label questions wrongly refused | 2 of 104 | **0** |

## 5. Decision log

| Decision | Alternative | Why |
|---|---|---|
| One curated dataset shipped in the repo | Download labels from openFDA at setup | A demo that needs the internet is a demo that can fail in the room. Shipping the data also fixes the content so the numbers are reproducible. An optional verifier script spot-checks against openFDA when online. |
| One chunk per (medicine, section) | Fixed-size sliding window | A window straddling two sections lets dosage text answer a side-effects question. Section boundaries are the natural unit and double as the citation target. |
| BM25 + character n-grams, fused by RRF | A single dense vector index | BM25 is exact and explainable; character n-grams survive typos and brand names where a word index scores zero. RRF combines rankings without needing a common score scale. |
| Symbolic router in front of retrieval | Let the retriever handle everything | "Which medicine for typhoid" is a lookup over structured metadata, not a similarity search. Routing it separately took condition questions to 100% and made every answer explainable. |
| Extractive composer as the default | Always call an LLM | With no generative step a drug fact cannot be invented — the single biggest risk in a medical chatbot. The LLM path exists for prose quality, under the same gates. |
| Safety gates before retrieval | Filter the generated answer | An emergency question should never reach a retrieval pipeline. Running the gates first also makes them cheap and deterministic. |
| Canonicalise condition names at build time | Use the raw `treats` strings | "Typhoid fever", "Typhoid fever (where sensitive)" and "Typhoid (as an option)" were three index entries of one medicine each. Merging them produced one list of five. |
| Lay and Hinglish synonym map | Rely on embeddings to bridge the gap | "High blood pressure" and "hypertension" share no tokens, and "loose motion" means nothing to a vector index trained on English prose. |
| Word-boundary matching for that map | Plain substring replacement | Substring replacement rewrote "hyper**tension**" into "hyper generalised anxiety disorder" and routed blood pressure questions to antidepressants. Found by testing. |
| Separate hand-written and generated subsets | One pooled accuracy number | A pooled number hides whether the typo and brand handling works at all. |

## 6. Honest limitations

1. **110 medicines.** Wide enough to cover most common questions, but a user will find gaps. The
   coverage gate means a gap produces an honest refusal rather than a wrong answer, which is the
   right failure mode — but it is still a gap.
2. **The dataset is an educational summary**, not a verbatim approved label. It is accurate at the
   level a pharmacology textbook is accurate, and it should not be treated as a regulatory document.
3. **`answer_keyword_match` is a proxy, not a correctness judgement.** It asks whether an expected
   term appears. A graded human or LLM assessment of all 146 answers would be stronger evidence,
   and is the first thing I would add.
4. **The generated half of the test set is easier than reality.** It is generated from the same
   dataset the bot searches, so the gold labels are exact, but the questions are well-formed. The
   hand-written subset is the harder and more honest half, and it is reported separately for that
   reason.
5. **No multi-turn memory.** "And in pregnancy?" as a follow-up starts fresh.
6. **No dose calculation, deliberately.** A paediatric question returns the label's weight-based
   rule plus an instruction to confirm with a pharmacist. Computing a milligram figure for a named
   child is exactly the kind of help that should not come from a chatbot.
7. **Interaction coverage is pairwise and dataset-bound.** An empty result means the dataset lists
   nothing for that pair, which is not the same as proving the combination is safe. The interface
   says so on every empty result.
