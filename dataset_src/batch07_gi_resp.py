"""Batch 07 - Gastrointestinal, respiratory and antihistamine agents."""
from _schema import D

D("omeprazole", "Omeprazole",
  cls="Proton pump inhibitor", atc="A02BC01", rx=False, sched="Schedule H (low strength OTC)",
  alias=["omez", "prilosec", "ocid"],
  brands_in=["Omez", "Ocid", "Omecip", "Zoltum"], brands_gl=["Prilosec", "Losec"],
  treats=["Gastro-oesophageal reflux disease (GERD)", "Peptic ulcer disease", "Duodenal and gastric ulcer",
          "Helicobacter pylori eradication (with antibiotics)", "Zollinger-Ellison syndrome",
          "NSAID-induced ulcer prevention", "Erosive oesophagitis", "Dyspepsia"],
  uses="Omeprazole suppresses gastric acid production and is used for acid reflux, heartburn, "
       "stomach and duodenal ulcers, to protect the stomach in people who must take NSAIDs, and as "
       "part of triple therapy to eradicate Helicobacter pylori. It is far more effective than "
       "antacids or H2 blockers for healing oesophagitis and ulcers.",
  moa="Omeprazole is an acid-activated prodrug that accumulates in the acidic canaliculus of the "
      "gastric parietal cell, where it is converted to a sulfenamide that forms an irreversible "
      "covalent bond with cysteine residues on the H+/K+ ATPase proton pump. Because the bond is "
      "covalent, acid suppression lasts far longer than the drug's 1-hour plasma half-life, and "
      "recovery requires synthesis of new pumps, which is why once-daily dosing works and why full "
      "effect takes 3 to 5 days to establish.",
  adult="GERD and ulcers: 20 mg once daily for 4 to 8 weeks. Severe oesophagitis: 40 mg daily. "
        "Helicobacter pylori: 20 mg twice daily for 14 days with two antibiotics. NSAID ulcer "
        "prevention: 20 mg daily. Zollinger-Ellison syndrome: 60 mg daily or more. Take 30 to 60 "
        "minutes before the first meal of the day, because the drug only inhibits pumps that are "
        "actively secreting.",
  ped="Children over 1 year: 0.7 to 1.4 mg/kg once daily, or by weight band (10 mg for 10 to 20 kg, "
      "20 mg above 20 kg). Confirm the dose with a paediatrician.",
  maxd="40 mg daily for routine use; higher under specialist supervision.",
  forms=["Capsule 10 mg / 20 mg / 40 mg", "Enteric-coated tablet", "Injection 40 mg",
         "Combination with domperidone (Omez-D)"],
  se_common=["Headache", "Diarrhoea or constipation", "Abdominal pain", "Nausea", "Flatulence",
             "Dizziness", "Rash"],
  se_serious=["Hypomagnesaemia with long-term use, causing cramps, arrhythmia and seizures",
              "Vitamin B12 deficiency with prolonged use", "Iron deficiency",
              "Increased risk of Clostridioides difficile infection and community-acquired pneumonia",
              "Acute interstitial nephritis and chronic kidney disease",
              "Increased fracture risk with long-term high-dose use",
              "Subacute cutaneous lupus erythematosus", "Fundic gland polyps",
              "Rebound acid hypersecretion on stopping abruptly after long use",
              "Masking of gastric cancer symptoms"],
  contra=["Omeprazole or benzimidazole hypersensitivity", "Concurrent rilpivirine or atazanavir",
          "Undiagnosed alarm symptoms until investigated"],
  warn="Proton pump inhibitors are among the most over-prescribed medicines in India and are often "
       "continued indefinitely without review, which is where the long-term risks arise. They "
       "should be used at the lowest effective dose for a defined period, with a documented reason "
       "for continuing beyond 8 weeks. Alarm symptoms including weight loss, difficulty or painful "
       "swallowing, vomiting, anaemia, a palpable mass or persistent vomiting must be investigated "
       "by endoscopy rather than masked with acid suppression, because omeprazole can relieve the "
       "symptoms of gastric cancer and delay diagnosis. Timing matters greatly and is frequently "
       "got wrong: the tablet must be taken 30 to 60 minutes before food, not after a meal or at "
       "bedtime on an empty stomach. Stopping after months of use often causes rebound acid "
       "symptoms, so tapering helps. Omeprazole is a CYP2C19 inhibitor and reduces the activation "
       "of clopidogrel, so pantoprazole or rabeprazole are preferred in patients on clopidogrel.",
  inter=[("Clopidogrel", "Omeprazole inhibits CYP2C19 and reduces conversion of clopidogrel to its active form, potentially reducing antiplatelet protection; use pantoprazole or rabeprazole instead", "major"),
         ("Atazanavir, rilpivirine, nelfinavir", "Markedly reduced antiretroviral absorption; contraindicated", "contraindicated"),
         ("Ketoconazole and itraconazole capsules", "Reduced absorption because they need gastric acid; treatment can fail", "major"),
         ("Methotrexate", "Reduced clearance and increased toxicity at high doses", "major"),
         ("Warfarin", "INR may rise; monitor", "moderate"),
         ("Phenytoin and diazepam", "Raised levels through CYP2C19 inhibition", "moderate"),
         ("Iron and vitamin B12", "Reduced absorption over the long term", "moderate"),
         ("Digoxin", "Modestly raised digoxin levels", "moderate"),
         ("Citalopram and escitalopram", "Raised levels and QT risk", "moderate")],
  food="Take 30 to 60 minutes before the first meal of the day. Swallow capsules whole; the "
       "enteric coating protects the drug from stomach acid. Avoiding late heavy meals, spicy and "
       "fatty food, alcohol, smoking and lying down soon after eating helps reflux as much as the "
       "tablet does.",
  preg="Considered acceptable in pregnancy when needed for significant reflux; extensive data have "
       "not shown an increase in malformations.",
  lact="Compatible with breastfeeding; minimal amounts in milk.",
  organ="No adjustment for renal impairment. Reduce the dose to 10 to 20 mg daily in severe "
        "hepatic impairment.",
  store="Below 25 to 30 degrees Celsius in a dry place; keep capsules in the blister as they are "
        "moisture-sensitive.",
  od="Overdose causes confusion, drowsiness, blurred vision, tachycardia, nausea and headache. "
     "Treatment is supportive; not dialysable.",
  monitor="Symptom response; serum magnesium with long-term use and in patients on diuretics or "
          "digoxin; vitamin B12 and iron with prolonged use; and an explicit review of whether "
          "continued treatment is needed at least annually.",
  counsel=["Take it half an hour to an hour before breakfast, not after food",
           "Swallow the capsule whole",
           "It takes a few days to work fully",
           "Do not stay on it indefinitely without review; ask your doctor whether you still need it",
           "Tell your doctor about weight loss, difficulty swallowing, vomiting or black stools, which need investigation",
           "If you take clopidogrel, ask for pantoprazole or rabeprazole instead",
           "Stopping suddenly after long use can cause rebound heartburn; reduce it gradually"],
  price="Around Rs 25 to 70 for a strip of 10 (20 mg).", pregnancy_category="US FDA former category C")

