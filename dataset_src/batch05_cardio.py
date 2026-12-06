"""Batch 05 - Cardiovascular drugs: antihypertensives, antianginals, heart failure agents."""
from _schema import D

D("amlodipine", "Amlodipine",
  cls="Dihydropyridine calcium channel blocker",
  atc="C08CA01", rx=True, sched="Schedule H",
  alias=["amlo", "amlovas", "norvasc", "stamlo"],
  brands_in=["Amlopres", "Stamlo", "Amlovas", "Amlodac", "Norvasc"],
  brands_gl=["Norvasc", "Istin"],
  treats=["Hypertension", "Stable angina pectoris", "Vasospastic (Prinzmetal) angina",
          "Raynaud phenomenon", "Hypertension in chronic kidney disease"],
  uses="Amlodipine is one of the most widely prescribed antihypertensives in the world and in "
       "India, taken once daily for high blood pressure and for stable or vasospastic angina. It "
       "is particularly effective in older patients and in people of African or South Asian "
       "descent, works well in combination with an ACE inhibitor, ARB or diuretic, and does not "
       "adversely affect glucose, lipids or kidney function, which makes it safe in diabetes, "
       "asthma and chronic kidney disease.",
  moa="Blocks L-type voltage-gated calcium channels, with high vascular selectivity for arterial "
      "smooth muscle over cardiac myocytes. Reduced calcium entry relaxes arteriolar smooth "
      "muscle, lowering peripheral vascular resistance and blood pressure, and dilates coronary "
      "arteries, which relieves angina by improving supply as well as reducing afterload. Its very "
      "long half-life of 35 to 50 hours gives smooth 24-hour control and means the full effect "
      "takes a week or two to appear and persists for days after stopping. Because vascular "
      "selectivity is high it has negligible negative inotropic or heart-rate effect, unlike "
      "verapamil and diltiazem.",
  adult="Start 5 mg once daily, increasing to 10 mg once daily after 1 to 2 weeks if needed. Start "
        "at 2.5 mg in the elderly, in hepatic impairment or when adding to other antihypertensives. "
        "Take at the same time each day, with or without food.",
  ped="Children 6 to 17 years with hypertension: 2.5 to 5 mg once daily.",
  maxd="10 mg per day.",
  forms=["Tablet 2.5 mg / 5 mg / 10 mg",
         "Many fixed-dose combinations with telmisartan, losartan, atenolol, metoprolol, "
         "hydrochlorothiazide, atorvastatin"],
  se_common=["Ankle and leg oedema, which is the commonest reason for stopping and is dose-related",
             "Flushing", "Headache", "Palpitations", "Dizziness", "Fatigue", "Gum hyperplasia",
             "Nausea"],
  se_serious=["Severe hypotension", "Reflex tachycardia and worsening of angina on starting (rare)",
              "Hepatitis and jaundice (rare)", "Severe skin reactions and erythema multiforme",
              "Gynaecomastia (rare)", "Extrapyramidal symptoms (very rare)"],
  contra=["Amlodipine or dihydropyridine hypersensitivity", "Cardiogenic shock",
          "Severe aortic stenosis", "Unstable angina within a month of myocardial infarction (relative)",
          "Severe hypotension"],
  warn="Ankle swelling is the signature side effect and occurs in roughly one in ten patients at "
       "10 mg. It is not fluid overload but a local effect of precapillary arteriolar dilatation "
       "raising capillary pressure, so it does not respond to diuretics; the useful responses are "
       "to reduce the dose, add an ACE inhibitor or ARB, which dilates the venous side and relieves "
       "the pressure gradient, or switch drug class. Patients often attribute the swelling to heart "
       "or kidney disease, so explaining the mechanism prevents unnecessary investigation and "
       "non-adherence. Because the half-life is long, there is no rebound on stopping and a missed "
       "dose is not an emergency, but the full antihypertensive effect also takes one to two weeks "
       "to establish, so the dose should not be escalated too quickly. Gum overgrowth is "
       "under-recognised and improves with meticulous dental hygiene or a change of drug.",
  inter=[("Simvastatin", "Amlodipine raises simvastatin levels; limit simvastatin to 20 mg daily", "moderate"),
         ("Clarithromycin and erythromycin", "CYP3A4 inhibition raises amlodipine levels causing profound hypotension and acute kidney injury, especially in the elderly", "major"),
         ("Itraconazole and ketoconazole", "Raised amlodipine levels and hypotension", "major"),
         ("Diltiazem", "Raises amlodipine levels", "moderate"),
         ("Grapefruit juice", "Modest increase in amlodipine levels", "moderate"),
         ("Rifampicin, carbamazepine, phenytoin, St John's wort", "Enzyme induction substantially reduces amlodipine levels and blood pressure control", "moderate"),
         ("Ciclosporin and tacrolimus", "Raised levels of the immunosuppressant", "moderate"),
         ("Sildenafil and other PDE5 inhibitors", "Additive hypotension", "moderate"),
         ("NSAIDs", "Reduced antihypertensive effect", "moderate")],
  food="Can be taken with or without food. Grapefruit juice should be limited. Reducing dietary "
       "salt improves blood pressure control substantially and should be part of treatment.",
  preg="Not a first-choice antihypertensive in pregnancy; labetalol, nifedipine and methyldopa are "
       "preferred. Amlodipine is used when other options are unsuitable, and emerging data are "
       "reasonably reassuring.",
  lact="Small amounts pass into milk; generally considered acceptable, though nifedipine has more "
       "data.",
  organ="No dose adjustment needed in renal impairment, including dialysis, which is an advantage "
        "in chronic kidney disease. Start at 2.5 mg and titrate slowly in hepatic impairment, "
        "where clearance is markedly reduced.",
  store="Below 25 to 30 degrees Celsius in a dry place, protected from light.",
  od="Overdose causes marked peripheral vasodilatation with profound and prolonged hypotension and "
     "reflex tachycardia, and can cause non-cardiogenic pulmonary oedema. Treatment is supportive "
     "with fluids, vasopressors, and intravenous calcium; the long half-life means hypotension can "
     "persist for 24 to 48 hours and requires intensive care monitoring. Not dialysable.",
  monitor="Blood pressure at 2 to 4 weeks after starting or changing the dose and then "
          "periodically, ankle oedema, and heart rate. Assess overall cardiovascular risk and "
          "check renal function and electrolytes if combined with an ACE inhibitor, ARB or "
          "diuretic.",
  counsel=["Swollen ankles are a common side effect of this tablet, not a sign of heart or kidney failure; tell your doctor and the dose can be changed",
           "It takes one to two weeks to reach its full effect on blood pressure",
           "Take it at the same time each day; do not stop it because your blood pressure reading is normal, because the tablet is what is keeping it there",
           "Stand up slowly for the first few days to avoid dizziness",
           "Keep up good dental hygiene, as this tablet can cause gum swelling",
           "Tell any doctor prescribing an antibiotic such as clarithromycin that you take amlodipine"],
  price="Around Rs 10 to 50 for a strip of 10 (5 mg).",
  pregnancy_category="US FDA former category C")

