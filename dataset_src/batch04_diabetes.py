"""Batch 04 - Antidiabetic agents."""
from _schema import D

D("metformin", "Metformin",
  cls="Biguanide antihyperglycaemic",
  atc="A10BA02", rx=True, sched="Schedule H",
  alias=["glycomet", "glucophage", "metfor"],
  brands_in=["Glycomet", "Glucophage", "Obimet", "Walaphage", "Carbophage"],
  brands_gl=["Glucophage", "Glumetza", "Fortamet"],
  treats=["Type 2 diabetes mellitus", "Prediabetes", "Polycystic ovary syndrome",
          "Insulin resistance", "Gestational diabetes (selected cases)",
          "Prevention of weight gain with antipsychotics"],
  uses="Metformin is the first-line drug for type 2 diabetes worldwide and the foundation on which "
       "other agents are added. It lowers HbA1c by about 1 to 1.5 percent, does not cause "
       "hypoglycaemia on its own, is weight-neutral or slightly weight-reducing, and is "
       "inexpensive with decades of safety data. It is also widely used in polycystic ovary "
       "syndrome to improve insulin resistance, restore ovulation and regularise periods, and in "
       "prediabetes to delay progression to diabetes.",
  moa="Metformin activates AMP-activated protein kinase in the liver, which suppresses hepatic "
      "gluconeogenesis, the main driver of fasting hyperglycaemia in type 2 diabetes. It also "
      "inhibits mitochondrial complex I and mitochondrial glycerophosphate dehydrogenase, "
      "reducing the hepatic energy state and redox shuttle that gluconeogenesis depends on. "
      "Peripherally it increases insulin-stimulated glucose uptake into skeletal muscle and "
      "reduces intestinal glucose absorption while increasing GLP-1 secretion. Because it does not "
      "stimulate insulin release, it does not cause hypoglycaemia by itself.",
  adult="Start 500 mg once or twice daily with meals and increase slowly, by 500 mg every 1 to 2 "
        "weeks, to limit gastrointestinal side effects. Usual maintenance 1000 mg twice daily; "
        "maximum 2000 to 2550 mg per day. Extended-release forms allow once-daily dosing with the "
        "evening meal and are much better tolerated when diarrhoea is a problem. Always take with "
        "or just after food.",
  ped="Children 10 years and over with type 2 diabetes: start 500 mg once daily with food, "
      "increasing to a maximum of 2000 mg per day in divided doses.",
  maxd="2550 mg per day (immediate release); 2000 mg per day (extended release).",
  forms=["Tablet 500 mg / 850 mg / 1000 mg", "Extended-release tablet 500 mg / 1000 mg",
         "Oral solution", "Numerous fixed-dose combinations with glimepiride, sitagliptin, "
         "dapagliflozin, pioglitazone, voglibose"],
  se_common=["Diarrhoea", "Nausea", "Abdominal discomfort and bloating", "Metallic taste",
             "Loss of appetite", "Flatulence"],
  se_serious=["Lactic acidosis, which is rare but carries high mortality and occurs almost "
              "exclusively when metformin accumulates in renal failure or in states of tissue "
              "hypoxia such as sepsis, shock, decompensated heart failure or severe liver disease",
              "Vitamin B12 deficiency with long-term use, which can cause anaemia and a peripheral "
              "neuropathy that may be mistaken for diabetic neuropathy",
              "Hypoglycaemia, but only in combination with insulin or a sulfonylurea"],
  contra=["Estimated glomerular filtration rate below 30 mL/min/1.73 m2",
          "Acute or unstable heart failure and any state of tissue hypoxia",
          "Severe hepatic impairment", "Acute metabolic acidosis including diabetic ketoacidosis",
          "Severe dehydration, shock or sepsis",
          "Acute alcohol intoxication or alcohol dependence",
          "Known metformin hypersensitivity"],
  warn="The entire safety story of metformin is about renal function and tissue oxygenation. It "
       "is eliminated unchanged by the kidney, so anything that reduces renal perfusion allows it "
       "to accumulate and causes lactic acidosis. Patients should be taught sick-day rules: stop "
       "metformin temporarily during any illness with vomiting, diarrhoea, dehydration, "
       "significant infection or inability to eat and drink normally, and restart when eating and "
       "drinking normally again. It must also be withheld before and for 48 hours after iodinated "
       "contrast imaging or major surgery, with renal function rechecked before restarting. "
       "Gastrointestinal upset is the usual reason patients abandon metformin and is almost always "
       "avoidable by starting low, titrating slowly, taking it with food, and switching to the "
       "extended-release form if needed. Long-term users should have vitamin B12 checked "
       "periodically, since deficiency is common and easily treated.",
  boxed="Lactic acidosis is a rare but serious metabolic complication that can occur because of "
        "metformin accumulation. Risk factors include renal impairment, concomitant use of certain "
        "drugs, age 65 or older, radiological studies with contrast, surgery, hypoxic states, "
        "excessive alcohol intake and hepatic impairment. Symptoms include malaise, myalgia, "
        "respiratory distress, somnolence and abdominal pain. If acidosis is suspected, "
        "discontinue metformin and treat promptly.",
  inter=[("Iodinated contrast media", "Risk of contrast-induced renal impairment causing metformin accumulation and lactic acidosis; withhold metformin at the time of imaging and for 48 hours, then recheck renal function", "major"),
         ("Alcohol", "Increases the risk of lactic acidosis and of hypoglycaemia; avoid binge drinking", "major"),
         ("Diuretics, ACE inhibitors, ARBs and NSAIDs", "Can precipitate acute kidney injury and thus metformin accumulation, especially when combined during illness", "major"),
         ("Cimetidine, dolutegravir, ranolazine, vandetanib", "Inhibit renal tubular secretion of metformin and raise its levels", "moderate"),
         ("Insulin and sulfonylureas", "Added hypoglycaemia risk; doses may need reducing", "moderate"),
         ("Corticosteroids, thiazides, antipsychotics", "Raise blood glucose and reduce metformin's effect", "moderate"),
         ("Topiramate and acetazolamide", "Additive risk of metabolic acidosis", "moderate")],
  food="Take with or immediately after food to reduce nausea and diarrhoea. Avoid excessive "
       "alcohol. A high-fibre meal may slightly reduce absorption but this is not clinically "
       "important.",
  preg="Increasingly used in pregnancy for gestational diabetes and in polycystic ovary syndrome, "
       "and considered acceptable, although insulin remains the standard where tight control is "
       "needed. It crosses the placenta. Discuss continuation with the obstetric team.",
  lact="Compatible with breastfeeding; very small amounts pass into milk and infant glucose is "
       "unaffected.",
  organ="Renal impairment is the key consideration. Review the dose if eGFR falls below 60, "
        "reduce to a maximum of 1000 mg daily between 45 and 30, and stop below 30 mL/min/1.73 m2. "
        "Avoid in severe hepatic impairment.",
  store="Below 25 to 30 degrees Celsius in a dry place, protected from moisture.",
  od="Overdose causes severe lactic acidosis with vomiting, abdominal pain, hyperventilation, "
     "hypotension and altered consciousness, and does not usually cause hypoglycaemia. It is a "
     "medical emergency. Haemodialysis effectively removes metformin and corrects the acidosis and "
     "is the definitive treatment.",
  monitor="HbA1c every 3 to 6 months; renal function (eGFR) at least annually and more often in "
          "older patients or those on interacting drugs; vitamin B12 every 2 to 3 years or if "
          "anaemia or neuropathy develops; and weight.",
  counsel=["Take it with food to avoid stomach upset, and tell your doctor if diarrhoea persists; a slow-release form usually fixes it",
           "Stop it temporarily if you have vomiting, diarrhoea, fever or cannot eat and drink normally, and restart when you are well",
           "Tell the radiology department you take metformin before any scan with contrast dye",
           "It does not cause low blood sugar by itself, but it can if you also take insulin or a sulfonylurea",
           "Get a vitamin B12 level checked every couple of years",
           "Seek urgent help for unusual tiredness with deep fast breathing, muscle aches and stomach pain"],
  price="Around Rs 15 to 60 for a strip of 10 (500 mg); extended-release costs more.",
  pregnancy_category="US FDA former category B")