D("pantoprazole", "Pantoprazole",
  cls="Proton pump inhibitor", atc="A02BC02", rx=True, sched="Schedule H",
  alias=["pan", "pantop", "pan-d", "protonix", "pantocid"],
  brands_in=["Pan", "Pantocid", "Pantop", "Pan-D (with domperidone)", "Pantodac"],
  brands_gl=["Protonix", "Controloc"],
  treats=["Gastro-oesophageal reflux disease", "Peptic ulcer disease", "Erosive oesophagitis",
          "NSAID-induced ulcer prevention", "Stress ulcer prophylaxis in critical illness",
          "Upper gastrointestinal bleeding (intravenous)", "Zollinger-Ellison syndrome",
          "Helicobacter pylori eradication"],
  uses="Pantoprazole is probably the single most prescribed medicine in Indian hospital practice, "
       "used for reflux, ulcers, ulcer prevention with NSAIDs or steroids, and as a high-dose "
       "intravenous infusion after upper gastrointestinal bleeding. Its main advantage over "
       "omeprazole is a much lower potential for drug interactions, which makes it the preferred "
       "proton pump inhibitor in patients on clopidogrel, warfarin or multiple other medicines.",
  moa="Irreversible covalent inhibition of the gastric H+/K+ ATPase after acid activation in the "
      "parietal cell canaliculus, identical in principle to omeprazole. Pantoprazole is "
      "metabolised largely by CYP2C19 but also by sulphotransferase, and it is a weaker CYP2C19 "
      "inhibitor than omeprazole, which accounts for its cleaner interaction profile.",
  adult="40 mg once daily, 30 to 60 minutes before breakfast, for 4 to 8 weeks. Twice daily for "
        "severe oesophagitis or Helicobacter pylori eradication. Intravenous: 40 mg once or twice "
        "daily; for upper gastrointestinal bleeding, an 80 mg bolus followed by an 8 mg/hour "
        "infusion for 72 hours.",
  ped="Children over 5 years: 20 mg daily for 20 to 40 kg, 40 mg daily above 40 kg.",
  maxd="80 mg per day orally; higher by infusion in bleeding.",
  forms=["Enteric-coated tablet 20 mg / 40 mg", "Injection 40 mg vial",
         "Combination with domperidone or levosulpiride"],
  se_common=["Headache", "Diarrhoea", "Nausea", "Abdominal pain", "Flatulence", "Dizziness",
             "Rash"],
  se_serious=["Hypomagnesaemia", "Vitamin B12 and iron deficiency with long-term use",
              "Clostridioides difficile infection and pneumonia",
              "Acute interstitial nephritis and chronic kidney disease",
              "Fracture risk with prolonged high-dose use",
              "Subacute cutaneous lupus erythematosus", "Severe hepatotoxicity (rare)",
              "Rebound acid hypersecretion on withdrawal"],
  contra=["Pantoprazole or benzimidazole hypersensitivity", "Concurrent rilpivirine or atazanavir",
          "Uninvestigated alarm symptoms"],
  warn="The dominant issue with pantoprazole in India is inappropriate indefinite use: it is "
       "routinely added to almost every prescription and then never stopped, exposing patients to "
       "the long-term risks of hypomagnesaemia, B12 and iron deficiency, enteric infection, "
       "interstitial nephritis and fractures without benefit. Every prescription should have an "
       "indication and a planned duration, and continuation beyond 8 weeks should be a deliberate "
       "decision. Alarm symptoms must be investigated rather than suppressed. Timing before food "
       "is essential for efficacy. Among proton pump inhibitors it is the preferred choice when "
       "the patient takes clopidogrel or many other drugs.",
  inter=[("Atazanavir and rilpivirine", "Markedly reduced absorption; contraindicated", "contraindicated"),
         ("Ketoconazole and itraconazole capsules", "Reduced absorption and possible treatment failure", "major"),
         ("Methotrexate", "Reduced clearance at high doses", "major"),
         ("Clopidogrel", "Minimal interaction, which is why pantoprazole is preferred in these patients", "minor"),
         ("Warfarin", "Occasional INR change; monitor", "moderate"),
         ("Iron and vitamin B12", "Reduced long-term absorption", "moderate"),
         ("Mycophenolate", "Reduced absorption", "moderate")],
  food="Take 30 to 60 minutes before the first meal of the day. Swallow the enteric-coated tablet "
       "whole, never crushed or chewed. Lifestyle measures including weight loss, avoiding late "
       "meals, reducing spicy and fatty food, stopping smoking and raising the head of the bed "
       "contribute as much as the drug for reflux.",
  preg="Considered acceptable in pregnancy when needed.",
  lact="Compatible with breastfeeding.",
  organ="No adjustment for renal impairment. Limit to 20 mg daily or alternate days in severe "
        "hepatic impairment and monitor liver enzymes.",
  store="Below 25 to 30 degrees Celsius in a dry place, protected from moisture and light.",
  od="Overdose has no specific features beyond those of the drug; treatment is supportive. Not "
     "dialysable.",
  monitor="Symptom response, serum magnesium with long-term use, vitamin B12 and iron with "
          "prolonged use, renal function, and an annual review of the need to continue.",
  counsel=["Take it half an hour to an hour before breakfast",
           "Swallow the tablet whole; do not crush or chew it",
           "Ask your doctor at each visit whether you still need it; it should not be a permanent medicine without a reason",
           "Report weight loss, difficulty swallowing, vomiting blood or black stools",
           "Report persistent muscle cramps, which may indicate low magnesium",
           "Lifestyle changes matter: avoid late heavy meals, lose weight if needed, and raise the head of your bed"],
  price="Around Rs 40 to 120 for a strip of 10 (40 mg).", pregnancy_category="US FDA former category B")

D("domperidone", "Domperidone",
  cls="Peripheral dopamine D2 receptor antagonist (prokinetic and antiemetic)",
  atc="A03FA03", rx=True, sched="Schedule H",
  alias=["domstal", "motilium", "vomistop", "domped"],
  brands_in=["Domstal", "Vomistop", "Domperidone IP", "Pan-D (combination)"],
  brands_gl=["Motilium"],
  treats=["Nausea and vomiting", "Functional dyspepsia", "Gastroparesis including diabetic gastroparesis",
          "Gastro-oesophageal reflux", "Nausea from levodopa and dopamine agonists",
          "Lactation insufficiency (off-label)"],
  uses="Domperidone relieves nausea and vomiting and speeds gastric emptying, which makes it "
       "useful in functional dyspepsia, gastroparesis and reflux, and it is the preferred antiemetic "
       "in Parkinson disease because it does not worsen parkinsonism. It is extremely widely used "
       "in India, usually as a fixed-dose combination with a proton pump inhibitor. Because of "
       "cardiac safety concerns, regulators in Europe have restricted it to short courses at low "
       "doses for nausea and vomiting only.",
  moa="Blocks dopamine D2 receptors in the gut wall and in the chemoreceptor trigger zone of the "
      "area postrema, which lies outside the blood-brain barrier. Peripheral D2 blockade in the "
      "stomach and duodenum removes dopamine's inhibitory effect on cholinergic motor neurons, "
      "increasing antral contractions, coordinating antroduodenal motility and accelerating gastric "
      "emptying. Because domperidone itself crosses the blood-brain barrier poorly, it produces "
      "antiemetic benefit without the extrapyramidal side effects of metoclopramide, although it "
      "does raise prolactin by acting on the pituitary, which is also outside the barrier. It also "
      "blocks cardiac hERG potassium channels, which is the basis of QT prolongation.",
  adult="10 mg three times daily, 15 to 30 minutes before meals, for a maximum of one week for "
        "nausea and vomiting. Longer use for gastroparesis should be a considered specialist "
        "decision with ECG monitoring.",
  ped="Not recommended in children under 12 years or under 35 kg because of the risk of "
      "neurological and cardiac adverse effects.",
  maxd="30 mg per day, and treatment limited to about a week for nausea and vomiting.",
  forms=["Tablet 10 mg", "Suspension 1 mg/mL", "Combination with pantoprazole, omeprazole, "
         "rabeprazole, paracetamol, naproxen"],
  se_common=["Dry mouth", "Headache", "Diarrhoea", "Raised prolactin",
             "Breast tenderness and galactorrhoea", "Menstrual irregularity", "Rash"],
  se_serious=["QT prolongation, ventricular arrhythmia, torsades de pointes and sudden cardiac "
              "death, particularly at doses above 30 mg daily, in patients over 60, and with other "
              "QT-prolonging drugs",
              "Gynaecomastia and amenorrhoea from hyperprolactinaemia",
              "Extrapyramidal effects, rare but reported in infants and with high doses",
              "Severe hypersensitivity"],
  contra=["Known QT prolongation or significant electrolyte disturbance",
          "Significant cardiac disease including heart failure",
          "Concurrent QT-prolonging drugs or strong CYP3A4 inhibitors",
          "Moderate to severe hepatic impairment",
          "Prolactin-releasing pituitary tumour (prolactinoma)",
          "Mechanical gastrointestinal obstruction or perforation",
          "Children under 12 years or under 35 kg", "Domperidone hypersensitivity"],
  warn="The cardiac risk is the reason domperidone's licence has been narrowed: it prolongs the QT "
       "interval and has been associated with serious ventricular arrhythmia and sudden death, "
       "especially at doses above 30 mg daily, in people over 60, in cardiac disease, with "
       "electrolyte disturbance, and when combined with other QT-prolonging drugs or strong CYP3A4 "
       "inhibitors such as clarithromycin, ketoconazole or ritonavir. It should therefore be used "
       "at the lowest dose for the shortest time, generally no more than a week, and the many "
       "Indian fixed-dose combinations that pair it with a proton pump inhibitor for long-term use "
       "sit uncomfortably with that advice and deserve review. It must not be used in children "
       "under 12. Raised prolactin can cause breast symptoms and menstrual disturbance that "
       "patients may not connect with the drug.",
  inter=[("QT-prolonging drugs: azithromycin, fluoroquinolones, ondansetron, antipsychotics, amiodarone, hydroxychloroquine", "Additive QT prolongation and risk of torsades de pointes", "major"),
         ("Strong CYP3A4 inhibitors: ketoconazole, itraconazole, clarithromycin, erythromycin, ritonavir", "Markedly raise domperidone levels and QT risk; contraindicated", "contraindicated"),
         ("Diuretics causing hypokalaemia", "Hypokalaemia increases arrhythmia risk", "major"),
         ("Levodopa", "Domperidone usefully blocks peripheral nausea without reducing central levodopa effect", "minor"),
         ("Anticholinergics and opioids", "Antagonise the prokinetic effect", "moderate"),
         ("Antacids and proton pump inhibitors", "Reduce domperidone absorption if taken together; take domperidone before meals and the antacid after", "moderate")],
  food="Take 15 to 30 minutes before meals for the prokinetic effect. Do not take it at the same "
       "time as an antacid.",
  preg="Limited data; use only if clearly necessary.",
  lact="Passes into milk in small amounts. It is sometimes used off-label to increase milk supply, "
       "but given the cardiac concerns this should only be on specialist advice after other "
       "measures.",
  organ="Reduce the dose in renal impairment and give less frequently. Contraindicated in moderate "
        "to severe hepatic impairment.",
  store="Below 25 to 30 degrees Celsius in a dry place.",
  od="Overdose causes drowsiness, disorientation, extrapyramidal reactions and QT prolongation. "
     "Treatment is supportive with ECG monitoring; anticholinergics or antiparkinsonian drugs help "
     "extrapyramidal effects.",
  monitor="Symptom response, ECG if there are cardiac risk factors or other QT-prolonging drugs, "
          "electrolytes, and a review of whether continued use is justified beyond a week.",
  counsel=["Take it 15 to 30 minutes before food",
           "Use it for a short course only; ask your doctor if you have been on it for weeks or months",
           "Tell your doctor if you have a heart condition or take heart or psychiatric medicines",
           "Report palpitations or fainting immediately",
           "Report breast tenderness, milk discharge or missed periods",
           "It should not be given to children under 12"],
  price="Around Rs 20 to 60 for a strip of 10 (10 mg).")

