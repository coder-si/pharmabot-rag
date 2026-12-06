"""Batch 06 - Diuretics, lipid-lowering agents, antiplatelets, anticoagulants, nitrates."""
from _schema import D

D("hydrochlorothiazide", "Hydrochlorothiazide",
  cls="Thiazide diuretic",
  atc="C03AA03", rx=True, sched="Schedule H",
  alias=["hctz", "hydrochlorthiazide", "aquazide"],
  brands_in=["Aquazide", "Hydrazide", "Esidrex", "(in Telma-H, Losar-H, etc.)"],
  brands_gl=["Microzide", "Esidrix"],
  treats=["Hypertension", "Oedema in heart failure", "Oedema of hepatic or renal origin",
          "Nephrogenic diabetes insipidus", "Recurrent calcium kidney stones (hypercalciuria)"],
  uses="Hydrochlorothiazide is a first-line antihypertensive, used far more often in combination "
       "tablets with an ARB or ACE inhibitor than alone, and it enhances the effect of those drugs "
       "substantially. It also reduces oedema and, paradoxically, reduces urine output in "
       "nephrogenic diabetes insipidus. By lowering urinary calcium it is used to prevent "
       "recurrent calcium-containing kidney stones.",
  moa="Inhibits the sodium-chloride symporter in the distal convoluted tubule, reducing sodium and "
      "chloride reabsorption and producing a modest natriuresis. The acute fall in blood pressure "
      "is due to reduced plasma volume, but the sustained effect over weeks comes from reduced "
      "peripheral vascular resistance through mechanisms that are incompletely understood. "
      "Increased sodium delivery to the collecting duct drives potassium and hydrogen ion loss, "
      "explaining hypokalaemia and metabolic alkalosis, while enhanced distal calcium reabsorption "
      "causes hypocalciuria and mild hypercalcaemia.",
  adult="Hypertension: 12.5 to 25 mg once daily in the morning; doses above 25 mg add metabolic "
        "harm without much extra blood pressure benefit. Oedema: 25 to 50 mg once daily or on "
        "alternate days. Take in the morning to avoid night-time urination.",
  ped="1 to 2 mg/kg/day, specialist supervision.",
  maxd="50 mg per day for hypertension; up to 100 mg daily short-term for oedema.",
  forms=["Tablet 12.5 mg / 25 mg", "Numerous fixed-dose combinations with telmisartan, losartan, "
         "olmesartan, enalapril, amlodipine, metoprolol"],
  se_common=["Increased urination, mainly in the first weeks", "Dizziness and postural hypotension",
             "Hypokalaemia", "Hyponatraemia", "Raised uric acid", "Raised blood glucose",
             "Raised cholesterol and triglycerides", "Erectile dysfunction", "Muscle cramps"],
  se_serious=["Severe hyponatraemia, which is commonest in elderly women and can cause confusion, "
              "falls, seizures and coma",
              "Severe hypokalaemia with arrhythmia, particularly with digoxin or QT-prolonging drugs",
              "Acute gout", "New-onset diabetes mellitus",
              "Photosensitivity and increased risk of non-melanoma skin cancer with long-term use",
              "Acute pancreatitis", "Severe hypersensitivity and Stevens-Johnson syndrome",
              "Acute angle-closure glaucoma and transient myopia", "Hypercalcaemia",
              "Non-cardiogenic pulmonary oedema (rare)"],
  contra=["Anuria", "Severe renal impairment (eGFR under 30 mL/min/1.73 m2), where thiazides lose "
          "efficacy",
          "Sulfonamide hypersensitivity", "Refractory hypokalaemia or hyponatraemia",
          "Hypercalcaemia", "Addison disease", "Symptomatic hyperuricaemia or gout (relative)",
          "Severe hepatic impairment with encephalopathy risk"],
  warn="Electrolyte disturbance is the main hazard, and hyponatraemia deserves particular "
       "attention because thiazide-induced hyponatraemia in an older woman is a common and "
       "potentially serious cause of confusion and falls. Sodium and potassium must be checked "
       "within two to four weeks of starting and periodically thereafter, and sooner during hot "
       "weather or any illness with vomiting or diarrhoea, which is relevant in the Indian summer "
       "when dehydration compounds the effect. Thiazides raise uric acid and can precipitate gout, "
       "raise glucose and can unmask diabetes, particularly when combined with a beta blocker, "
       "and the metabolic penalty rises with dose while the blood pressure benefit plateaus, which "
       "is why 12.5 to 25 mg is the appropriate range. Long-term use has been associated with an "
       "increased risk of basal cell and squamous cell skin cancer, so sun protection and skin "
       "surveillance are sensible advice. Thiazides are ineffective once eGFR falls below about 30, "
       "where a loop diuretic is needed instead.",
  inter=[("Digoxin", "Hypokalaemia markedly increases digoxin toxicity", "major"),
         ("Lithium", "Reduced lithium clearance with toxicity; avoid or monitor levels closely", "major"),
         ("NSAIDs", "Reduced diuretic and antihypertensive effect, and with an ACE inhibitor or ARB a high risk of acute kidney injury", "major"),
         ("Corticosteroids and amphotericin B", "Additive potassium loss", "major"),
         ("QT-prolonging drugs", "Hypokalaemia increases torsades de pointes risk", "major"),
         ("ACE inhibitors and ARBs", "Combination is intentional and effective, but watch for hypotension and electrolyte shifts", "moderate"),
         ("Carbamazepine and SSRIs", "Additive risk of hyponatraemia", "major"),
         ("Allopurinol", "Thiazide raises urate and antagonises it; also increased hypersensitivity risk", "moderate"),
         ("Antidiabetic drugs", "Reduced glycaemic control", "moderate"),
         ("Calcium and vitamin D supplements", "Risk of hypercalcaemia", "moderate")],
  food="Take in the morning with or after food. Maintain adequate but not excessive fluid intake. "
       "A potassium-rich diet with bananas, coconut water, citrus and leafy vegetables helps, but "
       "potassium-based salt substitutes should be avoided if also on an ACE inhibitor or ARB.",
  preg="Generally avoided in pregnancy because of reduced plasma volume expansion and risk of "
       "neonatal thrombocytopenia and electrolyte disturbance; labetalol, nifedipine or methyldopa "
       "are preferred.",
  lact="Low doses are generally considered acceptable, though high doses can suppress lactation.",
  organ="Ineffective and not recommended if eGFR is below 30 mL/min/1.73 m2; use a loop diuretic "
        "instead. Use with caution in hepatic impairment, where electrolyte shifts can precipitate "
        "encephalopathy.",
  store="Below 25 to 30 degrees Celsius in a dry place, protected from light.",
  od="Overdose causes profound dehydration, hypotension, severe hypokalaemia, hyponatraemia and "
     "arrhythmia. Treatment is supportive with fluid and electrolyte replacement.",
  monitor="Serum sodium, potassium, creatinine and eGFR at baseline, at 2 to 4 weeks, and then "
          "periodically; uric acid if gout occurs; blood glucose and HbA1c in those at metabolic "
          "risk; blood pressure; and periodic skin examination with long-term use.",
  counsel=["Take it in the morning so you are not up at night passing urine",
           "You need a blood test for sodium and potassium a few weeks after starting",
           "Tell your doctor about confusion, weakness, severe cramps or feeling faint, which can mean a salt imbalance",
           "In hot weather or if you have vomiting or diarrhoea, you may become dehydrated; ask whether to pause it",
           "Use sunscreen and cover up; this tablet makes skin more sun-sensitive and raises skin cancer risk over years",
           "Report a hot swollen joint, which could be gout"],
  price="Around Rs 10 to 40 for a strip of 10 (12.5 mg).",
  pregnancy_category="US FDA former category B")