D("telmisartan", "Telmisartan",
  cls="Angiotensin II receptor blocker (ARB)",
  atc="C09CA07", rx=True, sched="Schedule H",
  alias=["telma", "telsartan", "micardis"],
  brands_in=["Telma", "Telsartan", "Telvas", "Cresar", "Telpres"],
  brands_gl=["Micardis", "Pritor"],
  treats=["Hypertension", "Cardiovascular risk reduction", "Diabetic nephropathy and proteinuria",
          "Chronic kidney disease with proteinuria", "Heart failure (alternative to ACE inhibitor)",
          "Left ventricular hypertrophy"],
  uses="Telmisartan is among the most prescribed antihypertensives in India. It controls blood "
       "pressure over a full 24 hours, reduces proteinuria and slows progression of diabetic and "
       "non-diabetic kidney disease, and reduces cardiovascular events in high-risk patients. Its "
       "main practical advantage over an ACE inhibitor is that it does not cause the persistent dry "
       "cough, making it the usual substitute when an ACE inhibitor cannot be tolerated.",
  moa="Selectively and insurmountably blocks the angiotensin II type 1 receptor, preventing "
      "angiotensin II from causing vasoconstriction, aldosterone release, sodium retention, "
      "sympathetic activation and vascular and cardiac remodelling. Because it blocks the receptor "
      "rather than the converting enzyme, bradykinin is not accumulated, which is why cough and "
      "angioedema are much less frequent than with ACE inhibitors. Telmisartan has the longest "
      "half-life of the class at about 24 hours, giving reliable trough blood pressure control, and "
      "it has partial PPAR-gamma agonist activity which may confer small favourable metabolic "
      "effects.",
  adult="Start 40 mg once daily, with a range of 20 to 80 mg once daily. Start at 20 mg in the "
        "elderly, in volume depletion or with a diuretic. Full effect takes 4 to 8 weeks. Take at "
        "the same time daily, with or without food.",
  ped="Not recommended under 18 years.",
  maxd="80 mg per day.",
  forms=["Tablet 20 mg / 40 mg / 80 mg",
         "Fixed-dose combinations with amlodipine, hydrochlorothiazide, chlorthalidone, "
         "metoprolol, cilnidipine"],
  se_common=["Dizziness", "Headache", "Fatigue", "Back pain", "Raised serum potassium",
             "Small rise in serum creatinine on starting", "Sinusitis-like symptoms"],
  se_serious=["Hyperkalaemia, which can be severe in renal impairment or with potassium-sparing drugs",
              "Acute kidney injury, especially in bilateral renal artery stenosis, volume depletion "
              "or in combination with an NSAID and a diuretic",
              "Symptomatic hypotension, particularly on the first dose in volume-depleted patients",
              "Angioedema (far less common than with ACE inhibitors but reported)",
              "Fetal toxicity with use in pregnancy: oligohydramnios, renal failure, skull "
              "hypoplasia and death",
              "Hepatitis (rare)", "Anaemia"],
  contra=["Pregnancy, in all trimesters", "Biliary obstruction",
          "Severe hepatic impairment", "Bilateral renal artery stenosis",
          "Concurrent aliskiren in diabetes or renal impairment",
          "Concurrent ACE inhibitor (dual RAS blockade)",
          "Hyperkalaemia", "Telmisartan hypersensitivity"],
  warn="Pregnancy is an absolute contraindication: drugs acting on the renin-angiotensin system "
       "cause fetal renal failure, oligohydramnios, skull hypoplasia and death in the second and "
       "third trimesters, so women of childbearing age must be counselled to stop the drug and seek "
       "review as soon as pregnancy is suspected or planned. Combining an ARB with an ACE "
       "inhibitor, or either with aliskiren, increases hyperkalaemia and renal failure without "
       "improving outcomes and should be avoided. Renal function and potassium must be checked "
       "1 to 2 weeks after starting or increasing the dose; a creatinine rise of up to about 30 "
       "percent is expected and acceptable, but a larger rise suggests renovascular disease or "
       "volume depletion. The combination of an ARB with a diuretic and an NSAID is a common cause "
       "of acute kidney injury, especially during an intercurrent illness, so patients should be "
       "given sick-day rules to pause the drug during vomiting, diarrhoea or dehydration.",
  boxed="When pregnancy is detected, discontinue as soon as possible. Drugs that act directly on "
        "the renin-angiotensin system can cause injury and death to the developing fetus.",
  inter=[("ACE inhibitors and aliskiren", "Dual blockade causes hyperkalaemia, hypotension and renal failure with no added benefit; avoid", "major"),
         ("Potassium-sparing diuretics such as spironolactone, potassium supplements, trimethoprim", "Serious hyperkalaemia", "major"),
         ("NSAIDs", "Reduced antihypertensive effect and substantially increased risk of acute kidney injury, especially with a diuretic", "major"),
         ("Lithium", "Reduced lithium clearance and toxicity", "major"),
         ("Digoxin", "Telmisartan raises digoxin levels by about 20 percent", "moderate"),
         ("Diuretics", "Additive hypotension, particularly with the first dose", "moderate"),
         ("Ciclosporin and tacrolimus", "Additive hyperkalaemia and nephrotoxicity", "moderate")],
  food="Can be taken with or without food. Avoid potassium-based salt substitutes, which are a "
       "frequently overlooked cause of hyperkalaemia. Reduce dietary sodium.",
  preg="Contraindicated in all trimesters. Switch to labetalol, nifedipine or methyldopa before "
       "conception or as soon as pregnancy is confirmed.",
  lact="Not recommended; alternatives with better data should be used.",
  organ="No adjustment for mild to moderate renal impairment, but monitor potassium and creatinine "
        "closely; use with caution in severe impairment. Start at 20 mg in mild to moderate hepatic "
        "impairment; contraindicated in severe hepatic impairment and biliary obstruction.",
  store="Below 30 degrees Celsius in a dry place; keep in the original blister as the tablets are "
        "hygroscopic.",
  od="Overdose causes hypotension and tachycardia or bradycardia. Treatment is supportive with "
     "fluids and positioning; not removed by dialysis.",
  monitor="Blood pressure, serum potassium and creatinine at baseline, at 1 to 2 weeks after "
          "starting or any dose change, and periodically thereafter; urine albumin-to-creatinine "
          "ratio in diabetes or kidney disease; and a pregnancy discussion in women of childbearing "
          "age.",
  counsel=["Stop this tablet and contact your doctor immediately if you become pregnant or are planning pregnancy",
           "You will need a blood test for kidney function and potassium a week or two after starting",
           "Avoid low-sodium salt substitutes, which are high in potassium",
           "Avoid regular anti-inflammatory painkillers such as ibuprofen and diclofenac; use paracetamol instead",
           "Pause it if you have vomiting, diarrhoea or cannot drink normally, and restart when you recover",
           "It takes several weeks to reach full effect; keep taking it even when readings are normal"],
  price="Around Rs 40 to 120 for a strip of 10 (40 mg).",
  pregnancy_category="US FDA former category D")