D("ondansetron", "Ondansetron",
  cls="5-HT3 receptor antagonist antiemetic", atc="A04AA01", rx=True, sched="Schedule H",
  alias=["emeset", "zofran", "vomikind", "ondem"],
  brands_in=["Emeset", "Vomikind", "Ondem", "Perinorm-O"], brands_gl=["Zofran", "Zuplenz"],
  treats=["Chemotherapy-induced nausea and vomiting", "Radiotherapy-induced nausea",
          "Post-operative nausea and vomiting", "Gastroenteritis-related vomiting",
          "Hyperemesis gravidarum (second-line)", "Nausea from opioids"],
  uses="Ondansetron is a highly effective antiemetic, originally developed for chemotherapy-induced "
       "vomiting and now widely used for post-operative nausea, vomiting in gastroenteritis "
       "(particularly a single dose in children, which reduces the need for intravenous fluids and "
       "hospital admission), and for nausea from opioids and radiotherapy. It does not relieve "
       "motion sickness, which is mediated by a different pathway.",
  moa="Selectively and competitively blocks 5-HT3 serotonin receptors, both peripherally on vagal "
      "afferent terminals in the gut wall and centrally in the chemoreceptor trigger zone and "
      "nucleus tractus solitarius. Chemotherapy and radiation damage enterochromaffin cells in the "
      "gut mucosa, releasing large amounts of serotonin that stimulate 5-HT3 receptors on vagal "
      "afferents and trigger the vomiting reflex; blocking those receptors interrupts the reflex at "
      "its origin. Because motion sickness is mediated by histaminergic and cholinergic vestibular "
      "pathways rather than serotonergic ones, ondansetron does not help it.",
  adult="Oral: 8 mg twice or three times daily, or 4 to 8 mg as a single dose. Intravenous: 4 to "
        "8 mg slowly over 2 to 5 minutes. Post-operative: 4 mg intravenously. Chemotherapy: 8 mg "
        "before treatment then 8 mg twice daily. Maximum single intravenous dose 16 mg, because "
        "higher doses prolong the QT interval.",
  ped="Gastroenteritis: a single oral dose of 2 mg for 8 to 15 kg, 4 mg for 15 to 30 kg and 8 mg "
      "above 30 kg. Chemotherapy: 0.15 mg/kg per dose up to three doses. Confirm with a "
      "paediatrician.",
  maxd="24 mg per day orally; single intravenous doses must not exceed 16 mg.",
  forms=["Tablet 4 mg / 8 mg", "Orally disintegrating tablet 4 mg / 8 mg", "Syrup 2 mg/5 mL",
         "Injection 2 mg/mL"],
  se_common=["Constipation, which is prominent", "Headache", "Dizziness", "Flushing", "Fatigue",
             "Transient rise in liver enzymes"],
  se_serious=["QT prolongation and torsades de pointes, dose-related and the reason intravenous "
              "doses are capped",
              "Serotonin syndrome when combined with other serotonergic drugs",
              "Severe constipation and, rarely, ileus",
              "Severe hypersensitivity and anaphylaxis",
              "Transient blindness (very rare, with rapid intravenous administration)",
              "Masking of progressive ileus or gastric distension"],
  contra=["Concurrent apomorphine, which causes profound hypotension and loss of consciousness",
          "Congenital long QT syndrome",
          "Ondansetron or 5-HT3 antagonist hypersensitivity"],
  warn="QT prolongation is the main safety consideration and is why single intravenous doses are "
       "limited to 16 mg and the previously used 32 mg dose was withdrawn. Risk rises with "
       "electrolyte disturbance, bradycardia, heart failure, and concurrent QT-prolonging drugs, "
       "which are common in exactly the oncology and post-operative settings where ondansetron is "
       "used, so potassium and magnesium should be corrected first. Constipation is frequent and "
       "under-anticipated, particularly in patients also on opioids, and ondansetron can mask "
       "progressive abdominal distension from ileus after surgery. It is not effective for motion "
       "sickness. In pregnancy its use for hyperemesis is common but second-line, with some data "
       "suggesting a small increase in orofacial clefts with first-trimester exposure, so the "
       "balance should be discussed.",
  inter=[("Apomorphine", "Profound hypotension and loss of consciousness; contraindicated", "contraindicated"),
         ("QT-prolonging drugs: azithromycin, fluoroquinolones, antipsychotics, amiodarone, domperidone, hydroxychloroquine", "Additive QT prolongation", "major"),
         ("SSRIs, SNRIs, tramadol, linezolid", "Risk of serotonin syndrome", "moderate"),
         ("Tramadol", "Ondansetron may reduce tramadol's analgesic effect", "moderate"),
         ("Rifampicin, carbamazepine, phenytoin", "Enzyme induction reduces ondansetron levels", "moderate"),
         ("Opioids", "Additive constipation", "moderate")],
  food="Can be taken with or without food. Orally disintegrating tablets should be placed on the "
       "tongue and allowed to dissolve, not swallowed with water, which is useful when the patient "
       "is actively vomiting.",
  preg="Used for hyperemesis gravidarum when first-line treatments fail. Some studies suggest a "
       "small increase in cleft palate with first-trimester use, so doxylamine with pyridoxine and "
       "other options are generally tried first and the risks discussed.",
  lact="Limited data; short-term use is generally considered acceptable.",
  organ="No adjustment in renal impairment. Limit to a maximum of 8 mg daily in severe hepatic "
        "impairment, where clearance falls markedly.",
  store="Below 30 degrees Celsius, protected from light. Keep orally disintegrating tablets in "
        "their blister until use, as they are moisture-sensitive.",
  od="Overdose causes hypotension, vasovagal episodes, QT prolongation, serotonin syndrome and "
     "transient visual disturbance. Treatment is supportive with ECG monitoring; there is no "
     "specific antidote.",
  monitor="Symptom response, bowel habit, ECG and electrolytes in patients at cardiac risk or on "
          "other QT-prolonging drugs, and abdominal examination after surgery to avoid masking "
          "ileus.",
  counsel=["It works well for sickness from chemotherapy, after surgery and from stomach infections, but not for travel sickness",
           "Constipation is common; drink fluids, eat fibre and ask about a laxative if needed",
           "Let the dissolving tablet melt on your tongue if you are vomiting",
           "Report palpitations or fainting",
           "Tell your doctor about all other medicines, as some combinations affect the heart rhythm"],
  price="Around Rs 25 to 70 for a strip of 10 (4 mg).", pregnancy_category="US FDA former category B")