D("furosemide", "Furosemide (Frusemide)",
  cls="Loop diuretic",
  atc="C03CA01", rx=True, sched="Schedule H",
  alias=["frusemide", "lasix", "frusenex"],
  brands_in=["Lasix", "Frusenex", "Dytor (torsemide alt)", "Frusemide IP"],
  brands_gl=["Lasix", "Furosemide"],
  treats=["Acute pulmonary oedema", "Heart failure with fluid overload", "Oedema in chronic kidney disease",
          "Oedema and ascites in liver cirrhosis", "Nephrotic syndrome", "Hypercalcaemia",
          "Hyperkalaemia (adjunct)", "Resistant hypertension with renal impairment"],
  uses="Furosemide is the principal drug for relieving fluid overload. It is given intravenously "
       "in acute pulmonary oedema, where it produces rapid symptomatic relief, and orally for "
       "chronic heart failure, nephrotic syndrome, cirrhotic ascites and oedema in chronic kidney "
       "disease. Unlike thiazides it remains effective at low glomerular filtration rates, which "
       "makes it the diuretic of choice in significant renal impairment. It relieves congestion "
       "and symptoms but does not by itself improve survival in heart failure.",
  moa="Inhibits the sodium-potassium-2-chloride co-transporter (NKCC2) in the thick ascending limb "
      "of the loop of Henle, where about 25 percent of filtered sodium is normally reabsorbed. "
      "This produces a powerful natriuresis and abolishes the medullary concentration gradient, so "
      "the kidney can neither concentrate nor dilute urine effectively. Increased distal sodium "
      "delivery drives potassium, hydrogen, magnesium and calcium loss. Furosemide also has a "
      "direct venodilator effect that relieves pulmonary congestion within minutes, before any "
      "diuresis occurs, which is why intravenous furosemide helps in acute pulmonary oedema faster "
      "than urine output alone would explain.",
  adult="Oral: 20 to 80 mg once or twice daily, with the second dose by early afternoon to avoid "
        "nocturia; doses up to 250 to 500 mg daily are used in resistant oedema or renal "
        "impairment. Intravenous: 20 to 40 mg slowly, repeated and titrated; in acute pulmonary "
        "oedema 40 to 80 mg intravenously, or a continuous infusion in resistant cases. Oral "
        "bioavailability is erratic (10 to 100 percent), so a patient failing on oral therapy may "
        "respond to the same dose intravenously.",
  ped="1 to 2 mg/kg per dose, up to 6 mg/kg/day, under specialist supervision.",
  maxd="Up to 600 mg per day in severe resistant oedema with renal impairment; far lower in "
       "ordinary use.",
  forms=["Tablet 20 mg / 40 mg / 80 mg / 100 mg", "Injection 10 mg/mL",
         "Oral solution", "Fixed-dose combinations with spironolactone or amiloride"],
  se_common=["Increased urination and urgency", "Hypokalaemia", "Hyponatraemia", "Hypomagnesaemia",
             "Dehydration and postural hypotension", "Raised uric acid", "Muscle cramps",
             "Metabolic alkalosis", "Raised blood glucose"],
  se_serious=["Severe electrolyte depletion with arrhythmia",
              "Acute kidney injury from over-diuresis and volume depletion",
              "Ototoxicity with tinnitus and hearing loss, dose-related and more likely with rapid "
              "intravenous injection, high doses, renal impairment or concurrent aminoglycosides",
              "Acute gout", "Severe hypersensitivity and Stevens-Johnson syndrome",
              "Interstitial nephritis", "Thrombocytopenia and agranulocytosis",
              "Hepatic encephalopathy precipitated in cirrhosis",
              "Pancreatitis", "Thiamine deficiency with chronic use"],
  contra=["Anuria", "Severe dehydration or hypovolaemia", "Severe hypokalaemia or hyponatraemia",
          "Hepatic coma or precoma", "Sulfonamide hypersensitivity (relative)",
          "Digoxin toxicity with hypokalaemia"],
  warn="Over-diuresis is the commonest harm: too much furosemide causes dehydration, postural "
       "hypotension, falls, acute kidney injury and electrolyte depletion, and the dose must be "
       "matched to the patient's current fluid state rather than left unchanged indefinitely. "
       "Patients with heart failure benefit greatly from being taught to weigh themselves daily and "
       "adjust within an agreed range, and from sick-day rules to pause the diuretic during "
       "vomiting, diarrhoea or dehydration. Intravenous furosemide must be injected slowly, because "
       "rapid administration of a high dose can cause permanent hearing loss, a risk multiplied by "
       "concurrent aminoglycosides or vancomycin. The combination of a diuretic with an ACE "
       "inhibitor or ARB and an NSAID is the classic triple combination that precipitates acute "
       "kidney injury. Potassium needs monitoring and often supplementation or a "
       "potassium-sparing partner, particularly in patients on digoxin, in whom hypokalaemia "
       "precipitates toxicity.",
  inter=[("Aminoglycosides, vancomycin, cisplatin", "Greatly increased ototoxicity and nephrotoxicity", "major"),
         ("Digoxin", "Hypokalaemia and hypomagnesaemia precipitate digoxin toxicity", "major"),
         ("NSAIDs", "Blunt the diuretic response and, with an ACE inhibitor or ARB, cause acute kidney injury", "major"),
         ("Lithium", "Reduced clearance and toxicity", "major"),
         ("ACE inhibitors and ARBs", "First-dose hypotension and additive renal risk; the combination is nonetheless standard in heart failure", "moderate"),
         ("Corticosteroids and amphotericin B", "Additive potassium loss", "major"),
         ("QT-prolonging drugs", "Hypokalaemia increases arrhythmia risk", "major"),
         ("Metformin", "Volume depletion can precipitate metformin accumulation and lactic acidosis", "moderate"),
         ("Sucralfate", "Markedly reduces furosemide absorption; separate by at least 2 hours", "moderate"),
         ("Antidiabetic drugs", "Reduced glycaemic control", "moderate")],
  food="Can be taken with or without food, though food reduces absorption somewhat, so it should "
       "be taken consistently. Take the last dose by early afternoon. Avoid excessive salt, which "
       "defeats the diuretic, and ask about fluid restriction in heart failure.",
  preg="Generally avoided unless needed for pulmonary oedema or heart failure, because it reduces "
       "placental perfusion. Not used for gestational hypertension or oedema.",
  lact="Can suppress lactation; small amounts pass into milk. Use only if necessary.",
  organ="Remains effective in renal impairment and is the diuretic of choice there, though higher "
        "doses are needed as eGFR falls. Use with caution in hepatic impairment and cirrhosis, "
        "usually combined with spironolactone for ascites, because aggressive diuresis can "
        "precipitate encephalopathy and renal failure.",
  store="Below 25 to 30 degrees Celsius, protected from light. Do not use solutions that are "
        "yellow or discoloured; furosemide is light-sensitive.",
  od="Overdose causes profound diuresis, dehydration, hypotension, severe electrolyte depletion, "
     "circulatory collapse and acute kidney injury. Treatment is fluid and electrolyte replacement "
     "with careful monitoring. Not effectively dialysed.",
  monitor="Weight daily in heart failure, blood pressure sitting and standing, urea, creatinine, "
          "eGFR, sodium, potassium and magnesium at baseline, within 1 to 2 weeks of any dose "
          "change and periodically; uric acid if gout occurs; hearing if high doses are used; and "
          "fluid balance and signs of congestion.",
  counsel=["Take it in the morning, and any second dose by early afternoon, so you are not up all night",
           "Weigh yourself at the same time each morning and tell your doctor about a gain or loss of more than 2 kg over a few days",
           "You will need regular blood tests for kidney function and potassium",
           "Pause it and contact your doctor if you have vomiting, diarrhoea or cannot drink normally",
           "Stand up slowly to avoid dizziness and falls",
           "Report ringing in the ears or any change in hearing",
           "Avoid anti-inflammatory painkillers such as ibuprofen; use paracetamol instead"],
  price="Around Rs 10 to 40 for a strip of 10 (40 mg).",
  pregnancy_category="US FDA former category C")