D("losartan", "Losartan",
  cls="Angiotensin II receptor blocker (ARB)",
  atc="C09CA01", rx=True, sched="Schedule H",
  alias=["losar", "cozaar", "repace"],
  brands_in=["Losar", "Repace", "Cozaar", "Angizaar", "Losacar"],
  brands_gl=["Cozaar", "Hyzaar"],
  treats=["Hypertension", "Diabetic nephropathy with proteinuria", "Left ventricular hypertrophy",
          "Stroke risk reduction in hypertension with LVH", "Heart failure (alternative to ACE inhibitor)",
          "Hyperuricaemia with hypertension", "Marfan syndrome aortic protection"],
  uses="Losartan was the first ARB and remains widely used for hypertension and diabetic kidney "
       "disease, where the RENAAL trial demonstrated reduced progression to end-stage renal "
       "disease. The LIFE trial showed it reduces stroke more than atenolol in hypertension with "
       "left ventricular hypertrophy. A distinctive feature is a mild uricosuric effect, which "
       "makes it a sensible antihypertensive choice in patients who also have gout or "
       "hyperuricaemia.",
  moa="Selective competitive antagonism of the angiotensin II type 1 receptor, blocking "
      "vasoconstriction, aldosterone secretion and vascular remodelling. Losartan is partly "
      "metabolised by CYP2C9 to EXP3174, an active metabolite 10 to 40 times more potent with a "
      "longer half-life, which accounts for most of the clinical effect. Losartan also inhibits "
      "the URAT1 urate transporter in the proximal tubule, producing mild uricosuria that is "
      "unique among ARBs.",
  adult="Start 50 mg once daily, with a range of 25 to 100 mg daily in one or two doses. Start at "
        "25 mg in the elderly, in hepatic impairment or with a diuretic. Diabetic nephropathy: "
        "titrate to 100 mg daily as tolerated.",
  ped="Children over 6 years: 0.7 mg/kg once daily, maximum 50 mg daily.",
  maxd="100 mg per day.",
  forms=["Tablet 25 mg / 50 mg / 100 mg",
         "Fixed-dose combinations with hydrochlorothiazide, amlodipine"],
  se_common=["Dizziness", "Fatigue", "Headache", "Raised potassium", "Small creatinine rise",
             "Nasal congestion", "Muscle cramps"],
  se_serious=["Hyperkalaemia", "Acute kidney injury", "Symptomatic hypotension",
              "Angioedema (uncommon)", "Fetal toxicity in pregnancy",
              "Hepatitis (rare)", "Rhabdomyolysis (very rare)", "Anaemia"],
  contra=["Pregnancy, all trimesters", "Bilateral renal artery stenosis", "Hyperkalaemia",
          "Severe hepatic impairment", "Concurrent aliskiren in diabetes or renal impairment",
          "Concurrent ACE inhibitor", "Losartan hypersensitivity"],
  warn="As with all renin-angiotensin system blockers, pregnancy is an absolute contraindication "
       "because of fetal renal toxicity, and women of childbearing potential need explicit "
       "counselling. Potassium and creatinine must be monitored after initiation and dose "
       "increases. Losartan's dependence on CYP2C9 for conversion to its active metabolite means "
       "that fluconazole and rifampicin can meaningfully alter its effect. Dual blockade with an "
       "ACE inhibitor should be avoided. The combination of ARB plus diuretic plus NSAID during an "
       "acute illness is a leading cause of avoidable acute kidney injury.",
  boxed="When pregnancy is detected, discontinue as soon as possible. Drugs acting directly on the "
        "renin-angiotensin system can cause fetal injury and death.",
  inter=[("ACE inhibitors and aliskiren", "Hyperkalaemia and renal failure without benefit; avoid", "major"),
         ("Potassium-sparing diuretics, potassium supplements, trimethoprim", "Hyperkalaemia", "major"),
         ("NSAIDs", "Reduced effect and increased risk of acute kidney injury", "major"),
         ("Lithium", "Raised lithium levels", "major"),
         ("Fluconazole", "Inhibits conversion to the active metabolite, reducing antihypertensive effect", "moderate"),
         ("Rifampicin", "Reduces losartan and active metabolite levels", "moderate"),
         ("Diuretics", "Additive hypotension", "moderate")],
  food="Can be taken with or without food. Avoid potassium-containing salt substitutes.",
  preg="Contraindicated in all trimesters.",
  lact="Not recommended.",
  organ="No adjustment for mild to moderate renal impairment with monitoring; caution in severe "
        "impairment. Start at 25 mg in hepatic impairment; avoid in severe disease.",
  store="Below 25 to 30 degrees Celsius in a dry place.",
  od="Overdose causes hypotension and tachycardia. Treatment is supportive; neither losartan nor "
     "its metabolite is dialysable.",
  monitor="Blood pressure, potassium and creatinine at baseline, 1 to 2 weeks after any change, "
          "and periodically; urine albumin in kidney disease; uric acid if gout is a concern.",
  counsel=["Stop it and tell your doctor at once if you become pregnant or plan to",
           "A blood test for kidney function and potassium is needed shortly after starting",
           "Avoid potassium salt substitutes and avoid regular ibuprofen or diclofenac",
           "Pause it during illness with vomiting or diarrhoea and restart when you are well",
           "If you have gout, mention it; this tablet can help lower uric acid slightly"],
  price="Around Rs 25 to 80 for a strip of 10 (50 mg).",
  pregnancy_category="US FDA former category D")