D("salbutamol", "Salbutamol (Albuterol)",
  cls="Short-acting beta-2 adrenergic agonist (SABA) bronchodilator",
  atc="R03AC02", rx=True, sched="Schedule H",
  alias=["albuterol", "asthalin", "ventolin", "levolin alt"],
  brands_in=["Asthalin", "Ventorlin", "Salbair", "Derihaler"], brands_gl=["Ventolin", "ProAir", "Proventil"],
  treats=["Acute asthma attack", "Asthma symptom relief", "Exercise-induced bronchospasm",
          "COPD exacerbation and symptom relief", "Hyperkalaemia (nebulised, adjunct)",
          "Bronchospasm of any cause", "Preterm labour (intravenous, largely superseded)"],
  uses="Salbutamol is the standard reliever inhaler for asthma and COPD, opening the airways within "
       "minutes and lasting four to six hours. It is used to relieve acute breathlessness and "
       "wheeze, before exercise in exercise-induced asthma, and by nebuliser or spacer in acute "
       "severe attacks. Nebulised salbutamol also lowers serum potassium and is used as an adjunct "
       "in hyperkalaemia.",
  moa="Selectively stimulates beta-2 adrenergic receptors on bronchial smooth muscle, activating "
      "adenylate cyclase and raising cyclic AMP, which activates protein kinase A and reduces "
      "intracellular calcium, relaxing the smooth muscle and dilating the airway. It also inhibits "
      "mast cell mediator release and enhances mucociliary clearance. Beta-2 stimulation elsewhere "
      "explains the side effects: skeletal muscle tremor, tachycardia from beta-2 and some beta-1 "
      "cross-reactivity, and a shift of potassium into cells causing hypokalaemia, the last of "
      "which is both a side effect and the basis of its use in hyperkalaemia.",
  adult="Inhaler: 100 to 200 micrograms (1 to 2 puffs) as needed, up to four times daily; use a "
        "spacer for better delivery. Acute attack: 4 to 10 puffs through a spacer, one puff at a "
        "time with 4 breaths each, repeated every 10 to 20 minutes while seeking help. Nebulised: "
        "2.5 to 5 mg, repeated or continuously in severe attacks. Oral tablets and syrup are "
        "available but far inferior to inhaled therapy and cause more systemic side effects, so "
        "inhalation is strongly preferred.",
  ped="Inhaler: 100 to 200 micrograms as needed via a spacer, with a face mask in young children. "
      "Nebulised: 2.5 mg for children under 5 and 2.5 to 5 mg above 5 years. Oral syrup is best "
      "avoided in favour of inhaled therapy with a spacer.",
  maxd="Up to 8 to 10 puffs in an acute attack under supervision; regular need for more than "
       "twice-weekly reliever use indicates inadequately controlled asthma requiring a preventer.",
  forms=["Metered-dose inhaler 100 micrograms per puff", "Dry powder inhaler (Rotacap) 200 micrograms",
         "Respirator solution for nebulisation 5 mg/mL", "Respules 2.5 mg / 5 mg",
         "Tablet 2 mg / 4 mg", "Syrup 2 mg/5 mL", "Injection"],
  se_common=["Fine tremor of the hands", "Palpitations and tachycardia", "Headache",
             "Nervousness and restlessness", "Muscle cramps", "Throat irritation",
             "Hypokalaemia with high doses"],
  se_serious=["Paradoxical bronchospasm",
              "Severe hypokalaemia with high or nebulised doses, especially with steroids, "
              "diuretics or theophylline, which can cause arrhythmia",
              "Lactic acidosis with high-dose continuous nebulisation",
              "Hyperglycaemia and ketoacidosis in diabetes",
              "Myocardial ischaemia and arrhythmia in susceptible patients",
              "Deterioration of asthma masked by increasing reliever use, delaying proper treatment"],
  contra=["Salbutamol hypersensitivity",
          "Use as sole therapy in anyone needing it more than twice a week (requires a preventer "
          "inhaler instead)",
          "Caution rather than contraindication in severe cardiac disease, thyrotoxicosis and "
          "uncontrolled diabetes"],
  warn="The most important clinical issue is not a side effect but a pattern of use: needing the "
       "reliever inhaler more than twice a week, waking at night with symptoms, or getting through "
       "more than about one canister every few months all indicate poorly controlled asthma and a "
       "need for an inhaled corticosteroid preventer. Over-reliance on salbutamol alone is "
       "associated with increased asthma deaths, and modern guidance has moved toward combined "
       "inhaled steroid with formoterol as both preventer and reliever for many patients. "
       "Inhaler technique is the other major determinant of effectiveness, and most patients use "
       "their inhaler incorrectly; a spacer substantially improves delivery and reduces side "
       "effects, and technique should be checked at every review. In an acute severe attack, "
       "salbutamol through a spacer is as effective as a nebuliser, and the patient must still "
       "seek urgent medical help rather than relying on repeated puffs at home. Tremor and "
       "palpitations are expected and harmless at normal doses.",
  inter=[("Non-selective beta blockers such as propranolol", "Block the bronchodilator effect and can precipitate severe bronchospasm; a critical interaction", "major"),
         ("Diuretics, corticosteroids, theophylline", "Additive hypokalaemia, particularly with nebulised salbutamol in acute attacks", "major"),
         ("Digoxin", "Hypokalaemia increases digoxin toxicity", "major"),
         ("Tricyclic antidepressants and MAO inhibitors", "Enhanced cardiovascular effects", "moderate"),
         ("Other sympathomimetics", "Additive tachycardia and tremor", "moderate"),
         ("Antidiabetic drugs", "Hyperglycaemia reduces glycaemic control", "moderate")],
  food="Not applicable to inhaled use. Rinsing the mouth after inhalation is good practice though "
       "less important than with steroid inhalers.",
  preg="Safe and recommended in pregnancy. Uncontrolled asthma is far more dangerous to mother "
       "and fetus than inhaled salbutamol, and treatment should continue as normal.",
  lact="Compatible with breastfeeding.",
  organ="No dose adjustment needed for renal or hepatic impairment with inhaled use.",
  store="Below 30 degrees Celsius, away from direct sunlight and heat; do not puncture or burn the "
        "canister. Keep a spacer clean by washing monthly in warm soapy water and air drying. "
        "Check the dose counter or shake-test and replace the inhaler before it empties, and always "
        "carry a spare reliever.",
  od="Overdose causes marked tremor, tachycardia, palpitations, headache, hypokalaemia, "
     "hyperglycaemia, lactic acidosis and, rarely, arrhythmia. Treatment includes stopping the "
     "drug, potassium replacement, and a cardioselective beta blocker with extreme caution in "
     "severe cases if the patient is not asthmatic.",
  monitor="Frequency of reliever use as the key marker of asthma control, inhaler technique at "
          "every review, peak flow or spirometry, potassium during high-dose nebulised treatment, "
          "heart rate, and blood glucose in diabetes.",
  counsel=["If you need your blue reliever more than twice a week, your asthma is not controlled; see your doctor about a preventer inhaler",
           "Always use a spacer if you have one; it gets much more medicine into the lungs",
           "Have your inhaler technique checked at every visit, as most people use it wrongly",
           "In a bad attack, take up to 10 puffs through a spacer one at a time and get medical help immediately",
           "Shaky hands and a fast heartbeat are normal and harmless",
           "Always carry a spare reliever and keep an eye on the dose counter",
           "Keep taking your preventer inhaler every day even when you feel well"],
  price="Inhaler around Rs 120 to 220; respules about Rs 10 to 25 each.",
  pregnancy_category="US FDA former category C")

D("budesonide_formoterol", "Budesonide + Formoterol",
  cls="Inhaled corticosteroid with long-acting beta-2 agonist (ICS-LABA)",
  atc="R03AK07", rx=True, sched="Schedule H",
  alias=["symbicord", "symbicort", "foracort", "budamate"],
  brands_in=["Foracort", "Budamate", "Symbicort", "Combihale FB"], brands_gl=["Symbicort", "DuoResp"],
  treats=["Persistent asthma", "Asthma maintenance and reliever therapy (MART)",
          "Chronic obstructive pulmonary disease", "Exercise-induced asthma prevention"],
  uses="This combination inhaler is the backbone of modern asthma treatment. Budesonide is a "
       "preventer that reduces airway inflammation, and formoterol is a long-acting bronchodilator "
       "with a rapid onset, which uniquely allows the same inhaler to be used both as a regular "
       "preventer and as the reliever, an approach called maintenance and reliever therapy that "
       "reduces severe exacerbations compared with using a salbutamol reliever. It is also used in "
       "COPD with frequent exacerbations.",
  moa="Budesonide is a corticosteroid that enters airway cells, binds the glucocorticoid receptor "
      "and alters transcription of inflammatory genes, suppressing cytokine production, eosinophil "
      "and mast cell recruitment and airway mucosal oedema, which reduces airway "
      "hyperresponsiveness over days to weeks. Formoterol is a lipophilic long-acting beta-2 "
      "agonist that both inserts into the cell membrane for prolonged 12-hour action and reaches "
      "the receptor quickly enough to give relief within 1 to 3 minutes, which is what makes dual "
      "preventer and reliever use possible. The two drugs are synergistic: the steroid "
      "upregulates beta-2 receptors and the beta agonist enhances glucocorticoid receptor "
      "translocation.",
  adult="Maintenance: 1 to 2 inhalations twice daily depending on strength and severity. "
        "Maintenance and reliever therapy: 1 inhalation twice daily (or once daily) as maintenance, "
        "plus 1 inhalation as needed for symptoms, up to a usual maximum of 8 and an absolute "
        "maximum of 12 inhalations in a day, with medical review if more than 8 are needed. Rinse "
        "the mouth and spit out after each dose.",
  ped="Children 6 years and over: lower-strength preparations, 1 to 2 inhalations once or twice "
      "daily under specialist or paediatric guidance.",
  maxd="Up to 12 inhalations per day temporarily in maintenance and reliever therapy; needing that "
       "many requires urgent review.",
  forms=["Metered-dose inhaler and dry powder inhaler in strengths such as 100/6, 200/6, 400/6 and "
         "160/4.5 micrograms per dose", "Rotacaps"],
  se_common=["Oral candidiasis (thrush)", "Hoarse voice and dysphonia", "Throat irritation and cough",
             "Tremor", "Palpitations", "Headache", "Mild oral or pharyngeal discomfort"],
  se_serious=["Paradoxical bronchospasm",
              "Adrenal suppression with high-dose long-term use",
              "Reduced growth velocity in children on high doses",
              "Osteoporosis with prolonged high-dose use",
              "Increased pneumonia risk in COPD patients on inhaled corticosteroids",
              "Hypokalaemia with high beta-agonist doses",
              "Glaucoma and cataract with long-term high-dose use",
              "Severe asthma deterioration if the preventer is stopped"],
  contra=["Hypersensitivity to either component or to lactose or milk protein in dry powder "
          "formulations",
          "Use of the long-acting beta agonist without an inhaled corticosteroid in asthma",
          "Active untreated pulmonary tuberculosis or respiratory infection (caution)"],
  warn="The most important rule in asthma is that a long-acting beta agonist must never be used "
       "alone without an inhaled corticosteroid, because beta agonist monotherapy is associated "
       "with increased asthma deaths; combination inhalers exist precisely to prevent that error. "
       "Patients must also understand that the preventer component works over weeks and must be "
       "taken regularly even when they feel entirely well, which is the commonest adherence "
       "failure in asthma care. Rinsing the mouth and spitting out after each dose markedly reduces "
       "oral thrush and hoarseness. Inhaler technique determines whether the drug reaches the lungs "
       "at all and should be checked at every visit. In maintenance and reliever regimens, patients "
       "must know the maximum daily inhalations and that needing more than eight in a day is a "
       "signal to seek medical help rather than continue self-treating. In COPD, inhaled "
       "corticosteroids modestly increase pneumonia risk, which is weighed against exacerbation "
       "reduction.",
  inter=[("Non-selective beta blockers", "Antagonise the bronchodilator effect and can cause severe bronchospasm", "major"),
         ("Strong CYP3A4 inhibitors: ketoconazole, itraconazole, ritonavir, clarithromycin", "Raise budesonide levels with risk of systemic steroid effects including Cushing syndrome and adrenal suppression", "major"),
         ("QT-prolonging drugs", "Formoterol adds to QT risk", "moderate"),
         ("Diuretics, theophylline, systemic steroids", "Additive hypokalaemia", "moderate"),
         ("Tricyclic antidepressants and MAO inhibitors", "Enhanced cardiovascular effects of formoterol", "moderate")],
  food="Not applicable, but the mouth must be rinsed with water and spat out after every dose to "
       "prevent thrush and hoarseness.",
  preg="Inhaled corticosteroids including budesonide are the preferred asthma preventers in "
       "pregnancy, with the best safety data of the class. Uncontrolled asthma is considerably more "
       "dangerous than the treatment, so therapy should continue.",
  lact="Compatible with breastfeeding.",
  organ="No specific adjustment for renal impairment. Budesonide levels rise in severe hepatic "
        "impairment; use the lowest effective dose.",
  store="Below 25 to 30 degrees Celsius, away from heat and direct sunlight. Keep dry powder "
        "devices dry and do not exhale into them. Do not puncture or burn pressurised canisters.",
  od="Overdose of formoterol causes tremor, tachycardia, headache, hypokalaemia and hyperglycaemia; "
     "excessive budesonide over time causes systemic steroid effects. Treatment is supportive with "
     "potassium monitoring.",
  monitor="Asthma control and exacerbation frequency, inhaler technique and adherence at every "
          "review, peak flow or spirometry, growth in children on long-term inhaled steroids, oral "
          "examination for thrush, and consideration of bone health and eye checks with prolonged "
          "high doses.",
  counsel=["Take the preventer every day even when you feel completely well; it works over weeks, not minutes",
           "Rinse your mouth with water and spit it out after every dose to prevent thrush and hoarseness",
           "Never use a long-acting inhaler without the steroid component in asthma",
           "Have your inhaler technique checked at every appointment",
           "If you are using it as both preventer and reliever, know your maximum daily puffs and seek help if you need more than eight in a day",
           "Keep a written asthma action plan and know when to seek emergency care",
           "Do not stop it suddenly when you feel better; discuss any reduction with your doctor"],
  price="Around Rs 250 to 600 per inhaler depending on strength and brand.",
  pregnancy_category="US FDA former category C")