D("spironolactone", "Spironolactone",
  cls="Potassium-sparing diuretic (mineralocorticoid receptor antagonist)",
  atc="C03DA01", rx=True, sched="Schedule H",
  alias=["aldactone", "spiro", "spirono"],
  brands_in=["Aldactone", "Spiractin", "Aldactide (combination)", "Spirono"],
  brands_gl=["Aldactone", "CaroSpir"],
  treats=["Heart failure with reduced ejection fraction", "Resistant hypertension",
          "Primary hyperaldosteronism (Conn syndrome)", "Ascites and oedema in liver cirrhosis",
          "Polycystic ovary syndrome with hirsutism and acne", "Female pattern hair loss",
          "Hormonal acne in women", "Nephrotic syndrome"],
  uses="Spironolactone has two distinct roles. In cardiology it reduces mortality in heart failure "
       "with reduced ejection fraction, as shown in the RALES trial, and is one of the most "
       "effective add-on drugs for resistant hypertension, shown in PATHWAY-2. In hepatology it is "
       "the first-line diuretic for cirrhotic ascites, usually with furosemide. Separately, its "
       "antiandrogen effect makes it widely used off-label in women for hormonal acne, hirsutism "
       "in polycystic ovary syndrome and female pattern hair loss.",
  moa="Competitively antagonises the mineralocorticoid (aldosterone) receptor in the distal "
      "nephron, reducing sodium reabsorption and potassium secretion, which gives a mild diuresis "
      "with potassium retention. In heart failure the survival benefit comes less from diuresis "
      "than from blocking aldosterone's profibrotic effects on the myocardium and vasculature. "
      "Spironolactone also binds androgen receptors as an antagonist and inhibits androgen "
      "synthesis, which produces the antiandrogen effects used in dermatology and the "
      "gynaecomastia seen as a side effect in men.",
  adult="Heart failure: 12.5 to 25 mg once daily, occasionally 50 mg. Resistant hypertension: 25 "
        "to 50 mg once daily. Cirrhotic ascites: 100 mg daily, titrated up to 400 mg with "
        "furosemide in a 100:40 ratio. Primary hyperaldosteronism: 100 to 400 mg daily. Acne, "
        "hirsutism or hair loss in women: 50 to 200 mg daily, with effects taking 3 to 6 months. "
        "Take with food.",
  ped="1 to 3 mg/kg/day, specialist supervision.",
  maxd="400 mg per day in ascites and hyperaldosteronism; 50 mg per day in heart failure.",
  forms=["Tablet 12.5 mg / 25 mg / 50 mg / 100 mg", "Suspension",
         "Fixed-dose combinations with furosemide or torsemide"],
  se_common=["Hyperkalaemia", "Gynaecomastia and breast tenderness in men, which is dose-related "
             "and the commonest reason men stop the drug",
             "Menstrual irregularity in women", "Reduced libido", "Dizziness", "Nausea",
             "Mild rise in creatinine", "Headache"],
  se_serious=["Severe hyperkalaemia causing fatal arrhythmia, particularly in renal impairment or "
              "combined with an ACE inhibitor, ARB or potassium supplement",
              "Acute kidney injury", "Hyponatraemia",
              "Metabolic acidosis in cirrhosis",
              "Severe skin reactions including DRESS and Stevens-Johnson syndrome",
              "Agranulocytosis (rare)", "Hepatotoxicity (rare)"],
  contra=["Hyperkalaemia", "Severe renal impairment (eGFR under 30 mL/min/1.73 m2) or acute kidney "
          "injury",
          "Anuria", "Addison disease",
          "Concurrent eplerenone or another aldosterone antagonist",
          "Pregnancy (relative, because of antiandrogen effects on a male fetus)",
          "Spironolactone hypersensitivity"],
  warn="Hyperkalaemia is the critical risk and it can be fatal. The danger is highest in older "
       "patients, in chronic kidney disease, and when spironolactone is combined with an ACE "
       "inhibitor or ARB, a potassium supplement, trimethoprim or a potassium-based salt "
       "substitute, which are all common in exactly the patients who need it. Potassium and "
       "creatinine must be checked before starting, at one week, at one month, and periodically "
       "thereafter, and after every dose increase or addition of an interacting drug. Patients "
       "must be told to avoid potassium salt substitutes and to pause the drug during illness with "
       "dehydration. Gynaecomastia affects a substantial minority of men, is dose-related, and may "
       "not fully reverse if treatment has been prolonged; eplerenone is an alternative with less "
       "antiandrogen effect. In women using it for acne or hirsutism, effective contraception is "
       "needed because of the risk of feminising a male fetus, and the therapeutic effect takes "
       "months to appear.",
  inter=[("ACE inhibitors, ARBs, aliskiren", "Serious hyperkalaemia; the combination is used deliberately in heart failure but demands close monitoring", "major"),
         ("Potassium supplements and potassium-based salt substitutes", "Dangerous hyperkalaemia; avoid", "major"),
         ("Trimethoprim and co-trimoxazole", "Marked hyperkalaemia, with reported sudden deaths in older patients", "major"),
         ("NSAIDs", "Reduced effect, hyperkalaemia and acute kidney injury", "major"),
         ("Digoxin", "Raised digoxin levels and interference with some digoxin assays", "moderate"),
         ("Lithium", "Reduced clearance with toxicity", "major"),
         ("Heparin and low molecular weight heparin", "Additive hyperkalaemia", "moderate"),
         ("Ciclosporin and tacrolimus", "Additive hyperkalaemia and nephrotoxicity", "major")],
  food="Take with food to improve absorption and reduce nausea. Avoid potassium-based salt "
       "substitutes and very large amounts of high-potassium foods such as coconut water, banana "
       "and tender coconut if potassium is already at the upper limit; ordinary dietary intake is "
       "usually fine but should be discussed.",
  preg="Generally avoided because the antiandrogen effect could affect a male fetus; alternatives "
       "are preferred. If used in cirrhosis or heart failure during pregnancy, it is on specialist "
       "advice.",
  lact="The active metabolite canrenone passes into milk in small amounts and is generally "
       "considered acceptable; alternatives may be preferred.",
  organ="Avoid if eGFR is below 30 mL/min/1.73 m2 and use with great caution between 30 and 60, "
        "with frequent potassium checks. In cirrhosis it is the diuretic of choice for ascites but "
        "needs monitoring for hyperkalaemia and encephalopathy.",
  store="Below 25 to 30 degrees Celsius in a dry place, protected from light.",
  od="Overdose causes drowsiness, confusion, nausea, diarrhoea and, most importantly, severe "
     "hyperkalaemia with cardiac arrhythmia. Treatment includes stopping the drug, potassium "
     "restriction, calcium gluconate for cardiac protection, insulin with dextrose, "
     "potassium-binding resins and dialysis if needed. Any suspected overdose needs urgent "
     "potassium measurement and an ECG.",
  monitor="Serum potassium and creatinine before starting, at 1 week, at 1 month, then every 3 to "
          "6 months and after every dose change or new interacting drug; blood pressure; weight "
          "and ascites in cirrhosis; and enquiry about breast tenderness or swelling in men.",
  counsel=["You must have blood tests for potassium and kidney function; this tablet can raise potassium to dangerous levels",
           "Do not use low-sodium salt substitutes, which are high in potassium",
           "Avoid ibuprofen and similar painkillers; use paracetamol",
           "Pause the tablet and contact your doctor if you have vomiting, diarrhoea or cannot drink normally",
           "Men should report breast swelling or tenderness; the dose can be changed or another drug used",
           "If you are taking it for acne or unwanted hair, allow three to six months and use reliable contraception",
           "Tell any doctor prescribing an antibiotic that you take spironolactone, especially trimethoprim"],
  price="Around Rs 30 to 110 for a strip of 10 (25 mg).",
  pregnancy_category="US FDA former category C")

D("atorvastatin", "Atorvastatin",
  cls="HMG-CoA reductase inhibitor (statin)",
  atc="C10AA05", rx=True, sched="Schedule H",
  alias=["atorva", "lipitor", "storvas", "atocor"],
  brands_in=["Atorva", "Storvas", "Atocor", "Lipvas", "Tonact"],
  brands_gl=["Lipitor", "Atorvastatin"],
  treats=["Primary and secondary prevention of cardiovascular disease", "Hypercholesterolaemia",
          "Mixed dyslipidaemia", "Familial hypercholesterolaemia", "After myocardial infarction or stroke",
          "Diabetes with cardiovascular risk", "Chronic kidney disease with raised cardiovascular risk",
          "After coronary stenting or bypass"],
  uses="Atorvastatin is one of the most prescribed medicines in the world. It lowers LDL "
       "cholesterol by 35 to 55 percent depending on dose and reduces heart attacks, strokes and "
       "cardiovascular death, both in people who already have cardiovascular disease and in those "
       "at high risk. High-intensity atorvastatin at 40 to 80 mg is standard after a myocardial "
       "infarction, stroke or coronary stent. South Asians have a higher cardiovascular risk at a "
       "given cholesterol level, which makes statin treatment particularly relevant in Indian "
       "practice.",
  moa="Competitively inhibits HMG-CoA reductase, the rate-limiting enzyme converting HMG-CoA to "
      "mevalonate in hepatic cholesterol synthesis. Reduced intracellular cholesterol upregulates "
      "LDL receptors on hepatocytes, which clear more LDL from the circulation, so the main "
      "LDL-lowering effect comes from increased clearance rather than reduced synthesis alone. "
      "Statins also have pleiotropic effects independent of lipid lowering, including plaque "
      "stabilisation, improved endothelial function, and reduced inflammation and thrombogenicity, "
      "which is why benefit begins within weeks of a cardiovascular event.",
  adult="Start 10 to 20 mg once daily for primary prevention, or 40 to 80 mg once daily for "
        "high-intensity treatment after a cardiovascular event or in familial "
        "hypercholesterolaemia. It can be taken at any time of day because its half-life is long, "
        "unlike simvastatin, which must be taken at night. Recheck lipids after 6 to 8 weeks.",
  ped="Children 10 years and over with familial hypercholesterolaemia: 10 to 20 mg once daily "
      "under specialist supervision.",
  maxd="80 mg per day.",
  forms=["Tablet 5 mg / 10 mg / 20 mg / 40 mg / 80 mg",
         "Fixed-dose combinations with ezetimibe, aspirin, clopidogrel, amlodipine, fenofibrate"],
  se_common=["Muscle aches (myalgia), the commonest complaint and often not truly caused by the drug "
             "in blinded trials", "Headache", "Nausea", "Constipation or diarrhoea",
             "Mild rise in liver enzymes", "Insomnia", "Raised HbA1c and small increased risk of "
             "new-onset diabetes"],
  se_serious=["Rhabdomyolysis with myoglobinuria and acute kidney injury, which is rare but serious",
              "Myopathy with marked creatine kinase elevation",
              "Immune-mediated necrotising myopathy, which persists after stopping the drug",
              "Hepatotoxicity, rarely severe",
              "New-onset diabetes mellitus, a small absolute risk greatly outweighed by "
              "cardiovascular benefit",
              "Interstitial lung disease (very rare)",
              "Haemorrhagic stroke risk (small, debated)",
              "Severe hypersensitivity and DRESS"],
  contra=["Active liver disease or unexplained persistent transaminase elevation",
          "Pregnancy and breastfeeding", "Statin hypersensitivity",
          "Concurrent strong CYP3A4 inhibitors at high statin doses (dose adjustment required)"],
  warn="Muscle symptoms dominate the conversation about statins and deserve careful handling. True "
       "statin myopathy is uncommon and rhabdomyolysis is rare, while blinded trials show most "
       "muscle aches attributed to statins occur equally on placebo, so the usual approach is to "
       "check creatine kinase, exclude hypothyroidism and vitamin D deficiency, and try a dose "
       "reduction, an alternate-day regimen or a different statin rather than abandoning treatment, "
       "because stopping a statin after a cardiovascular event measurably increases the risk of "
       "another. Severe unexplained muscle pain with dark urine requires immediate assessment for "
       "rhabdomyolysis. Liver enzymes should be checked at baseline; routine repeated monitoring is "
       "no longer considered necessary, but testing is warranted if symptoms develop. Statins are "
       "contraindicated in pregnancy, so women of childbearing age need counselling and the drug "
       "should be stopped before a planned conception. The small increase in new diabetes is real "
       "but far outweighed by the reduction in cardiovascular events. Grapefruit juice in large "
       "quantities and strong CYP3A4 inhibitors raise levels and myopathy risk.",
  inter=[("Clarithromycin and erythromycin", "Markedly raised atorvastatin levels with myopathy risk; suspend the statin or reduce the dose during the antibiotic course", "major"),
         ("Itraconazole, ketoconazole, voriconazole", "Raised statin levels and myopathy risk", "major"),
         ("Gemfibrozil", "Substantially increased rhabdomyolysis risk; avoid the combination", "major"),
         ("Fenofibrate", "Lower risk than gemfibrozil but still additive myopathy risk; the combination is sometimes used with monitoring", "moderate"),
         ("Ciclosporin", "Greatly raised statin levels; limit atorvastatin to 10 mg daily", "major"),
         ("HIV protease inhibitors", "Raised statin levels; dose limits apply", "major"),
         ("Colchicine", "Additive myopathy risk", "major"),
         ("Grapefruit juice in large quantities", "Raised statin levels", "moderate"),
         ("Rifampicin", "Reduces atorvastatin levels; take them simultaneously rather than apart", "moderate"),
         ("Digoxin", "Atorvastatin raises digoxin levels about 20 percent", "moderate"),
         ("Warfarin", "Possible modest INR increase; monitor when starting", "moderate"),
         ("Oral contraceptives", "Raised hormone levels", "minor")],
  food="Can be taken with or without food, at any time of day. Large amounts of grapefruit juice "
       "should be avoided. Diet remains important: reducing saturated fat and increasing fibre adds "
       "to the statin's effect rather than being replaced by it.",
  preg="Contraindicated. Statins should be stopped before a planned pregnancy and as soon as "
       "pregnancy is discovered, since cholesterol is needed for fetal development, although "
       "inadvertent first-trimester exposure has not been clearly associated with harm.",
  lact="Contraindicated during breastfeeding.",
  organ="No dose adjustment for renal impairment, and atorvastatin is the preferred statin in "
        "significant kidney disease because it is not renally excreted. Contraindicated in active "
        "liver disease; use with caution in stable chronic liver disease.",
  store="Below 25 to 30 degrees Celsius in a dry place.",
  od="Overdose has no specific antidote; treatment is supportive with monitoring of liver function "
     "and creatine kinase. Not dialysable.",
  monitor="Lipid profile at baseline and 6 to 8 weeks after starting or changing the dose, then "
          "annually; liver enzymes at baseline; creatine kinase only if muscle symptoms occur; "
          "HbA1c in those at diabetes risk; and an annual review of adherence and cardiovascular "
          "risk.",
  counsel=["This tablet reduces your risk of heart attack and stroke; it is for the long term, not a short course",
           "Muscle aches are common but usually not caused by the tablet; tell your doctor rather than stopping it yourself, as the dose or the statin can be changed",
           "Seek urgent advice for severe unexplained muscle pain or weakness with dark urine",
           "You can take it at any time of day, with or without food",
           "Avoid large amounts of grapefruit juice",
           "Stop it and tell your doctor if you become pregnant or plan to",
           "Diet, exercise and stopping smoking add to the benefit; the tablet does not replace them"],
  price="Around Rs 25 to 120 for a strip of 10 (10 mg or 20 mg).",
  pregnancy_category="US FDA former category X")

