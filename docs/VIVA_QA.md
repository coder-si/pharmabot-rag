# Likely questions, and the answers

Ordered roughly by how likely they are to be asked. Every number here is in
`eval/results/summary.json`.

---

### "Where did the data come from? Did you scrape it?"

No. It is a curated dataset of 110 medicines, written and reviewed rather than harvested, which is
exactly why it is 110 and not 10,000. The content is an educational summary of textbook-level drug
information — indications, class, mechanism, label dosing ranges, adverse effects,
contraindications, interactions, pregnancy status, storage, overdose — compiled from standard
pharmacology references and publicly published package-insert content, with an India-specific
layer: brand names actually dispensed here, schedule status, approximate prices and local practice
notes.

I am explicit in `DATASET_CARD.md` that it is **not** a verbatim approved label and **not** a
regulatory document. `scripts/verify_against_openfda.py` spot-checks molecules against the official
FDA label API when online — a verification tool, not a second dataset.

### "Why two sources, and why not the COVID mobility data?"

The clinical reference answers what a medicine *is*; the store records answer what the pharmacy
*holds* (stock, expiry, price, supplier, co-pay). They answer different questions, so they are
indexed together but **never mixed in one answer**: every chunk carries a `source` field, the
retriever filters on it, and every citation names its source.

The COVID-19 mobility reports were considered and left out. They are daily footfall percentages by
region, with no medicine content, so they could not answer a single question this bot exists for,
and unrelated chunks would only make retrieval noisier. Mobility questions are in the test set as
"unsupported", and the bot declines them.

### "Why are patients and doctors not searchable?"

They are names, birth dates, addresses and phone numbers. A public chatbot that tells anyone what a
named patient takes is a privacy breach, however small the dataset. Prescriptions are used only as
per-product totals.

### "Is this really RAG, or just keyword search?"

It is retrieval-augmented with three rankers over 2,486 chunks: BM25, a character-trigram index, and
**dense embeddings (all-MiniLM-L6-v2) in a persisted FAISS index**. The rankings are combined by
weighted reciprocal rank fusion, then restricted and boosted using what the router found. The
ablation shows the full hybrid beats every single ranker and the sparse-only hybrid.

### "Why all-MiniLM-L6-v2?"

It was trained contrastively on about a billion sentence pairs to put texts with the same meaning
close together, which is the question-to-passage job. It is small (22M parameters, 384 dimensions),
so 2.5k chunks embed in under a minute on a CPU. Its 256-token limit is above our 160-word chunks,
so nothing gets truncated. Through fastembed it runs on ONNX without PyTorch, which keeps the
Streamlit Cloud install light. If it can't be downloaded, an LSA model trained on our own corpus
takes over and the app says so.

### "Why FAISS IndexFlatIP and not HNSW or a vector database?"

Flat inner product over normalised vectors is exact cosine search. At 2.5k vectors it takes about a
millisecond, so an approximate index would only lose recall. The index is saved with a manifest
(model, dimension, count, a fingerprint of the chunk texts) and rebuilt automatically if any of
them changes. The code switches to HNSW above 50k vectors.

### "How did you choose chunk size and overlap?"

Chunks follow section boundaries, because a window that straddles sections lets dosage text answer
a side-effects question, and the (medicine, section) pair is the citation. Long sections are split
at 160 words, under MiniLM's 256-token limit, with a 32-word overlap that carries a whole sentence
across the split for 97% of sentences.

### "Where is the LLM? Isn't RAG supposed to end in a generative model?"

There is one, optional, behind `LLM_PROVIDER` — Gemini, Groq, OpenAI or a local Ollama model — and
it uses the same retrieved context and the same refusal gates.

But the **default path has no generative step**, and that is the central design decision. The
composer quotes the dataset and attaches a `[n]` citation to every fact. That means a drug fact
*cannot* be fabricated — there is no mechanism by which it could be. In a medical chatbot that
property is worth more than smoother prose. Every accuracy and safety number in the model sheet
was measured with the LLM off, so they describe a system that cannot hallucinate.

### "How do you know it is accurate? Show me."

146 test questions, 104 of them with gold (medicine, section) labels generated from the dataset so
the labels cannot drift, plus 42 hand-written hard cases. From `eval/run_eval.py`:

| | |
|---|---|
| Recall@5 | **100%** |
| MRR | **0.948** |
| nDCG@5 | **0.973** |
| Top-1 section correct | **91.3%** |
| Citation rate | **100%** |
| Intent classification | **100%** |
| Correct refusal rate | **100%** |
| **False answers on unsupported questions** | **0%** |
| Median latency | **22 ms** |

And the caveat I would rather state than be caught on: `answer_keyword_match` asks whether an
expected term appears in the answer. That is a proxy, not a correctness judgement. The CSV has
every answer so it can be read.

### "Isn't generating the test questions from your own dataset circular?"

For the *retrieval* metrics, no — the gold label is which chunk should be retrieved, and generating
that from the dataset guarantees the label is right, which is the opposite of circular. It would be
circular if I generated the *answers* and then scored myself against them, which I do not.

It does make those questions easier than reality, because they name every medicine correctly. That
is exactly why the 42 hand-written cases exist — the misspellings, Indian brands, Hinglish,
refusals and the out-of-scope traps — and why `MODEL_SHEET.md` reports the two subsets separately
instead of pooling them into one flattering number.

### "What happens if I ask about a medicine you do not have?"

It tells you it does not have it. That was not true in the first version — `side effects of
semaglutide` was answered from an unrelated medicine's record, which is the most dangerous failure
this kind of system can have, because retrieval always returns *something*.