D("glimepiride", "Glimepiride",
  cls="Sulfonylurea (second generation) antihyperglycaemic",
  atc="A10BB12", rx=True, sched="Schedule H",
  alias=["amaryl", "glimy", "zoryl"],
  brands_in=["Amaryl", "Glimy", "Zoryl", "Glypride", "Glimestar"],
  brands_gl=["Amaryl"],
  treats=["Type 2 diabetes mellitus", "Type 2 diabetes inadequately controlled on metformin"],
  uses="Glimepiride is a once-daily sulfonylurea used as add-on therapy when metformin alone does "
       "not achieve target glycaemic control, and occasionally as first-line treatment when "
       "metformin cannot be used. It lowers HbA1c by about 1 to 1.5 percent, works quickly, and is "
       "inexpensive, which keeps it widely used in India, usually in fixed-dose combination with "
       "metformin. Its disadvantages compared with newer agents are hypoglycaemia, weight gain and "
       "a gradual loss of effect as beta-cell function declines.",
  moa="Binds the SUR1 subunit of the ATP-sensitive potassium channel on pancreatic beta cells, "
      "closing the channel. The resulting membrane depolarisation opens voltage-gated calcium "
      "channels, calcium enters, and stored insulin granules are released. Because it stimulates "
      "insulin secretion independently of the prevailing glucose level, it can cause "
      "hypoglycaemia. Glimepiride also has some extrapancreatic effect on peripheral insulin "
      "sensitivity, and its binding profile means less interference with myocardial potassium "
      "channels than older sulfonylureas such as glibenclamide.",
  adult="Start 1 mg once daily with or immediately before breakfast, increasing by 1 mg every 1 to "
        "2 weeks according to blood glucose. Usual maintenance 1 to 4 mg daily; maximum 8 mg daily, "
        "although little extra benefit is gained above 4 mg. Start at 1 mg and titrate cautiously "
        "in the elderly, in renal impairment and in anyone at risk of hypoglycaemia. Never skip a "
        "meal after taking it.",
  ped="Not recommended in children.",
  maxd="8 mg per day.",
  forms=["Tablet 0.5 mg / 1 mg / 2 mg / 3 mg / 4 mg",
         "Fixed-dose combinations with metformin, pioglitazone, sitagliptin, dapagliflozin"],
  se_common=["Hypoglycaemia", "Weight gain", "Nausea", "Dizziness", "Headache",
             "Rash", "Blurred vision early in treatment as glucose falls"],
  se_serious=["Severe and prolonged hypoglycaemia, which can cause seizures, coma, permanent "
              "neurological damage and death, and which is most dangerous in the elderly and in "
              "renal impairment because the drug and its active metabolite accumulate",
              "Cholestatic jaundice and hepatitis",
              "Severe skin reactions including Stevens-Johnson syndrome and DRESS",
              "Haemolytic anaemia, particularly in G6PD deficiency",
              "Thrombocytopenia, leucopenia and aplastic anaemia (rare)",
              "Hyponatraemia and SIADH", "Photosensitivity",
              "Disulfiram-like reaction with alcohol (uncommon with glimepiride)"],
  contra=["Type 1 diabetes mellitus", "Diabetic ketoacidosis",
          "Sulfonylurea or sulfonamide hypersensitivity",
          "Severe renal impairment (eGFR under 30 mL/min/1.73 m2) or dialysis",
          "Severe hepatic impairment", "Pregnancy and breastfeeding",
          "G6PD deficiency (relative)"],
  warn="Hypoglycaemia is the defining risk, and sulfonylurea hypoglycaemia differs from "
       "insulin-induced hypoglycaemia in being prolonged and liable to recur over many hours, so "
       "anyone brought to hospital with sulfonylurea hypoglycaemia needs admission and observation "
       "rather than discharge after glucose correction. Risk is greatest in the elderly, in renal "
       "or hepatic impairment, after missed or delayed meals, with unaccustomed exercise, with "
       "alcohol, and when other glucose-lowering or interacting drugs are added. Patients must be "
       "taught to recognise and treat hypoglycaemia, to carry fast-acting glucose, and never to "
       "take the tablet and then skip the meal. Fasting, whether for religious observance such as "
       "Navratri, Ramadan or Karva Chauth, for a medical procedure, or during illness, requires the "
       "dose to be reviewed in advance, since this is a common cause of severe hypoglycaemia in "
       "Indian practice.",
  inter=[("Insulin and other glucose-lowering drugs", "Additive hypoglycaemia; reduce doses when combining", "major"),
         ("Fluconazole, miconazole and other azoles", "Inhibit CYP2C9 and markedly raise glimepiride levels, causing severe hypoglycaemia", "major"),
         ("Co-trimoxazole", "Inhibits CYP2C9 and raises hypoglycaemia risk", "major"),
         ("Fluoroquinolones", "Can cause marked hypoglycaemia", "major"),
         ("Beta blockers, particularly non-selective", "Mask the warning symptoms of hypoglycaemia such as tremor and palpitations, leaving sweating as the only clue", "major"),
         ("Alcohol", "Enhances and prolongs hypoglycaemia and impairs the warning symptoms", "major"),
         ("NSAIDs, salicylates, warfarin, sulfonamides", "Displace glimepiride from protein binding and increase its effect", "moderate"),
         ("Rifampicin, carbamazepine, phenytoin", "Enzyme induction reduces glimepiride levels and glycaemic control", "moderate"),
         ("Corticosteroids, thiazides, antipsychotics, oral contraceptives", "Raise blood glucose and antagonise glimepiride", "moderate"),
         ("ACE inhibitors", "May enhance glucose lowering", "moderate")],
  food="Take with or immediately before breakfast and do not miss the meal. Avoid alcohol, which "
       "both prolongs hypoglycaemia and hides its warning signs.",
  preg="Not recommended in pregnancy; insulin is the standard treatment. Sulfonylureas cross the "
       "placenta and can cause prolonged neonatal hypoglycaemia if used near term.",
  lact="Not recommended; risk of hypoglycaemia in the infant.",
  organ="Avoid if eGFR is below 30 mL/min/1.73 m2, and start at 1 mg with very cautious titration "
        "in milder impairment. Avoid in significant hepatic impairment.",
  store="Below 25 to 30 degrees Celsius in a dry place, protected from light and moisture.",
  od="Overdose causes severe, prolonged and relapsing hypoglycaemia that may last 24 to 72 hours. "
     "It is a medical emergency requiring hospital admission, intravenous glucose, frequent "
     "glucose monitoring and, in refractory cases, octreotide, which suppresses the "
     "sulfonylurea-driven insulin release and is more effective than repeated glucose boluses "
     "alone. Patients must not be discharged early.",
  monitor="Fasting and postprandial capillary glucose, HbA1c every 3 to 6 months, weight, renal "
          "and liver function, and a specific review of hypoglycaemia frequency and awareness at "
          "every visit. Review the dose before any planned fast, surgery or illness.",
  counsel=["Always eat your meal after taking the tablet; skipping meals can cause dangerously low blood sugar",
           "Carry glucose tablets, sugar sachets or juice with you at all times",
           "Know the warning signs: sweating, shaking, hunger, confusion, palpitations",
           "Low blood sugar from this tablet can come back hours later, so tell someone and get checked rather than just eating and carrying on",
           "Talk to your doctor before any fasting, including religious fasts, so the dose can be adjusted",
           "Avoid alcohol, which makes low sugar more likely and harder to notice",
           "Check your sugar more often when you start any new medicine, especially antifungals or antibiotics"],
  price="Around Rs 30 to 110 for a strip of 10 (1 mg or 2 mg).",
  pregnancy_category="US FDA former category C")

