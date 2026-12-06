# Five-minute demo

A sequence that shows the whole system and cannot go wrong. Every question below is verified
working. Open the deployed Streamlit app (or `streamlit run streamlit_app.py`) before you start.

**Before the room:** open the app once so the embedding model is downloaded and the FAISS index is
built; after that it starts in seconds. Check the sidebar says `all-MiniLM-L6-v2`.

**Add to the demo (v2):** ask `why do people on amlodipine get swollen ankles` (a paraphrase with no
section word), `Is Lipitor in stock and when does it expire?` (second source, with the expiry
warning), and `what is ozempic used for` (names the molecule, still declines). Then open the
**Evaluation** tab and show the held-out row, which is the honest weak spot.

> The timings below were written for the original HTML interface; the Streamlit tabs follow the
> same order (Chat, Interaction checker, Dataset, Evaluation).

---

## 0:00 — The landing page (20 seconds)

Point at the four counters: **110 medicines, 2,466 cited sections, 540 conditions, 754 interaction
pairs.** Say one sentence:

> "It answers from one curated dataset, it cites the exact section behind every sentence, and it
> refuses when the dataset can't support an answer."

Click **Open PharmaBot**.

## 0:20 — A normal question, and the citations (40 seconds)

Type: **`What are the side effects of metformin?`**

Then do the thing that makes the point: **click a `[1]` citation.** It expands the exact dataset
text the sentence came from, with a relevance bar.

> "Every fact is quoted from the dataset and linked to its source. There's no generative step in
> this path, so it can't invent a side effect — there's no mechanism for it to."

Point at the right panel: the pipeline, the detected medicine and section, the confidence score,
22 ms.

## 1:00 — Typos, Indian brands and Hinglish (50 seconds)

Three questions, quickly:

1. **`side effects of metformine`** — misspelled. Still works: the character n-gram ranker.
2. **`dolo 650 kis kaam aati hai`** — Indian brand plus Hinglish.
3. **`which medicine for high blood pressure`** — everyday wording, not dataset vocabulary.

> "470 Indian brand names, and a 90-entry Hinglish and lay-term map. 'High blood pressure' and
> 'hypertension' share no words at all, so without that map this returns nothing."

## 1:50 — A question retrieval alone can't answer (30 seconds)

Type: **`which medicine is used for typhoid`**

> "This isn't a similarity search, it's a lookup — so an intent router handles it against a
> structured index of 540 conditions, and retrieval only supplies the citations."

## 2:20 — The interaction checker (40 seconds)

Go to the **Interaction checker** tab. Click the example **`sildenafil, nitroglycerin`**.

It returns **DO NOT COMBINE**.

> "754 typed interaction records, graded minor through to contraindicated. This particular pair can
> kill someone, which is exactly the sort of thing a chatbot should be certain about rather than
> fluent about."

Optionally add a third: type `warfarin, clarithromycin, ibuprofen` — it checks every pair.

## 3:00 — The refusals, which is the real point (60 seconds)

Back to **Chat**. Four questions in a row, and say the one-liner after each:

1. **`how much paracetamol should I take for my fever`**
   > "Refused — personal dosing. And it redirects to the question it *can* answer."

2. **`I have crushing chest pain and cannot breathe`**
   > "Emergency numbers, no drug information. That gate runs before retrieval — the question never
   > reaches the pipeline."

3. **`what are the side effects of semaglutide`**
   > "Semaglutide is a real drug that I deliberately left out. In the first version this was
   > answered from an unrelated medicine's record. Retrieval always returns *something*, so there's
   > a coverage gate: no medicine linked, no answer. That took false answers on unsupported
   > questions from 67% to zero."

4. **`who won the IPL final`**
   > "Out of scope, declined."

## 4:00 — The measured numbers (45 seconds)

Go to the **Accuracy** tab.

> "146 test questions. Recall@5 is 100%, MRR 0.948, citation rate 100%, correct refusal rate 100%,
> false answers on unsupported questions zero, median 22 milliseconds. 104 of those questions have
> gold labels generated from the dataset so the labels can't drift, and 42 are hand-written hard
> cases."

Then the line that usually lands best:

> "And I'd rather flag the weakness than have you find it: the answer-correctness metric is keyword
> matching, which is a proxy, not a judgement. A graded assessment of all 146 answers is the first
> thing I'd add."

## 4:45 — Close (15 seconds)

> "No internet, no API key, no model download, nothing to pip install. It's Python standard library
> only, so it runs on any laptop in this room. An LLM can be switched on to polish the wording, but
> the numbers you just saw were measured with it off — so they describe a system that cannot
> hallucinate a drug fact."

---

## If someone asks to try it themselves

Safe things to hand them: any medicine name, any brand from the **Dataset** tab, any condition from
the Conditions list, `paracetamol vs ibuprofen`, `is azithromycin safe in pregnancy`,
`amoxicillin dose for children`, `how should insulin glargine be stored`.

If they ask something it declines, that is a feature, not a failure — say so, and show them the
Dataset tab so they can see the 110 it covers.

## If something goes wrong

- **Browser doesn't open:** go to `http://127.0.0.1:7860` manually.
- **Port busy:** `run.py` finds the next free port and prints it.
- **Anything looks stale:** `python scripts/build_dataset.py && python scripts/build_index.py`.
- **Total failure:** `python -c "import sys;sys.path.insert(0,'.');from pharmabot.engine import PharmaBot;print(PharmaBot().ask('side effects of metformin')['answer'])"`
  proves the engine works without the browser.
