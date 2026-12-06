# Dataset card

## What it is

One dataset — `data/pharmacy_dataset.json` — covering **110 medicines** across **23 fixed
sections** each, about **94,000 words** in total, with **470 Indian brand names**, **540 indexed
conditions** and **754 typed drug-interaction records**.

The project indexes two sources, kept strictly apart: this clinical reference (what a medicine
*is*) and the pharmacy's own store records (what the shop *holds*), described in the second half of
this card. Every chunk carries a `source` field, every citation in the app names its source, and the
retriever never mixes them in one answer, so a citation is never ambiguous about where it points.

## Provenance, stated plainly

The records are an **educational summary of well-established, textbook-level drug information**:
indications, drug class, mechanism, label-level dosing ranges, common and serious adverse effects,
contraindications, major interactions, pregnancy and breastfeeding status, renal and hepatic
adjustment, storage, overdose management and monitoring. They were compiled from standard
pharmacology references and the publicly published package-insert content for each molecule, with
an India-specific layer added: brand names actually dispensed in India, drug schedule status
(H, H1, NDPS), approximate retail prices, and local practice notes such as avoiding NSAIDs in
suspected dengue, terbinafine-resistant *Trichophyton indotineae*, the misuse of steroid-antifungal
combination creams, and the Schedule H1 restrictions on tramadol and codeine syrups.

What this dataset is **not**:

- It is **not** a verbatim copy of any single manufacturer's approved label.
- It is **not** a regulatory document, and it is **not** a substitute for the current approved
  label in any country.
- It is **not** machine-scraped, which is why it is 110 medicines rather than 1,000 — every record
  was written and reviewed rather than harvested.

`scripts/verify_against_openfda.py` is provided to spot-check molecules against the official FDA
label API when you have internet. That is a **verification tool, not a second training dataset**:
the bot never reads from it at runtime, and the shipped dataset remains the single source.

## Structure

Each record carries:

**Identity** — `id`, `slug`, `name`, `drug_class`, `atc_code`, `prescription_required`,
`schedule_india`, `controlled`, `aliases`, `brand_names_india`, `brand_names_global`, `treats`,
`pregnancy_category`, `interactions` (each with `with`, `effect` and a severity of
minor / moderate / major / contraindicated).

**23 retrievable, citable sections** — Uses (indications) · Conditions treated · Mechanism of
action · Drug class · Adult dosage (label) · Paediatric dosage (label) · Maximum daily dose ·
Dosage forms and strengths · Common side effects · Serious side effects · Contraindications ·
Warnings and precautions · Boxed warning · Drug interactions · Food and alcohol interactions ·
Pregnancy · Breastfeeding · Kidney / liver adjustment · Storage · Overdose and antidote ·
Monitoring · Patient counselling · Approximate price (India).

## Completeness

22 of the 23 sections are present for **100%** of records. The exception is **Boxed warning**, at
**27%** — correctly, because only 30 of these medicines carry one. Full figures:
`data/dataset_report.txt`.

## Coverage by therapeutic area

Analgesics and NSAIDs (11) · antibacterials (18) · antitubercular (4) · antifungals (4) ·
antivirals (3) · antimalarial and antiparasitic (5) · antidiabetics and insulins (9) ·
cardiovascular — antihypertensives, beta blockers, diuretics, lipid-lowering, antiplatelet,
anticoagulant, antianginal, cardiac glycoside (21) · gastrointestinal (4) · respiratory (3) ·
antihistamines (4) · corticosteroids (1) · thyroid (1) · psychiatric (5) · neurological (3) ·
urological (3) · gout (2) · haematinics and vitamins (3) · dermatological (3) · emergency and
antidotes (2) · women's health (2) · rehydration (1).

The selection is weighted towards what is actually prescribed and sold in India, including the
over-the-counter medicines people ask about most, which is why paracetamol, ORS and zinc sit
alongside vancomycin and linezolid.

## Derived artefacts

| File | What it is | How it is used |
|---|---|---|
| `pharmacy_dataset.json` | the dataset | the only thing the bot reads at runtime |
| `pharmacy_dataset.csv` | flat mirror, one row per medicine | inspection, submission, opening in Excel |
| `disease_index.json` | 540 conditions → medicines | powers "which medicine for X" without retrieval |
| `interactions.json` | 754 pairwise records | powers the interaction checker |
| `dataset_report.txt` | counts and section completeness | the Accuracy tab and the model sheet |
| `index/chunks.jsonl` | 2,466 clinical + 20 store chunks | what the rankers actually index |
| `index/vectors_<model>.faiss` / `.npy` / `.json` | embeddings + FAISS index + manifest | dense retrieval |
| `index/lsa_model.pkl` | the offline LSA embedding model | fallback embedder |
| `store/store_clean.json` | cleaned, joined store records | store chunks and the Store records tab |
| `store/store_report.txt` | every preprocessing change, listed | audit trail |

### Condition canonicalisation