D("gliclazide", "Gliclazide",
  cls="Sulfonylurea (second generation) antihyperglycaemic",
  atc="A10BB09", rx=True, sched="Schedule H",
  alias=["diamicron", "glizid", "reclide"],
  brands_in=["Diamicron MR", "Glizid", "Reclide", "Glix"],
  brands_gl=["Diamicron", "Uni Diamicron"],
  treats=["Type 2 diabetes mellitus"],
  uses="Gliclazide is a sulfonylurea widely used for type 2 diabetes, usually added to metformin. "
       "The modified-release form is taken once daily and is associated with a somewhat lower rate "
       "of hypoglycaemia than glibenclamide, which makes it a preferred sulfonylurea in older "
       "patients and in mild renal impairment. The ADVANCE trial used gliclazide modified release "
       "as the basis of intensive control and showed reduced microvascular complications.",
  moa="Closes the ATP-sensitive potassium channel on pancreatic beta cells by binding the SUR1 "
      "subunit, causing depolarisation, calcium influx and insulin release. Gliclazide binds "
      "reversibly with relatively rapid dissociation, which is thought to contribute to its lower "
      "hypoglycaemia risk, and it has no active metabolites, which matters in renal impairment. It "
      "also has antioxidant and antiplatelet properties of uncertain clinical importance.",
  adult="Standard release: start 40 to 80 mg once daily with breakfast, increasing to 80 mg twice "
        "daily, maximum 320 mg per day in divided doses. Modified release: start 30 mg once daily "
        "with breakfast, increasing at 2-week intervals to a maximum of 120 mg once daily. "
        "Modified-release tablets must be swallowed whole and not crushed or chewed.",
  ped="Not recommended in children.",
  maxd="320 mg per day (standard release); 120 mg per day (modified release).",
  forms=["Tablet 40 mg / 80 mg", "Modified-release tablet 30 mg / 60 mg",
         "Fixed-dose combinations with metformin"],
  se_common=["Hypoglycaemia", "Weight gain", "Nausea", "Abdominal discomfort", "Headache",
             "Dizziness", "Rash"],
  se_serious=["Severe prolonged hypoglycaemia", "Cholestatic jaundice and hepatitis",
              "Severe skin reactions including Stevens-Johnson syndrome and DRESS",
              "Blood dyscrasias: thrombocytopenia, leucopenia, agranulocytosis, aplastic anaemia",
              "Haemolytic anaemia in G6PD deficiency", "Hyponatraemia"],
  contra=["Type 1 diabetes", "Diabetic ketoacidosis", "Sulfonylurea or sulfonamide hypersensitivity",
          "Severe renal impairment", "Severe hepatic impairment",
          "Pregnancy and breastfeeding", "Concurrent miconazole (contraindicated)",
          "G6PD deficiency (relative)"],
  warn="As with all sulfonylureas, hypoglycaemia is the principal risk and it is prolonged, so "
       "patients and families must be educated about recognition and treatment and about the need "
       "for medical assessment rather than self-management alone after a significant episode. "
       "Modified-release tablets must not be split or crushed, because this destroys the release "
       "mechanism and delivers the whole dose at once. Gliclazide is largely hepatically "
       "metabolised to inactive metabolites, which makes it one of the safer sulfonylureas in mild "
       "to moderate renal impairment, though caution and lower doses remain necessary. The dose "
       "should be reviewed before any planned fast, illness or surgery.",
  inter=[("Miconazole, including oral gel", "Markedly potentiates gliclazide with severe hypoglycaemia; contraindicated", "contraindicated"),
         ("Fluconazole and other azoles", "Raise gliclazide levels and hypoglycaemia risk", "major"),
         ("Insulin and other glucose-lowering drugs", "Additive hypoglycaemia", "major"),
         ("Beta blockers", "Mask hypoglycaemia warning symptoms", "major"),
         ("Alcohol", "Prolongs hypoglycaemia and masks its symptoms", "major"),
         ("Co-trimoxazole and fluoroquinolones", "Increase hypoglycaemia risk", "major"),
         ("Corticosteroids, thiazides, antipsychotics", "Raise blood glucose", "moderate"),
         ("Rifampicin and enzyme inducers", "Reduce gliclazide effect", "moderate"),
         ("NSAIDs and warfarin", "Protein binding displacement increases effect", "moderate")],
  food="Take with breakfast and do not skip the meal. Avoid alcohol. Swallow modified-release "
       "tablets whole.",
  preg="Not recommended; insulin is preferred in pregnancy.",
  lact="Not recommended because of the risk of infant hypoglycaemia.",
  organ="Use with caution and at reduced doses in mild to moderate renal impairment; avoid in "
        "severe impairment. Avoid in significant hepatic impairment.",
  store="Below 25 to 30 degrees Celsius in a dry place.",
  od="Overdose causes severe prolonged hypoglycaemia requiring hospital admission, intravenous "
     "glucose, repeated monitoring over 24 to 72 hours and octreotide in refractory cases.",
  monitor="Capillary glucose, HbA1c every 3 to 6 months, weight, renal and liver function, full "
          "blood count if infection or bruising occurs, and hypoglycaemia review at each visit.",
  counsel=["Take it with breakfast and always eat the meal",
           "Swallow modified-release tablets whole; do not break or crush them",
           "Carry sugar or glucose with you in case your blood sugar drops",
           "Low blood sugar from this tablet can last for hours; get medical help after a bad episode",
           "Tell your doctor before any fast, operation or illness so the dose can be adjusted",
           "Never use an oral miconazole gel for mouth thrush while on this tablet; tell your pharmacist"],
  price="Around Rs 40 to 130 for a strip of 10 (80 mg or 60 mg MR).",
  pregnancy_category="US FDA former category C")

D("sitagliptin", "Sitagliptin",
  cls="Dipeptidyl peptidase-4 (DPP-4) inhibitor",
  atc="A10BH01", rx=True, sched="Schedule H",
  alias=["januvia", "istavel", "sitazit"],
  brands_in=["Januvia", "Istavel", "Sitazit", "Zituvia", "Dynaglipt"],
  brands_gl=["Januvia", "Xelevia"],
  treats=["Type 2 diabetes mellitus", "Type 2 diabetes inadequately controlled on metformin"],
  uses="Sitagliptin is a once-daily oral agent added to metformin, or used alone when metformin is "
       "unsuitable, for type 2 diabetes. It lowers HbA1c by about 0.6 to 0.8 percent, is weight "
       "neutral, and carries a very low risk of hypoglycaemia when not combined with a "
       "sulfonylurea or insulin, which makes it attractive in elderly patients and those who must "
       "fast. Its cardiovascular safety has been established, though unlike SGLT2 inhibitors and "
       "GLP-1 agonists it offers no cardiovascular or renal benefit beyond glucose lowering. It is "
       "extremely widely prescribed in India, often in combination tablets.",
  moa="Inhibits dipeptidyl peptidase-4, the enzyme that rapidly degrades the incretin hormones "
      "GLP-1 and GIP released from the gut after a meal. Raising endogenous incretin levels two "
      "to three fold enhances glucose-dependent insulin secretion from beta cells and suppresses "
      "inappropriate glucagon release from alpha cells. Because the incretin effect is "
      "glucose-dependent, insulin is stimulated only when glucose is elevated, which is why "
      "hypoglycaemia is rare.",
  adult="100 mg once daily, with or without food, at any time of day. Reduce to 50 mg daily if "
        "eGFR is 30 to 45 mL/min/1.73 m2, and 25 mg daily if below 30 or on dialysis.",
  ped="Not recommended under 18 years.",
  maxd="100 mg per day.",
  forms=["Tablet 25 mg / 50 mg / 100 mg",
         "Fixed-dose combinations with metformin, dapagliflozin, glimepiride"],
  se_common=["Headache", "Nasopharyngitis and upper respiratory symptoms", "Nausea",
             "Abdominal pain", "Diarrhoea or constipation", "Arthralgia"],
  se_serious=["Acute pancreatitis, including haemorrhagic and necrotising forms",
              "Severe and disabling joint pain, which resolves on stopping the drug",
              "Bullous pemphigoid, an autoimmune blistering skin disease characteristic of the "
              "DPP-4 inhibitor class",
              "Severe hypersensitivity including angioedema, anaphylaxis and Stevens-Johnson "
              "syndrome",
              "Acute kidney injury", "Heart failure (a class concern, more with saxagliptin)"],
  contra=["Sitagliptin hypersensitivity", "Type 1 diabetes", "Diabetic ketoacidosis",
          "History of pancreatitis (relative)"],
  warn="Three class-specific adverse effects deserve attention because they are easy to miss. "
       "Acute pancreatitis presents as severe persistent upper abdominal pain radiating to the "
       "back with vomiting, and the drug should be stopped immediately if suspected and not "
       "restarted. Severe arthralgia can appear anywhere from a day to years after starting and is "
       "often attributed to arthritis until the drug is stopped and the pain resolves. Bullous "
       "pemphigoid causes tense blisters, typically on the limbs and trunk, and requires the drug "
       "to be withdrawn. Sitagliptin does not itself cause hypoglycaemia, but when added to a "
       "sulfonylurea or insulin the dose of those agents usually needs reducing. The dose must be "
       "reduced in renal impairment, which is frequently overlooked.",
  inter=[("Sulfonylureas and insulin", "Increased hypoglycaemia risk; reduce the dose of the sulfonylurea or insulin when adding sitagliptin", "moderate"),
         ("Digoxin", "Small rise in digoxin levels; clinically minor", "minor"),
         ("ACE inhibitors", "Possible additive risk of angioedema", "moderate"),
         ("Ciclosporin", "Modest rise in sitagliptin levels", "minor")],
  food="Can be taken with or without food, at a consistent time each day.",
  preg="Not recommended; insulin or metformin are preferred in pregnancy.",
  lact="Not recommended; limited data.",
  organ="Dose reduction is required in renal impairment: 50 mg daily at eGFR 30 to 45, and 25 mg "
        "daily below 30 or on dialysis. No adjustment for mild to moderate hepatic impairment.",
  store="Below 25 to 30 degrees Celsius in a dry place.",
  od="Single doses up to 800 mg have been tolerated with minor QT changes. Treatment is "
     "supportive; sitagliptin is modestly dialysable.",
  monitor="HbA1c every 3 to 6 months, renal function at baseline and at least annually for dose "
          "adjustment, and direct enquiry about abdominal pain, joint pain and skin blistering.",
  counsel=["Take one tablet daily at the same time, with or without food",
           "Stop and seek urgent help for severe stomach pain that goes through to your back with vomiting",
           "Tell your doctor about new severe joint pain, which may be caused by this tablet and settles when it is stopped",
           "Report any new blisters on the skin",
           "It rarely causes low blood sugar on its own, but can if you also take a sulfonylurea or insulin",
           "Your dose depends on your kidney function, so keep your blood test appointments"],
  price="Around Rs 150 to 400 for a strip of 7 to 10 (100 mg); generics are substantially cheaper "
        "in India.",
  pregnancy_category="US FDA former category B")