D("rosuvastatin", "Rosuvastatin",
  cls="HMG-CoA reductase inhibitor (statin)",
  atc="C10AA07", rx=True, sched="Schedule H",
  alias=["rosuvas", "crestor", "rozavel"],
  brands_in=["Rosuvas", "Rozavel", "Crestor", "Rosulip", "Novastat"],
  brands_gl=["Crestor", "Ezallor"],
  treats=["Hypercholesterolaemia", "Primary and secondary cardiovascular prevention",
          "Familial hypercholesterolaemia", "Mixed dyslipidaemia",
          "Statin-intolerant patients needing an alternative"],
  uses="Rosuvastatin is the most potent statin per milligram and achieves the greatest LDL "
       "reductions, up to about 55 to 60 percent at higher doses. It is used for "
       "hypercholesterolaemia and cardiovascular prevention, including in the JUPITER trial "
       "population with raised C-reactive protein, and is often chosen when a target LDL is not "
       "reached on atorvastatin or when fewer drug interactions are needed, since it is minimally "
       "metabolised by CYP3A4.",
  moa="Competitive inhibition of HMG-CoA reductase reduces hepatic cholesterol synthesis and "
      "upregulates LDL receptors, increasing LDL clearance. Rosuvastatin is hydrophilic and taken "
      "up into hepatocytes largely by the OATP1B1 transporter, with minimal CYP3A4 metabolism, "
      "which gives it a cleaner interaction profile than atorvastatin or simvastatin but makes it "
      "susceptible to interactions with transporter inhibitors such as ciclosporin and some "
      "antiretrovirals.",
  adult="Start 5 to 10 mg once daily; 20 mg for higher-intensity treatment and 40 mg only in "
        "specialist use when targets are not met. A starting dose of 5 mg is recommended in Asian "
        "patients, who achieve about twice the plasma concentration of other populations at the "
        "same dose, which is directly relevant to Indian patients.",
  ped="Children 8 years and over with familial hypercholesterolaemia: 5 to 20 mg once daily under "
      "specialist supervision.",
  maxd="40 mg per day, and 20 mg per day is the usual ceiling in Asian patients.",
  forms=["Tablet 5 mg / 10 mg / 20 mg / 40 mg",
         "Fixed-dose combinations with ezetimibe, aspirin, clopidogrel, fenofibrate"],
  se_common=["Myalgia", "Headache", "Nausea", "Constipation", "Dizziness", "Proteinuria, usually "
             "transient and of tubular origin", "Mild liver enzyme rise"],
  se_serious=["Rhabdomyolysis and acute kidney injury", "Myopathy",
              "Immune-mediated necrotising myopathy", "Hepatotoxicity",
              "New-onset diabetes", "Interstitial lung disease (very rare)",
              "Severe hypersensitivity"],
  contra=["Active liver disease or persistent unexplained transaminase elevation",
          "Pregnancy and breastfeeding", "Severe renal impairment (eGFR under 30) for the 40 mg dose",
          "Concurrent ciclosporin at higher doses",
          "Myopathy", "Statin hypersensitivity"],
  warn="Asian ethnicity matters for this particular statin: plasma concentrations are roughly "
       "double those in Caucasian patients at the same dose, so Indian patients should start at "
       "5 mg and rarely need more than 20 mg, and the 40 mg dose should be used cautiously if at "
       "all. Otherwise the class warnings apply: investigate significant muscle symptoms rather "
       "than reflexively stopping treatment, seek urgent care for severe muscle pain with dark "
       "urine, stop before planned pregnancy, and recognise that the small increase in diabetes "
       "risk is outweighed by cardiovascular benefit. Dose reduction is required in significant "
       "renal impairment, unlike atorvastatin.",
  inter=[("Ciclosporin", "Raises rosuvastatin exposure sevenfold; limit to 5 mg daily or avoid", "major"),
         ("Gemfibrozil", "Substantially increased myopathy risk; limit rosuvastatin to 10 mg or avoid", "major"),
         ("Warfarin", "INR may rise; monitor when starting or changing the dose", "moderate"),
         ("Antacids containing aluminium or magnesium", "Reduce absorption; take at least 2 hours apart", "moderate"),
         ("HIV protease inhibitors", "Raised rosuvastatin levels; dose limits apply", "major"),
         ("Colchicine", "Additive myopathy risk", "major"),
         ("Fenofibrate", "Additive myopathy risk", "moderate"),
         ("Clopidogrel", "Modest increase in rosuvastatin levels", "minor")],
  food="Can be taken with or without food at any time of day. Separate antacids by 2 hours.",
  preg="Contraindicated.", lact="Contraindicated.",
  organ="Reduce the dose in renal impairment: start at 5 mg and do not exceed 20 mg if eGFR is "
        "below 60, and avoid the 40 mg dose below 30 mL/min/1.73 m2. Contraindicated in active "
        "liver disease.",
  store="Below 30 degrees Celsius in a dry place.",
  od="No specific antidote; supportive treatment with monitoring of creatine kinase and liver "
     "function. Not dialysable.",
  monitor="Lipid profile at baseline and 6 to 8 weeks after any change, then annually; liver "
          "enzymes at baseline; creatine kinase if muscle symptoms occur; renal function for dose "
          "selection; HbA1c in those at risk.",
  counsel=["As an Indian patient you need a lower dose than Western dosing charts suggest; 5 to 20 mg is usually enough",
           "Take it at any time of day, with or without food",
           "Tell your doctor about muscle aches rather than stopping the tablet yourself",
           "Seek urgent help for severe muscle pain or weakness with dark urine",
           "Keep antacids at least two hours apart from this tablet",
           "Stop it and tell your doctor if you become pregnant or plan to"],
  price="Around Rs 40 to 160 for a strip of 10 (10 mg).",
  pregnancy_category="US FDA former category X")

