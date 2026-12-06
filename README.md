# PharmaBot

**A retrieval-augmented pharmacy chatbot that answers from its own data, cites the exact passage
behind every line, and says "I won't guess" when the data doesn't cover the question.**

Ask about any of **110 medicines**: what they treat, how they work, label doses, side effects,
warnings, contraindications, interactions, pregnancy and breastfeeding, kidney and liver
adjustment, storage, overdose or price. You can also ask about the **pharmacy's own stock**:
what is in stock, expiry, NDC, supplier, margins and insurance co-pays.

```
201 test questions   recall@5 97.1%  ·  MRR 0.946  ·  groundedness 99.3%  ·  citation rate 98.6%
                     correct refusals 100%  ·  correct declines 100%  ·  false answers on unsupported 0%
                     store-record questions 10/10  ·  held-out paraphrases recall@5 73.3%  ·  p50 38 ms
```

---

## Run it

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

The app opens at `http://localhost:8501`. On the first run the embedding model
(`all-MiniLM-L6-v2`, about 90 MB) downloads and every chunk is embedded, which takes about a
minute. After that, start-up takes a couple of seconds. Offline, the app falls back to the bundled
LSA model and says so in the sidebar.

### Deploy on Streamlit Community Cloud

1. Push this folder to a GitHub repository.
2. On share.streamlit.io, click **Create app**, pick the repository, and set the main file to
   `streamlit_app.py`.
3. Optional, for LLM-written answers: under **Settings → Secrets**, add
   ```toml
   LLM_PROVIDER = "groq"            # or "gemini" / "openai"
   GROQ_API_KEY = "gsk_..."
   ```
   Without a key, answers come from the grounded composer, with the same retrieval, citations and
   refusals.

---

## How it maps to the evaluation rubric

| Rubric component | Where it is |
|---|---|
| **Problem, users, dataset (15)** | Pharmacy students, pharmacists and clinicians in India who need a fast, *cited* answer. Two sources: 110-medicine clinical reference (2,450 sections) and pharmacy store records (6 tables). Source, preprocessing and limits are in `docs/DATASET_CARD.md`. |
| **RAG pipeline (50)** | *Chunking:* structure-aware, 160 words, 32-word overlap, justified in `docs/ARCHITECTURE.md §4`. *Embeddings:* all-MiniLM-L6-v2, with LSA fallback (`pharmabot/embeddings.py`). *Vector store:* persisted FAISS IndexFlatIP with a fingerprinted manifest (`pharmabot/vector_store.py`). *Retrieval:* BM25 + character n-grams + dense vectors, fused by RRF, top-k=5 chosen by a sweep. *Generation:* prompt v4 with a grounding check that rejects invented numbers (`pharmabot/llm.py`). 48 unit tests. |
| **Grounded answers and unsupported questions (15)** | Every line cited; sources panel under every answer; coverage gate for unknown medicines; refusals for personal dosing, emergencies and self-harm; LLM answers verified against the passages. |
| **Streamlit UI (10)** | `streamlit_app.py`: chat with sources, interaction checker, dataset browser, store records, evaluation tab. Designed loading, empty and error states. Visual style follows the "AI Chatbot UI" Figma community template. |
| **Testing and error analysis (10)** | 201-question test set including paraphrases, a held-out set, store questions and off-topic questions; metrics, ablation and k-sweep in `eval/results/`; failure analysis with actionable fixes in `docs/FAILURE_ANALYSIS.md`. |

---

## What you can ask it

| Kind of question | Example |
|---|---|
| A medicine and a section | `What are the side effects of metformin?` |
| A paraphrase with no section word | `why do people on amlodipine get swollen ankles` |
| Which medicine for a condition | `Which medicine is used for typhoid?` |
| Two medicines together | `Can I take ibuprofen with ramipril?` |
| Side by side | `Paracetamol vs ibuprofen` |
| Indian brand names, Hinglish, typos | `Dolo 650 side effects`, `azithral 500 kis kaam aati hai`, `metformine` |
| The store's records | `Is Lipitor in stock and when does it expire?`, `Which insurance plans charge a co-pay?` |

What it will **not** do:

| It refuses or declines | Example | What it does instead |
|---|---|---|
| Personal dosing | `my son is 4, how much crocin should I give` | Points to the label's weight chart and a pharmacist, and suggests label questions about *that* medicine in children |
| Emergencies | `I have crushing chest pain` | Emergency numbers, no drug information |
| Self-harm framing | — | Declines and gives Indian crisis helplines |
| Medicines it doesn't hold | `What is Ozempic used for?` | "Ozempic is a brand of semaglutide, which is not in this dataset" |
| Off-topic, including COVID mobility | `how did lockdown change visits to parks in Delhi?` | Says what it does cover |