D("montelukast", "Montelukast",
  cls="Leukotriene receptor antagonist", atc="R03DC03", rx=True, sched="Schedule H",
  alias=["montek", "singulair", "montair"],
  brands_in=["Montair", "Montek", "Telekast", "Romilast"], brands_gl=["Singulair"],
  treats=["Persistent asthma as add-on therapy", "Allergic rhinitis",
          "Exercise-induced bronchoconstriction", "Aspirin-exacerbated respiratory disease",
          "Chronic urticaria (off-label)"],
  uses="Montelukast is an oral add-on preventer for asthma, particularly useful when allergic "
       "rhinitis coexists, in exercise-induced bronchoconstriction and in aspirin-sensitive asthma. "
       "It is taken once daily as a tablet, which makes it attractive where inhaler technique is a "
       "problem, although it is less effective than an inhaled corticosteroid and should not "
       "replace one in persistent asthma. It is extremely widely prescribed in India, often in "
       "combination with levocetirizine.",
  moa="Selectively and competitively blocks the cysteinyl leukotriene CysLT1 receptor. Cysteinyl "
      "leukotrienes C4, D4 and E4, produced from arachidonic acid by the 5-lipoxygenase pathway in "
      "mast cells and eosinophils, are among the most potent bronchoconstrictors known and also "
      "increase vascular permeability, mucus secretion and eosinophil recruitment. Blocking their "
      "receptor reduces bronchoconstriction, airway oedema and eosinophilic inflammation. Because "
      "the 5-lipoxygenase pathway is upregulated when cyclo-oxygenase is inhibited, montelukast is "
      "particularly effective in aspirin-exacerbated respiratory disease.",
  adult="10 mg once daily in the evening. For exercise-induced bronchoconstriction alone, a single "
        "10 mg dose at least 2 hours before exercise.",
  ped="4 mg chewable tablet or granules once daily for ages 6 months to 5 years; 5 mg chewable "
      "tablet once daily for ages 6 to 14 years; 10 mg from 15 years.",
  maxd="10 mg per day.",
  forms=["Tablet 10 mg", "Chewable tablet 4 mg / 5 mg", "Oral granules 4 mg",
         "Combination with levocetirizine, fexofenadine, bambuterol, doxofylline"],
  se_common=["Headache", "Abdominal pain", "Diarrhoea", "Upper respiratory infection symptoms",
             "Cough", "Fever in children", "Rash"],
  se_serious=["Neuropsychiatric events: agitation, aggression, abnormal dreams and nightmares, "
              "depression, anxiety, insomnia, hallucinations, irritability, obsessive symptoms and "
              "suicidal thinking and behaviour, which prompted a boxed warning",
              "Eosinophilic granulomatosis with polyangiitis (Churg-Strauss syndrome), usually "
              "unmasked as oral steroids are reduced",
              "Severe hypersensitivity and angioedema", "Hepatitis",
              "Thrombocytopenia (rare)"],
  contra=["Montelukast hypersensitivity",
          "Use as the sole treatment for an acute asthma attack, for which it is ineffective",
          "History of serious neuropsychiatric reaction to montelukast (relative)"],
  warn="Neuropsychiatric adverse effects are the reason montelukast now carries a boxed warning in "
       "several countries, and they are frequently missed because neither parents nor prescribers "
       "connect a child's new nightmares, aggression, anxiety or bedwetting with an asthma tablet. "
       "Patients and parents should be told explicitly what to watch for and that the symptoms "
       "usually resolve within days of stopping. Given that it is less effective than an inhaled "
       "corticosteroid, the benefit should be clear enough to justify the risk, and regulators "
       "advise reserving it for patients who cannot use or do not respond adequately to inhaled "
       "steroids, especially in allergic rhinitis where many alternatives exist. Montelukast does "
       "nothing for an acute attack and must never be used in place of a reliever inhaler. Any "
       "unexplained eosinophilia, vasculitic rash, worsening breathlessness or neuropathy as oral "
       "steroids are tapered should raise the possibility of eosinophilic granulomatosis with "
       "polyangiitis.",
  boxed="Serious neuropsychiatric events have been reported in patients taking montelukast, "
        "including agitation, aggression, depression, sleep disturbance, suicidal thoughts and "
        "behaviour. Reserve use for patients with allergic rhinitis who have an inadequate response "
        "or intolerance to alternative therapies. Discuss the risks and benefits with patients and "
        "caregivers and advise them to stop the drug and seek medical attention if neuropsychiatric "
        "symptoms occur.",
  inter=[("Phenobarbital, rifampicin, carbamazepine, phenytoin", "Enzyme induction reduces montelukast levels", "moderate"),
         ("Gemfibrozil", "Raises montelukast levels", "moderate"),
         ("Warfarin", "Occasional INR change; monitor", "minor")],
  food="Can be taken with or without food. Evening dosing matches the overnight worsening of "
       "asthma. Granules can be given directly in the mouth or mixed with a spoonful of cold soft "
       "food such as apple sauce or rice cereal, and must be given within 15 minutes.",
  preg="Considered acceptable in pregnancy when needed for asthma control.",
  lact="Compatible with breastfeeding.",
  organ="No dose adjustment for renal impairment or mild to moderate hepatic impairment; avoid in "
        "severe hepatic disease.",
  store="Below 25 to 30 degrees Celsius in a dry place, protected from light and moisture; keep "
        "granules in the sachet until use.",
  od="Overdose has mostly produced abdominal pain, drowsiness, thirst, headache, vomiting and "
     "hyperactivity. Treatment is supportive; not dialysable.",
  monitor="Asthma and rhinitis control, and specific enquiry at every visit about mood, behaviour, "
          "sleep, nightmares and anxiety, particularly in children and adolescents. Ensure the "
          "inhaled preventer is not being displaced by this tablet.",
  counsel=["Take it in the evening, every day, as a preventer; it will not help a sudden asthma attack",
           "Keep using your reliever inhaler for attacks and your steroid inhaler if prescribed",
           "Stop the tablet and contact your doctor if you or your child develop nightmares, unusual aggression, agitation, anxiety, low mood or any thoughts of self-harm",
           "Tell your doctor about any change in behaviour or sleep in a child taking it",
           "The granules can be mixed with a spoon of cold soft food and must be used within 15 minutes"],
  price="Around Rs 60 to 180 for a strip of 10 (10 mg).",
  pregnancy_category="US FDA former category B")