D("clopidogrel", "Clopidogrel",
  cls="P2Y12 ADP receptor antagonist (antiplatelet)",
  atc="B01AC04", rx=True, sched="Schedule H",
  alias=["plavix", "clopilet", "deplatt", "clavix"],
  brands_in=["Clopilet", "Deplatt", "Clavix", "Plavix", "Ceruvin"],
  brands_gl=["Plavix", "Iscover"],
  treats=["Acute coronary syndrome", "After coronary stent placement (with aspirin)",
          "Secondary prevention after myocardial infarction", "Ischaemic stroke and TIA",
          "Peripheral arterial disease", "Aspirin intolerance requiring an antiplatelet"],
  uses="Clopidogrel prevents arterial thrombosis and is used after acute coronary syndromes and "
       "coronary stenting, usually combined with aspirin as dual antiplatelet therapy for a defined "
       "period, and then often continued alone. It is also used after ischaemic stroke or transient "
       "ischaemic attack, in peripheral arterial disease, and as the alternative antiplatelet for "
       "patients who cannot take aspirin.",
  moa="Clopidogrel is a prodrug requiring two-step hepatic activation, principally by CYP2C19, to "
      "an active thiol metabolite that irreversibly binds the platelet P2Y12 ADP receptor. This "
      "blocks ADP-mediated amplification of platelet activation and prevents the "
      "glycoprotein IIb/IIIa conformational change needed for fibrinogen cross-linking, so "
      "aggregation is inhibited for the platelet's remaining lifespan of 7 to 10 days. The "
      "dependence on CYP2C19 is clinically important, because loss-of-function alleles, which are "
      "common in South and East Asian populations, produce reduced antiplatelet effect and a "
      "higher risk of stent thrombosis.",
  adult="Acute coronary syndrome: 300 to 600 mg loading dose, then 75 mg once daily. Stroke, "
        "transient ischaemic attack, peripheral arterial disease or maintenance after stenting: "
        "75 mg once daily. Duration of dual therapy with aspirin is individualised, commonly 6 to "
        "12 months after a drug-eluting stent, and must be decided by the cardiologist.",
  ped="Not established; specialist use only.",
  maxd="75 mg per day maintenance after any loading dose.",
  forms=["Tablet 75 mg", "Tablet 150 mg",
         "Fixed-dose combinations with aspirin, atorvastatin, rosuvastatin"],
  se_common=["Bruising and prolonged bleeding from minor cuts", "Nosebleeds", "Dyspepsia",
             "Diarrhoea", "Rash", "Headache", "Abdominal pain"],
  se_serious=["Major bleeding including gastrointestinal and intracranial haemorrhage",
              "Thrombotic thrombocytopenic purpura, which is rare but can occur within the first "
              "two weeks and is a haematological emergency",
              "Neutropenia and aplastic anaemia (rare)",
              "Acquired haemophilia (rare)",
              "Severe hypersensitivity, DRESS and Stevens-Johnson syndrome",
              "Stent thrombosis if stopped prematurely, which carries high mortality"],
  contra=["Active pathological bleeding such as peptic ulcer or intracranial haemorrhage",
          "Severe hepatic impairment", "Clopidogrel hypersensitivity",
          "Planned surgery within 5 to 7 days (relative, and must be balanced against stent "
          "thrombosis risk)"],
  warn="The most dangerous mistake with clopidogrel is stopping it early after coronary stenting, "
       "because premature discontinuation can cause stent thrombosis, which presents as myocardial "
       "infarction and has a high mortality. Patients must be told never to stop it on their own "
       "advice or on the advice of a dentist or another doctor without first checking with the "
       "cardiologist who placed the stent. Bleeding risk is the counterweight and is increased by "
       "aspirin, anticoagulants, NSAIDs and SSRIs, so gastroprotection with a proton pump inhibitor "
       "is often appropriate, preferring pantoprazole or rabeprazole over omeprazole because strong "
       "CYP2C19 inhibition reduces clopidogrel activation. CYP2C19 loss-of-function alleles are "
       "common in Indian and East Asian patients and can cause clopidogrel non-response; where it "
       "matters, genotyping or a switch to ticagrelor or prasugrel is considered. Thrombotic "
       "thrombocytopenic purpura, presenting with fever, confusion, purpura, anaemia and renal "
       "impairment in the first weeks, is rare but demands immediate attention.",
  inter=[("Omeprazole and esomeprazole", "Strong CYP2C19 inhibition reduces conversion to the active metabolite and may reduce antiplatelet efficacy; prefer pantoprazole or rabeprazole", "major"),
         ("Aspirin", "Dual antiplatelet therapy is frequently intentional but roughly doubles major bleeding risk", "major"),
         ("Warfarin and direct oral anticoagulants", "Substantially increased bleeding risk; triple therapy is kept as short as possible", "major"),
         ("NSAIDs", "Increased gastrointestinal bleeding", "major"),
         ("SSRIs and SNRIs", "Additive platelet inhibition and bleeding risk", "moderate"),
         ("Fluconazole, fluoxetine, fluvoxamine (CYP2C19 inhibitors)", "Reduced clopidogrel activation", "moderate"),
         ("Repaglinide", "Clopidogrel markedly raises repaglinide levels with hypoglycaemia risk", "major"),
         ("Rifampicin", "Increases clopidogrel activation and bleeding risk", "moderate")],
  food="Can be taken with or without food. Avoid excessive alcohol because of gastric bleeding "
       "risk.",
  preg="Limited data; used only when clearly necessary, generally continued if a recent stent "
       "makes stopping dangerous, with specialist input on delivery planning.",
  lact="Limited data; generally avoided or the infant monitored, with specialist advice.",
  organ="No specific dose adjustment for renal impairment, though efficacy may be reduced in "
        "severe disease. Use with caution and avoid in severe hepatic impairment.",
  store="Below 25 to 30 degrees Celsius in a dry place.",
  od="Overdose prolongs bleeding time and increases bleeding risk. There is no specific antidote; "
     "platelet transfusion may be needed for serious bleeding. Treatment is otherwise supportive.",
  monitor="Full blood count if bleeding or bruising occurs, haemoglobin periodically, and review of "
          "bleeding risk and of the planned duration of dual antiplatelet therapy at each visit. "
          "No routine platelet function testing in most settings.",
  counsel=["Never stop this tablet on your own, especially if you have had a stent; stopping early can cause a heart attack",
           "Tell every dentist and surgeon that you take it before any procedure, and let them contact your cardiologist",
           "You will bruise more easily and cuts will bleed longer; apply firm pressure",
           "Report black or tarry stools, coffee-ground vomit, severe headache or any unusual bleeding immediately",
           "Avoid ibuprofen and similar painkillers; use paracetamol",
           "If you need a stomach-protecting tablet, ask for pantoprazole or rabeprazole rather than omeprazole"],
  price="Around Rs 40 to 130 for a strip of 10 (75 mg).",
  pregnancy_category="US FDA former category B")

D("warfarin", "Warfarin",
  cls="Vitamin K antagonist oral anticoagulant",
  atc="B01AA03", rx=True, sched="Schedule H",
  alias=["coumadin", "warf", "uniwarfin"],
  brands_in=["Warf", "Uniwarfin", "Sofarin", "Warfarin Sodium IP"],
  brands_gl=["Coumadin", "Jantoven", "Marevan"],
  treats=["Mechanical heart valve", "Atrial fibrillation with valvular disease",
          "Deep vein thrombosis and pulmonary embolism", "Rheumatic heart disease with atrial fibrillation",
          "Antiphospholipid syndrome", "Left ventricular thrombus",
          "Thrombophilia requiring long-term anticoagulation"],
  uses="Warfarin remains essential for conditions where direct oral anticoagulants are not "
       "suitable, most importantly mechanical heart valves and antiphospholipid syndrome, and is "
       "very widely used in India for rheumatic heart disease with atrial fibrillation, a far more "
       "common indication there than in Western practice. It also treats and prevents venous "
       "thromboembolism. It requires regular INR monitoring and careful dietary and drug "
       "interaction awareness, but it is inexpensive and reversible.",
  moa="Inhibits vitamin K epoxide reductase, preventing regeneration of reduced vitamin K, which "
      "is the cofactor needed for gamma-carboxylation of clotting factors II, VII, IX and X and of "
      "the natural anticoagulants protein C and S. Without carboxylation these factors cannot bind "
      "calcium and phospholipid surfaces and are functionally inactive. Because existing "
      "circulating factors must first be cleared, the full anticoagulant effect takes 3 to 5 days, "
      "and because protein C has a shorter half-life than factor II there is a transient "
      "procoagulant state at initiation, which is why bridging with heparin is used in acute "
      "thrombosis and why warfarin-induced skin necrosis can occur.",
  adult="Start 5 mg once daily (2.5 mg in the elderly, low body weight, liver disease, heart "
        "failure or on interacting drugs), adjusted according to INR. Target INR is usually 2 to 3 "
        "for atrial fibrillation and venous thromboembolism, and 2.5 to 3.5 for a mechanical "
        "mitral valve. Take at the same time each day, conventionally in the evening so that dose "
        "changes can follow a same-day INR result.",
  ped="0.2 mg/kg loading then adjusted to INR, under specialist supervision.",
  maxd="No fixed maximum; the dose is whatever achieves the target INR, and ranges widely from "
       "about 1 mg to 15 mg daily between individuals.",
  forms=["Tablet 1 mg / 2 mg / 3 mg / 5 mg", "Injection"],
  se_common=["Bruising", "Nosebleeds and bleeding gums", "Prolonged bleeding from cuts",
             "Heavier menstrual bleeding", "Hair thinning with long-term use"],
  se_serious=["Major haemorrhage: intracranial, gastrointestinal, retroperitoneal, which can be fatal",
              "Warfarin-induced skin necrosis, typically of fatty tissue in the first days of "
              "treatment, associated with protein C deficiency",
              "Purple toe syndrome from cholesterol microembolisation",
              "Calciphylaxis", "Osteoporosis with very long-term use",
              "Fetal warfarin syndrome with nasal hypoplasia, stippled epiphyses and central "
              "nervous system abnormalities",
              "Hepatitis"],
  contra=["Pregnancy, particularly the first trimester and near term (with the exception of some "
          "mechanical valve cases managed by specialists)",
          "Active major bleeding", "Severe uncontrolled hypertension",
          "Recent or planned neurosurgery or ophthalmic surgery",
          "Severe hepatic impairment with coagulopathy",
          "Inability to attend for INR monitoring",
          "Bacterial endocarditis", "Warfarin hypersensitivity"],
  warn="Warfarin has a narrow therapeutic index and interacts with an enormous number of drugs, "
       "foods and illnesses, so every new medicine, including over-the-counter and traditional "
       "remedies, requires an INR check about 3 to 5 days later. The key dietary principle is "
       "consistency rather than avoidance: patients should eat a steady amount of vitamin K rich "
       "green vegetables such as spinach, methi, coriander, cabbage and broccoli rather than "
       "avoiding them, because large swings in intake destabilise the INR. Alcohol binges and "
       "acute illness also destabilise control. Patients should carry an anticoagulant alert card, "
       "know their target INR, and be told that unexplained severe headache, vomiting blood, black "
       "stools, blood in urine, or a fall with head injury requires immediate medical attention "
       "regardless of how well they feel. Antibiotics, azole antifungals, amiodarone and NSAIDs are "
       "the interactions encountered most often in practice. A patient on warfarin must never "
       "double a missed dose. Warfarin is teratogenic, so women of childbearing age need "
       "contraception counselling and prompt specialist review if pregnancy is planned or occurs.",
  boxed="Warfarin can cause major or fatal bleeding. Perform regular INR monitoring in all treated "
        "patients. Drugs, dietary changes and other factors affect INR levels. Instruct patients "
        "about prevention measures to minimise bleeding risk and to report signs and symptoms of "
        "bleeding.",
  inter=[("Antibiotics: co-trimoxazole, metronidazole, ciprofloxacin, macrolides, fluconazole", "Markedly increase INR and bleeding risk; check INR within a few days of starting any antibiotic", "major"),
         ("Amiodarone", "Raises INR substantially and for weeks because of its long half-life; the warfarin dose usually needs reducing by a third to a half", "major"),
         ("NSAIDs and aspirin", "Greatly increased gastrointestinal and overall bleeding risk", "major"),
         ("Rifampicin, carbamazepine, phenytoin, St John's wort", "Enzyme induction markedly reduces warfarin effect and risks thrombosis", "major"),
         ("Vitamin K rich foods: spinach, methi, coriander, cabbage, broccoli, green tea", "Reduce warfarin effect; keep intake consistent rather than avoiding them", "moderate"),
         ("Alcohol", "Binge drinking raises INR; chronic heavy use lowers it", "major"),
         ("Paracetamol in regular high doses", "Can raise INR with sustained use above 2 g daily", "moderate"),
         ("Tramadol", "May raise INR", "moderate"),
         ("Levothyroxine", "Increases warfarin effect as thyroid status changes clotting factor turnover", "moderate"),
         ("Statins and fibrates", "May raise INR", "moderate"),
         ("Ayurvedic and herbal products including ginkgo, garlic supplements, ginseng, turmeric in large doses", "Unpredictable effects on INR and bleeding; always disclose them", "major")],
  food="Keep vitamin K intake consistent day to day rather than avoiding green vegetables "
       "altogether. Avoid binge drinking. Avoid cranberry juice in large amounts. Disclose all "
       "herbal, Ayurvedic and supplement use, because many affect the INR.",
  preg="Contraindicated in pregnancy because of embryopathy and fetal haemorrhage, except in "
       "specific mechanical valve situations managed by specialists. Low molecular weight heparin "
       "is used instead. Women should plan pregnancy with their cardiologist in advance.",
  lact="Compatible with breastfeeding; warfarin does not pass into milk in meaningful amounts.",
  organ="Use with caution in renal impairment, where bleeding risk is higher. Reduce the dose and "
        "monitor closely in hepatic impairment, where clotting factor synthesis is already "
        "impaired; avoid in severe disease with coagulopathy.",
  store="Below 25 degrees Celsius, protected from light in the original container.",
  od="Overdose causes a raised INR with bleeding. Management depends on the INR and whether "
     "bleeding is present: withholding doses for a mildly raised INR, oral vitamin K for higher "
     "INRs without bleeding, and intravenous vitamin K with prothrombin complex concentrate or "
     "fresh frozen plasma for major bleeding. Any significant bleed or a very high INR requires "
     "emergency assessment.",
  monitor="INR is the central monitoring test: every few days at initiation, then weekly, then "
          "every 2 to 4 weeks once stable, and 3 to 5 days after any new drug, dose change or "
          "significant illness. Also full blood count, renal and liver function periodically, and "
          "ongoing assessment of bleeding and thrombotic risk. Time in therapeutic range is the "
          "best measure of control quality.",
  counsel=["Take it at the same time every evening and never double a missed dose; ask your clinic what to do if you miss one",
           "Attend every INR blood test; the dose depends entirely on the result",
           "Eat a consistent amount of green vegetables rather than avoiding them",
           "Tell every doctor, dentist and pharmacist that you take warfarin before any new medicine or procedure",
           "Have an INR check about three to five days after starting any antibiotic",
           "Get emergency help for a severe headache, vomiting blood, black stools, blood in urine, or any head injury",
           "Avoid ibuprofen and similar painkillers; paracetamol in normal doses is safer",
           "Tell your doctor about all herbal and Ayurvedic products",
           "Carry your anticoagulant card and know your target INR",
           "Discuss pregnancy plans with your cardiologist well in advance"],
  price="Around Rs 20 to 70 for a strip of 10 to 30 tablets, making it much cheaper than direct "
        "oral anticoagulants.",
  pregnancy_category="US FDA former category X (category D for mechanical valve indications)")

