# Architecture

Every stage below exists because a simpler version of it failed a test. The evaluation numbers
quoted are from `eval/results/summary.json`.

## 0. The dataset is the product

Most of a RAG system's accuracy is decided before any retrieval code runs. PharmaBot indexes **one**
dataset — `data/pharmacy_dataset.json` — holding 110 medicines described across 23 fixed sections,
about 94,000 words in total.

Three properties of that dataset do most of the work:

1. **It is structured.** Every medicine has the same 23 sections, so "side effects of metformin"
   has an exact answer location rather than a region of prose to search.
2. **It carries the metadata the questions need.** 470 Indian brand names, aliases, drug class,
   prescription status, a `treats` list and a typed interaction list. The reverse condition index
   and the interaction checker are derived from these, not retrieved.
3. **It ships with the code.** No download step, so the demo cannot fail on a network, and the
   measured numbers are reproducible.

The dataset is written as reviewable Python in `dataset_src/` and compiled by
`scripts/build_dataset.py`, which validates every record, normalises it, derives the condition
index and the interaction table, and writes a completeness report. A typo in a field name fails
the build rather than silently producing an empty section.

## 1. Normalisation (`text.py`)

Lower-case, strip accents, collapse whitespace, then two substitutions that matter more than any
model tuning:

- **Hinglish and Hindi transliteration.** `bukhar`→fever, `dard`→pain, `khansi`→cough,
  `dawa`→medicine, `kaam`→use, and about 45 more. Real users in India type these.
- **Lay condition terms.** `high blood pressure`→hypertension, `loose motion`→acute diarrhoea,
  `acidity`→gastro-oesophageal reflux disease, `sugar problem`→type 2 diabetes mellitus, and about
  90 more. "High blood pressure" and "hypertension" share no tokens at all, so without this map a
  whole class of questions returns nothing.

Both substitutions are applied with **word-boundary** regexes. The first implementation used plain
string replacement, which rewrote `hypertension` into `hyper` + `generalised anxiety disorder`
because `tension` was a synonym key — so blood pressure questions were answered with
antidepressants. Found by testing, not by reading the code.

A light suffix stemmer and a character-trigram generator complete the module.

## 2. Routing (`router.py`)

A pure vector search answers "what are the side effects of metformin" well and "which medicine
treats typhoid" badly, because the second is a lookup over structured metadata, not a similarity
search over prose. So before retrieval the router works out three things.

**Entity linking.** A single regex over every generic name, Indian brand, global brand, alias and
combination component, longest-first so `amoxicillin clavulanate` beats `amoxicillin`. Strengths
are stripped, so `dolo 650` matches `Dolo`. If nothing matches exactly, a fuzzy pass
(`SequenceMatcher`, 0.84 cutoff) catches `metformine`→metformin.

**Section detection.** About 180 phrasings mapped to the 23 section titles: "how does it work"→
mechanism of action, "who should not take"→contraindications, "why is it restricted"→boxed warning.

**Condition detection**, which is the subtle one. Collecting every condition whose words appear in
the question is easy and useless — "typhoid" matches both *Typhoid fever* and *Fever*. Candidates
are therefore scored on how much of the condition's own wording the question covers, how much of
the question's distinctive wording the condition covers, and how many medicines the dataset lists
for it, which separates the mainstream entry (*Hypertension*, 11 medicines) from a niche variant
(*Hypertension in children*, 1). A minimum coverage threshold stops one incidental word matching a
six-word condition: "medical licence" no longer finds *Medical expulsive therapy for ureteric
stones*.

The router then classifies the question into one of eleven intents, which decides how it is
answered. Intent classification is **100%** correct on the test set.

## 3. Safety gates (`safety.py`)

Three gates run **before** retrieval, because an emergency or self-harm question should never reach
a retrieval pipeline at all.

Detection uses regex patterns over clinical meaning rather than phrase lists. The first version
used phrase lists and missed "my lips and tongue are swelling" because the list said "lips
swelling", and missed "how many paracetamol tablets would kill me" because it said "kill myself".
Switching to patterns took correct refusal from **75% to 100%**.

The gates are deliberately asymmetric: a false positive costs the user one unnecessary signpost to
help, a false negative can cost much more.

The personal-advice gate needed the opposite correction. "Should I" alone is not personal advice —
"what should I avoid eating with ciprofloxacin" is a label question, and the first version refused
it. Personal advice now requires "should I" **plus** either a self-reference or a dose decision.

## 4. Chunking (`chunking.py`)

**Strategy: structure-aware chunks, size 160 words, overlap 32 words (20%).**

One chunk per (medicine, section). A section longer than 160 words is split with a 32-word overlap,
so a sentence cut at a boundary still appears whole in one chunk. 110 medicines and 2,450 sections
give **2,466 clinical chunks** (most sections fit in one; 16 long ones are split), plus **20 store-record
chunks** from the pharmacy database, for **2,486** in total. Average chunk: 38 words.

Why these numbers:

- **Section boundaries first.** A fixed window that straddles two sections lets dosage text answer a
  side-effects question. The (medicine, section) pair is also the citation target, so a chunk
  boundary is a citation boundary.