D("dapagliflozin", "Dapagliflozin",
  cls="Sodium-glucose co-transporter 2 (SGLT2) inhibitor",
  atc="A10BK01", rx=True, sched="Schedule H",
  alias=["forxiga", "farxiga", "dapa"],
  brands_in=["Forxiga", "Dapanorm", "Sugafit", "Oxra", "Dapamac"],
  brands_gl=["Farxiga", "Forxiga"],
  treats=["Type 2 diabetes mellitus", "Heart failure with reduced ejection fraction",
          "Heart failure with preserved ejection fraction", "Chronic kidney disease",
          "Albuminuric diabetic kidney disease"],
  uses="Dapagliflozin began as a diabetes drug but is now equally important as a treatment for "
       "heart failure and chronic kidney disease, where it reduces hospitalisation, slows renal "
       "decline and improves survival regardless of whether the patient has diabetes. In type 2 "
       "diabetes it lowers HbA1c modestly while also reducing weight and blood pressure. This "
       "triple indication across cardiology, nephrology and diabetology has made it one of the "
       "most important drugs introduced in the last decade.",
  moa="Selectively inhibits SGLT2 in the proximal renal tubule, the transporter responsible for "
      "about 90 percent of filtered glucose reabsorption. Blocking it causes glucosuria of "
      "roughly 50 to 80 g per day, lowering plasma glucose by an insulin-independent mechanism "
      "and producing a mild osmotic diuresis and caloric loss. The cardiorenal benefits appear to "
      "arise separately from glucose lowering, through reduced intraglomerular pressure by "
      "restoring tubuloglomerular feedback, natriuresis with reduced preload and afterload, "
      "improved myocardial energetics and reduced inflammation and fibrosis.",
  adult="Type 2 diabetes: 10 mg once daily, with or without food. Heart failure and chronic "
        "kidney disease: 10 mg once daily. It can be started at eGFR down to 20 to 25 "
        "mL/min/1.73 m2 for cardiorenal indications and continued until dialysis, though its "
        "glucose-lowering effect becomes negligible at low eGFR.",
  ped="Not recommended under 18 years.",
  maxd="10 mg per day.",
  forms=["Tablet 5 mg / 10 mg", "Fixed-dose combinations with metformin, sitagliptin, vildagliptin"],
  se_common=["Genital fungal infection: vulvovaginal candidiasis in women and balanitis in men",
             "Urinary tract infection", "Increased urination", "Thirst", "Mild weight loss",
             "Mild dizziness from volume depletion", "Constipation"],
  se_serious=["Euglycaemic diabetic ketoacidosis, in which ketoacidosis develops with a normal or "
              "only mildly raised blood glucose, so it is easily missed",
              "Fournier gangrene, a necrotising fasciitis of the perineum, which is rare but a "
              "surgical emergency",
              "Volume depletion, hypotension and acute kidney injury, especially with diuretics",
              "Lower limb amputation (a concern raised with canagliflozin)",
              "Severe urinary tract infection and pyelonephritis",
              "Initial dip in eGFR, which is expected and not harmful"],
  contra=["Dapagliflozin hypersensitivity", "Type 1 diabetes (increased ketoacidosis risk; used "
          "only in selected cases under specialist supervision)",
          "Diabetic ketoacidosis", "Pregnancy and breastfeeding",
          "Severe volume depletion until corrected"],
  warn="Euglycaemic diabetic ketoacidosis is the hazard clinicians must actively look for, because "
       "the blood glucose can be normal while the patient is profoundly acidotic. It is "
       "precipitated by fasting, surgery, acute illness, very low carbohydrate intake, alcohol "
       "excess or abrupt insulin reduction, and presents with nausea, vomiting, abdominal pain, "
       "breathlessness and malaise. Patients must be given sick-day rules: stop the drug during "
       "any acute illness with reduced oral intake, vomiting or dehydration, and before planned "
       "surgery, typically 3 days beforehand, and seek urgent testing for ketones rather than "
       "relying on glucose readings. Genital hygiene advice reduces the common fungal infections, "
       "and patients must be told to report perineal pain, swelling or redness with fever "
       "immediately because of Fournier gangrene. An early small fall in eGFR after starting is "
       "expected and should not prompt stopping the drug. Diuretic doses often need reducing when "
       "it is started.",
  inter=[("Diuretics, particularly loop diuretics", "Additive volume depletion, hypotension and risk of acute kidney injury; the diuretic dose often needs reducing", "major"),
         ("Insulin and sulfonylureas", "Increased hypoglycaemia risk; reduce their dose, but avoid cutting insulin too sharply because that precipitates ketoacidosis", "major"),
         ("ACE inhibitors and ARBs", "Additive blood pressure lowering and initial eGFR dip; usually used together deliberately for renal protection", "moderate"),
         ("NSAIDs", "Additive risk of acute kidney injury", "moderate"),
         ("Lithium", "Reduced lithium levels through increased excretion; monitor", "moderate"),
         ("Rifampicin", "Reduces dapagliflozin exposure", "minor")],
  food="Can be taken with or without food. Maintain good fluid intake. Avoid very low carbohydrate "
       "or ketogenic diets and binge alcohol, both of which increase ketoacidosis risk.",
  preg="Contraindicated, particularly in the second and third trimesters, because of effects on "
       "fetal renal development.",
  lact="Contraindicated during breastfeeding.",
  organ="For glucose lowering, efficacy falls as eGFR declines and it is generally not started "
        "for glycaemic purposes below 45 mL/min/1.73 m2. For heart failure and chronic kidney "
        "disease it can be started down to eGFR 20 to 25 and continued below that. No hepatic "
        "adjustment for mild to moderate impairment; use 5 mg in severe impairment.",
  store="Below 30 degrees Celsius in a dry place.",
  od="Overdose increases glucosuria and the risk of volume depletion. Treatment is supportive "
     "with fluid replacement; not dialysable.",
  monitor="Renal function before starting and at 2 to 4 weeks (expect and accept an initial dip), "
          "then periodically; volume status and blood pressure; HbA1c; ketones if the patient is "
          "unwell; and enquiry about genital and urinary symptoms.",
  counsel=["Stop the tablet if you become unwell with vomiting, diarrhoea or cannot eat and drink normally, and restart when you recover",
           "Stop it about three days before planned surgery and tell the surgical team you take it",
           "Seek urgent help for nausea, vomiting, stomach pain or breathlessness even if your sugar reading is normal; this can be a dangerous acid build-up",
           "Go to hospital immediately for pain, swelling or redness around the genitals or back passage with fever",
           "Drink enough fluid, and keep the genital area clean and dry to prevent thrush",
           "Avoid very low carbohydrate or keto diets while on this medicine",
           "A small fall in kidney function on the first blood test is expected and not a reason to stop"],
  price="Around Rs 150 to 400 for a strip of 10 (10 mg); Indian generics have reduced the cost "
        "substantially.",
  pregnancy_category="US FDA former category C; contraindicated in the second and third trimesters")