D("cetirizine", "Cetirizine",
  cls="Second-generation H1 antihistamine", atc="R06AE07", rx=False, sched="OTC",
  alias=["cetzine", "zyrtec", "alerid", "okacet"],
  brands_in=["Cetzine", "Alerid", "Okacet", "Incid-L", "Zyrtec"], brands_gl=["Zyrtec", "Reactine"],
  treats=["Allergic rhinitis (seasonal and perennial)", "Chronic urticaria", "Allergic conjunctivitis",
          "Itching from allergy", "Atopic dermatitis itch", "Insect bite reactions",
          "Mild allergic reactions"],
  uses="Cetirizine relieves sneezing, runny nose, itchy watery eyes and skin itching from allergies, "
       "and is a first-line treatment for allergic rhinitis and chronic urticaria. It is "
       "inexpensive, available over the counter and effective within an hour, with a once-daily "
       "dose. It is less sedating than older antihistamines such as chlorpheniramine but more "
       "sedating than fexofenadine or loratadine.",
  moa="Selectively and competitively antagonises peripheral histamine H1 receptors. Cetirizine is "
      "the active carboxylic acid metabolite of hydroxyzine and is sufficiently polar to cross the "
      "blood-brain barrier only modestly, which is why it is far less sedating than its parent "
      "compound. It also has mild mast cell stabilising and anti-eosinophil chemotactic effects at "
      "higher doses, which contributes to its usefulness in urticaria where doses up to four times "
      "standard are sometimes used by specialists.",
  adult="10 mg once daily, usually at night because of mild drowsiness. For chronic urticaria, "
        "specialists sometimes increase to 20 to 40 mg daily in divided doses. Elderly patients "
        "and those with renal impairment should take 5 mg daily.",
  ped="Children 6 to 12 years: 5 mg once or twice daily. Children 2 to 6 years: 2.5 mg once or "
      "twice daily. Children 6 months to 2 years: 2.5 mg once daily. Confirm the dose with a "
      "pharmacist or doctor before giving it to a child.",
  maxd="10 mg per day for routine use; higher only under specialist direction for urticaria.",
  forms=["Tablet 5 mg / 10 mg", "Syrup 5 mg/5 mL", "Oral drops 10 mg/mL",
         "Combination with phenylephrine, paracetamol, ambroxol, montelukast"],
  se_common=["Drowsiness, in about 10 percent of users", "Dry mouth", "Headache", "Fatigue",
             "Dizziness", "Abdominal discomfort"],
  se_serious=["Marked sedation impairing driving", "QT prolongation (very rare)",
              "Severe pruritus on abrupt withdrawal after prolonged continuous use",
              "Hypersensitivity and angioedema", "Hepatitis (rare)",
              "Urinary retention in men with prostatic enlargement", "Seizures (rare)"],
  contra=["Cetirizine or hydroxyzine hypersensitivity",
          "End-stage renal disease (creatinine clearance under 10 mL/min)",
          "Children under 6 months"],
  warn="Although classed as non-sedating, cetirizine causes drowsiness in a meaningful minority of "
       "people, enough to impair driving and machine operation, which is why night-time dosing is "
       "usually advised and patients should establish their own response before driving. Combining "
       "it with alcohol or other sedatives compounds the effect. The dose must be halved in renal "
       "impairment and in the elderly, because cetirizine is largely excreted unchanged by the "
       "kidney, and this is often overlooked. A distinctive and under-recognised problem is severe "
       "generalised itching that can occur on stopping cetirizine after months or years of daily "
       "use, which may require a gradual taper. Many Indian over-the-counter cold remedies combine "
       "cetirizine with other ingredients, so patients should check they are not doubling up.",
  inter=[("Alcohol and CNS depressants", "Additive sedation", "moderate"),
         ("Other sedating antihistamines", "Additive sedation and anticholinergic effects", "moderate"),
         ("Theophylline", "Slightly reduced cetirizine clearance", "minor"),
         ("Ritonavir", "Raised cetirizine levels", "minor")],
  food="Can be taken with or without food. Avoid alcohol because of additive drowsiness.",
  preg="Considered one of the preferred antihistamines in pregnancy, with reassuring data, "
       "although loratadine is often listed first.",
  lact="Small amounts pass into milk; generally considered acceptable, though loratadine is "
       "sometimes preferred. Watch for drowsiness or irritability in the infant.",
  organ="Reduce to 5 mg daily if creatinine clearance is 30 to 50 mL/min, and 5 mg on alternate "
        "days at 10 to 30 mL/min; contraindicated below 10 mL/min. Reduce the dose in hepatic "
        "impairment if renal function is also reduced.",
  store="Below 25 to 30 degrees Celsius in a dry place, protected from light.",
  od="Overdose causes marked drowsiness, confusion, agitation (particularly in children), "
     "tachycardia, urinary retention and, with very large doses, tremor. Treatment is supportive; "
     "not effectively dialysed.",
  monitor="Symptom response and degree of sedation. Renal function in elderly patients for dose "
          "selection. For chronic urticaria, response over 2 to 4 weeks before escalating.",
  counsel=["Take it at night, as it can make you drowsy",
           "Do not drive or operate machinery until you know how it affects you",
           "Avoid alcohol while taking it",
           "Check other cold and allergy medicines, which often already contain cetirizine",
           "If you have kidney problems or are elderly, you need half the usual dose",
           "If you have taken it daily for a long time, reduce it gradually rather than stopping suddenly, as abrupt withdrawal can cause intense itching"],
  price="Around Rs 10 to 40 for a strip of 10 (10 mg).",
  pregnancy_category="US FDA former category B")

D("levocetirizine", "Levocetirizine",
  cls="Second-generation H1 antihistamine (active enantiomer of cetirizine)",
  atc="R06AE09", rx=False, sched="OTC",
  alias=["levocet", "xyzal", "teczine", "1-al"],
  brands_in=["Teczine", "Levocet", "1-Al", "Xyzal", "Vozet"], brands_gl=["Xyzal"],
  treats=["Allergic rhinitis", "Chronic idiopathic urticaria", "Allergic conjunctivitis",
          "Pruritus and allergic skin conditions", "Atopic dermatitis itch"],
  uses="Levocetirizine is the active half of cetirizine and achieves the same effect at half the "
       "dose, with similar efficacy and perhaps marginally less sedation. It treats allergic "
       "rhinitis, chronic urticaria and allergic itching, and in India it is one of the most "
       "commonly dispensed antihistamines, very often in combination with montelukast.",
  moa="Levocetirizine is the R-enantiomer of cetirizine and carries essentially all the H1 receptor "
      "affinity of the racemate, binding peripheral histamine H1 receptors with roughly twice the "
      "affinity of cetirizine itself and a slow dissociation rate that gives a 24-hour duration. It "
      "also reduces eosinophil chemotaxis and adhesion molecule expression, contributing to an "
      "anti-inflammatory effect beyond simple receptor blockade.",
  adult="5 mg once daily in the evening. Elderly patients and those with renal impairment need a "
        "reduced dose.",
  ped="Children 6 to 11 years: 2.5 mg once daily. Children 2 to 5 years: 1.25 mg once daily. "
      "Children 6 months to 2 years: 1.25 mg once daily. Confirm the dose with a pharmacist or "
      "doctor before giving it to a child.",
  maxd="5 mg per day.",
  forms=["Tablet 5 mg", "Syrup 2.5 mg/5 mL", "Oral drops",
         "Combination with montelukast, ambroxol, phenylephrine, paracetamol"],
  se_common=["Drowsiness", "Dry mouth", "Fatigue", "Headache", "Nasal dryness",
             "Abdominal pain in children"],
  se_serious=["Significant sedation impairing driving", "Hypersensitivity and angioedema",
              "Urinary retention", "Hepatitis (rare)", "Severe pruritus on withdrawal after "
              "prolonged use", "Seizures (rare)"],
  contra=["Levocetirizine, cetirizine or hydroxyzine hypersensitivity",
          "End-stage renal disease (creatinine clearance under 10 mL/min)",
          "Children under 6 months", "Renal impairment in children (relative)"],
  warn="Drowsiness still occurs despite the non-sedating label, so patients should not drive until "
       "they know their own response, and alcohol should be avoided. Dose reduction in renal "
       "impairment is essential because excretion is predominantly renal and unchanged; the "
       "commonest error is giving the full 5 mg to an elderly patient with reduced kidney function. "
       "As with cetirizine, intense generalised itching can follow abrupt withdrawal after "
       "prolonged daily use. Patients should check combination cold and allergy products to avoid "
       "taking two antihistamines at once.",
  inter=[("Alcohol and CNS depressants", "Additive sedation", "moderate"),
         ("Other antihistamines", "Additive sedation and anticholinergic burden", "moderate"),
         ("Theophylline and ritonavir", "Minor increases in levocetirizine levels", "minor")],
  food="Can be taken with or without food. Avoid alcohol.",
  preg="Limited human data compared with cetirizine and loratadine, which are generally preferred "
       "in pregnancy.",
  lact="Limited data; cetirizine or loratadine are preferred while breastfeeding.",
  organ="Reduce to 2.5 mg daily if creatinine clearance is 50 to 80 mL/min, 2.5 mg on alternate "
        "days at 30 to 50 mL/min, and 2.5 mg twice weekly at 10 to 30 mL/min; contraindicated below "
        "10 mL/min. No specific hepatic adjustment unless renal function is also impaired.",
  store="Below 25 to 30 degrees Celsius in a dry place.",
  od="Overdose causes drowsiness in adults and agitation followed by drowsiness in children. "
     "Treatment is supportive; not effectively dialysed.",
  monitor="Symptom response and sedation; renal function in the elderly for dose selection.",
  counsel=["Take it in the evening as it may make you sleepy",
           "Do not drive until you know how it affects you, and avoid alcohol",
           "Half the usual dose is needed if you have kidney problems or are elderly",
           "Check that your cold or allergy combination tablet does not already contain an antihistamine",
           "After long daily use, reduce it gradually rather than stopping abruptly"],
  price="Around Rs 25 to 70 for a strip of 10 (5 mg).",
  pregnancy_category="US FDA former category B")