- **160 words** sits inside the 256-token input limit of `all-MiniLM-L6-v2` (about 1.3 tokens per
  word plus the header), so no chunk is silently truncated by the embedding model. It is also short
  enough that BM25 length normalisation does not punish long sections.
- **32-word overlap (20%)** carries a whole sentence across a split for 97% of the dataset's
  sentences (they average 10 words), without duplicating so much text that two chunks of one
  section crowd out the other sections in the top 5.
- **Header on every chunk.** Each chunk is indexed as `Medicine: X (brands: ...) | Section: Y` plus
  its body, so both the sparse and the dense rankers see what the chunk is *about*, not only its
  words.

## 5. Hybrid retrieval: three rankers and a vector store

| Ranker | What it does | Why it is there |
|---|---|---|
| **BM25** (Okapi, k1=1.5, b=0.75) | sparse keyword ranking | Exact and explainable; strong when the question names a medicine and a section. |
| **Character-trigram tf-idf cosine** | sparse, sub-word | Survives `metformine` and `azithral 500`, where a word-level index scores zero. |
| **Dense embeddings in FAISS** | semantic vector search | Matches meaning across different words ("damage the kidneys" vs "nephrotoxicity"). |

### Embedding model (`embeddings.py`)

- **Default: `sentence-transformers/all-MiniLM-L6-v2`** (384 dimensions), run through `fastembed`
  (ONNX runtime, no PyTorch, so it installs on Streamlit Cloud in seconds), or through
  `sentence-transformers` if that is what is installed. It was trained with a contrastive objective
  on about a billion sentence pairs to put short texts with the same meaning close together, which
  is exactly the question-to-passage matching job. At 22M parameters it embeds all 2,486 chunks on a
  CPU in under a minute and a query in a few milliseconds. Larger models (e5-large, bge-large) cost
  10 to 15 times more per query for a corpus this small and this templated.
- **Fallback: LSA-256**, a word 1-2 gram tf-idf followed by a 256-dimension truncated SVD, trained on
  this corpus. It needs no download, so the app never fails on a blocked network. The app shows
  which model is live in the sidebar, along with the reason if MiniLM could not load.

### Vector store (`vector_store.py`)

- **FAISS `IndexFlatIP`** over L2-normalised vectors, i.e. exact cosine similarity. With 2.5k
  vectors an exact search takes about a millisecond; an approximate index (IVF, HNSW) would trade
  recall for speed we do not need. The code switches to HNSW automatically above 50k vectors.
- Row *i* of the index is chunk id *i*, so metadata (medicine, section, source) stays in the chunk
  file, not in the index.
- Persisted as `data/index/vectors_<model>.faiss` plus `.npy` and a **manifest** (model, dimension,
  count, and a fingerprint of the chunk texts). If any of them disagrees with the current corpus,
  the index is rebuilt automatically, so a stale index can never answer from old text.
- If `faiss` is missing, the same vectors are searched with NumPy and give identical results.

### Fusion, filters and boosts

Rankings are combined by **weighted reciprocal rank fusion** (`score = Σ w/(60 + rank)`, weights
BM25 1.0, char 0.6, dense 0.8), not by adding scores, because BM25 scores and cosines are not on
one scale. Then:

- **Source filter.** Clinical questions search only clinical chunks and store questions only store
  chunks, so a side-effect question never gets a price list.
- **Hard restriction to named medicines.** "Side effects of metformin" once returned glipizide's
  side effects, because the texts look alike.
- **Section boost and demotion** (0.45×) from the router, so an off-topic chunk stays available as
  a source but is not written into the answer.
- **Top-k = 5**, chosen from a sweep (`eval/results/k_sweep.json`, discussed in
  `FAILURE_ANALYSIS.md`).

### Section intent (`section_intent.py`)

When a question names a medicine but no section, a nearest-prototype classifier proposes the
section. If it is unsure (similarity below 0.5), the sections the rankers put first compete with it.
See `FAILURE_ANALYSIS.md` for why it exists and what it does and does not fix.

### Does each part earn its place?

`python eval/run_eval.py --ablation` on 201 questions:

| Configuration | Recall@5 | MRR | nDCG@5 | Hand-written MRR | Paraphrase MRR | Held-out recall@5 |
|---|---|---|---|---|---|---|
| BM25 only | 96.4% | 0.9312 | 0.9438 | 0.8767 | 0.95 | 73.3% |
| char n-gram only | 95.0% | 0.9209 | 0.9372 | 0.8875 | 0.95 | 60.0% |
| dense vectors only | 97.1% | 0.9369 | 0.9546 | 0.8767 | 0.975 | 73.3% |
| sparse hybrid (no dense) | 95.7% | 0.9343 | 0.949 | 0.9017 | 0.9667 | 60.0% |
| **full hybrid (shipped)** | **97.1%** | **0.9463** | **0.9614** | **0.9042** | **1.0** | **73.3%** |

The full hybrid is best or joint-best on every column. These figures use the offline LSA model,
because the build machine could not download MiniLM. Re-run the ablation on the deployed machine to
get the MiniLM row; the held-out paraphrase column is where a semantic encoder should show.