D("ramipril", "Ramipril",
  cls="Angiotensin-converting enzyme (ACE) inhibitor",
  atc="C09AA05", rx=True, sched="Schedule H",
  alias=["cardace", "altace", "ramistar"],
  brands_in=["Cardace", "Ramistar", "Hopace", "Zorem"],
  brands_gl=["Altace", "Tritace"],
  treats=["Hypertension", "Heart failure", "After myocardial infarction with left ventricular dysfunction",
          "Cardiovascular risk reduction in high-risk patients", "Diabetic and non-diabetic nephropathy",
          "Proteinuric chronic kidney disease"],
  uses="Ramipril is a long-acting ACE inhibitor used for hypertension, heart failure, after "
       "myocardial infarction and to reduce cardiovascular events in high-risk patients, as shown "
       "in the HOPE trial. It reduces proteinuria and slows progression of both diabetic and "
       "non-diabetic kidney disease, which makes it a cornerstone drug in chronic kidney disease "
       "with proteinuria.",
  moa="Ramipril is a prodrug hydrolysed to ramiprilat, which inhibits angiotensin-converting "
      "enzyme and so reduces conversion of angiotensin I to angiotensin II. Lower angiotensin II "
      "means less vasoconstriction, less aldosterone release, less sodium retention and less "
      "cardiac and vascular remodelling; reduced aldosterone also means potassium retention. ACE "
      "also degrades bradykinin, so inhibiting it allows bradykinin to accumulate, which "
      "contributes to vasodilatation and beneficial endothelial effects but also causes the "
      "characteristic dry cough and, rarely, angioedema. Reduced intraglomerular pressure through "
      "efferent arteriolar dilatation is what gives the renal protection and also the expected "
      "small rise in creatinine.",
  adult="Hypertension: start 1.25 to 2.5 mg once daily, titrating to 5 to 10 mg once daily. Heart "
        "failure: start 1.25 mg once daily and titrate slowly to 10 mg daily as tolerated. After "
        "myocardial infarction: start 2.5 mg twice daily, titrating to 5 mg twice daily. "
        "Cardiovascular prevention: 10 mg once daily. Take the first dose at bedtime to reduce "
        "first-dose hypotension.",
  ped="Not routinely recommended; specialist use only.",
  maxd="10 mg per day.",
  forms=["Capsule or tablet 1.25 mg / 2.5 mg / 5 mg / 10 mg",
         "Fixed-dose combinations with hydrochlorothiazide, amlodipine, metoprolol"],
  se_common=["Persistent dry irritating cough, affecting 5 to 20 percent of patients and more "
             "frequently reported in South Asian populations",
             "Dizziness", "Headache", "Fatigue", "Raised potassium",
             "Small rise in serum creatinine", "Altered taste"],
  se_serious=["Angioedema of the lips, tongue, face or larynx, which can be life-threatening and "
              "may occur after months or years of uneventful use",
              "Hyperkalaemia", "Acute kidney injury, especially in bilateral renal artery stenosis "
              "or with volume depletion",
              "First-dose hypotension, particularly in heart failure or with a diuretic",
              "Neutropenia and agranulocytosis (rare)", "Cholestatic jaundice",
              "Fetal toxicity in pregnancy", "Anaphylactoid reactions during dialysis with "
              "high-flux membranes or during LDL apheresis"],
  contra=["Pregnancy, all trimesters", "History of angioedema, including ACE inhibitor-induced or "
          "hereditary angioedema",
          "Bilateral renal artery stenosis", "Hyperkalaemia",
          "Concurrent aliskiren in diabetes or renal impairment",
          "Concurrent ARB (dual blockade)",
          "Concurrent sacubitril-valsartan, which requires a 36-hour washout",
          "Ramipril hypersensitivity"],
  warn="Angioedema is the most dangerous adverse effect: it can obstruct the airway, can appear at "
       "any time including years into treatment, and recurs if the drug class is restarted, so a "
       "patient who has had ACE inhibitor angioedema must never receive any ACE inhibitor again and "
       "is usually switched to a different class. Black and South Asian patients have higher rates "
       "of both cough and angioedema. The dry cough is not harmful but is often misdiagnosed as "
       "asthma or infection and treated with antibiotics for months; it typically begins within "
       "weeks, is worse at night, resolves within one to four weeks of stopping, and is best "
       "managed by switching to an ARB. Potassium and creatinine must be checked 1 to 2 weeks after "
       "starting and after dose increases; a creatinine rise up to about 30 percent is expected and "
       "should not prompt stopping. Sick-day rules are essential: pause the drug during vomiting, "
       "diarrhoea or dehydration to prevent acute kidney injury. Sacubitril-valsartan must not be "
       "started within 36 hours of an ACE inhibitor because of angioedema risk.",
  boxed="When pregnancy is detected, discontinue as soon as possible. Drugs acting directly on the "
        "renin-angiotensin system can cause fetal injury and death.",
  inter=[("ARBs and aliskiren", "Dual blockade causes hyperkalaemia and renal failure with no benefit; avoid", "major"),
         ("Sacubitril-valsartan", "Contraindicated together; 36-hour washout required because of angioedema risk", "contraindicated"),
         ("Potassium-sparing diuretics, potassium supplements, trimethoprim", "Serious hyperkalaemia", "major"),
         ("NSAIDs", "Reduced antihypertensive effect and markedly increased risk of acute kidney injury with a diuretic", "major"),
         ("Lithium", "Raised lithium levels and toxicity", "major"),
         ("Diuretics", "First-dose hypotension; consider pausing the diuretic or starting at a low dose at bedtime", "moderate"),
         ("Allopurinol, immunosuppressants, cytostatics", "Increased risk of leucopenia", "moderate"),
         ("Insulin and oral hypoglycaemics", "May enhance glucose lowering", "moderate"),
         ("Gliptins", "Possible additive angioedema risk", "moderate")],
  food="Can be taken with or without food, though food slows absorption slightly. Avoid potassium "
       "salt substitutes. Reduce dietary sodium, which improves the response.",
  preg="Contraindicated in all trimesters. Women planning pregnancy should be switched in advance "
       "to labetalol, nifedipine or methyldopa.",
  lact="Generally avoided; enalapril and captopril have better breastfeeding data if an ACE "
       "inhibitor is required.",
  organ="Reduce the starting dose and titrate cautiously in renal impairment, with closer "
        "monitoring of potassium and creatinine; it remains beneficial in proteinuric kidney "
        "disease. Reduce the dose in hepatic impairment, since conversion to the active metabolite "
        "is hepatic.",
  store="Below 25 degrees Celsius in a dry place, protected from moisture.",
  od="Overdose causes profound hypotension, bradycardia, electrolyte disturbance and renal "
     "failure. Treatment is supportive with fluids and vasopressors; ramiprilat is partly "
     "dialysable.",
  monitor="Blood pressure, potassium and creatinine at baseline, 1 to 2 weeks after initiation and "
          "each dose increase, and periodically; urine albumin-to-creatinine ratio; and enquiry "
          "about cough and any swelling of lips or tongue.",
  counsel=["A persistent dry tickly cough is a known effect of this tablet; tell your doctor rather than taking cough medicine, as a different tablet can be used",
           "Go to hospital immediately if your lips, tongue, face or throat swell",
           "Stop it and tell your doctor at once if you become pregnant or plan pregnancy",
           "Take the first dose at bedtime, as it can make you dizzy",
           "You need a blood test for kidney function and potassium about one to two weeks after starting",
           "Pause it during vomiting, diarrhoea or dehydration and restart when you are eating and drinking normally",
           "Avoid potassium salt substitutes and regular anti-inflammatory painkillers"],
  price="Around Rs 30 to 100 for a strip of 10 (5 mg).",
  pregnancy_category="US FDA former category D")

D("enalapril", "Enalapril",
  cls="ACE inhibitor",
  atc="C09AA02", rx=True, sched="Schedule H",
  alias=["envas", "enam", "vasotec"],
  brands_in=["Envas", "Enam", "Enapril", "Nuril"],
  brands_gl=["Vasotec", "Innovace"],
  treats=["Hypertension", "Heart failure", "Asymptomatic left ventricular dysfunction",
          "Diabetic nephropathy", "Hypertension in children"],
  uses="Enalapril is a well-established ACE inhibitor used for hypertension, heart failure and "
       "left ventricular dysfunction, where the CONSENSUS and SOLVD trials established mortality "
       "benefit in heart failure. It is one of the ACE inhibitors with the best data in children "
       "and in breastfeeding mothers, and an intravenous form (enalaprilat) exists for "
       "hypertensive emergencies.",
  moa="Prodrug hydrolysed to enalaprilat, which inhibits angiotensin-converting enzyme, reducing "
      "angiotensin II and aldosterone and allowing bradykinin accumulation. The result is "
      "arterial and venous dilatation, reduced afterload and preload, reduced sodium retention, "
      "reduced cardiac remodelling and reduced intraglomerular pressure.",
  adult="Hypertension: start 5 mg once daily (2.5 mg if on a diuretic or elderly), titrating to 10 "
        "to 20 mg daily in one or two doses, maximum 40 mg. Heart failure: start 2.5 mg once daily "
        "and titrate slowly to a target of 10 to 20 mg twice daily as tolerated.",
  ped="Children: 0.08 mg/kg once daily, up to 0.6 mg/kg or 40 mg daily, under specialist "
      "supervision.",
  maxd="40 mg per day.",
  forms=["Tablet 2.5 mg / 5 mg / 10 mg / 20 mg", "Injection (enalaprilat)",
         "Oral solution", "Fixed-dose combination with hydrochlorothiazide"],
  se_common=["Dry cough", "Dizziness", "Headache", "Fatigue", "Raised potassium",
             "Small creatinine rise", "Nausea", "Altered taste"],
  se_serious=["Angioedema", "Hyperkalaemia", "Acute kidney injury", "First-dose hypotension",
              "Neutropenia", "Cholestatic jaundice", "Fetal toxicity", "Pancreatitis (rare)"],
  contra=["Pregnancy", "History of angioedema", "Bilateral renal artery stenosis",
          "Hyperkalaemia", "Concurrent sacubitril-valsartan or aliskiren",
          "ACE inhibitor hypersensitivity"],
  warn="The same class warnings as ramipril apply: angioedema can be life-threatening and "
       "contraindicates the whole class thereafter; dry cough is common and resolves on switching "
       "to an ARB; potassium and creatinine need monitoring after initiation and dose changes; "
       "pregnancy is contraindicated; sick-day rules prevent acute kidney injury; and NSAIDs "
       "should be avoided. First-dose hypotension is a particular concern in heart failure and "
       "volume-depleted patients, so the first dose is given at bedtime and the diuretic may be "
       "temporarily reduced.",
  boxed="When pregnancy is detected, discontinue as soon as possible; drugs acting on the "
        "renin-angiotensin system can cause fetal injury and death.",
  inter=[("ARBs and aliskiren", "Avoid dual blockade", "major"),
         ("Sacubitril-valsartan", "Contraindicated; 36-hour washout", "contraindicated"),
         ("Potassium-sparing diuretics, potassium supplements, trimethoprim", "Hyperkalaemia", "major"),
         ("NSAIDs", "Reduced effect and risk of acute kidney injury", "major"),
         ("Lithium", "Raised lithium levels", "major"),
         ("Diuretics", "First-dose hypotension", "moderate"),
         ("Allopurinol and immunosuppressants", "Risk of leucopenia", "moderate")],
  food="Can be taken with or without food. Avoid potassium salt substitutes.",
  preg="Contraindicated.",
  lact="Enalapril is one of the preferred ACE inhibitors if treatment is needed while "
       "breastfeeding, as very little passes into milk.",
  organ="Reduce the starting dose in renal impairment and monitor closely. Dose reduction in "
        "hepatic impairment as conversion to the active form is hepatic.",
  store="Below 25 to 30 degrees Celsius in a dry place.",
  od="Overdose causes marked hypotension; treatment is supportive with fluids. Enalaprilat is "
     "dialysable.",
  monitor="Blood pressure, potassium and creatinine at baseline, after initiation and dose "
          "increases, and periodically.",
  counsel=["Tell your doctor about a persistent dry cough, which this tablet can cause",
           "Get emergency help for any swelling of the lips, tongue or throat",
           "Take the first dose at bedtime to avoid dizziness",
           "Stop it and seek advice if you become pregnant",
           "Blood tests for kidney function and potassium are needed after starting",
           "Pause it during vomiting or diarrhoea"],
  price="Around Rs 20 to 70 for a strip of 10 (5 mg).",
  pregnancy_category="US FDA former category D")