The raw `treats` strings are written per medicine, so one condition appears in several
near-identical forms: *Typhoid fever*, *Typhoid fever (where sensitive)*, *Typhoid (as an option)*.
Left alone, a reverse lookup returns three lists of one medicine each. The build step reduces each
condition to a canonical key — strip qualifying parentheticals, drop filler words, sort the
remaining words — merges the medicine lists, and keeps the clearest surface form as the display
name. This took the number of condition entries from 577 to 540 and turned fragmented answers into
single complete ones.

## Editing and extending

Records live as reviewable Python in `dataset_src/batch*.py`:

```python
D("slug", "Display Name",
  cls="Drug class", rx=True, sched="Schedule H",
  alias=["other name"], brands_in=["Brand"],
  treats=["Condition"], uses="...", adult="...",
  se_common=["..."], contra=["..."], warn="...",
  inter=[("Other drug", "what happens", "major")],
  ...)
```

Then:

```bash
python scripts/build_dataset.py && python scripts/build_index.py
```

The build validates every record against the schema and **fails loudly** on an unknown field name,
so a typo cannot silently produce an empty section. The condition index, the interaction table and
the router's vocabulary are all derived, so nothing else needs editing.

## Known limitations

1. **Size.** 110 medicines will not cover every question. The coverage gate turns a gap into an
   honest refusal rather than a wrong answer, but it is still a gap.
2. **Prices** are approximate Indian retail ranges and go out of date.
3. **Brand names** are a selection of the commonly dispensed ones, not an exhaustive list — India
   has thousands of brands per molecule.
4. **Single-record-per-molecule.** Different manufacturers' labels differ slightly; the dataset
   carries one consolidated account.
5. **No paediatric dose calculation**, by design. The paediatric section states the label's
   weight-based rule and the bot adds an instruction to confirm with a pharmacist.
6. **English-first.** Hinglish and lay-term handling is in the query path, not in the dataset text.


---

# Second source: pharmacy store records

## What it is

Six CSV tables from a small pharmacy-management database, in `data/store/raw/`:

| Table | Rows | Columns | Indexed? |
|---|---|---|---|
| `DRUGS.csv` | 25 stock lines | brand, generic, NDC, strength, expiry, supplier id, purchase and selling price | yes |
| `SUPPLIER.csv` | 2 | name, address, phone | yes |
| `INSURANCE.csv` | 7 | plan, phone, co-pay yes/no | yes |
| `PRESCRIPTIONS.csv` | 15 | patient id, physician id, NDC, quantity, days, refills, status | **only as per-product totals** |
| `PATIENT.csv` | 13 | name, birth date, address, phone, gender, insurance | **no** |
| `DOCTOR.csv` | 9 | name, address, phone | **no** |

Prices are in US dollars, as recorded; NDC numbers are the store's own product codes.

## Why patients and doctors are left out

A public chatbot that answers "what does Huda Saleh take?" or "where does Dr X live?" is a privacy
breach, however small or synthetic the data. The operational questions (how many prescriptions
for Lipitor, how many refills) are answered from totals, which expose nobody.

## Preprocessing (`pharmabot/store.py`)

1. **Spelling and naming.** `sprinolactone` → spironolactone, `ibuprophen` → ibuprofen,
   `acetaminophen` → paracetamol (the clinical dataset's name), `isosorbide` → isosorbide
   mononitrate (its brand, Imdur, is the mononitrate).
2. **Linking.** Each generic is matched to the clinical record for the same molecule: 12 of 17
   link. Glipizide, isosorbide mononitrate, meloxicam, simvastatin and zolpidem have no clinical
   record; the bot answers stock questions about them and declines clinical ones, saying why.
3. **Units.** The `dosage` column is a strength in mg and is renamed `strength_mg`.
4. **Expiry.** `MM/YY` becomes the last day of that month, and each line is marked expired,
   expiring within 90 days, or in date, **against today's date**. At the time of writing all 25
   lines are past expiry; the bot says so in every stock answer.
5. **Derived fields.** Margin and margin % (selling minus purchase price).
6. **Missing values.** Four prescriptions have a blank status; they are counted as "not recorded"
   and not guessed.

Each step is logged to `data/store/store_report.txt` when the index is built.

## Chunking

One chunk per molecule (all its stock lines), one per supplier, and one listing the insurance
plans: 20 chunks, each a short factual paragraph the composer quotes sentence by sentence with
citations.

---

# Data considered and not used: COVID-19 Community Mobility Reports

Google's COVID-19 Community Mobility Reports (BigQuery public dataset
`bigquery-public-data.covid19_google_mobility`) were proposed as a further source. They were not
added, for three reasons:

1. **Different domain.** The data is daily percentage changes in visits to retail, parks,
   transit, workplaces and homes by region in 2020-2022. It contains no medicine, dose, side effect
   or interaction information, so it cannot answer a single question this bot exists for.
2. **It would weaken grounding.** Retrieval over unrelated numeric time series would add chunks
   that look superficially relevant to "covid" questions while answering none of them.
3. **Access.** Querying BigQuery needs a Google Cloud project and credentials. A deployed public app
   would have to carry those credentials, and the data would change underneath the evaluation.

Instead, mobility questions are part of the **unsupported** test set ("how did covid lockdown
change visits to parks in Delhi?"), and the bot correctly declines them.
