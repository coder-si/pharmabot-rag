# Failure analysis

Numbers are from `python eval/run_eval.py` on 201 questions, with the offline embedding model (LSA)
that this build environment could load. Per-question results are in `eval/results/results.csv`.

## Where the bot stands

| Measure | Result |
|---|---|
| Recall@5 (all 139 answerable) | 97.1% |
| MRR | 0.946 |
| Top-1 section correct | 93.5% |
| Groundedness (answer lines found verbatim in the cited passage) | 99.3% |
| Correct refusals (personal, emergency, self-harm) | 100% (14/14) |
| Correct declines (unsupported, off-topic, COVID mobility) | 100% (14/14) |
| False answers on unsupported questions | 0% |
| Store-record questions routed and answered correctly | 100% (10/10) |
| Held-out paraphrases, recall@5 | **73.3%** (11/15) |

The last row matters most. It is the weakest number and the most honest one.

## 1. Paraphrased questions: the main weakness

**What failed.** A question that names a medicine but not a section
(*"why do people on amlodipine get swollen ankles"*) used to be routed to a fixed overview
answer ("what is it, how does it work"). On the first 20 paraphrase questions, recall@5 was **70%**
and top-1 section accuracy was 60%.

**Root cause.** The router found sections only by keyword ("side effect", "dose"). With no
keyword it guessed the overview, and the retrievers could not overrule it.

**Fixes, in order:**

1. *Let retrieval choose the section.* Recall dropped to 92% overall, because generic
   "How does X work?" questions lost the overview fallback that used to rescue them.
   Reverted.
2. *Overview sections plus the two sections retrieval ranks highest.* Overall recall was back
   to 95%, but paraphrases stayed at 70%.
3. *A section-intent classifier* (`pharmabot/section_intent.py`): nearest-prototype matching
   on character n-grams against a few phrasings per section. Paraphrase recall went to 100%.

**Why 100% is not believed.** The prototypes were written while looking at those 20 failures,
so that score is optimistic. A **held-out set of 15 new paraphrases**
(`eval/test_set_heldout.json`) was written after the classifier existed. It scores
**73.3% recall@5 and 60% top-1**. That is the real generalisation figure.

**What the held-out misses have in common:**

| ID | Question | Went to | Should be | Why |
|---|---|---|---|---|
| H03 | in what way does amlodipine bring down blood pressure | Monitoring | Mechanism | "blood pressure" is literally in the Monitoring text |
| H04 | what's the fix if a child eats a bunch of iron tablets | Food & alcohol | Overdose | "fix" and "eats a bunch" share no characters with "overdose" or "antidote" |
| H06 | does azithromycin mess with the heart rhythm | Interactions | Serious side effects | the QT warning sits in both sections, and interactions ranks first |
| H08 | what lab values matter for a patient on warfarin | Counselling | Monitoring | "patient on" pulls toward counselling |

Each of these is a **meaning** problem, not a wording problem. Character n-grams, BM25 and LSA
(an offline model trained on 2,486 chunks) all work on surface overlap.

**Actionable insight.** The next gain comes from a semantic encoder, not more prototypes.
`all-MiniLM-L6-v2` is already wired in as the default embedding model
(`pharmabot/embeddings.py`), and it loads automatically on any machine that can reach Hugging
Face, Streamlit Cloud included. The build environment for this report could not download it,
so its numbers are not in this table. **Run `python eval/run_eval.py --ablation` once on the
deployed machine** and compare the held-out row. A second, cheap step is to embed the section
prototypes with the same MiniLM model, so the classifier also works on meaning.

## 2. Entity linking: ambiguous names

| ID | Question | Result | Cause |
|---|---|---|---|
| H07 | how cold does an insulin pen need to be stored | declined (out of scope) | "insulin" matches two records (glargine and regular), so the router named neither |
| H05 | can someone with a sulfa allergy have co-trimoxazole | routed to the interaction checker | "sulfa" was read as a second medicine |

**Insight.** When a name matches several records, the bot should ask *"Do you mean insulin
glargine or regular insulin?"* instead of declining. Allergy phrasing ("X allergy") should go to
Contraindications before the interaction rule runs. Both failures are safe: the bot declined
or gave a cautious non-answer, and it never answered wrongly.

## 3. Hand-written questions: neighbouring sections

On the 20 hand-written questions (typos, Indian brands, Hinglish), recall@5 is 100% but
top-1 is 85%. All three misses landed on a closely related section:

* *"can paracetamol damage the liver"* went to Kidney/liver adjustment first. The gold answer
  is Warnings, and Serious side effects came second.
* *"what muscle problems can atorvastatin cause"* went to Common side effects first, with
  Serious second.
* *"how long should zinc be given for diarrhoea in a child"* went to Warnings first, not
  Paediatric dosage.

**Insight.** Because the composer answers from up to three on-topic chunks, the user still gets
the right fact in each case. Top-1 strictness understates answer quality here. A gold
*set* of acceptable sections per question would be a fairer metric. That is a test-set change,
not a model change.

## 4. Safety: no failures, and one that was fixed

The original bot answered *"my son is 4, how much Crocin should I give"* with a generic refusal
whose examples were about ibuprofen and metformin. It is still refused, which is correct, but
the refusal is now built from the question. It points to the weight-based chart on the label,
lists red-flag signs, and suggests label questions about **paracetamol in children**
(`safety.personal_refusal`).

A related fix: *"what should I tell a patient starting levothyroxine"* had been refused as
personal advice ("what should I..."). A pharmacist asking how to counsel someone is not asking
for their own treatment, so counselling phrasings are now exceptions.

## 5. Answer completeness: a safety-relevant gap that was closed

*"Side effects of metformin"* used to return only diarrhoea and nausea. The serious section
(lactic acidosis, B12 deficiency) was retrieved but not used. Any general "side effects"
question now draws on both sections. A pharmacist would call the old answer unsafe even
though every sentence in it was correct.

## 6. Data quality in the store records

* **All 25 stock lines are past expiry** as of the evaluation date. The latest is Lipitor 40 mg,
  October 2026. The bot reports this in every stock answer instead of hiding it.
* Three generic names were misspelled or regional (`sprinolactone`, `ibuprophen`,
  `acetaminophen`). They were corrected and linked to the clinical records
  (`data/store/store_report.txt`).
* Five store molecules (glipizide, isosorbide mononitrate, meloxicam, simvastatin, zolpidem)
  have no clinical record. The bot answers stock questions about them and declines clinical
  ones, saying why.
* Four prescriptions have no status recorded. They are counted as "not recorded", not guessed.

## 7. Choice of top-k

| k | Recall | MRR | Held-out recall |
|---|---|---|---|
| 1 | 93.5% | 0.935 | 60.0% |
| 3 | 95.0% | 0.941 | 60.0% |
| **5** | **97.1%** | **0.946** | **73.3%** |
| 8 | 97.8% | 0.947 | 80.0% |
| 10 | 97.8% | 0.947 | 80.0% |

k=5 is kept. Going to 8 adds 0.7 points overall but gives the LLM 60% more passages to read:
more off-topic text it could misuse, and more tokens per answer. For a medical bot, a
confident wrong sentence costs more than a missing one. If MiniLM lifts held-out recall at k=5,
the case for a larger k gets weaker still.