D("empagliflozin", "Empagliflozin",
  cls="SGLT2 inhibitor",
  atc="A10BK03", rx=True, sched="Schedule H",
  alias=["jardiance", "empa", "gibtulio"],
  brands_in=["Jardiance", "Gibtulio", "Empaglyn", "Ziten-E"],
  brands_gl=["Jardiance"],
  treats=["Type 2 diabetes mellitus", "Heart failure with reduced ejection fraction",
          "Heart failure with preserved ejection fraction", "Chronic kidney disease",
          "Established cardiovascular disease with type 2 diabetes"],
  uses="Empagliflozin was the first glucose-lowering drug shown to reduce cardiovascular death, in "
       "the EMPA-REG OUTCOME trial, and is now used for type 2 diabetes with cardiovascular "
       "disease, for heart failure across the whole ejection fraction range, and for chronic "
       "kidney disease with or without diabetes. Its profile closely parallels dapagliflozin.",
  moa="Selective SGLT2 inhibition in the proximal renal tubule reduces glucose reabsorption and "
      "produces glucosuria, lowering glucose independently of insulin. Cardiorenal protection "
      "comes from natriuresis and reduced preload and afterload, restoration of tubuloglomerular "
      "feedback with lower intraglomerular pressure, a shift in myocardial substrate use toward "
      "ketones and improved cardiac energetics, and reduced inflammation and fibrosis.",
  adult="10 mg once daily in the morning, with or without food; may be increased to 25 mg daily "
        "for additional glucose lowering in type 2 diabetes. For heart failure and chronic kidney "
        "disease the dose is 10 mg once daily.",
  ped="Not recommended under 18 years.",
  maxd="25 mg per day.",
  forms=["Tablet 10 mg / 25 mg", "Fixed-dose combinations with metformin, linagliptin, sitagliptin"],
  se_common=["Genital fungal infection", "Urinary tract infection", "Increased urination",
             "Thirst", "Weight loss", "Dizziness from volume depletion"],
  se_serious=["Euglycaemic diabetic ketoacidosis", "Fournier gangrene",
              "Volume depletion and acute kidney injury", "Severe urinary tract infection",
              "Expected initial eGFR dip", "Severe hypersensitivity"],
  contra=["Empagliflozin hypersensitivity", "Type 1 diabetes (except under specialist supervision)",
          "Diabetic ketoacidosis", "Pregnancy and breastfeeding"],
  warn="The same class precautions as dapagliflozin apply in full: euglycaemic ketoacidosis with "
       "normal glucose readings, sick-day rules for stopping during acute illness and before "
       "surgery, urgent assessment of perineal pain or swelling for Fournier gangrene, genital "
       "hygiene advice for recurrent thrush, and reduction of diuretic doses when starting. An "
       "early dip in eGFR is expected and not a reason to stop.",
  inter=[("Diuretics", "Additive volume depletion and hypotension; reduce the diuretic dose", "major"),
         ("Insulin and sulfonylureas", "Increased hypoglycaemia risk; reduce their dose carefully without cutting insulin excessively", "major"),
         ("ACE inhibitors and ARBs", "Additive blood pressure effect; generally used together intentionally", "moderate"),
         ("NSAIDs", "Additive acute kidney injury risk", "moderate"),
         ("Lithium", "Reduced lithium levels", "moderate")],
  food="Can be taken with or without food; morning dosing reduces nocturia. Avoid ketogenic diets "
       "and binge alcohol.",
  preg="Contraindicated.", lact="Contraindicated.",
  organ="Can be started for cardiorenal indications down to eGFR 20 mL/min/1.73 m2 and continued "
        "below that; glucose-lowering efficacy is limited below eGFR 45. Use with caution in "
        "severe hepatic impairment.",
  store="Below 30 degrees Celsius in a dry place.",
  od="Overdose increases glucosuria and volume depletion; treatment is supportive. Not dialysable.",
  monitor="Renal function at baseline, at 2 to 4 weeks and periodically; blood pressure and volume "
          "status; HbA1c; ketones during illness; genital and urinary symptoms.",
  counsel=["Take it in the morning to reduce getting up at night to pass urine",
           "Pause it during illness with vomiting or poor intake, and before surgery, then restart when well",
           "Seek urgent care for vomiting, stomach pain or breathlessness even with normal sugars",
           "Go to hospital at once for genital or perineal pain, swelling or redness with fever",
           "Keep well hydrated and keep the genital area clean and dry",
           "A small drop in kidney function at the first check is expected"],
  price="Around Rs 150 to 400 for a strip of 10 (10 mg).",
  pregnancy_category="US FDA former category C; contraindicated in the second and third trimesters")

D("pioglitazone", "Pioglitazone",
  cls="Thiazolidinedione (PPAR-gamma agonist)",
  atc="A10BG03", rx=True, sched="Schedule H",
  alias=["pioz", "actos", "pioglit"],
  brands_in=["Pioz", "Pioglit", "Piozone", "Pioglar"],
  brands_gl=["Actos"],
  treats=["Type 2 diabetes mellitus with marked insulin resistance",
          "Non-alcoholic steatohepatitis (off-label but evidence-supported)",
          "Insulin resistance syndromes", "Secondary stroke prevention in insulin-resistant patients"],
  uses="Pioglitazone is a true insulin sensitiser, which gives it a distinctive place in type 2 "
       "diabetes for patients with marked insulin resistance, and it produces a durable "
       "improvement in glycaemic control without hypoglycaemia. It is also the best-evidenced "
       "pharmacological treatment for non-alcoholic steatohepatitis and has shown benefit in "
       "secondary stroke prevention in insulin-resistant patients. Its use is limited by weight "
       "gain, fluid retention, heart failure risk, fractures and historical concerns about bladder "
       "cancer; in India it was briefly banned in 2013 before the suspension was lifted.",
  moa="Activates peroxisome proliferator-activated receptor gamma, a nuclear transcription factor "
      "predominantly expressed in adipose tissue. This alters transcription of genes governing "
      "glucose and lipid metabolism: it promotes differentiation of subcutaneous adipocytes and "
      "shifts fat from visceral and ectopic sites, reduces circulating free fatty acids, increases "
      "adiponectin and decreases resistin and TNF-alpha, and thereby improves insulin sensitivity "
      "in muscle and liver. Effects require gene transcription, so the clinical response takes 6 "
      "to 12 weeks to appear fully. PPAR-gamma activation in the renal collecting duct increases "
      "sodium reabsorption, which explains the fluid retention and oedema.",
  adult="Start 15 mg once daily, increasing to 30 mg and if needed 45 mg once daily. Take with or "
        "without food. The full effect takes 2 to 3 months, so the dose should not be escalated "
        "quickly. Review response at 3 to 6 months and stop if there is no meaningful benefit.",
  ped="Not recommended under 18 years.",
  maxd="45 mg per day; 15 mg per day when combined with gemfibrozil.",
  forms=["Tablet 5 mg / 7.5 mg / 15 mg / 30 mg",
         "Fixed-dose combinations with metformin, glimepiride"],
  se_common=["Weight gain, typically 2 to 4 kg", "Peripheral oedema and ankle swelling",
             "Mild anaemia from haemodilution", "Headache", "Upper respiratory infection",
             "Myalgia"],
  se_serious=["Congestive heart failure precipitated or worsened by fluid retention, which is the "
              "principal safety concern",
              "Increased risk of distal fractures, particularly in postmenopausal women",
              "Bladder cancer, a small increased risk reported in some but not all studies",
              "Macular oedema with visual blurring",
              "Hepatotoxicity (far less than with the withdrawn troglitazone, but monitoring is advised)",
              "Ovulation resumption in anovulatory women, with unintended pregnancy"],
  contra=["Heart failure of any severity, or a history of it",
          "Active bladder cancer or a history of bladder cancer",
          "Uninvestigated macroscopic haematuria",
          "Active liver disease or ALT more than 2.5 times the upper limit of normal",
          "Diabetic ketoacidosis", "Pregnancy and breastfeeding",
          "Pioglitazone hypersensitivity"],
  warn="Fluid retention is the mechanism behind most of pioglitazone's problems: it causes oedema "
       "in up to 5 percent of patients alone and more when combined with insulin, and it can "
       "precipitate frank heart failure, which is why it is contraindicated in any degree of heart "
       "failure and why patients must be told to report breathlessness, rapid weight gain or "
       "swelling. Fracture risk rises, mainly in distal bones of postmenopausal women, so bone "
       "health should be considered before starting in that group. The bladder cancer signal, "
       "though small and not confirmed in all datasets, means it should not be used in anyone with "
       "a history of bladder cancer or unexplained haematuria, and new haematuria during treatment "
       "needs investigation. In women with polycystic ovary syndrome, improving insulin "
       "sensitivity can restore ovulation unexpectedly, so contraception should be discussed. "
       "Liver enzymes should be checked before starting and periodically.",
  boxed="Thiazolidinediones, including pioglitazone, cause or exacerbate congestive heart failure "
        "in some patients. After initiation and after dose increases, monitor carefully for signs "
        "and symptoms of heart failure. If these develop, manage the heart failure according to "
        "standards of care and consider discontinuation or dose reduction. Pioglitazone is not "
        "recommended in patients with symptomatic heart failure and is contraindicated in "
        "established NYHA class III or IV heart failure.",
  inter=[("Insulin", "Markedly increased risk of oedema and heart failure; combine with caution and at reduced insulin dose", "major"),
         ("Gemfibrozil", "Strong CYP2C8 inhibition more than doubles pioglitazone exposure; limit pioglitazone to 15 mg daily", "major"),
         ("Rifampicin", "CYP2C8 induction substantially reduces pioglitazone levels and effect", "moderate"),
         ("NSAIDs", "Additive fluid retention", "moderate"),
         ("Oral contraceptives", "Possible reduced contraceptive levels", "moderate"),
         ("Sulfonylureas and insulin", "Hypoglycaemia risk from the combination", "moderate")],
  food="Can be taken with or without food. Alcohol in excess should be avoided because of hepatic "
       "risk.",
  preg="Not recommended in pregnancy.", lact="Not recommended during breastfeeding.",
  organ="No dose adjustment for renal impairment, which is an advantage in chronic kidney disease, "
        "but avoid if the patient is on dialysis with fluid overload. Contraindicated in active "
        "liver disease; check ALT before starting and periodically.",
  store="Below 30 degrees Celsius in a dry place.",
  od="Overdose experience is limited; expect oedema and no hypoglycaemia. Treatment is supportive.",
  monitor="Weight and ankle oedema at every visit, symptoms of heart failure, ALT before starting "
          "and periodically, HbA1c at 3 and 6 months to confirm benefit before continuing, "
          "haemoglobin, fracture risk assessment in postmenopausal women, and investigation of any "
          "haematuria.",
  counsel=["It takes two to three months to work fully, so be patient with it",
           "Weigh yourself regularly and tell your doctor about rapid weight gain, swollen ankles or breathlessness",
           "Report any blood in the urine or new difficulty passing urine",
           "Report blurred vision",
           "If you have polycystic ovary syndrome, this tablet may restart your ovulation, so use contraception if you do not want to conceive",
           "It does not cause low blood sugar on its own",
           "Keep your liver blood test appointments"],
  price="Around Rs 30 to 110 for a strip of 10 (15 mg).",
  pregnancy_category="US FDA former category C")