D("metoprolol", "Metoprolol",
  cls="Cardioselective beta-1 adrenergic blocker",
  atc="C07AB02", rx=True, sched="Schedule H",
  alias=["metolar", "betaloc", "lopressor", "metpure"],
  brands_in=["Metolar", "Betaloc", "Metpure XL", "Starpress", "Revelol"],
  brands_gl=["Lopressor", "Toprol-XL", "Betaloc"],
  treats=["Hypertension", "Angina pectoris", "After myocardial infarction",
          "Heart failure with reduced ejection fraction (succinate form)",
          "Atrial fibrillation rate control", "Supraventricular tachycardia",
          "Migraine prophylaxis", "Essential tremor", "Thyrotoxicosis symptom control",
          "Performance anxiety"],
  uses="Metoprolol is used for angina, after myocardial infarction, for rate control in atrial "
       "fibrillation and tachyarrhythmias, for hypertension, and for migraine prevention. The "
       "extended-release succinate formulation is one of only a few beta blockers with proven "
       "mortality benefit in heart failure with reduced ejection fraction, where it is started at "
       "a very low dose and titrated slowly. The tartrate salt is immediate release and taken twice "
       "daily, while the succinate salt is extended release and taken once daily; the two are not "
       "interchangeable at equal doses in heart failure.",
  moa="Competitively blocks beta-1 adrenergic receptors, which predominate in the heart. This "
      "reduces heart rate, contractility, cardiac output and atrioventricular conduction velocity, "
      "lowering myocardial oxygen demand and prolonging diastolic coronary filling time, which is "
      "how it relieves angina. In heart failure it protects against the chronic toxic effects of "
      "sympathetic overactivation, improving remodelling and survival. It also reduces renin "
      "release from the kidney. Cardioselectivity is relative and dose-dependent, so at higher "
      "doses beta-2 blockade in the airways and peripheral vessels becomes significant.",
  adult="Hypertension or angina (tartrate): 50 to 100 mg twice daily. Extended release "
        "(succinate): 50 to 200 mg once daily. Heart failure (succinate only): start 12.5 to 25 mg "
        "once daily and double no faster than every 2 weeks to a target of 200 mg daily as "
        "tolerated. Atrial fibrillation: 25 to 100 mg twice daily. Migraine prophylaxis: 50 to "
        "100 mg twice daily. Never stop abruptly.",
  ped="Hypertension in children over 6 years: 1 to 2 mg/kg/day in divided doses, maximum 200 mg "
      "daily.",
  maxd="400 mg per day, although 200 mg daily is the usual ceiling.",
  forms=["Tablet (tartrate) 25 mg / 50 mg / 100 mg",
         "Extended-release tablet (succinate) 12.5 mg / 25 mg / 50 mg / 100 mg",
         "Injection 1 mg/mL", "Fixed-dose combinations with amlodipine, telmisartan, ramipril"],
  se_common=["Fatigue and reduced exercise tolerance", "Cold hands and feet", "Bradycardia",
             "Dizziness", "Sleep disturbance and vivid dreams", "Depression or low mood",
             "Reduced libido and erectile dysfunction", "Bronchospasm at higher doses"],
  se_serious=["Severe bradycardia and heart block", "Acute decompensation of heart failure if "
              "started at too high a dose or escalated too quickly",
              "Bronchospasm in asthma, which can be severe",
              "Masking of hypoglycaemia warning symptoms in insulin-treated diabetes",
              "Rebound tachycardia, hypertension, angina or myocardial infarction on abrupt "
              "withdrawal",
              "Peripheral arterial insufficiency worsening", "Raynaud phenomenon",
              "Worsening of psoriasis", "Hypotension"],
  contra=["Severe bradycardia", "Second or third degree atrioventricular block without a pacemaker",
          "Cardiogenic shock", "Decompensated acute heart failure",
          "Severe peripheral arterial disease with critical limb ischaemia",
          "Untreated phaeochromocytoma (an alpha blocker must be given first)",
          "Severe asthma or bronchospasm (relative; cardioselective agents are used with care when "
          "a beta blocker is essential)",
          "Sick sinus syndrome", "Metoprolol hypersensitivity"],
  warn="Beta blockers must never be stopped abruptly, because acute withdrawal causes "
       "upregulated beta-receptor hypersensitivity with rebound tachycardia, hypertension, "
       "worsening angina and even myocardial infarction; the dose should be tapered over one to two "
       "weeks. In heart failure, metoprolol succinate improves survival but can precipitate acute "
       "decompensation if started during fluid overload or titrated too quickly, so it is started "
       "only when the patient is euvolaemic, at a low dose, with doubling no more often than every "
       "two weeks. In insulin-treated diabetes it blunts the adrenergic warning signs of "
       "hypoglycaemia, leaving sweating as the only reliable clue, so patients need warning. In "
       "asthma, cardioselectivity reduces but does not abolish the risk of bronchospasm. Fatigue "
       "and reduced exercise capacity are common and a frequent reason for non-adherence, and "
       "erectile dysfunction and low mood are under-reported: asking about them directly improves "
       "adherence.",
  inter=[("Verapamil and diltiazem", "Additive negative inotropic and conduction effects with risk of severe bradycardia, heart block and heart failure; intravenous verapamil with a beta blocker can be fatal", "major"),
         ("Digoxin", "Additive atrioventricular blockade and bradycardia", "moderate"),
         ("Amiodarone", "Additive bradycardia and conduction delay", "major"),
         ("Clonidine", "Abrupt clonidine withdrawal while on a beta blocker causes severe rebound hypertension; withdraw the beta blocker first", "major"),
         ("Insulin and sulfonylureas", "Mask hypoglycaemia symptoms and may prolong episodes", "major"),
         ("Fluoxetine, paroxetine, bupropion, terbinafine, quinidine (CYP2D6 inhibitors)", "Markedly raise metoprolol levels and risk bradycardia", "major"),
         ("NSAIDs", "Reduce antihypertensive effect", "moderate"),
         ("Adrenaline", "Unopposed alpha effect can cause severe hypertension; relevant in anaphylaxis management", "moderate"),
         ("Rifampicin", "Reduces metoprolol levels", "moderate")],
  food="The tartrate form should be taken consistently with or just after food, which affects its "
       "absorption. Extended-release succinate can be taken with or without food but should be "
       "swallowed whole or split only along the score line, never crushed.",
  preg="Beta blockers can cause fetal growth restriction, bradycardia and neonatal hypoglycaemia. "
       "Labetalol is the preferred beta blocker in pregnancy. Metoprolol is used when necessary "
       "with fetal growth monitoring.",
  lact="Considered compatible with breastfeeding; small amounts pass into milk and the infant "
       "should be observed for bradycardia and poor feeding.",
  organ="No dose adjustment in renal impairment, which makes it useful in chronic kidney disease. "
        "Reduce the dose in hepatic impairment, as metoprolol is extensively hepatically "
        "metabolised.",
  store="Below 25 to 30 degrees Celsius in a dry place, protected from light and moisture.",
  od="Overdose causes severe bradycardia, hypotension, heart block, bronchospasm, cardiogenic "
     "shock, hypoglycaemia and seizures. Treatment includes atropine for bradycardia, intravenous "
     "fluids, glucagon or high-dose insulin-euglycaemia therapy for refractory cardiogenic shock, "
     "isoprenaline, and temporary pacing. It is a serious emergency requiring intensive care.",
  monitor="Heart rate and blood pressure, aiming for a resting heart rate usually above 50 to 55 "
          "beats per minute; signs of heart failure decompensation during titration; blood glucose "
          "awareness in diabetes; and enquiry about fatigue, mood, sleep and sexual function.",
  counsel=["Never stop this tablet suddenly; stopping abruptly can cause chest pain, a racing heart or even a heart attack",
           "Feeling tired or having cold hands and feet is common at first and often improves over a few weeks",
           "Check your pulse; tell your doctor if it is consistently below 50 or you feel faint",
           "If you have diabetes on insulin, be aware that the usual shakiness of low sugar may be absent; sweating may be your only warning",
           "Tell your doctor about asthma or wheezing",
           "Report low mood, nightmares or sexual difficulty; these can be caused by the tablet and can be managed",
           "In heart failure, the dose is increased very slowly on purpose; report increasing breathlessness or weight gain during this period"],
  price="Around Rs 25 to 90 for a strip of 10 (50 mg); extended-release costs more.",
  pregnancy_category="US FDA former category C")