D("apixaban", "Apixaban",
  cls="Direct oral anticoagulant (factor Xa inhibitor)",
  atc="B01AF02", rx=True, sched="Schedule H",
  alias=["eliquis", "apixa", "doac"],
  brands_in=["Eliquis", "Apixaban", "Apixarich", "Apiclot"],
  brands_gl=["Eliquis"],
  treats=["Non-valvular atrial fibrillation stroke prevention", "Deep vein thrombosis treatment",
          "Pulmonary embolism treatment", "Prevention of recurrent venous thromboembolism",
          "Thromboprophylaxis after hip or knee replacement"],
  uses="Apixaban is a direct oral anticoagulant for stroke prevention in non-valvular atrial "
       "fibrillation and for treating and preventing venous thromboembolism. Compared with "
       "warfarin it needs no INR monitoring, has far fewer food and drug interactions, and causes "
       "less intracranial bleeding, with the ARISTOTLE trial showing reduced stroke, bleeding and "
       "mortality. It does not replace warfarin for mechanical heart valves or antiphospholipid "
       "syndrome, where it is inferior or contraindicated.",
  moa="Directly, selectively and reversibly inhibits activated factor X, both free in plasma and "
      "bound within the prothrombinase complex, and also clot-associated factor Xa. Inhibiting "
      "factor Xa blocks the conversion of prothrombin to thrombin, reducing thrombin generation and "
      "thrombus formation without directly affecting existing thrombin or requiring antithrombin "
      "as a cofactor. Its predictable pharmacokinetics are what allow fixed dosing without routine "
      "monitoring.",
  adult="Atrial fibrillation: 5 mg twice daily, reduced to 2.5 mg twice daily if two or more of "
        "the following apply: age 80 or over, body weight 60 kg or less, serum creatinine 1.5 mg/dL "
        "or more. Venous thromboembolism treatment: 10 mg twice daily for 7 days, then 5 mg twice "
        "daily. Extended prevention after at least 6 months: 2.5 mg twice daily. Take at "
        "approximately 12-hour intervals, with or without food.",
  ped="Not established except in specialist paediatric practice.",
  maxd="10 mg twice daily during the initial phase of venous thromboembolism treatment.",
  forms=["Tablet 2.5 mg / 5 mg"],
  se_common=["Bruising", "Nosebleeds", "Heavier menstrual bleeding", "Haematuria",
             "Gum bleeding", "Nausea", "Anaemia"],
  se_serious=["Major bleeding including gastrointestinal and intracranial haemorrhage",
              "Spinal or epidural haematoma with neuraxial anaesthesia or lumbar puncture",
              "Increased risk of thrombotic events if discontinued prematurely without substituting "
              "another anticoagulant",
              "Severe hypersensitivity", "Hepatotoxicity (rare)"],
  contra=["Active clinically significant bleeding",
          "Mechanical prosthetic heart valve",
          "Antiphospholipid syndrome, especially triple-positive",
          "Severe hepatic impairment or coagulopathy (Child-Pugh C)",
          "Pregnancy and breastfeeding",
          "Concurrent strong dual CYP3A4 and P-glycoprotein inhibitors or inducers",
          "Lesions at high risk of bleeding, such as a recent intracranial bleed or active peptic ulcer",
          "Apixaban hypersensitivity"],
  warn="The convenience of apixaban can lead to a false sense of security: it is a potent "
       "anticoagulant with real bleeding risk and a short half-life, so missed doses meaningfully "
       "increase thrombotic risk and adherence matters more than with warfarin, where a missed dose "
       "is partly buffered by the long duration of action. It must not be used for mechanical heart "
       "valves, where it increases thrombosis and bleeding, nor in antiphospholipid syndrome, where "
       "it was inferior to warfarin. Renal function must be checked at baseline and at least "
       "annually, since dosing depends on it and declining renal function increases exposure. "
       "Patients need clear instructions on perioperative interruption, typically stopping 24 to "
       "48 hours before a procedure depending on bleeding risk and renal function, and on the "
       "existence of a specific reversal agent, andexanet alfa, which is available in some centres. "
       "Timing is crucial with neuraxial anaesthesia because of the risk of spinal haematoma. "
       "Cost is a practical barrier in India compared with warfarin, though generics have narrowed "
       "the gap.",
  boxed="Premature discontinuation increases the risk of thrombotic events. Epidural or spinal "
        "haematomas may occur in patients treated with apixaban who are receiving neuraxial "
        "anaesthesia or undergoing spinal puncture, and can result in long-term or permanent "
        "paralysis.",
  inter=[("Strong dual CYP3A4 and P-glycoprotein inhibitors: ketoconazole, itraconazole, ritonavir, clarithromycin", "Markedly raise apixaban levels and bleeding risk; avoid or halve the dose", "major"),
         ("Strong inducers: rifampicin, carbamazepine, phenytoin, St John's wort", "Substantially reduce apixaban levels with risk of thrombosis; avoid the combination", "major"),
         ("Aspirin, clopidogrel and other antiplatelets", "Additive bleeding risk; combination therapy is kept as short as clinically possible", "major"),
         ("NSAIDs", "Increased gastrointestinal bleeding", "major"),
         ("Other anticoagulants including heparin and warfarin", "Do not combine except during a carefully managed switch", "major"),
         ("SSRIs and SNRIs", "Additive bleeding risk", "moderate")],
  food="Can be taken with or without food, which is an advantage over rivaroxaban. No dietary "
       "vitamin K restriction is needed. Avoid excessive alcohol.",
  preg="Not recommended; low molecular weight heparin is used in pregnancy.",
  lact="Not recommended.",
  organ="Dose reduction criteria apply as above. Avoid if creatinine clearance is below 15 mL/min "
        "or on dialysis, where data are limited and practice varies. Avoid in severe hepatic "
        "impairment (Child-Pugh C) and use with caution in moderate impairment.",
  store="Below 30 degrees Celsius in a dry place.",
  od="Overdose increases bleeding risk. Activated charcoal reduces absorption if given within a "
     "few hours. Andexanet alfa is a specific reversal agent where available; otherwise "
     "prothrombin complex concentrate and supportive measures are used. Not dialysable because of "
     "high protein binding.",
  monitor="Renal function at baseline and at least annually, more often if it is borderline or "
          "declining; full blood count and haemoglobin periodically; adherence at every visit; and "
          "reassessment of bleeding and thrombotic risk. Routine coagulation monitoring is not "
          "required and the INR is not useful.",
  counsel=["Take it twice a day, about 12 hours apart, and do not miss doses; it wears off quickly and missing doses raises your stroke risk",
           "Do not stop it without medical advice, even for a dental or surgical procedure; ask the doctor who prescribed it how to pause it safely",
           "Report black stools, vomiting blood, blood in urine, severe headache or any unusual bleeding immediately",
           "Tell every doctor, dentist and pharmacist that you take an anticoagulant",
           "You do not need INR tests or dietary vitamin K restrictions, but you do need an annual kidney blood test",
           "Avoid ibuprofen and similar painkillers; use paracetamol",
           "Carry an anticoagulant alert card"],
  price="Around Rs 300 to 900 for a strip of 10 (5 mg); Indian generics have reduced costs "
        "considerably.",
  pregnancy_category="US FDA former category B")