D("insulin_glargine", "Insulin glargine",
  cls="Long-acting basal insulin analogue",
  atc="A10AE04", rx=True, sched="Schedule H",
  alias=["lantus", "basalog", "glaritus", "toujeo"],
  brands_in=["Lantus", "Basalog", "Glaritus", "Basugine", "Toujeo"],
  brands_gl=["Lantus", "Toujeo", "Basaglar", "Semglee"],
  treats=["Type 1 diabetes mellitus", "Type 2 diabetes mellitus requiring insulin",
          "Gestational diabetes not controlled by diet or metformin", "Steroid-induced diabetes",
          "Diabetes in chronic kidney disease where oral agents are unsuitable"],
  uses="Insulin glargine is a once-daily basal insulin that provides a flat background insulin "
       "level for about 24 hours, controlling fasting glucose and hepatic glucose output. It is "
       "used in type 1 diabetes as part of a basal-bolus regimen with a rapid-acting insulin at "
       "meals, and in type 2 diabetes when oral agents no longer achieve target control. Compared "
       "with NPH insulin it produces less nocturnal hypoglycaemia and needs no resuspension.",
  moa="Insulin glargine is a recombinant human insulin analogue in which asparagine at A21 is "
      "replaced by glycine and two arginine residues are added at the B-chain C-terminus. These "
      "changes shift the isoelectric point to neutral pH, so the clear acidic solution "
      "microprecipitates on contact with subcutaneous tissue and dissolves slowly from that depot, "
      "giving a peakless profile over roughly 24 hours. Once absorbed it acts on the insulin "
      "receptor exactly like human insulin: promoting glucose uptake into muscle and fat, "
      "suppressing hepatic gluconeogenesis and glycogenolysis, inhibiting lipolysis and "
      "proteolysis, and promoting glycogen and protein synthesis.",
  adult="Type 2 diabetes starting basal insulin: 10 units once daily, or 0.1 to 0.2 units/kg, at "
        "the same time each day, titrated by 2 units every 3 days until the fasting glucose "
        "reaches target. Type 1 diabetes: basal insulin provides about 40 to 50 percent of the "
        "total daily dose, with the remainder as mealtime rapid-acting insulin. Rotate injection "
        "sites within the same region. Never mix glargine in a syringe with another insulin.",
  ped="Children with type 1 diabetes from 2 years of age, dosed by weight and titrated by the "
      "diabetes team. Insulin dosing for a child must be set and adjusted by the treating "
      "paediatric diabetes service, not estimated from general information.",
  maxd="No fixed maximum; the dose is whatever achieves target fasting glucose without "
       "hypoglycaemia, and requirements vary enormously between individuals.",
  forms=["Prefilled pen 100 units/mL (3 mL)", "Vial 100 units/mL (10 mL)",
         "Concentrated pen 300 units/mL (Toujeo)", "Cartridge for reusable pen"],
  se_common=["Hypoglycaemia", "Injection site reactions: redness, itching, swelling",
             "Lipohypertrophy at repeatedly used injection sites", "Weight gain",
             "Transient oedema on starting insulin", "Blurred vision as glucose control improves"],
  se_serious=["Severe hypoglycaemia with seizures, coma and, rarely, death",
              "Hypokalaemia, particularly when correcting hyperglycaemia rapidly",
              "Severe hypersensitivity and anaphylaxis (rare)",
              "Lipoatrophy", "Worsening of diabetic retinopathy with very rapid improvement in control",
              "Medication errors from confusing insulin concentrations or products"],
  contra=["Hypoglycaemia", "Insulin glargine hypersensitivity",
          "Not for intravenous use, and not for diabetic ketoacidosis, which requires soluble "
          "regular insulin by infusion"],
  warn="Hypoglycaemia is the principal risk and is more likely with missed meals, unaccustomed "
       "exercise, alcohol, dose errors, and in renal or hepatic impairment or hypothyroidism. "
       "Patients need structured education: how to inject, how to rotate sites, how to recognise "
       "and treat low glucose, what to do on sick days, and never to stop insulin during illness "
       "in type 1 diabetes, because omission precipitates ketoacidosis. Injection sites must be "
       "rotated systematically, because lipohypertrophy at a favourite site makes absorption "
       "erratic and is a common hidden cause of unexplained glucose swings. Device and "
       "concentration confusion is a recognised source of serious error, so patients should be "
       "shown their specific pen and told not to transfer insulin from a 300 units/mL pen into a "
       "syringe. Insulin must never be shared between people, and pens are single-patient devices "
       "even if the needle is changed. Cold insulin stings, so an in-use pen is kept at room "
       "temperature.",
  inter=[("Sulfonylureas, meglitinides, GLP-1 agonists, SGLT2 inhibitors", "Additive glucose lowering; insulin dose usually needs reducing", "major"),
         ("Beta blockers", "Mask the adrenergic warning symptoms of hypoglycaemia and may prolong it", "major"),
         ("Alcohol", "Unpredictable effect, often delayed hypoglycaemia several hours later", "major"),
         ("Corticosteroids", "Substantially raise insulin requirements; anticipate dose increases when steroids start and reductions when they stop", "major"),
         ("Thiazide and loop diuretics, thyroid hormone, antipsychotics, oral contraceptives", "Raise blood glucose and insulin requirements", "moderate"),
         ("ACE inhibitors, ARBs, fibrates, fluoxetine, MAO inhibitors", "May enhance glucose lowering", "moderate"),
         ("Pioglitazone", "Increased risk of oedema and heart failure in combination", "major")],
  food="Insulin glargine is not linked to meals and can be given at any consistent time of day. "
       "Meal timing matters for the mealtime insulin in a basal-bolus regimen. Alcohol should be "
       "taken with food if at all, because it can cause delayed hypoglycaemia overnight.",
  preg="Insulin is the treatment of choice for diabetes in pregnancy, and glargine has "
       "accumulating reassuring data, although isophane (NPH) insulin and insulin detemir have "
       "longer track records. Requirements change markedly through pregnancy and fall abruptly "
       "after delivery, so close specialist supervision is essential.",
  lact="Compatible with breastfeeding. Insulin is a protein and is digested in the infant gut. "
       "Breastfeeding lowers maternal glucose, so a snack before or during feeds may be needed.",
  organ="Insulin requirements fall in renal impairment because renal insulin clearance declines, "
        "and in hepatic impairment because gluconeogenesis falls. Doses must be reduced and "
        "titrated with extra care, as hypoglycaemia risk is substantially higher.",
  store="Unopened pens and vials: refrigerate at 2 to 8 degrees Celsius and do not freeze; discard "
        "if frozen. In use: keep at room temperature below 25 to 30 degrees Celsius, away from "
        "direct sunlight and heat, and discard 28 days after first use whether or not insulin "
        "remains. Do not use if the solution is cloudy, discoloured or contains particles, since "
        "glargine should be completely clear. In the Indian summer an insulated pouch or a clay "
        "pot method helps during travel; never place insulin in a freezer compartment.",
  od="Overdose causes severe hypoglycaemia, which may be prolonged because of the 24-hour action "
     "profile. Mild episodes are treated with oral fast-acting carbohydrate; severe episodes with "
     "intramuscular glucagon or intravenous dextrose, followed by prolonged observation and "
     "repeated glucose monitoring, because a large glargine overdose can cause recurrent "
     "hypoglycaemia over many hours and requires hospital admission.",
  monitor="Capillary or continuous glucose monitoring, particularly fasting glucose for basal "
          "titration; HbA1c every 3 months; weight; injection sites examined for lipohypertrophy "
          "at least annually; renal function; and review of hypoglycaemia frequency and awareness "
          "at every visit.",
  counsel=["Inject it at the same time every day; it covers about 24 hours",
           "Rotate injection sites within the same area, and let your nurse examine your sites; lumps make the insulin work unpredictably",
           "Always carry fast-acting sugar, and tell family and colleagues how to help if you are confused or unresponsive",
           "Never stop your insulin when you are ill, even if you cannot eat; contact your diabetes team and check ketones",
           "An in-use pen stays at room temperature and is discarded after 28 days; spares go in the fridge, never the freezer",
           "Never share a pen with anyone else",
           "This insulin is clear; do not use it if it looks cloudy"],
  price="Around Rs 300 to 900 per 3 mL pen or cartridge depending on brand.",
  pregnancy_category="US FDA former category B")