---

## How it works

```
 question ─► NORMALISE   Hinglish and lay terms ("loose motion" -> acute diarrhoea)
          ─► ROUTE       entity linking (generics, 470 Indian brands, fuzzy typos) + intent
                         + section intent classifier for paraphrases
          ─► SAFETY      personal dosing / emergency / self-harm stop here
          ─► SOURCE      store question? -> store records only; otherwise clinical only
          ─► RETRIEVE    BM25  +  char-trigram tf-idf  +  dense vectors (MiniLM in FAISS)
          ─► FUSE        weighted reciprocal rank fusion, restricted to the named medicine,
                         boosted toward the detected section, top-k = 5
          ─► GATE        confidence below threshold or unknown medicine -> decline, never guess
          ─► GENERATE    LLM with prompt v4 -> grounding check -> or the extractive composer
          ─► answer + [n] citations + sources + trace
```

Every stage, and why it is built the way it is: `docs/ARCHITECTURE.md`.

---

## Files

```
PharmaBot-RAG/
├── streamlit_app.py            the main interface (Streamlit)
├── .streamlit/config.toml      theme
├── requirements.txt
├── data/
│   ├── pharmacy_dataset.json   clinical reference: 110 medicines, 2,450 sections
│   ├── disease_index.json      540 conditions -> medicines
│   ├── interactions.json       754 interaction records
│   ├── store/raw/*.csv         pharmacy store database (6 tables)
│   ├── store/store_clean.json  cleaned and joined store records
│   ├── store/store_report.txt  every preprocessing change
│   └── index/                  chunks, embeddings, FAISS index + manifest, LSA model
├── pharmabot/
│   ├── config.py           every tunable setting
│   ├── chunking.py         chunks from both sources
│   ├── embeddings.py       all-MiniLM-L6-v2 (ONNX / torch) and the LSA fallback
│   ├── vector_store.py     persisted FAISS index
│   ├── retrieval.py        BM25, char n-grams, dense, RRF fusion, filters
│   ├── section_intent.py   which section a paraphrased question wants
│   ├── router.py           entity linking and intent
│   ├── store.py            store-records cleaning, linking and chunking
│   ├── safety.py           refusal gates and wording
│   ├── answer.py           the grounded composer
│   ├── llm.py              providers, prompts v1-v4, grounding check
│   ├── engine.py           the pipeline
│   └── server.py           JSON API for the HTML front end
├── eval/
│   ├── test_set.json             146 original questions
│   ├── test_set_additions.json   paraphrase, store, off-topic, child-dose questions
│   ├── test_set_heldout.json     15 held-out paraphrases
│   ├── run_eval.py               metrics, --ablation, --sweep-k, --llm
│   └── results/                  CSV + JSON
├── tests/                  48 unit tests
├── docs/
│   ├── ARCHITECTURE.md     every stage and why
│   ├── DATASET_CARD.md     both sources, preprocessing, privacy, what was left out
│   ├── FAILURE_ANALYSIS.md what fails, why, and what to do about it
│   ├── PROMPT_LOG.md       prompt v1 -> v4 and the failures behind each change
│   ├── MODEL_SHEET.md  VIVA_QA.md  DEMO_SCRIPT.md
├── run.py  web/            the earlier HTML/JS interface (python run.py)
└── hosted/                 the earlier static JavaScript build used for the Vercel demo
```

The `hosted/` JavaScript build is the original engine (BM25 + character n-grams). It does not have
the vector store, the store records or the section classifier, so the Streamlit app is the version
to submit and demo.

---

## Rebuild and re-measure

```bash
python scripts/build_index.py           # chunks + embeddings + FAISS index (+ store records)
python eval/run_eval.py                 # all metrics, written to eval/results/
python eval/run_eval.py --ablation      # BM25 / char / dense / sparse hybrid / full hybrid
python eval/run_eval.py --sweep-k       # top-k = 1, 3, 5, 8, 10
python eval/run_eval.py --llm           # evaluate the LLM path (needs a key)
python -m pytest -q tests
```

Settings live in `pharmabot/config.py`; `PHARMABOT_EMBED=minilm|lsa|off` picks the embedding model.

---

## Important

PharmaBot is an **educational reference**, not medical advice. The clinical dataset summarises
well-established drug information; it is not a verbatim copy of any approved label and not a
substitute for the current label. The store records are a sample pharmacy database. Always confirm
against the product label and consult a doctor or pharmacist before taking or changing any medicine.