D("nitroglycerin", "Glyceryl trinitrate (Nitroglycerin)",
  cls="Organic nitrate vasodilator",
  atc="C01DA02", rx=True, sched="Schedule H",
  alias=["gtn", "nitroglycerine", "sorbitrate alt", "nitrocontin", "angised"],
  brands_in=["Angised", "Nitrocontin", "Nitrogard", "Myovin", "Nitroject"],
  brands_gl=["Nitrostat", "Nitrolingual", "Nitro-Dur", "Transderm-Nitro"],
  treats=["Acute angina attack", "Prophylaxis before exertion in angina", "Acute coronary syndrome",
          "Acute pulmonary oedema", "Hypertensive emergency (intravenous)",
          "Anal fissure (topical)", "Heart failure with congestion"],
  uses="Sublingual glyceryl trinitrate relieves an acute angina attack within one to three minutes "
       "and can be taken prophylactically before activity known to provoke angina. Intravenous "
       "nitroglycerin is used in acute coronary syndrome, acute pulmonary oedema and hypertensive "
       "emergencies. Long-acting oral and transdermal forms prevent angina but require a "
       "nitrate-free interval to avoid tolerance. Topical nitrate is also used to heal chronic anal "
       "fissure.",
  moa="Glyceryl trinitrate is denitrated in vascular smooth muscle to release nitric oxide, which "
      "activates soluble guanylate cyclase and raises cyclic GMP, causing myosin light chain "
      "dephosphorylation and smooth muscle relaxation. The effect is predominantly venous at low "
      "doses, reducing venous return, ventricular filling pressure and therefore myocardial wall "
      "tension and oxygen demand, which is the main antianginal mechanism. At higher doses it also "
      "dilates arteries, reducing afterload, and it dilates epicardial coronary arteries and "
      "collaterals, relieving spasm. Continuous exposure depletes the sulfhydryl groups needed for "
      "bioactivation and causes tolerance, which is why a daily nitrate-free period is necessary.",
  adult="Acute attack: one sublingual tablet (0.5 mg) or one to two metered spray doses (0.4 mg "
        "each) under the tongue while sitting down; repeat after 5 minutes if pain persists, up to "
        "three doses in 15 minutes, and call emergency services if the pain continues after that. "
        "Sustained-release oral: 2.6 to 6.4 mg two or three times daily with a nitrate-free "
        "interval overnight. Transdermal patch: 5 to 15 mg applied for 12 to 14 hours daily and "
        "removed for 10 to 12 hours to prevent tolerance. Intravenous: 5 to 200 micrograms/minute "
        "titrated to blood pressure and symptoms.",
  ped="Not routinely used; specialist settings only.",
  maxd="Three sublingual doses within 15 minutes for an acute attack; beyond that, emergency "
       "assessment is needed.",
  forms=["Sublingual tablet 0.5 mg", "Sublingual or buccal spray 0.4 mg per dose",
         "Sustained-release tablet 2.6 mg / 6.4 mg", "Transdermal patch 5 mg / 10 mg",
         "Ointment 2 percent", "Rectal ointment 0.2 to 0.4 percent", "Injection 5 mg/mL"],
  se_common=["Throbbing headache, which is very common and reflects cerebral vasodilatation",
             "Flushing", "Dizziness and postural hypotension", "Palpitations",
             "Nausea", "Burning or tingling under the tongue", "Local irritation with patches"],
  se_serious=["Severe hypotension with reflex tachycardia, which can worsen myocardial ischaemia",
              "Life-threatening hypotension and cardiovascular collapse with phosphodiesterase-5 "
              "inhibitors such as sildenafil",
              "Syncope", "Methaemoglobinaemia with very high doses",
              "Paradoxical bradycardia and hypotension", "Tolerance with continuous exposure",
              "Rebound angina on abrupt withdrawal of long-acting forms"],
  contra=["Concurrent or recent use of a phosphodiesterase-5 inhibitor: sildenafil or vardenafil "
          "within 24 hours, tadalafil within 48 hours",
          "Concurrent riociguat",
          "Severe hypotension or hypovolaemia",
          "Hypertrophic obstructive cardiomyopathy and severe aortic or mitral stenosis",
          "Right ventricular myocardial infarction (relative)",
          "Raised intracranial pressure or recent head trauma",
          "Constrictive pericarditis and cardiac tamponade",
          "Closed-angle glaucoma (relative)", "Nitrate hypersensitivity"],
  warn="The interaction with phosphodiesterase-5 inhibitors is potentially fatal and must be "
       "asked about directly: a man taking sildenafil, tadalafil or vardenafil for erectile "
       "dysfunction who then takes nitroglycerin for chest pain can suffer catastrophic "
       "hypotension, so patients must be told the two must never be combined and must disclose "
       "such use to emergency staff. Patients should be taught how to use sublingual tablets or "
       "spray correctly: sit down first because of the risk of fainting, place it under the tongue "
       "and do not swallow it, and take no more than three doses in 15 minutes before seeking "
       "emergency help, because unrelieved pain may signal myocardial infarction. Headache is "
       "almost universal at first and usually settles over a week or two; paracetamol helps and it "
       "is not a reason to abandon treatment. Sublingual tablets lose potency once the bottle is "
       "opened and must be replaced every few months and kept in their original glass container, "
       "not in a pill organiser; a tablet that does not tingle or cause a headache may have lost "
       "potency. Long-acting nitrates require a daily nitrate-free interval, or tolerance develops "
       "and they stop working.",
  inter=[("Sildenafil, tadalafil, vardenafil", "Profound and potentially fatal hypotension; absolutely contraindicated together", "contraindicated"),
         ("Riociguat", "Severe hypotension; contraindicated", "contraindicated"),
         ("Antihypertensives, alpha blockers, calcium channel blockers", "Additive hypotension", "major"),
         ("Alcohol", "Additive hypotension and dizziness", "major"),
         ("Heparin", "Intravenous nitroglycerin may reduce the anticoagulant effect of heparin", "moderate"),
         ("Tricyclic antidepressants and antipsychotics", "Additive postural hypotension", "moderate"),
         ("Ergot alkaloids", "Antagonism of the antianginal effect", "moderate")],
  food="Sublingual tablets and sprays are used independently of meals. Alcohol should be avoided or "
       "limited because it adds to hypotension and dizziness.",
  preg="Used when clinically necessary; also used intravenously as a tocolytic and in hypertensive "
       "emergencies in pregnancy under specialist care.",
  lact="Limited data; short-term use when needed is generally considered acceptable.",
  organ="No specific adjustment needed in renal or hepatic impairment, but use lower doses and "
        "monitor blood pressure.",
  store="Sublingual tablets must be kept in their original tightly closed amber glass bottle, "
        "below 25 degrees Celsius, away from heat and moisture, with the cotton wool removed after "
        "first opening, and discarded within about 8 weeks to 6 months of opening as per the label "
        "because the drug is volatile and loses potency. Do not transfer them to a plastic pill box. "
        "Store sprays below 25 degrees Celsius away from flames, as the propellant is flammable.",
  od="Overdose causes severe throbbing headache, flushing, profound hypotension, reflex "
     "tachycardia, syncope and methaemoglobinaemia. Treatment is to lie the patient flat with legs "
     "raised, give intravenous fluids, and use vasopressors if needed; methylene blue is used for "
     "significant methaemoglobinaemia. Adrenaline is ineffective and not recommended.",
  monitor="Blood pressure and heart rate, frequency of angina attacks and sublingual use (an "
          "increase signals deteriorating disease needing urgent review), headache tolerance, and "
          "adherence to the nitrate-free interval with long-acting forms.",
  counsel=["Sit down before you take it, as it can make you faint",
           "Put the tablet or spray under your tongue; do not swallow the tablet",
           "If the pain is not gone after three doses over 15 minutes, call emergency services; it may be a heart attack",
           "Never take it with Viagra, Cialis or any similar erectile dysfunction medicine; the combination can be fatal",
           "A throbbing headache is expected at first and usually settles; paracetamol helps",
           "Keep tablets in their original glass bottle, not a pill box, and replace them as the label advises",
           "Tell your doctor if you are needing it much more often than before",
           "With patches, take them off for 10 to 12 hours each day or they stop working"],
  price="Sublingual tablets around Rs 30 to 80 per bottle; spray about Rs 250 to 450.",
  pregnancy_category="US FDA former category C")