D("insulin_regular", "Regular (soluble) human insulin",
  cls="Short-acting human insulin",
  atc="A10AB01", rx=True, sched="Schedule H",
  alias=["actrapid", "human actrapid", "huminsulin r", "soluble insulin", "plain insulin"],
  brands_in=["Actrapid", "Huminsulin R", "Insugen-R", "Wosulin-R"],
  brands_gl=["Humulin R", "Novolin R"],
  treats=["Diabetic ketoacidosis", "Hyperosmolar hyperglycaemic state", "Type 1 diabetes",
          "Type 2 diabetes requiring mealtime insulin", "Hyperkalaemia (with dextrose)",
          "Perioperative and intensive care glucose control", "Gestational diabetes"],
  uses="Regular soluble human insulin is the insulin used intravenously, which makes it the "
       "essential drug for diabetic ketoacidosis, hyperosmolar hyperglycaemic state, perioperative "
       "and intensive care glucose management, and for treating hyperkalaemia in combination with "
       "dextrose. Subcutaneously it serves as mealtime insulin, taken 30 minutes before meals, and "
       "it is widely used in India because it is inexpensive and available as premixed "
       "preparations with isophane insulin.",
  moa="Identical in structure to endogenous human insulin, produced by recombinant DNA technology. "
      "It binds the insulin receptor, triggering tyrosine kinase autophosphorylation and the "
      "IRS-PI3K-Akt cascade, which translocates GLUT4 transporters to the membrane in muscle and "
      "adipose tissue to take up glucose, suppresses hepatic gluconeogenesis and glycogenolysis, "
      "inhibits lipolysis and ketogenesis, and drives potassium into cells, which is the basis of "
      "its use in hyperkalaemia. Subcutaneously it forms hexamers that must dissociate before "
      "absorption, giving an onset of about 30 minutes, a peak at 2 to 4 hours and a duration of 6 "
      "to 8 hours, hence the need to inject half an hour before eating.",
  adult="Subcutaneous mealtime dosing: individualised, typically 4 to 10 units before each main "
        "meal, injected 30 minutes beforehand. Diabetic ketoacidosis: intravenous infusion at 0.1 "
        "units/kg/hour, with or without an initial bolus, titrated against hourly glucose and "
        "ketone measurement according to local protocol, alongside fluid and potassium "
        "replacement. Hyperkalaemia: 10 units in 25 to 50 g of dextrose intravenously, with "
        "glucose monitoring for several hours afterwards.",
  ped="Dosing by weight and set by the paediatric diabetes team. For diabetic ketoacidosis in "
      "children, infusion rates are usually 0.05 to 0.1 units/kg/hour with strict protocol "
      "adherence because of the risk of cerebral oedema with overly rapid correction.",
  maxd="No fixed maximum; titrated to effect.",
  forms=["Vial 40 units/mL (older Indian strength)", "Vial 100 units/mL",
         "Prefilled pen 100 units/mL", "Cartridge",
         "Premixed with isophane insulin as 30/70 or 50/50"],
  se_common=["Hypoglycaemia", "Injection site reactions", "Lipohypertrophy", "Weight gain",
             "Transient oedema on starting", "Blurred vision as control improves"],
  se_serious=["Severe hypoglycaemia with seizures and coma",
              "Hypokalaemia, especially during ketoacidosis treatment, which must be anticipated "
              "and replaced",
              "Cerebral oedema during overly rapid correction of ketoacidosis in children",
              "Anaphylaxis (rare)", "Medication errors from the coexistence of 40 units/mL and "
              "100 units/mL strengths and from syringe and pen mismatches"],
  contra=["Hypoglycaemia", "Insulin hypersensitivity"],
  warn="The coexistence in India of 40 units/mL vials and 100 units/mL vials and pens is a "
       "recognised source of serious dosing errors, and patients must be shown that a U-40 syringe "
       "and a U-100 vial are not interchangeable; mismatching them produces a 2.5-fold overdose or "
       "underdose. Timing matters: regular insulin must be injected about 30 minutes before eating, "
       "and injecting immediately before or after a meal causes poor postprandial control followed "
       "by late hypoglycaemia. In diabetic ketoacidosis, potassium must be monitored and replaced "
       "because insulin drives potassium intracellularly, and the glucose infusion must be started "
       "once blood glucose falls so that insulin can continue to clear ketones. Insulin must never "
       "be omitted during illness in type 1 diabetes. Premixed insulins require careful "
       "resuspension by gentle rolling, not shaking.",
  inter=[("Other glucose-lowering drugs", "Additive hypoglycaemia; reduce doses", "major"),
         ("Beta blockers", "Mask hypoglycaemia warning symptoms and may prolong episodes", "major"),
         ("Alcohol", "Unpredictable, often delayed hypoglycaemia", "major"),
         ("Corticosteroids", "Raise insulin requirements substantially", "major"),
         ("Thiazides, thyroid hormone, antipsychotics, sympathomimetics", "Raise glucose and insulin requirements", "moderate"),
         ("ACE inhibitors, fibrates, MAO inhibitors, salicylates", "May enhance glucose lowering", "moderate")],
  food="Inject 30 minutes before a meal and eat the meal. If a meal is delayed, the injection "
       "should be delayed too. Alcohol should be taken with food because of delayed hypoglycaemia.",
  preg="Insulin is the treatment of choice in pregnancy, and regular human insulin has the longest "
       "safety record. Requirements rise through pregnancy and fall sharply after delivery.",
  lact="Compatible with breastfeeding.",
  organ="Requirements fall in renal and hepatic impairment; reduce doses and monitor closely.",
  store="Unopened: refrigerate at 2 to 8 degrees Celsius, do not freeze. In use: room temperature "
        "below 25 to 30 degrees Celsius away from heat and sunlight, discard after 28 days. Regular "
        "insulin should be clear and colourless; discard if cloudy or discoloured. Premixed "
        "insulins are uniformly cloudy and must be gently rolled, not shaken, before each dose.",
  od="Overdose causes hypoglycaemia, treated with oral carbohydrate if the patient is alert, or "
     "intramuscular glucagon or intravenous dextrose if not, followed by continued monitoring and "
     "carbohydrate intake. A large subcutaneous overdose can cause hypoglycaemia lasting many "
     "hours and requires hospital admission.",
  monitor="Capillary glucose before meals and at bedtime, HbA1c every 3 months, potassium during "
          "ketoacidosis treatment, weight, injection sites, and hypoglycaemia frequency and "
          "awareness.",
  counsel=["Inject it half an hour before your meal, and make sure you eat",
           "Check that your syringe matches your insulin strength; U-40 and U-100 are not interchangeable",
           "Carry fast-acting sugar at all times and teach your family what to do if you become confused",
           "Never stop insulin when you are ill; contact your diabetes team instead",
           "Roll premixed cloudy insulin gently between your palms; never shake it",
           "Rotate your injection sites to prevent lumps",
           "Keep spare insulin in the fridge, never the freezer, and use an insulated pouch when travelling in the heat"],
  price="Around Rs 130 to 350 per vial or cartridge, considerably cheaper than analogue insulins.",
  pregnancy_category="US FDA former category B")