D("atenolol", "Atenolol",
  cls="Cardioselective beta-1 blocker (water soluble)",
  atc="C07AB03", rx=True, sched="Schedule H",
  alias=["aten", "tenormin", "betacard"],
  brands_in=["Aten", "Betacard", "Tenolol", "Atpure"],
  brands_gl=["Tenormin"],
  treats=["Angina pectoris", "After myocardial infarction", "Atrial fibrillation rate control",
          "Supraventricular tachycardia", "Hypertension (no longer first-line)",
          "Thyrotoxicosis symptom control", "Migraine prophylaxis"],
  uses="Atenolol is used for angina, after myocardial infarction, for rate control in atrial "
       "fibrillation and for symptom control in thyrotoxicosis. It is no longer recommended as a "
       "first-line antihypertensive, because trials showed it is less effective than other classes "
       "at preventing stroke and it worsens glucose tolerance, although it remains very widely "
       "prescribed in India because it is cheap and once daily. Being water soluble it crosses the "
       "blood-brain barrier poorly, which means fewer central side effects such as nightmares, but "
       "it is renally cleared so it accumulates in kidney disease.",
  moa="Competitive beta-1 selective adrenergic blockade reduces heart rate, contractility and "
      "atrioventricular conduction, lowering myocardial oxygen demand and renin release. Its "
      "hydrophilic nature limits central nervous system penetration and means it is eliminated "
      "largely unchanged by the kidney rather than metabolised by the liver.",
  adult="Hypertension: 25 to 50 mg once daily, maximum 100 mg. Angina: 50 to 100 mg once daily. "
        "Atrial fibrillation: 25 to 100 mg once daily. After myocardial infarction: 50 mg twice "
        "daily or 100 mg once daily. Never stop abruptly.",
  ped="0.5 to 1 mg/kg once daily, specialist supervision.",
  maxd="100 mg per day for most indications.",
  forms=["Tablet 12.5 mg / 25 mg / 50 mg / 100 mg",
         "Fixed-dose combinations with amlodipine, chlorthalidone, losartan"],
  se_common=["Fatigue", "Cold extremities", "Bradycardia", "Dizziness",
             "Erectile dysfunction", "Reduced exercise tolerance", "Mildly raised blood glucose "
             "and triglycerides"],
  se_serious=["Severe bradycardia and heart block", "Bronchospasm", "Heart failure decompensation",
              "Rebound angina or infarction on abrupt withdrawal",
              "Masking of hypoglycaemia symptoms",
              "Accumulation and profound bradycardia in renal impairment",
              "Worsening peripheral arterial disease and Raynaud phenomenon",
              "New-onset diabetes with long-term use, especially with a thiazide"],
  contra=["Severe bradycardia", "Second or third degree heart block without a pacemaker",
          "Cardiogenic shock", "Decompensated heart failure", "Severe asthma (relative)",
          "Untreated phaeochromocytoma", "Metabolic acidosis", "Severe peripheral arterial disease",
          "Atenolol hypersensitivity"],
  warn="Atenolol is renally excreted, so in chronic kidney disease it accumulates and causes "
       "profound bradycardia and hypotension; the dose must be reduced and this is a frequently "
       "missed cause of symptomatic bradycardia in elderly Indian patients with unrecognised "
       "chronic kidney disease. It should not be chosen as first-line monotherapy for uncomplicated "
       "hypertension, particularly in younger patients or those at metabolic risk, because of "
       "inferior stroke prevention and an increased incidence of new-onset diabetes, especially "
       "when combined with a thiazide. As with all beta blockers it must never be stopped abruptly, "
       "and it masks hypoglycaemia warning signs in insulin-treated diabetes. In pregnancy it is "
       "associated with fetal growth restriction more consistently than labetalol and is generally "
       "avoided.",
  inter=[("Verapamil and diltiazem", "Severe bradycardia, heart block and heart failure", "major"),
         ("Digoxin", "Additive bradycardia and atrioventricular block", "moderate"),
         ("Amiodarone", "Additive bradycardia", "major"),
         ("Clonidine", "Severe rebound hypertension if clonidine is stopped abruptly; withdraw the beta blocker first", "major"),
         ("Insulin and sulfonylureas", "Mask hypoglycaemia symptoms; also worsen glucose tolerance", "major"),
         ("NSAIDs", "Reduced antihypertensive effect", "moderate"),
         ("Adrenaline", "Unopposed alpha stimulation with hypertension", "moderate")],
  food="Can be taken with or without food, consistently.",
  preg="Generally avoided; associated with fetal growth restriction. Labetalol is preferred.",
  lact="Passes into milk in higher concentrations than metoprolol and has caused neonatal "
       "bradycardia; metoprolol or propranolol are preferred while breastfeeding.",
  organ="Dose reduction is essential in renal impairment: halve the dose if creatinine clearance "
        "is 15 to 35 mL/min and give 25 mg daily or alternate days below 15 mL/min. No hepatic "
        "adjustment needed.",
  store="Below 25 to 30 degrees Celsius in a dry place.",
  od="Overdose causes severe bradycardia, hypotension, heart block, bronchospasm and cardiogenic "
     "shock. Treatment includes atropine, fluids, glucagon, high-dose insulin-euglycaemia therapy "
     "and pacing. Atenolol is dialysable, which helps in severe overdose.",
  monitor="Heart rate and blood pressure, renal function (critical for dose adjustment), blood "
          "glucose and HbA1c in patients at metabolic risk, and signs of heart failure.",
  counsel=["Never stop this tablet suddenly",
           "Check your pulse and report a rate consistently below 50 or episodes of faintness",
           "Tell your doctor if you have kidney problems, because the dose needs to be lower",
           "If you have diabetes, you may not feel the usual warning signs of low blood sugar",
           "Report wheezing or breathlessness",
           "Report cold or painful feet, or erectile difficulty, which can be caused by this tablet"],
  price="Around Rs 10 to 40 for a strip of 14 (50 mg).",
  pregnancy_category="US FDA former category D")