D("digoxin", "Digoxin",
  cls="Cardiac glycoside",
  atc="C01AA05", rx=True, sched="Schedule H",
  alias=["lanoxin", "dixin", "digitalis"],
  brands_in=["Lanoxin", "Dixin", "Digoxin IP", "Cardioxin"],
  brands_gl=["Lanoxin", "Digitek", "Digox"],
  treats=["Atrial fibrillation rate control", "Atrial flutter",
          "Heart failure with reduced ejection fraction as add-on therapy",
          "Supraventricular tachycardia", "Fetal tachyarrhythmia (specialist use)"],
  uses="Digoxin is used mainly to control ventricular rate in atrial fibrillation, particularly in "
       "sedentary or elderly patients and those with coexisting heart failure where beta blockers "
       "are poorly tolerated, and as add-on therapy in heart failure with reduced ejection fraction "
       "to reduce hospital admissions, though it does not reduce mortality. It remains widely used "
       "in India, where rheumatic heart disease with atrial fibrillation is common, and it is "
       "inexpensive.",
  moa="Inhibits the sarcolemmal sodium-potassium ATPase in cardiac myocytes, raising intracellular "
      "sodium, which reduces the driving force for the sodium-calcium exchanger and so raises "
      "intracellular calcium. More calcium available to the contractile apparatus increases "
      "contractility, which is the positive inotropic effect. Separately and more importantly in "
      "practice, digoxin enhances vagal tone and slows conduction through the atrioventricular "
      "node, which is how it reduces ventricular rate in atrial fibrillation. Because the vagal "
      "effect is blunted by sympathetic activation, digoxin controls the rate at rest better than "
      "during exertion. Competition with potassium at the same ATPase binding site explains why "
      "hypokalaemia worsens toxicity and hyperkalaemia accompanies severe poisoning.",
  adult="Maintenance: 62.5 to 250 micrograms once daily, commonly 125 micrograms, adjusted by "
        "renal function, age, body weight and serum level. Loading when rapid control is needed: "
        "500 micrograms then 250 micrograms at 6-hourly intervals to a total of 0.75 to 1.5 mg, "
        "with ECG monitoring. Target serum concentration is 0.5 to 0.9 nanograms/mL in heart "
        "failure, lower than historically used, since higher levels increase mortality without "
        "added benefit.",
  ped="Loading and maintenance doses are weight and age dependent and must be calculated by a "
      "paediatric specialist, with careful attention to the microgram dosing, because digoxin "
      "dosing errors in children are a well-recognised source of serious harm.",
  maxd="Guided by serum level and clinical response rather than a fixed ceiling; usually not above "
       "250 micrograms daily for maintenance.",
  forms=["Tablet 62.5 micrograms / 125 micrograms / 250 micrograms",
         "Paediatric elixir 50 micrograms/mL", "Injection 250 micrograms/mL"],
  se_common=["Nausea and vomiting", "Loss of appetite", "Diarrhoea", "Headache", "Dizziness",
             "Fatigue", "Bradycardia"],
  se_serious=["Digoxin toxicity, which can present with any arrhythmia, classically ventricular "
              "ectopy, bidirectional ventricular tachycardia, atrial tachycardia with block or "
              "complete heart block",
              "Life-threatening ventricular arrhythmia and cardiac arrest",
              "Visual disturbance with yellow-green halos and blurred vision (xanthopsia)",
              "Confusion, delirium and psychosis, especially in the elderly",
              "Severe bradycardia and sinoatrial or atrioventricular block",
              "Hyperkalaemia in acute severe poisoning",
              "Gynaecomastia with long-term use", "Thrombocytopenia"],
  contra=["Ventricular tachycardia or fibrillation",
          "Second or third degree atrioventricular block without a pacemaker",
          "Hypertrophic obstructive cardiomyopathy with outflow obstruction",
          "Wolff-Parkinson-White syndrome with atrial fibrillation, where digoxin can accelerate "
          "conduction down the accessory pathway and precipitate ventricular fibrillation",
          "Digoxin toxicity", "Sick sinus syndrome without a pacemaker",
          "Constrictive pericarditis", "Known hypersensitivity"],
  warn="Digoxin has one of the narrowest therapeutic indices in common use and the gap between an "
       "effective and a toxic level is small, so toxicity is frequent and often insidious. The "
       "earliest features are gastrointestinal and non-specific, with nausea, vomiting and anorexia "
       "often attributed to another cause, followed by visual disturbance, confusion and "
       "arrhythmia. Toxicity is precipitated by renal impairment, which is the commonest cause, by "
       "hypokalaemia and hypomagnesaemia from diuretics, by hypercalcaemia and hypothyroidism, by "
       "advanced age and low body weight, and by a long list of interacting drugs including "
       "amiodarone, verapamil, clarithromycin and spironolactone, many of which require the digoxin "
       "dose to be halved. Serum digoxin must be measured at least 6 hours after the last dose, "
       "and a trough level taken too early gives a falsely high reading that leads to inappropriate "
       "dose reduction. In atrial fibrillation with a pre-excitation syndrome, digoxin is dangerous "
       "and contraindicated. Dose must be reduced as renal function declines, and any new or "
       "worsening confusion, nausea or visual change in an older patient on digoxin should prompt "
       "a level and an electrolyte check.",
  inter=[("Amiodarone", "Raises digoxin levels substantially; halve the digoxin dose and monitor levels", "major"),
         ("Verapamil and diltiazem", "Raise digoxin levels and add atrioventricular blockade", "major"),
         ("Clarithromycin, erythromycin, azithromycin", "Raise digoxin levels markedly, partly through altered gut flora and P-glycoprotein inhibition", "major"),
         ("Diuretics causing hypokalaemia and hypomagnesaemia", "Greatly increase digoxin toxicity at any given level", "major"),
         ("Spironolactone", "Raises digoxin levels and interferes with some immunoassays", "major"),
         ("Quinidine, propafenone, dronedarone", "Raise digoxin levels", "major"),
         ("Beta blockers", "Additive bradycardia and atrioventricular block", "moderate"),
         ("Calcium salts intravenously", "Can precipitate fatal arrhythmia in digoxin toxicity", "major"),
         ("Ciclosporin, itraconazole, ritonavir", "Raise digoxin levels via P-glycoprotein inhibition", "major"),
         ("Antacids, kaolin, sucralfate, metoclopramide", "Reduce digoxin absorption; separate doses", "moderate"),
         ("St John's wort and rifampicin", "Reduce digoxin levels and effect", "moderate"),
         ("Levothyroxine", "Thyroid status alters digoxin requirement", "moderate")],
  food="Can be taken with or without food, though a high-fibre meal reduces absorption slightly, "
       "so take it consistently. Avoid taking it at the same time as antacids or kaolin. Potassium "
       "intake matters: low potassium predisposes to toxicity.",
  preg="Used in pregnancy when needed for maternal arrhythmia or heart failure and also to treat "
       "fetal tachyarrhythmia. Requirements may change and levels need monitoring.",
  lact="Compatible with breastfeeding; amounts in milk are small.",
  organ="Renal impairment is the critical determinant of dosing, since digoxin is renally "
        "excreted: the dose must be substantially reduced and levels monitored, and in end-stage "
        "renal disease doses as low as 62.5 micrograms on alternate days may suffice. Digoxin is "
        "not removed by dialysis. No specific hepatic adjustment.",
  store="Below 25 degrees Celsius in a dry place, protected from light. Keep the paediatric elixir "
        "capped and measure it with the supplied syringe, because microgram dosing errors in "
        "children can be fatal.",
  od="Digoxin poisoning is an emergency. Features include vomiting, confusion, visual disturbance, "
     "bradyarrhythmias or ventricular arrhythmias, and hyperkalaemia in acute poisoning, which is "
     "a marker of severity. Management includes activated charcoal if early, correction of "
     "hypokalaemia in chronic toxicity, atropine for bradycardia, and digoxin-specific antibody "
     "fragments (DigiFab) as the definitive antidote for life-threatening arrhythmia, "
     "haemodynamic instability or severe hyperkalaemia. Intravenous calcium must be avoided, and "
     "dialysis is ineffective.",
  monitor="Serum digoxin level at least 6 hours after a dose when toxicity is suspected, after "
          "dose changes, or when an interacting drug is added; renal function and electrolytes "
          "including potassium, magnesium and calcium regularly; heart rate and rhythm; and "
          "specific enquiry about nausea, visual change and confusion at every review.",
  counsel=["Take it once a day at the same time and never take a double dose if you miss one",
           "Tell your doctor straight away about nausea, vomiting, loss of appetite, confusion, or seeing yellow-green halos around lights; these can be signs the level is too high",
           "You need regular blood tests for kidney function, potassium and sometimes the digoxin level",
           "Check your pulse; report a rate below 60 or any new palpitations",
           "Tell every doctor you take digoxin before starting a new medicine, especially antibiotics and heart tablets",
           "Keep taking your potassium-related advice; low potassium makes this medicine dangerous",
           "Take the blood test at least six hours after your dose, not just before it"],
  price="Around Rs 15 to 50 for a strip of 10 (0.25 mg).",
  pregnancy_category="US FDA former category C")