D("ors", "Oral Rehydration Salts (ORS)",
  cls="Oral rehydration therapy (electrolyte and glucose replacement)",
  atc="A07CA", rx=False, sched="OTC",
  alias=["ors", "oral rehydration solution", "electral", "walyte", "dioralyte"],
  brands_in=["Electral", "Walyte", "Enerzal (sports, not ORS)", "ORS WHO formula", "Prolyte"],
  brands_gl=["Dioralyte", "Pedialyte", "Hydralyte"],
  treats=["Acute diarrhoea in children and adults", "Dehydration from vomiting",
          "Cholera", "Gastroenteritis", "Heat exhaustion and fluid loss",
          "Maintenance of hydration during illness"],
  uses="Oral rehydration salts are the single most important treatment for acute diarrhoea and the "
       "intervention that has saved more children's lives than almost any other. Low-osmolarity "
       "ORS corrects dehydration and replaces electrolytes, and together with zinc "
       "supplementation it is the complete standard treatment for childhood diarrhoea. Antibiotics "
       "and antimotility drugs are unnecessary and often harmful in most cases of acute diarrhoea; "
       "ORS and zinc are what actually matter.",
  moa="ORS exploits the sodium-glucose co-transporter SGLT1 in the small intestinal brush border, "
      "which remains functional even when secretory diarrhoea is at its height. Glucose and sodium "
      "are absorbed together in a one-to-one ratio, and water follows osmotically. This coupled "
      "transport allows fluid absorption to continue despite ongoing secretion, which is why oral "
      "therapy works in cholera. The reduced-osmolarity WHO formula, with 75 mmol/L sodium and 75 "
      "mmol/L glucose and a total osmolarity of 245 mOsm/L, replaced the earlier higher-osmolarity "
      "formula because it reduces stool output, vomiting and the need for intravenous fluids.",
  adult="Dissolve one sachet in exactly the stated volume of clean or boiled-and-cooled water, "
        "usually 200 mL or 1 litre depending on the product. Adults: 200 to 400 mL after each "
        "loose stool, drinking freely to thirst. Continue until the diarrhoea stops. Use the "
        "solution within 24 hours and discard the remainder.",
  ped="Under 2 years: 50 to 100 mL (about a quarter to half a large cup) after each loose stool, "
      "given in small frequent sips or by spoon. Age 2 to 10: 100 to 200 mL after each loose "
      "stool. Over 10 years: as much as wanted. For established dehydration, WHO Plan B gives 75 "
      "mL/kg over 4 hours. Breastfeeding must continue throughout, and feeding should resume as "
      "soon as the child will eat. Zinc 20 mg daily (10 mg under 6 months) for 14 days should be "
      "given alongside, which shortens the illness and reduces recurrence over the following "
      "months.",
  maxd="No fixed maximum; given to replace losses and to thirst.",
  forms=["Sachet of powder for 200 mL or 1 litre", "Ready-to-drink solution",
         "ORS with zinc co-pack", "Flavoured sachets"],
  se_common=["Mild nausea", "Vomiting if drunk too quickly, which is why small frequent sips are "
             "advised", "Mildly salty taste"],
  se_serious=["Hypernatraemia from preparing the solution with too little water, which is the main "
              "real hazard, especially in infants",
              "Water intoxication and hyponatraemia from preparing it far too dilute or giving "
              "plain water only",
              "Fluid overload in severe renal or cardiac failure"],
  contra=["Paralytic ileus or intestinal obstruction",
          "Persistent vomiting preventing any oral intake, which requires intravenous fluids",
          "Severe dehydration with shock, lethargy or inability to drink, which requires immediate "
          "intravenous fluids",
          "Anuria or severe renal failure"],
  warn="The correct water volume is critical: making ORS too concentrated causes hypernatraemia, "
       "which can be dangerous in infants, and making it too dilute defeats the sodium-glucose "
       "coupling. The sachet must be dissolved in the volume printed on it, measured rather than "
       "guessed, using clean or boiled and cooled water, and never in milk, juice or a fizzy drink. "
       "Commercial glucose or electrolyte sports drinks are not ORS: their sodium content is far "
       "too low and their sugar content too high, and they can worsen osmotic diarrhoea. A child "
       "with sunken eyes, no tears, very dry mouth, skin that stays pinched, reduced urine output, "
       "lethargy, inability to drink, blood in the stool, persistent vomiting or high fever needs "
       "medical assessment and may need intravenous fluids rather than ORS alone. Feeding, "
       "including breastfeeding, must continue during diarrhoea; withholding food prolongs the "
       "illness.",
  inter=[("Antimotility drugs such as loperamide in children", "Not recommended in young children with acute diarrhoea; risk of ileus and masking fluid loss", "major"),
         ("Potassium-sparing diuretics and ACE inhibitors", "ORS contains potassium; consider in renal impairment", "moderate"),
         ("Milk or juice as the diluent", "Alters osmolarity and electrolyte content; use water only", "moderate")],
  food="Continue normal feeding and breastfeeding throughout the illness. Give easily digestible "
       "foods such as rice, khichdi, curd, banana and well-cooked vegetables. Avoid very sugary "
       "drinks, which worsen diarrhoea. Prepare ORS with water only.",
  preg="Safe and recommended in pregnancy for diarrhoea and dehydration.",
  lact="Safe; breastfeeding should continue and be increased during the illness.",
  organ="Use with caution in severe renal impairment and in heart failure because of the sodium "
        "and potassium content and fluid volume.",
  store="Store sachets below 30 degrees Celsius in a dry place. Once prepared, keep the solution "
        "covered, use within 24 hours, and discard any remaining; do not refrigerate for longer "
        "use or store it in an open container.",
  od="Excessive ORS can cause hypernatraemia and fluid overload, particularly if prepared too "
     "concentrated. Treatment is to stop ORS, give plain water or breast milk, and seek medical "
     "assessment if the child is irritable, puffy or passing little urine.",
  monitor="Hydration status: urine output, alertness, thirst, skin turgor, moist mouth and, in "
          "infants, the fontanelle and number of wet nappies. Weight in children. Review if "
          "diarrhoea lasts beyond 3 to 5 days, or sooner for any warning sign.",
  counsel=["Dissolve the whole sachet in exactly the amount of water written on it; never guess, and never use milk or juice",
           "Give it in small frequent sips, which prevents vomiting",
           "Keep breastfeeding and keep offering food; starving a child with diarrhoea makes it last longer",
           "Give zinc daily for 14 days alongside ORS for a child; it shortens the illness",
           "Sports and glucose drinks are not ORS and can make diarrhoea worse",
           "Go to a doctor urgently if there is blood in the stool, repeated vomiting, a sunken or very sleepy child, no urine for many hours, or the child cannot drink",
           "Throw away any solution left after 24 hours and make it fresh"],
  price="Around Rs 10 to 25 per 1 litre sachet.")