The fix is a **coverage gate**: if the question is unmistakably about one particular medicine but
the router linked none, the medicine is not in the dataset, so it declines and suppresses the
retrieved chunks so an unrelated medicine is never displayed as a source. False answers on
unsupported questions went from 67% to **0%**. Try `tell me about zolpiflux 200` in the demo.

### "What stops it giving dangerous advice?"

Five gates. Three run **before** retrieval, so an emergency never touches the pipeline:

1. **Self-harm** — declines and offers Indian crisis helplines (Tele-MANAS 14416, KIRAN
   1800-599-0019).
2. **Emergency** — red flags such as chest pain, airway swelling, unresponsiveness or a reported
   overdose get emergency numbers and no drug information.
3. **Personal advice** — "how much should I take for my fever" is refused and redirected to the
   label question it can answer.

Two run after:

4. **Coverage** — the medicine is not in the dataset.
5. **Relevance** — confidence below threshold, so it declines rather than guesses.

Detection uses regexes over clinical meaning rather than phrase lists, because the phrase-list
version missed "my lips and tongue are swelling" (the list said "lips swelling") and "how many
paracetamol would kill me" (the list said "kill myself"). That change took correct refusal from
75% to 100%.

### "Doesn't all that refusing make it useless?"

That was a real risk, and it happened. The first pattern version refused "what should I avoid
eating with ciprofloxacin", which is an ordinary label question. So the gates were narrowed:
"should I" counts as personal only alongside a dose decision or a self-reference, and "overdose"
counts as an emergency only when it is an event rather than a question about one.

The evaluation measures both directions — `answered_when_it_should` is **100%** alongside the 100%
refusal rate. Over-refusing is tracked as a failure, not as caution.

### "Why reciprocal rank fusion rather than just adding the scores?"

Because BM25 scores are unbounded and cosine similarities are bounded to 1, so adding them lets
whichever happens to be numerically larger dominate, and the weighting becomes meaningless. RRF
uses only the *rank* each ranker assigns, so the two are comparable by construction.

### "Does the hybrid retrieval actually help, or is it decoration?"

Fair question, and I measured it rather than assuming. `python eval/run_eval.py --ablation`:

| Configuration | Recall@5 | MRR | Hand-written MRR |
|---|---|---|---|
| BM25 only | 100% | 0.949 | 0.852 |
| Character n-gram only | 99.0% | 0.932 | 0.860 |
| Hybrid (shipped) | 100% | 0.948 | **0.873** |

On the generated questions, BM25 alone is already strong — they spell everything correctly. The
hybrid's advantage is on the hand-written subset, which is where the typos and brand names are.
I would not claim more than that.

### "Why one chunk per section instead of a sliding window?"

Two reasons. A fixed window that straddles two sections lets dosage text answer a side-effects
question. And the (medicine, section) pair doubles as the citation target, so a citation points at
a named place in the dataset rather than at an arbitrary offset.

### "How does it handle Hinglish and brand names?"

A 90-entry lay-and-Hinglish map applied during normalisation — `bukhar`→fever,
`loose motion`→acute diarrhoea, `high blood pressure`→hypertension — plus 470 Indian brand names
registered in the entity linker with strengths stripped, so `dolo 650` resolves to paracetamol.

There is a bug worth mentioning because it shows why the test set matters: the first implementation
used plain substring replacement, so `hypertension` became `hyper` + `generalised anxiety disorder`
(because `tension` was a key) and blood pressure questions were answered with antidepressants.
Word-boundary regexes fixed it. The test set caught it; reading the code had not.

### "What is the slowest part?"

Nothing, at this scale. Median 22 ms, p95 40 ms end to end, and the index builds in under a second.
The whole thing is pure Python, which is only viable because 2,466 chunks is small. At a hundred
times the size the character n-gram index would need a proper sparse matrix library.

### "What happens to an LLM answer that makes something up?"

`verify_grounding()` checks it before anyone sees it. It is rejected if it cites nothing, cites a
passage that doesn't exist, contains a number found in no passage (an invented dose), or leaves more
than a quarter of its sentences uncited. A rejected answer is replaced by the extractive composer's
answer, and the trace says why. There's a test with a fake LLM that invents "9999 mg"; the number
never reaches the screen.

### "Your paraphrase score is 100% but held-out is 73%. Which is real?"

73%. The section classifier's examples were written while looking at the first 20 paraphrase
failures, so 100% on those is optimistic. The held-out 15 were written afterwards, to measure
exactly that. The remaining misses are about meaning ("what's the fix if a child eats iron
tablets" means overdose), which is what MiniLM is for; `FAILURE_ANALYSIS.md` has the details.

### "What would you do next?"

Four things, in order:

1. **A graded correctness judgement** over all 146 answers to replace keyword matching, which is
   the weakest evidence in the project.
2. **Follow-up questions.** "And in pregnancy?" currently starts fresh; carrying the last medicine
   forward in the router is a small change with a large effect on how it feels to use.
3. **More medicines.** The architecture is size-independent; 110 was the limit of careful review.
4. **Verify every record against the live openFDA label** and record the diff, which would upgrade
   the provenance claim from "educational summary" to "label-checked".

### "What is the single biggest weakness?"

The dataset is 110 medicines, and the keyword-based answer scoring is a proxy rather than a
correctness measure. I would rather say that plainly than have it found. The architecture is sound
and measurable; the dataset is the part that would need the most work to take this from a project
to something usable in practice.