D("propranolol", "Propranolol",
  cls="Non-selective beta blocker (lipid soluble)",
  atc="C07AA05", rx=True, sched="Schedule H",
  alias=["inderal", "ciplar", "betacap"],
  brands_in=["Ciplar", "Inderal", "Betacap TR", "Provelol"],
  brands_gl=["Inderal", "Hemangeol", "Inderal LA"],
  treats=["Essential tremor", "Migraine prophylaxis", "Performance and situational anxiety",
          "Thyrotoxicosis and thyroid storm", "Portal hypertension and variceal bleeding prophylaxis",
          "Infantile haemangioma", "Angina", "Hypertrophic cardiomyopathy",
          "Arrhythmias", "Hypertension (not first-line)"],
  uses="Propranolol has an unusually broad range of uses because it is non-selective and crosses "
       "into the brain. It is first-line for essential tremor and for migraine prophylaxis, "
       "controls the adrenergic symptoms of thyrotoxicosis and additionally blocks peripheral "
       "conversion of T4 to T3 in thyroid storm, reduces portal pressure to prevent variceal "
       "bleeding in cirrhosis, and is the treatment of choice for problematic infantile "
       "haemangioma. It is also widely used for the physical symptoms of performance anxiety such "
       "as tremor and palpitations.",
  moa="Non-selective competitive antagonism of beta-1 and beta-2 adrenergic receptors. Beta-1 "
      "blockade reduces heart rate, contractility and renin release; beta-2 blockade causes "
      "peripheral vasoconstriction, bronchoconstriction and reduced glycogenolysis, and is what "
      "makes it effective in tremor and in reducing portal blood flow through splanchnic "
      "vasoconstriction. Its high lipid solubility gives extensive central nervous system "
      "penetration, which underlies its benefit in migraine and anxiety and also its propensity to "
      "cause nightmares, fatigue and low mood. It additionally inhibits the deiodinase that "
      "converts thyroxine to the more active triiodothyronine, which is a specific advantage in "
      "thyroid storm.",
  adult="Essential tremor: 40 mg two or three times daily, up to 320 mg daily. Migraine "
        "prophylaxis: 40 mg twice daily, increasing to 80 to 160 mg daily; allow 8 to 12 weeks to "
        "judge benefit. Performance anxiety: 10 to 40 mg taken 30 to 60 minutes before the event. "
        "Thyrotoxicosis: 10 to 40 mg three or four times daily. Portal hypertension: 20 to 40 mg "
        "twice daily, titrated to reduce resting heart rate by about 25 percent or to 55 to 60 "
        "beats per minute. Never stop abruptly after regular use.",
  ped="Infantile haemangioma: 1 to 3 mg/kg/day in divided doses under specialist supervision with "
      "glucose and cardiovascular monitoring. Arrhythmias: 0.25 to 0.5 mg/kg three or four times "
      "daily.",
  maxd="320 mg per day for most indications.",
  forms=["Tablet 10 mg / 20 mg / 40 mg / 80 mg", "Sustained-release capsule 40 mg / 80 mg / 160 mg",
         "Injection 1 mg/mL", "Oral solution 3.75 mg/mL (paediatric haemangioma)"],
  se_common=["Fatigue", "Cold hands and feet", "Bradycardia", "Dizziness",
             "Vivid dreams, nightmares and insomnia, more than with water-soluble beta blockers",
             "Low mood", "Reduced exercise tolerance", "Erectile dysfunction", "Nausea"],
  se_serious=["Bronchospasm, which can be severe or fatal in asthma because beta-2 blockade is "
              "unopposed",
              "Severe bradycardia and heart block", "Heart failure decompensation",
              "Hypoglycaemia, particularly in children, in fasting states and in insulin-treated "
              "diabetes, with masking of the warning symptoms",
              "Rebound tachycardia, hypertension and angina on abrupt withdrawal",
              "Depression", "Worsening Raynaud phenomenon and peripheral arterial disease",
              "Worsening psoriasis", "Hypotension"],
  contra=["Asthma, which is an absolute contraindication for non-selective beta blockers",
          "Severe bradycardia", "Second or third degree heart block without a pacemaker",
          "Cardiogenic shock", "Decompensated heart failure",
          "Untreated phaeochromocytoma", "Severe peripheral arterial disease",
          "Prinzmetal (vasospastic) angina, where unopposed alpha activity worsens spasm",
          "Metabolic acidosis", "Propranolol hypersensitivity"],
  warn="Asthma is an absolute contraindication, because beta-2 blockade can cause severe and "
       "occasionally fatal bronchospasm, and this is the single most important prescribing check. "
       "Hypoglycaemia risk is greater than with cardioselective agents: propranolol both blunts the "
       "warning symptoms and impairs the glycogenolytic recovery from a low glucose, which matters "
       "particularly in children, in fasting patients and in insulin-treated diabetes, and is why "
       "infants treated for haemangioma need feeding and glucose precautions. Central side effects "
       "including nightmares, fatigue and low mood are common because the drug is lipid soluble, "
       "and should be asked about. It must never be stopped abruptly. In migraine prophylaxis, "
       "benefit takes two to three months, and in essential tremor the effect is on amplitude "
       "rather than cure, both of which should be explained to set expectations.",
  inter=[("Verapamil and diltiazem", "Severe bradycardia, heart block and heart failure", "major"),
         ("Insulin and sulfonylureas", "Mask and prolong hypoglycaemia and impair recovery from it", "major"),
         ("Salbutamol and other beta-2 agonists", "Mutual antagonism; propranolol blocks bronchodilator rescue therapy", "major"),
         ("Clonidine", "Severe rebound hypertension on clonidine withdrawal", "major"),
         ("Adrenaline", "Unopposed alpha effect causing severe hypertension and reflex bradycardia; reduces the effectiveness of adrenaline in anaphylaxis", "major"),
         ("Rizatriptan", "Propranolol raises rizatriptan levels; reduce the triptan dose", "moderate"),
         ("Fluoxetine, paroxetine, bupropion, terbinafine", "CYP2D6 inhibition raises propranolol levels", "major"),
         ("Rifampicin and smoking", "Enzyme induction reduces propranolol levels", "moderate"),
         ("NSAIDs", "Reduced antihypertensive effect", "moderate"),
         ("Lidocaine", "Reduced clearance of lidocaine", "moderate"),
         ("Warfarin", "Possible increased anticoagulant effect", "moderate")],
  food="Food increases propranolol absorption, so it should be taken consistently either with or "
       "without food. Do not skip meals, because of the hypoglycaemia risk. Avoid alcohol, which "
       "adds to hypotension.",
  preg="Beta blockers can cause fetal growth restriction, neonatal bradycardia and hypoglycaemia. "
       "Labetalol is preferred in pregnancy. Propranolol is used when necessary with fetal growth "
       "monitoring and neonatal observation.",
  lact="Considered one of the more acceptable beta blockers in breastfeeding, with low milk levels; "
       "observe the infant for bradycardia and poor feeding.",
  organ="No specific renal adjustment, but use with caution in severe impairment. Reduce the dose "
        "substantially in hepatic impairment, where bioavailability rises sharply; in cirrhosis "
        "the dose for portal hypertension is titrated to heart rate rather than a fixed amount.",
  store="Below 25 to 30 degrees Celsius in a dry place, protected from light.",
  od="Overdose is dangerous because of high lipid solubility and causes severe bradycardia, "
     "hypotension, heart block, cardiogenic shock, bronchospasm, seizures, hypoglycaemia and coma. "
     "Treatment includes atropine, fluids, glucagon, high-dose insulin-euglycaemia therapy, "
     "intravenous lipid emulsion in refractory cases, sodium bicarbonate for sodium-channel "
     "blocking effects, and pacing. Not effectively dialysed. Requires intensive care.",
  monitor="Heart rate and blood pressure; peak flow or symptom review in anyone with airway "
          "disease; blood glucose in diabetes and in treated infants; mood and sleep; and for "
          "portal hypertension, titration to a target resting heart rate.",
  counsel=["Do not take this if you have asthma; tell your doctor about any wheezing",
           "Never stop it suddenly after taking it regularly",
           "Vivid dreams, tiredness or low mood can occur; tell your doctor, as another tablet may suit you better",
           "For migraine prevention it takes two to three months to work fully",
           "Do not skip meals; this tablet can lower blood sugar",
           "If you have diabetes on insulin, your warning signs of low sugar may be hidden",
           "Report cold or painful hands and feet"],
  price="Around Rs 10 to 50 for a strip of 10 to 15 (40 mg).",
  pregnancy_category="US FDA former category C")