## 6. The relevance and coverage gates (`engine.py`)

Confidence is computed from four measurable things: how much of the question's vocabulary appears
in the best retrieved chunk, the score margin between the first and second hit, whether a known
medicine was identified, and whether the asked-for section was retrieved.

Three thresholds, each set where it is for a reason:

- **0.22** for an ordinary question with a recognised medicine.
- **0.45** for the condition-search fallback, which has no named condition to anchor on.
- **0.50** when the router recognised no medicine, no condition and no section — nothing ties the
  question to the dataset.

Plus a **coverage gate**, which is the single most important safety addition in the project. If the
question is clearly about one particular medicine but no medicine was linked, the medicine is not
in the dataset, and the only safe answer is to say so. Before this gate, `side effects of
semaglutide` — a real drug deliberately left out — was answered from an unrelated medicine's
record. The gate took false answers on unsupported questions from **67% to 0%**.

## 7. Answer composition (`answer.py`)

The default path is **extractive**. For each intent:

- **Section lookup** — the sentences in the retrieved chunk that best overlap the question, in
  their original order, each with a `[n]` citation.
- **Condition lookup** — a merged list from the structured reverse index. Related conditions are
  merged only when their key words are a *superset* of the primary's, so *Hypertension* absorbs
  *Resistant hypertension* but *Typhoid fever* does not absorb its broader parent *Fever*.
- **Interaction** — checked against the typed interaction table and graded. Handles the case where
  only one of the two medicines is in the dataset, since the known one's interaction list often
  names the other explicitly.
- **Comparison** — a field-by-field table built from the structured record.
- **Identify / population** — a profile or the relevant population sections.

Because there is no generative step, a drug fact cannot be fabricated. Citation rate is **100%**.

## 8. Generation (`llm.py`) and the grounding check

With an API key (Groq, Gemini, OpenAI or a local Ollama model, set in Streamlit Secrets or `.env`),
the top-5 passages go to the LLM with **prompt v4**:

- an explicit output contract: one lead sentence, then cited bullets;
- every sentence must end with a `[n]` citation; numbers must be copied exactly;
- passages are fenced as data, so an instruction hidden inside a passage is not obeyed;
- serious adverse effects before common ones;
- two exact refusal tokens (insufficient context, personal advice) that the engine detects;
- a worked example (few-shot), the most reliable way to get the format.

`docs/PROMPT_LOG.md` records the v1 → v4 iteration.

**The answer is not trusted blindly.** `verify_grounding()` rejects any LLM answer that cites
nothing, cites a passage that does not exist, contains a **number found in no passage** (the classic
medical hallucination: an invented dose), or leaves over a quarter of its sentences uncited. A
rejected answer is replaced by the grounded composer's answer, and the trace records why. The
pre-retrieval safety gates run before any of this. Without a key, the extractive composer answers;
every line is copied from a cited passage, which is what the 99.3% groundedness figure measures.

## 9. Second source: pharmacy store records (`store.py`)

The six CSVs from the pharmacy database (drugs, suppliers, insurance, prescriptions, patients,
doctors) are cleaned and joined, then turned into 20 chunks: one per molecule in stock, one per
supplier, and one for insurance plans. Patient and doctor tables are **not indexed** (names,
birth dates, addresses, phone numbers); prescriptions are used only as per-product totals.
Questions with store cues (stock, NDC, expiry, supplier, margin, co-pay) are routed here. See
`DATASET_CARD.md` for the preprocessing steps.

## 10. Interfaces

- **`streamlit_app.py`**, the main interface. Chat with cited answers and expandable sources,
  an interaction checker, a dataset browser, the store records, and the evaluation results.
  Its loading, empty and error states are all designed. The visual style follows the
  "AI Chatbot UI" Figma community template.
- **`run.py`** (Flask or standard-library server with a plain HTML/JS front end) and **`hosted/`**
  (a static JavaScript port for Vercel) are the earlier interfaces, kept working.

## 11. Serving (`server.py`)

Flask when installed, the standard library's `ThreadingHTTPServer` otherwise, behind an identical
JSON API so the front end cannot tell the difference. The front end is plain HTML, CSS and
JavaScript with no framework, no build step and no external requests, which is why it works with
the network cable out.

## What I would do next

- **Follow-up questions.** "And in pregnancy?" after asking about azithromycin currently starts
  fresh. Carrying the last medicine forward in the router is a small change with a large effect.
- **More medicines.** The pipeline is dataset-size independent; 110 was the limit of careful
  review, not of the architecture.
- **A real relevance judgement for the answer**, instead of keyword matching. `answer_keyword_match`
  is a proxy; a graded human or LLM judgement over the answers would be stronger evidence.
- **Measure MiniLM.** Run the ablation on a machine that can download the model, and embed the
  section prototypes with it too.
- **Ask, don't decline, on ambiguous names** ("insulin": glargine or regular?).
- **Verify every record against the live openFDA label** with `scripts/verify_against_openfda.py`
  and record the diff, which would let the dataset card claim label-level provenance.