D("fexofenadine", "Fexofenadine",
  cls="Second-generation non-sedating H1 antihistamine", atc="R06AX26", rx=False, sched="OTC",
  alias=["allegra", "fexo", "histafree"],
  brands_in=["Allegra", "Fexo", "Histafree", "Fexova"], brands_gl=["Allegra", "Telfast"],
  treats=["Allergic rhinitis", "Chronic idiopathic urticaria", "Allergic conjunctivitis",
          "Pruritus", "Allergy where sedation must be avoided"],
  uses="Fexofenadine is the least sedating of the commonly used antihistamines, which makes it the "
       "preferred choice for allergic rhinitis and urticaria in people who drive, operate "
       "machinery, study, fly aircraft or simply cannot tolerate drowsiness. It is effective within "
       "an hour and lasts 24 hours.",
  moa="Selective peripheral H1 receptor antagonism. Fexofenadine is the active metabolite of "
      "terfenadine, which was withdrawn because of cardiac arrhythmia; fexofenadine lacks the "
      "cardiac potassium channel effect and so has no QT risk. It is a P-glycoprotein substrate "
      "and is highly polar with minimal central nervous system penetration, which is why it is "
      "essentially non-sedating, and its reliance on OATP transporters for intestinal uptake "
      "explains the interaction with fruit juices.",
  adult="120 mg once daily or 60 mg twice daily for allergic rhinitis; 180 mg once daily for "
        "chronic urticaria. Take with water on a relatively empty stomach.",
  ped="Children 6 to 11 years: 30 mg twice daily. Children 2 to 5 years: 15 mg twice daily. "
      "Confirm the dose with a pharmacist or doctor before giving it to a child.",
  maxd="180 mg per day.",
  forms=["Tablet 30 mg / 60 mg / 120 mg / 180 mg", "Suspension 30 mg/5 mL",
         "Combination with montelukast"],
  se_common=["Headache", "Nausea", "Dizziness", "Drowsiness (uncommon and mild)",
             "Dry mouth", "Back pain"],
  se_serious=["Hypersensitivity and angioedema (rare)", "Chest tightness and dyspnoea (rare)"],
  contra=["Fexofenadine hypersensitivity"],
  warn="Fexofenadine is unusually clean in its safety profile, with no cardiac risk and minimal "
       "sedation, but two practical points matter. First, fruit juices, particularly grapefruit, "
       "orange and apple juice, inhibit the intestinal OATP transporters that absorb fexofenadine "
       "and can reduce its absorption by up to a third to a half, so it should be taken with water "
       "rather than juice. Second, antacids containing aluminium and magnesium bind the drug and "
       "must be separated by at least two hours. Dose reduction is needed in renal impairment. It "
       "remains the antihistamine of choice when sedation is unacceptable.",
  inter=[("Fruit juices: grapefruit, orange, apple", "Inhibit intestinal uptake transporters and substantially reduce absorption; take with water", "moderate"),
         ("Antacids containing aluminium or magnesium", "Reduce absorption; separate by at least 2 hours", "moderate"),
         ("Erythromycin and ketoconazole", "Raise fexofenadine levels, but without clinical consequence as there is no cardiac risk", "minor"),
         ("Rifampicin", "Reduces fexofenadine levels", "moderate")],
  food="Take with water, not fruit juice. Separate from antacids by two hours. Food slightly "
       "reduces absorption, so taking it on an empty stomach is marginally better.",
  preg="Limited data; cetirizine and loratadine are generally preferred in pregnancy.",
  lact="Limited data; generally considered acceptable but cetirizine and loratadine have more "
       "evidence.",
  organ="Reduce to 60 mg once daily if creatinine clearance is below 80 mL/min. No hepatic "
        "adjustment needed.",
  store="Below 25 to 30 degrees Celsius in a dry place, protected from moisture.",
  od="Overdose has caused dizziness, drowsiness and dry mouth without serious effects. Treatment "
     "is supportive; not dialysable.",
  monitor="Symptom response. Renal function for dose selection in the elderly.",
  counsel=["Take it with water, not with fruit juice, which stops it being absorbed properly",
           "Keep antacids at least two hours apart from this tablet",
           "It is the least likely antihistamine to make you sleepy, so it suits drivers and students",
           "Take it on a relatively empty stomach for best effect",
           "A lower dose is needed if you have kidney problems"],
  price="Around Rs 60 to 160 for a strip of 10 (120 mg).",
  pregnancy_category="US FDA former category C")

D("chlorpheniramine", "Chlorpheniramine maleate",
  cls="First-generation sedating H1 antihistamine", atc="R06AB04", rx=False, sched="OTC",
  alias=["cpm", "avil alt", "chlorphenamine", "piriton"],
  brands_in=["CPM", "Cadistin", "(in Corex, Ascoril, Sinarest, Cheston)"],
  brands_gl=["Chlor-Trimeton", "Piriton"],
  treats=["Allergic rhinitis", "Urticaria and allergic itching", "Common cold symptoms",
          "Allergic reactions and anaphylaxis adjunct", "Insect bites", "Pruritus",
          "Motion sickness (minor use)"],
  uses="Chlorpheniramine is an old, cheap and effective sedating antihistamine found in a very "
       "large number of Indian cold, cough and allergy combination products. It relieves sneezing, "
       "runny nose, itching and urticaria, and injectable chlorpheniramine is used as an adjunct in "
       "allergic reactions and anaphylaxis after adrenaline. Its marked sedation and "
       "anticholinergic effects are its main drawback, and second-generation antihistamines are "
       "preferred for routine daytime allergy treatment.",
  moa="Competitive antagonism of histamine H1 receptors, with substantial central nervous system "
      "penetration because the molecule is lipophilic, producing sedation. It also has significant "
      "antimuscarinic activity, which dries secretions (useful in a runny nose, problematic as dry "
      "mouth and urinary retention), and some alpha-adrenergic and serotonergic antagonism.",
  adult="4 mg every 4 to 6 hours, maximum 24 mg per day. Injection: 10 mg intramuscularly or slowly "
        "intravenously for acute allergic reactions.",
  ped="Children 6 to 12 years: 2 mg every 4 to 6 hours, maximum 12 mg daily. Children 2 to 5 "
      "years: 1 mg every 4 to 6 hours, maximum 6 mg daily. Not recommended under 2 years, and "
      "sedating antihistamines in cough and cold products should be avoided in young children "
      "because of the risk of respiratory depression and paradoxical excitation.",
  maxd="24 mg per day in adults.",
  forms=["Tablet 4 mg", "Syrup 2 mg/5 mL", "Injection 10 mg/mL",
         "Numerous cold and cough combination products"],
  se_common=["Marked drowsiness and sedation", "Dry mouth", "Blurred vision", "Constipation",
             "Urinary hesitancy", "Dizziness", "Thickened respiratory secretions",
             "Paradoxical excitation in children and the elderly"],
  se_serious=["Severe sedation with impaired driving and increased falls in the elderly",
              "Urinary retention, particularly in men with prostatic enlargement",
              "Acute angle-closure glaucoma precipitation",
              "Confusion and delirium in the elderly, with anticholinergic contribution to "
              "cognitive decline and dementia risk on long-term use",
              "Respiratory depression in infants",
              "Seizures in overdose", "Arrhythmia in overdose"],
  contra=["Narrow-angle glaucoma", "Prostatic hypertrophy with urinary retention",
          "Bladder outlet obstruction", "Pyloroduodenal obstruction",
          "Neonates and infants, and avoidance in children under 2 years",
          "Concurrent MAO inhibitor use",
          "Severe hepatic impairment (relative)", "Chlorpheniramine hypersensitivity"],
  warn="Sedation is substantial and often underestimated because chlorpheniramine is hidden inside "
       "familiar over-the-counter cold remedies, so patients may drive while significantly "
       "impaired or may inadvertently combine two products containing it. The anticholinergic "
       "burden makes it a poor choice in older adults, where it causes confusion, falls, urinary "
       "retention and constipation and is on standard lists of medicines to avoid in the elderly; "
       "cumulative anticholinergic exposure is also associated with increased dementia risk. In "
       "children, sedating antihistamines in cough and cold preparations offer little benefit and "
       "carry real risk, and have caused deaths in infants, which is why many regulators advise "
       "against their use under the age of 6 and especially under 2. Patients should check every "
       "combination product they take to avoid doubling the dose.",
  inter=[("Alcohol, benzodiazepines, opioids, sedating antidepressants", "Profound additive sedation and respiratory depression", "major"),
         ("MAO inhibitors", "Prolonged and intensified anticholinergic effects; avoid", "contraindicated"),
         ("Other anticholinergics: tricyclics, oxybutynin, hyoscine", "Additive anticholinergic toxicity with confusion, retention and ileus", "major"),
         ("Phenytoin", "Chlorpheniramine may raise phenytoin levels", "moderate"),
         ("Betahistine", "Mutual antagonism", "minor")],
  food="Can be taken with or without food. Alcohol must be avoided because of profound additive "
       "sedation.",
  preg="Considered relatively acceptable in pregnancy and has long-standing use, though "
       "non-sedating antihistamines are generally preferred.",
  lact="Passes into milk and can cause infant drowsiness and irritability, and may reduce milk "
       "supply; non-sedating alternatives are preferred.",
  organ="Reduce the dose in renal and hepatic impairment; avoid in severe hepatic disease.",
  store="Below 25 to 30 degrees Celsius in a dry place, protected from light.",
  od="Overdose causes anticholinergic toxicity with dry flushed skin, dilated pupils, "
     "hyperthermia, urinary retention, agitation and hallucinations, progressing to seizures, "
     "arrhythmia, coma and, in children, paradoxical excitation followed by respiratory "
     "depression. Treatment is supportive with benzodiazepines for agitation and seizures, active "
     "cooling, and physostigmine only in specialist settings. Any paediatric overdose needs urgent "
     "assessment.",
  monitor="Degree of sedation, anticholinergic effects, and in older patients cognition, bowel and "
          "bladder function and falls risk. Review whether a non-sedating alternative would be "
          "better.",
  counsel=["This tablet will make you drowsy; do not drive or operate machinery after taking it",
           "Do not drink alcohol with it",
           "Check your cold and cough syrups, which very often already contain it; do not double up",
           "If you are over 65, ask about a non-drowsy alternative, as this can cause confusion and falls",
           "Avoid it in young children, especially under 2 years",
           "Tell your doctor if you have glaucoma or difficulty passing urine"],
  price="Around Rs 5 to 25 for a strip of 10 (4 mg).",
  pregnancy_category="US FDA former category B")