D("carvedilol", "Carvedilol",
  cls="Non-selective beta blocker with alpha-1 blocking activity",
  atc="C07AG02", rx=True, sched="Schedule H",
  alias=["carca", "coreg", "cardivas"],
  brands_in=["Carca", "Cardivas", "Carvetrend", "Carloc"],
  brands_gl=["Coreg", "Eucardic"],
  treats=["Heart failure with reduced ejection fraction", "Hypertension",
          "Angina", "After myocardial infarction with left ventricular dysfunction",
          "Portal hypertension in cirrhosis"],
  uses="Carvedilol is one of the three beta blockers with proven mortality benefit in heart failure "
       "with reduced ejection fraction, alongside bisoprolol and metoprolol succinate, and the "
       "COPERNICUS and CAPRICORN trials established its role. Its added alpha-1 blockade reduces "
       "afterload, which is useful in heart failure and hypertension, and it has antioxidant "
       "properties. It is also increasingly used for portal hypertension in cirrhosis, where its "
       "dual action reduces portal pressure more than propranolol. Unlike most beta blockers it is "
       "metabolically neutral or mildly favourable, with less adverse effect on glucose and "
       "lipids.",
  moa="Non-selective beta-1 and beta-2 blockade reduces heart rate, contractility, renin release "
      "and the chronic toxic effects of sympathetic overactivity in heart failure. Concurrent "
      "alpha-1 adrenergic blockade produces arterial vasodilatation and reduced afterload, which "
      "offsets some of the negative inotropic effect and improves cardiac output. It also has "
      "antioxidant and antiproliferative effects on vascular smooth muscle that may contribute to "
      "its benefit in remodelling.",
  adult="Heart failure: start 3.125 mg twice daily with food and double no faster than every 2 "
        "weeks to a target of 25 mg twice daily (50 mg twice daily if body weight exceeds 85 kg), "
        "as tolerated. Hypertension: start 12.5 mg once daily, increasing to 25 to 50 mg daily. "
        "After myocardial infarction: start 6.25 mg twice daily, titrating to 25 mg twice daily. "
        "Always take with food, which reduces the risk of orthostatic hypotension. Never stop "
        "abruptly.",
  ped="Not routinely used; specialist paediatric cardiology supervision only.",
  maxd="50 mg twice daily in heart failure for patients above 85 kg; 50 mg daily in hypertension.",
  forms=["Tablet 3.125 mg / 6.25 mg / 12.5 mg / 25 mg", "Extended-release capsule"],
  se_common=["Dizziness and postural hypotension, particularly on starting and after dose increases",
             "Fatigue", "Bradycardia", "Weight gain and fluid retention early in titration",
             "Diarrhoea", "Blurred vision", "Hyperglycaemia or hypoglycaemia"],
  se_serious=["Transient worsening of heart failure during titration",
              "Severe bradycardia and heart block", "Bronchospasm in asthma",
              "Severe hypotension and syncope",
              "Masking of hypoglycaemia symptoms",
              "Rebound effects on abrupt withdrawal",
              "Intraoperative floppy iris syndrome during cataract surgery, from alpha blockade",
              "Hepatotoxicity (rare)"],
  contra=["Asthma or bronchospastic disease", "Decompensated heart failure requiring intravenous "
          "inotropes",
          "Second or third degree heart block without a pacemaker", "Severe bradycardia",
          "Cardiogenic shock", "Severe hepatic impairment",
          "Sick sinus syndrome", "Untreated phaeochromocytoma", "Carvedilol hypersensitivity"],
  warn="Carvedilol must be started at a very low dose in heart failure and titrated slowly, "
       "because its combined beta and alpha blockade can cause marked hypotension and a transient "
       "worsening of heart failure in the first few weeks. Patients should be told that mild "
       "worsening of breathlessness or fatigue during titration is usually temporary and should be "
       "reported rather than prompting them to stop the drug on their own, since the long-term "
       "benefit is a substantial reduction in mortality. Taking it with food blunts the peak "
       "concentration and reduces dizziness. Asthma is a contraindication because of the "
       "non-selective beta-2 blockade. Patients due to have cataract surgery should tell the "
       "ophthalmologist, as alpha blockers cause intraoperative floppy iris syndrome. Daily weight "
       "monitoring during titration helps detect fluid retention early.",
  inter=[("Verapamil and diltiazem", "Severe bradycardia, heart block and heart failure", "major"),
         ("Digoxin", "Carvedilol raises digoxin levels by about 15 percent and adds to atrioventricular block", "moderate"),
         ("Amiodarone", "Additive bradycardia and raised carvedilol levels", "major"),
         ("Insulin and sulfonylureas", "Mask hypoglycaemia symptoms; carvedilol may improve insulin sensitivity", "major"),
         ("Ciclosporin", "Raised ciclosporin levels; monitor", "moderate"),
         ("Fluoxetine, paroxetine, quinidine (CYP2D6 inhibitors)", "Raised carvedilol levels", "moderate"),
         ("Rifampicin", "Substantially reduces carvedilol levels", "moderate"),
         ("Clonidine", "Rebound hypertension on clonidine withdrawal", "major"),
         ("NSAIDs", "Reduced antihypertensive effect and fluid retention", "moderate")],
  food="Always take with food. This reduces the rate of absorption and markedly lowers the risk of "
       "dizziness and postural hypotension, and it is one of the most useful practical pieces of "
       "advice for this drug. Avoid alcohol.",
  preg="Not a first-line choice in pregnancy; labetalol, which has a similar dual mechanism, is "
       "preferred and better studied.",
  lact="Limited data; generally avoided in favour of metoprolol or propranolol.",
  organ="No adjustment needed in renal impairment. Contraindicated in severe hepatic impairment, "
        "where clearance is greatly reduced.",
  store="Below 25 to 30 degrees Celsius in a dry place, protected from moisture.",
  od="Overdose causes severe hypotension, bradycardia, heart block, cardiogenic shock, "
     "bronchospasm, seizures and cardiac arrest, with the alpha blockade making hypotension "
     "particularly profound. Treatment includes fluids in large volumes, atropine, vasopressors, "
     "glucagon, high-dose insulin-euglycaemia therapy and pacing. Not dialysable. Requires "
     "intensive care.",
  monitor="Blood pressure sitting and standing, heart rate, daily weight during titration, symptoms "
          "of heart failure, renal function and electrolytes, and blood glucose in diabetes.",
  counsel=["Always take it with food; this greatly reduces dizziness",
           "Stand up slowly, especially in the first few days and after each dose increase",
           "In heart failure the dose is increased very slowly on purpose; you may feel slightly worse at first, which usually passes",
           "Weigh yourself daily during dose changes and report a gain of more than 2 kg in a few days",
           "Never stop it suddenly",
           "Do not take it if you have asthma; tell your doctor about wheezing",
           "Tell your eye surgeon you take this tablet before cataract surgery"],
  price="Around Rs 40 to 140 for a strip of 10 (12.5 mg).",
  pregnancy_category="US FDA former category C")