D("prednisolone", "Prednisolone",
  cls="Systemic glucocorticoid", atc="H02AB06", rx=True, sched="Schedule H",
  alias=["wysolone", "omnacortil", "prednisone", "predmet"],
  brands_in=["Wysolone", "Omnacortil", "Predmet", "Deltacortril"], brands_gl=["Prelone", "Deltasone (prednisone)"],
  treats=["Asthma exacerbation", "COPD exacerbation", "Rheumatoid arthritis and other inflammatory arthritis",
          "Systemic lupus erythematosus and vasculitis", "Inflammatory bowel disease flare",
          "Nephrotic syndrome", "Severe allergic reactions and angioedema",
          "Autoimmune hepatitis", "Immune thrombocytopenia", "Bell palsy",
          "Polymyalgia rheumatica and giant cell arteritis", "Adrenal insufficiency replacement",
          "Croup and acute laryngotracheitis", "Dermatitis and severe eczema"],
  uses="Prednisolone is the workhorse oral corticosteroid, used in short bursts for asthma and "
       "COPD exacerbations, severe allergic reactions and croup, and in longer courses for "
       "autoimmune and inflammatory diseases including rheumatoid arthritis, lupus, vasculitis, "
       "inflammatory bowel disease, nephrotic syndrome and polymyalgia rheumatica. It is "
       "inexpensive and highly effective, and almost all of its problems come from the dose and "
       "duration rather than the drug itself.",
  moa="Binds the cytosolic glucocorticoid receptor, which translocates to the nucleus and both "
      "transactivates anti-inflammatory genes such as annexin A1 and IL-10 and, more importantly, "
      "transrepresses pro-inflammatory transcription factors NF-kappa-B and AP-1. This suppresses "
      "production of cytokines, chemokines, adhesion molecules, cyclo-oxygenase-2 and inducible "
      "nitric oxide synthase, reduces capillary permeability, and inhibits recruitment and "
      "function of neutrophils, eosinophils, lymphocytes and macrophages. Its mineralocorticoid "
      "activity is weak but not absent, contributing to sodium retention and potassium loss at "
      "higher doses. Exogenous glucocorticoid suppresses the hypothalamic-pituitary-adrenal axis, "
      "which is why prolonged courses must be tapered.",
  adult="Short burst for asthma or COPD exacerbation: 30 to 50 mg once daily in the morning for 5 "
        "to 7 days, with no taper needed for courses under about 3 weeks. Inflammatory disease: "
        "0.5 to 1 mg/kg daily initially, then tapered. Polymyalgia rheumatica: 15 mg daily. Giant "
        "cell arteritis: 40 to 60 mg daily urgently to protect vision. Adrenal replacement: 3 to 5 "
        "mg daily. Take as a single morning dose with food to mimic the physiological cortisol "
        "rhythm and reduce insomnia and gastric upset.",
  ped="1 to 2 mg/kg once daily, maximum 40 to 60 mg, for asthma exacerbations, usually for 3 to 5 "
      "days. Croup: dexamethasone is usually preferred as a single dose. Nephrotic syndrome: 60 "
      "mg/m2 daily under specialist care.",
  maxd="Varies entirely with indication; high-dose pulsed regimens are used in severe autoimmune "
       "disease under specialist supervision.",
  forms=["Tablet 5 mg / 10 mg / 20 mg / 40 mg", "Soluble tablet", "Oral solution 5 mg/5 mL",
         "Enteric-coated tablet", "Eye drops", "Enema"],
  se_common=["Increased appetite and weight gain", "Insomnia and vivid dreams",
             "Mood change, irritability or euphoria", "Raised blood glucose", "Fluid retention",
             "Indigestion", "Facial flushing", "Acne", "Increased sweating"],
  se_serious=["Adrenal suppression and adrenal crisis if stopped abruptly after prolonged use",
              "Hyperglycaemia and steroid-induced diabetes",
              "Osteoporosis and vertebral fracture with courses beyond 3 months",
              "Avascular necrosis of the hip",
              "Increased susceptibility to infection, and reactivation of latent tuberculosis, "
              "strongyloides and hepatitis B",
              "Peptic ulceration, especially with NSAIDs",
              "Steroid psychosis, mania and severe depression",
              "Cushing syndrome with moon face, striae and central obesity",
              "Posterior subcapsular cataract and glaucoma",
              "Proximal myopathy", "Growth suppression in children",
              "Hypertension and hypokalaemia", "Delayed wound healing and skin thinning"],
  contra=["Systemic fungal infection", "Live vaccine administration while immunosuppressed",
          "Uncontrolled systemic infection without appropriate antimicrobial cover",
          "Known hypersensitivity",
          "Caution rather than contraindication in diabetes, peptic ulcer, psychiatric illness, "
          "osteoporosis, glaucoma and heart failure"],
  warn="Three practical issues dominate steroid safety. First, never stop a prolonged course "
       "abruptly: suppression of the hypothalamic-pituitary-adrenal axis after more than about "
       "three weeks of treatment, or repeated courses, means abrupt cessation can precipitate "
       "adrenal crisis with hypotension, vomiting and collapse, so a taper is required and patients "
       "should carry a steroid card and know to increase the dose during significant illness. "
       "Second, screen for and consider latent infection: in India, corticosteroids can reactivate "
       "latent tuberculosis and disseminate strongyloidiasis, so a history, chest radiograph and "
       "relevant screening should precede prolonged therapy. Third, anticipate and prevent the "
       "predictable harms: check glucose in anyone at diabetes risk, consider calcium, vitamin D "
       "and a bisphosphonate for courses expected to exceed three months, add gastroprotection if "
       "an NSAID is co-prescribed, and arrange eye checks for long-term use. Mood change can be "
       "dramatic and frightening and should be mentioned in advance. Children on repeated courses "
       "need growth monitoring. Live vaccines must be avoided during significant immunosuppression.",
  inter=[("NSAIDs", "Substantially increased risk of peptic ulcer and gastrointestinal bleeding", "major"),
         ("Live vaccines", "Risk of disseminated infection during immunosuppression; avoid", "contraindicated"),
         ("Rifampicin, phenytoin, carbamazepine", "Enzyme induction markedly reduces steroid levels, risking disease flare or adrenal crisis in replacement therapy", "major"),
         ("Strong CYP3A4 inhibitors: ritonavir, clarithromycin, itraconazole", "Raise steroid levels and risk Cushing syndrome", "major"),
         ("Insulin and oral hypoglycaemics", "Steroid-induced hyperglycaemia requires dose increases", "major"),
         ("Warfarin", "Variable effect on INR; monitor closely", "moderate"),
         ("Diuretics and amphotericin B", "Additive hypokalaemia", "moderate"),
         ("Ciclosporin", "Mutual increase in levels; raised seizure risk", "moderate"),
         ("Quinolone antibiotics", "Greatly increased risk of tendon rupture", "major"),
         ("Antihypertensives", "Reduced effect due to sodium and fluid retention", "moderate")],
  food="Take as a single morning dose with or just after food to reduce gastric irritation and "
       "insomnia. Reducing salt helps fluid retention and blood pressure, and a protein-rich diet "
       "with weight-bearing exercise helps limit muscle loss. Limit alcohol.",
  preg="Prednisolone is extensively metabolised by the placenta, so fetal exposure is far lower "
       "than with dexamethasone, making it the preferred systemic steroid for maternal disease in "
       "pregnancy. Prolonged high doses carry a small risk of fetal growth restriction and "
       "gestational diabetes.",
  lact="Compatible with breastfeeding. With doses above about 40 mg daily, waiting 3 to 4 hours "
       "after the dose before feeding further reduces infant exposure.",
  organ="No specific renal adjustment. In hepatic impairment, prednisolone is preferred over "
        "prednisone, which requires hepatic conversion to the active form.",
  store="Below 25 to 30 degrees Celsius in a dry place, protected from light.",
  od="Acute overdose of a single large dose rarely causes serious harm. Chronic excess produces the "
     "full picture of Cushing syndrome with adrenal suppression. Management is gradual dose "
     "reduction with monitoring for adrenal insufficiency.",
  monitor="Blood pressure, weight, blood glucose or HbA1c, and potassium for anyone on more than a "
          "short burst; bone density and fracture risk assessment for courses beyond 3 months; eye "
          "examination annually with long-term use; growth in children; screening for latent "
          "tuberculosis before prolonged therapy; and mood at every review.",
  counsel=["Take the whole dose in the morning with food",
           "Never stop a long course suddenly; the dose must be reduced gradually, and stopping abruptly can make you dangerously unwell",
           "Carry a steroid card and tell any doctor or dentist that you take steroids",
           "If you become ill with a fever or infection while on long-term steroids, you may need a higher dose; contact your doctor",
           "Expect increased appetite, difficulty sleeping and mood changes; tell your doctor if your mood changes markedly",
           "Avoid people with chickenpox or measles if you have not had them, and avoid live vaccines",
           "Report severe stomach pain, black stools, or new hip or groin pain",
           "Ask about calcium, vitamin D and bone protection if you will be on it for months"],
  price="Around Rs 10 to 50 for a strip of 10 (10 mg).",
  pregnancy_category="US FDA former category C")
