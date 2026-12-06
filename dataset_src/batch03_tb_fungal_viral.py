"""Batch 03 - Antitubercular, antifungal, antiviral, antimalarial and antiparasitic agents."""
from _schema import D

D("isoniazid", "Isoniazid",
  cls="First-line antitubercular agent",
  atc="J04AC01", rx=True, sched="Schedule H",
  alias=["inh", "isonex", "h"],
  brands_in=["Isokin", "Solonex", "Akurit (combination)", "Forecox (combination)"],
  brands_gl=["Nydrazid", "Isotamine"],
  treats=["Pulmonary tuberculosis", "Extrapulmonary tuberculosis", "Latent tuberculosis infection",
          "Tuberculosis preventive therapy in HIV and in household contacts"],
  uses="Isoniazid is a cornerstone first-line drug for active tuberculosis, always used in "
       "combination to prevent resistance, and is the main drug for treating latent tuberculosis "
       "infection and for preventive therapy in children and people living with HIV. In India it "
       "is supplied within the national programme as fixed-dose combination tablets.",
  moa="Isoniazid is a prodrug activated by the mycobacterial catalase-peroxidase enzyme KatG. The "
      "active form inhibits InhA, an enoyl-acyl carrier protein reductase in the fatty acid "
      "synthase II system, blocking synthesis of mycolic acids that are essential and unique "
      "components of the mycobacterial cell wall. It is bactericidal against actively dividing "
      "bacilli. Mutations in katG or the inhA promoter cause resistance. Isoniazid also competes "
      "with pyridoxine, which is why peripheral neuropathy occurs and why pyridoxine is "
      "co-prescribed.",
  adult="5 mg/kg once daily, usually 300 mg daily for adults, always with pyridoxine 10 to 25 mg "
        "daily to prevent neuropathy. Latent tuberculosis: 300 mg daily for 6 to 9 months, or "
        "weekly isoniazid with rifapentine for 3 months. Taken on an empty stomach for best "
        "absorption.",
  ped="10 mg/kg once daily (range 7 to 15 mg/kg), maximum 300 mg, with pyridoxine. Weight-band "
      "dosing is used in the national programme.",
  maxd="300 mg per day for daily regimens; 900 mg for intermittent regimens.",
  forms=["Tablet 100 mg / 300 mg", "Syrup 100 mg/5 mL", "Injection",
         "Fixed-dose combinations with rifampicin, pyrazinamide and ethambutol"],
  se_common=["Nausea", "Loss of appetite", "Mild transient rise in liver enzymes, seen in 10 to "
             "20 percent of patients and usually not requiring the drug to be stopped",
             "Peripheral tingling", "Rash"],
  se_serious=["Hepatotoxicity, ranging from hepatitis to fulminant liver failure, with risk rising "
              "sharply after the age of 35 and with alcohol use",
              "Peripheral neuropathy, dose-related and preventable with pyridoxine",
              "Optic neuritis", "Psychosis, seizures and encephalopathy",
              "Drug-induced lupus", "Agranulocytosis and haemolytic anaemia (more so in G6PD deficiency)",
              "Pellagra-like syndrome", "Severe hypersensitivity and DRESS"],
  contra=["Acute liver disease or previous isoniazid-induced hepatitis",
          "Isoniazid hypersensitivity", "Severe drug-induced hepatic injury"],
  warn="Hepatotoxicity is the central concern and the reason patients on tuberculosis treatment "
       "need education about warning symptoms: persistent nausea and vomiting, abdominal pain, "
       "dark urine, pale stools, unusual tiredness or yellowing of the eyes should prompt stopping "
       "the drug and getting liver function tested the same day. Risk rises with age, alcohol, "
       "pre-existing liver disease, pregnancy and the postpartum period, and with concurrent "
       "rifampicin. Pyridoxine must be given alongside isoniazid, especially in diabetics, people "
       "with HIV, alcohol users, pregnant women, the malnourished and those with renal failure, to "
       "prevent peripheral neuropathy. Treatment adherence is critical: interrupted or "
       "single-drug therapy is the main driver of multidrug-resistant tuberculosis, so patients "
       "must never stop or skip doses because they feel better.",
  inter=[("Rifampicin", "Combined use is standard but hepatotoxicity risk is additive and greater than either alone", "major"),
         ("Phenytoin", "Isoniazid inhibits phenytoin metabolism causing toxicity; monitor levels", "major"),
         ("Carbamazepine", "Raised carbamazepine levels and increased hepatotoxicity", "major"),
         ("Alcohol", "Greatly increased hepatotoxicity and faster isoniazid metabolism", "major"),
         ("Paracetamol", "Increased hepatotoxicity risk", "moderate"),
         ("Valproate", "Raised valproate levels", "moderate"),
         ("Warfarin", "Enhanced anticoagulant effect", "moderate"),
         ("Levodopa", "Reduced effect of levodopa", "moderate"),
         ("Antacids containing aluminium", "Reduced isoniazid absorption; separate by at least an hour", "moderate"),
         ("Tyramine-rich and histamine-rich foods such as aged cheese and some fish", "Isoniazid is a weak MAO inhibitor; flushing, headache and palpitations can occur", "moderate")],
  food="Take on an empty stomach, at least an hour before food, because food substantially "
       "reduces absorption. If nausea is a problem it may be taken with a small amount of food on "
       "medical advice. Avoid alcohol completely. Limit aged cheese and certain fish, which can "
       "cause flushing and headache.",
  preg="Used in pregnancy when tuberculosis requires treatment, since untreated tuberculosis is "
       "far more dangerous to mother and fetus. Pyridoxine supplementation is essential and liver "
       "monitoring is intensified, as hepatotoxicity risk is higher in pregnancy and the "
       "postpartum period.",
  lact="Compatible with breastfeeding. The infant should receive pyridoxine if also on isoniazid "
       "preventive therapy.",
  organ="No adjustment needed in renal impairment for standard doses, though slow acetylators with "
        "renal failure may accumulate. Avoid or use with great caution and intensive monitoring in "
        "hepatic impairment.",
  store="Below 25 degrees Celsius, protected from light and moisture. Keep in the original "
        "blister; fixed-dose combination tablets are moisture-sensitive.",
  od="Overdose causes the triad of refractory seizures, metabolic acidosis and coma, typically "
     "within 30 to 120 minutes. It is a true emergency. High-dose intravenous pyridoxine is the "
     "specific antidote, given gram for gram with the ingested dose, alongside benzodiazepines "
     "for seizures and correction of acidosis. Haemodialysis may help in massive overdose.",
  monitor="Baseline liver function, repeated at 2 to 4 weeks and then as clinically indicated, "
          "and immediately if symptoms appear. Monitor weight for dose adjustment, visual acuity "
          "if on ethambutol too, and enquire about numbness and tingling at every visit. Adherence "
          "monitoring is part of standard tuberculosis care.",
  counsel=["Take every dose; stopping early or missing doses is how drug-resistant tuberculosis develops",
           "Take it on an empty stomach, an hour before food",
           "Take your pyridoxine (vitamin B6) tablet to protect your nerves",
           "Stop the tablets and get a liver test the same day if you develop vomiting, severe tiredness, dark urine or yellow eyes",
           "Do not drink any alcohol during treatment",
           "Report numbness or burning in your hands or feet",
           "You will feel better long before the infection is cured; complete the full course"],
  price="Supplied free through India's national tuberculosis programme; private cost around "
        "Rs 20 to 60 per strip.",
  pregnancy_category="US FDA former category C")

D("rifampicin", "Rifampicin (Rifampin)",
  cls="First-line antitubercular agent (rifamycin)",
  atc="J04AB02", rx=True, sched="Schedule H",
  alias=["rifampin", "rcin", "r-cin", "rifa"],
  brands_in=["R-Cin", "Rifacilin", "Akurit (combination)", "Forecox (combination)"],
  brands_gl=["Rifadin", "Rimactane"],
  treats=["Pulmonary and extrapulmonary tuberculosis", "Leprosy", "Latent tuberculosis",
          "Meningococcal carriage prophylaxis", "Staphylococcal prosthetic device infection",
          "Brucellosis (with doxycycline)", "Pruritus of cholestasis"],
  uses="Rifampicin is the most important single drug in tuberculosis treatment and the reason "
       "modern short-course therapy is possible. It is also central to multidrug therapy for "
       "leprosy, is used as a single dose for meningococcal contacts, and is added to other "
       "antibiotics for staphylococcal infection of prosthetic joints and heart valves because it "
       "penetrates biofilm.",
  moa="Binds the beta subunit of bacterial DNA-dependent RNA polymerase and blocks the initiation "
      "of transcription, preventing RNA synthesis. It is bactericidal and, importantly, kills "
      "semi-dormant bacilli, which is what allows treatment duration to be shortened. Mutations in "
      "the rpoB gene confer resistance, and rpoB mutation detection is the basis of rapid "
      "molecular tests such as Xpert MTB/RIF. Rifampicin is a powerful inducer of CYP3A4, CYP2C9, "
      "CYP2C19 and P-glycoprotein, which creates an extensive and clinically critical interaction "
      "profile.",
  adult="10 mg/kg once daily, usually 450 mg for body weight under 50 kg and 600 mg for 50 kg or "
        "more, taken on an empty stomach. Leprosy: 600 mg once monthly in multidrug therapy. "
        "Meningococcal prophylaxis: 600 mg twice daily for 2 days.",
  ped="10 to 20 mg/kg once daily, maximum 600 mg, by weight band in the national programme.",
  maxd="600 mg per day for tuberculosis; higher doses are used in research settings only.",
  forms=["Capsule 150 mg / 300 mg / 450 mg", "Syrup 100 mg/5 mL", "Injection 600 mg",
         "Fixed-dose combinations with isoniazid, pyrazinamide, ethambutol"],
  se_common=["Orange-red discoloration of urine, sweat, tears and saliva, which is harmless but "
             "will permanently stain soft contact lenses and some clothing",
             "Nausea and loss of appetite", "Abdominal discomfort", "Rash", "Headache"],
  se_serious=["Hepatotoxicity, usually cholestatic, additive with isoniazid",
              "Flu-like syndrome with fever, chills and myalgia, more common with intermittent dosing",
              "Thrombocytopenia and purpura", "Haemolytic anaemia",
              "Acute kidney injury and interstitial nephritis",
              "Shock and disseminated intravascular coagulation with high intermittent doses",
              "Severe hypersensitivity, DRESS and Stevens-Johnson syndrome",
              "Adrenal crisis in patients on replacement steroids, by accelerating steroid metabolism"],
  contra=["Rifamycin hypersensitivity", "Jaundice or active severe liver disease",
          "Previous rifampicin-induced thrombocytopenia or renal failure",
          "Concurrent use with certain protease inhibitors and other drugs whose levels would be "
          "rendered subtherapeutic"],
  warn="Rifampicin's interactions are its biggest practical danger because it accelerates the "
       "metabolism of a very large number of drugs. It makes combined oral contraceptives "
       "unreliable, so an alternative non-hormonal method is essential throughout treatment and "
       "for a month after. It can render antiretrovirals, direct oral anticoagulants, "
       "tacrolimus, ciclosporin, many antiepileptics, oral antidiabetics, some antifungals and "
       "corticosteroids ineffective, which can cause transplant rejection, treatment failure or "
       "adrenal crisis. Every medicine a patient takes must be reviewed when rifampicin is "
       "started and again when it is stopped, since induction takes about a week to develop and "
       "two weeks to wear off. Patients should be warned in advance about the harmless orange "
       "discoloration of body fluids, otherwise it causes alarm, and about permanent staining of "
       "contact lenses.",
  inter=[("Combined oral contraceptives and progestogen implants", "Markedly reduced efficacy; use a non-hormonal method during treatment and for 4 weeks after", "major"),
         ("Warfarin", "Greatly reduced anticoagulant effect; INR falls and the dose often needs doubling, then reducing again when rifampicin stops", "major"),
         ("Direct oral anticoagulants such as apixaban and rivaroxaban", "Substantially reduced levels and risk of thrombosis; avoid the combination", "major"),
         ("Protease inhibitors and some antiretrovirals", "Loss of antiretroviral efficacy; regimens must be adjusted by an HIV specialist", "major"),
         ("Tacrolimus and ciclosporin", "Dramatically reduced levels and risk of graft rejection", "major"),
         ("Corticosteroids", "Accelerated metabolism; doses often need doubling, and adrenal crisis can occur in replacement therapy", "major"),
         ("Oral hypoglycaemics such as glimepiride and gliclazide", "Reduced effect and loss of glycaemic control", "major"),
         ("Phenytoin, carbamazepine, lamotrigine", "Reduced antiepileptic levels with loss of seizure control", "major"),
         ("Azole antifungals", "Mutual reduction in levels", "major"),
         ("Statins", "Reduced statin levels", "moderate"),
         ("Levothyroxine", "Increased requirement", "moderate"),
         ("Isoniazid", "Additive hepatotoxicity, though the combination is standard and necessary", "major")],
  food="Take on an empty stomach, one hour before or two hours after food, because food reduces "
       "absorption significantly. Avoid alcohol. Antacids should be separated by at least an hour.",
  preg="Used in pregnancy when tuberculosis treatment is required; the benefit greatly outweighs "
       "the risk. Vitamin K is given to mother and newborn if rifampicin is used in late "
       "pregnancy, because of a risk of neonatal haemorrhage.",
  lact="Compatible with breastfeeding; milk may be coloured orange.",
  organ="No adjustment for renal impairment at standard doses. Avoid or use with intensive "
        "monitoring in hepatic impairment; reduce the dose in significant liver disease.",
  store="Below 25 degrees Celsius, protected from light and moisture, in the original container. "
        "Rifampicin degrades with moisture and heat, and fixed-dose combinations can suffer "
        "reduced rifampicin bioavailability if poorly stored.",
  od="Overdose causes the striking red man syndrome with orange-red discoloration of skin, "
     "sclerae, urine and sweat, along with nausea, vomiting, abdominal pain, hepatic "
     "enlargement, jaundice and, in severe cases, cardiac arrest. Treatment is supportive with "
     "activated charcoal if early, antiemetics and intensive supportive care. Seek emergency care.",
  monitor="Baseline and periodic liver function, full blood count including platelets, renal "
          "function, and a complete review of concurrent medicines at the start and end of "
          "treatment. Adherence monitoring as part of tuberculosis care.",
  counsel=["Your urine, sweat and tears will turn orange-red; this is harmless but it will "
           "permanently stain soft contact lenses, so wear glasses during treatment",
           "Take it on an empty stomach, an hour before food",
           "The pill and hormonal implants will not work reliably; use condoms or another non-hormonal method during treatment and for a month after",
           "Tell every doctor and pharmacist that you are on rifampicin before starting any new medicine",
           "Stop and get a liver test if you develop vomiting, yellow eyes or dark urine",
           "Never miss doses; resistance develops when treatment is irregular"],
  price="Supplied free through India's national tuberculosis programme; private cost around "
        "Rs 40 to 120 per strip.",
  pregnancy_category="US FDA former category C")

D("pyrazinamide", "Pyrazinamide",
  cls="First-line antitubercular agent",
  atc="J04AK01", rx=True, sched="Schedule H",
  alias=["pza", "z", "pyzina"],
  brands_in=["Pyzina", "Pyrazinamide IP", "Akurit-4 (combination)"],
  brands_gl=["Tebrazid", "Zinamide"],
  treats=["Pulmonary and extrapulmonary tuberculosis (intensive phase)", "Tuberculous meningitis",
          "Drug-resistant tuberculosis regimens"],
  uses="Pyrazinamide is used in the first two months, the intensive phase, of tuberculosis "
       "treatment. Its particular value is activity against bacilli inside acidic environments "
       "such as macrophages and caseous lesions, which allows the overall treatment duration to be "
       "shortened from nine months to six. It penetrates the cerebrospinal fluid well and is "
       "important in tuberculous meningitis.",
  moa="A prodrug converted by mycobacterial pyrazinamidase to pyrazinoic acid, which accumulates "
      "in the acidic intracellular environment, disrupts membrane potential and energy production "
      "and inhibits fatty acid synthase I. Its activity requires an acidic pH, which is why it is "
      "most effective early in treatment when inflammation produces acidic conditions. Mutations "
      "in pncA, the pyrazinamidase gene, cause resistance.",
  adult="25 mg/kg once daily (range 20 to 30 mg/kg), typically 1000 mg for under 50 kg, 1500 mg "
        "for 50 to 70 kg and 2000 mg above 70 kg, for the first 2 months.",
  ped="30 to 40 mg/kg once daily by weight band.",
  maxd="2 g per day.",
  forms=["Tablet 500 mg / 750 mg / 1000 mg", "Fixed-dose combination tablets"],
  se_common=["Raised serum uric acid, which is almost universal and usually asymptomatic",
             "Joint pains (arthralgia), often in the shoulders",
             "Nausea and loss of appetite", "Mild flushing", "Rash", "Photosensitivity"],
  se_serious=["Hepatotoxicity, which is dose-dependent and the most serious adverse effect",
              "Acute gout precipitated by hyperuricaemia",
              "Severe hypersensitivity and DRESS", "Thrombocytopenia",
              "Sideroblastic anaemia", "Interstitial nephritis", "Porphyria exacerbation"],
  contra=["Pyrazinamide hypersensitivity", "Acute gout", "Severe hepatic impairment or acute liver disease",
          "Porphyria"],
  warn="Pyrazinamide is the most hepatotoxic of the first-line antitubercular drugs, particularly "
       "at higher doses, so it is usually the first drug withdrawn when drug-induced liver injury "
       "occurs during tuberculosis treatment. It raises uric acid in nearly everyone by blocking "
       "renal urate excretion, which commonly causes aching joints and can precipitate a genuine "
       "gout attack in susceptible patients. Mild arthralgia with a raised urate alone does not "
       "usually require stopping the drug and responds to simple analgesia, but true gout does. "
       "In diabetic patients glycaemic control can become more difficult. Use with caution in "
       "pregnancy, where data are more limited than for the other first-line drugs.",
  inter=[("Allopurinol and febuxostat", "Pyrazinamide raises urate and antagonises urate-lowering therapy", "moderate"),
         ("Isoniazid and rifampicin", "Additive hepatotoxicity, though the combination is standard", "major"),
         ("Probenecid", "Mutual interference with urate excretion", "moderate"),
         ("Ciclosporin", "Reduced ciclosporin levels", "moderate"),
         ("Oral hypoglycaemics", "Glycaemic control may deteriorate", "moderate")],
  food="Can be taken with or without food; food reduces nausea. Avoid alcohol. Maintain a good "
       "fluid intake to help urate excretion.",
  preg="Data are more limited than for other first-line drugs, but it is used in pregnancy by "
       "WHO-aligned programmes when needed; the risk of untreated tuberculosis is far greater.",
  lact="Compatible with breastfeeding; small amounts pass into milk.",
  organ="Renal impairment: reduce to 25 to 35 mg/kg three times weekly if creatinine clearance is "
        "below 30 mL/min, and give after dialysis. Avoid in severe hepatic impairment.",
  store="Below 25 degrees Celsius in a dry place, protected from light.",
  od="Overdose primarily causes hepatic injury and hyperuricaemia. Treatment is supportive; "
     "haemodialysis removes the drug.",
  monitor="Baseline and periodic liver function, serum uric acid if joint symptoms develop, and "
          "blood glucose in diabetic patients. Enquire about joint pain and about symptoms of "
          "hepatitis at every visit.",
  counsel=["Aching joints, especially shoulders, are common and usually settle; tell your doctor "
           "if one joint becomes hot, red and very painful, which may be gout",
           "Stop the tablets and get a liver test if you develop vomiting, yellow eyes or dark urine",
           "Drink plenty of water",
           "Avoid alcohol",
           "Protect your skin from strong sunlight",
           "This drug is given only for the first two months; the others continue longer"],
  price="Supplied free through India's national tuberculosis programme; private cost around "
        "Rs 40 to 100 per strip.",
  pregnancy_category="US FDA former category C")

D("ethambutol", "Ethambutol",
  cls="First-line antitubercular agent",
  atc="J04AK02", rx=True, sched="Schedule H",
  alias=["emb", "e", "myambutol"],
  brands_in=["Mycobutol", "Themibutol", "Akurit-4 (combination)"],
  brands_gl=["Myambutol"],
  treats=["Pulmonary and extrapulmonary tuberculosis", "Mycobacterium avium complex infection",
          "Drug-resistant tuberculosis regimens"],
  uses="Ethambutol is used in the intensive phase of tuberculosis treatment, chiefly to protect "
       "the other drugs against the emergence of resistance rather than for its own bactericidal "
       "power. It is also part of treatment for Mycobacterium avium complex disease.",
  moa="Inhibits arabinosyl transferases encoded by the embCAB operon, blocking polymerisation of "
      "arabinogalactan, an essential component of the mycobacterial cell wall. The effect is "
      "bacteriostatic. Interference with zinc-dependent enzymes and metal chelation in the retina "
      "is thought to underlie the characteristic optic neuropathy.",
  adult="15 mg/kg once daily (range 15 to 20 mg/kg), typically 800 mg for under 50 kg, 1000 mg "
        "for 50 to 70 kg and 1200 mg above 70 kg.",
  ped="20 mg/kg once daily (range 15 to 25 mg/kg). Used in children when necessary, with the "
      "caveat that young children cannot reliably report visual change, so dosing must be careful "
      "and the drug avoided where an alternative exists.",
  maxd="1600 mg per day; cumulative exposure matters more than a single dose for ocular toxicity.",
  forms=["Tablet 400 mg / 600 mg / 800 mg", "Fixed-dose combination tablets"],
  se_common=["Nausea", "Abdominal discomfort", "Headache", "Dizziness", "Rash",
             "Raised serum uric acid"],
  se_serious=["Optic neuritis causing reduced visual acuity, loss of red-green colour "
              "discrimination and central scotoma, which is dose-related and may be irreversible "
              "if the drug is not stopped promptly",
              "Peripheral neuropathy", "Hepatotoxicity (less than other first-line drugs)",
              "Acute gout", "Thrombocytopenia", "Severe hypersensitivity"],
  contra=["Ethambutol hypersensitivity", "Pre-existing optic neuritis",
          "Children too young to report visual symptoms, where an alternative exists",
          "Inability to cooperate with visual monitoring (relative)"],
  warn="Optic neuritis is the defining toxicity and the entire basis for how ethambutol is "
       "monitored. It is dose- and duration-related, more likely in renal impairment because the "
       "drug is renally cleared, and it typically presents as blurred vision or difficulty "
       "distinguishing red from green. Every patient must be told explicitly to stop the drug and "
       "report immediately if vision changes in any way, because early withdrawal usually allows "
       "recovery while continued use can cause permanent loss. Baseline visual acuity and "
       "colour vision should be documented and rechecked monthly. The dose must be reduced in "
       "renal impairment, where most cases of serious ocular toxicity occur.",
  inter=[("Antacids containing aluminium hydroxide", "Reduce ethambutol absorption; separate by at least 4 hours", "moderate"),
         ("Other neurotoxic drugs such as isoniazid and linezolid", "Additive risk of optic and peripheral neuropathy", "moderate"),
         ("Allopurinol", "Ethambutol raises urate and may antagonise urate-lowering therapy", "moderate")],
  food="Can be taken with or without food. Separate from aluminium-containing antacids by several "
       "hours.",
  preg="Considered acceptable in pregnancy and is part of standard regimens when tuberculosis "
       "requires treatment.",
  lact="Compatible with breastfeeding.",
  organ="Renal impairment: this is critical, because ethambutol is renally excreted and "
        "accumulation causes ocular toxicity. Reduce to 15 to 25 mg/kg three times weekly if "
        "creatinine clearance is below 30 mL/min, and give after dialysis. No hepatic adjustment "
        "needed.",
  store="Below 25 degrees Celsius in a dry place, protected from light.",
  od="Overdose causes visual disturbance, nausea, vomiting, abdominal pain, confusion and "
     "hallucinations. Treatment is supportive; haemodialysis and peritoneal dialysis remove the "
     "drug.",
  monitor="Baseline visual acuity (Snellen) and colour vision (Ishihara) before starting, then "
          "monthly during treatment, with direct enquiry about vision at every visit. Renal "
          "function at baseline and periodically. Uric acid if joint symptoms occur.",
  counsel=["Stop this tablet and contact your doctor the same day if your vision becomes blurred, "
           "colours look different, or you have difficulty telling red from green",
           "Have your eyes and colour vision checked before starting and then monthly",
           "Tell your doctor if you have kidney problems, because the dose must be lower",
           "Keep antacids several hours apart from this tablet",
           "Do not stop any of your tuberculosis tablets without medical advice"],
  price="Supplied free through India's national tuberculosis programme; private cost around "
        "Rs 60 to 150 per strip.",
  pregnancy_category="US FDA former category B")

D("fluconazole", "Fluconazole",
  cls="Triazole antifungal",
  atc="J02AC01", rx=True, sched="Schedule H",
  alias=["forcan", "diflucan", "zocon"],
  brands_in=["Forcan", "Zocon", "Flucos", "Syscan"],
  brands_gl=["Diflucan"],
  treats=["Vaginal candidiasis (thrush)", "Oral and oesophageal candidiasis", "Candidaemia",
          "Cryptococcal meningitis", "Tinea infections (as an option)", "Candidal balanitis",
          "Prophylaxis of fungal infection in immunocompromised patients",
          "Recurrent vulvovaginal candidiasis"],
  uses="Fluconazole is the standard treatment for vaginal and oral candidiasis, where a single "
       "150 mg dose cures most uncomplicated vaginal thrush. It treats invasive candidiasis and "
       "cryptococcal meningitis, is used for maintenance therapy in HIV-associated cryptococcal "
       "disease, and is sometimes used in weekly doses for fungal skin and nail infection. Its "
       "excellent oral absorption and cerebrospinal fluid penetration make it unusually versatile "
       "among antifungals.",
  moa="Inhibits fungal cytochrome P450 enzyme 14-alpha-demethylase (CYP51), blocking conversion of "
      "lanosterol to ergosterol. Depletion of ergosterol and accumulation of toxic methylated "
      "sterol precursors disrupt fungal membrane structure and function, giving a fungistatic "
      "effect against most Candida species. Its selectivity for fungal rather than human P450 "
      "enzymes is good but incomplete, which accounts for interactions with drugs metabolised by "
      "CYP2C9, CYP2C19 and CYP3A4.",
  adult="Vaginal candidiasis: 150 mg as a single oral dose. Recurrent vaginal candidiasis: 150 mg "
        "weekly for 6 months after an induction course. Oral candidiasis: 50 to 100 mg daily for "
        "7 to 14 days. Oesophageal candidiasis: 200 to 400 mg daily. Candidaemia: 800 mg loading "
        "dose then 400 mg daily. Cryptococcal meningitis consolidation: 400 to 800 mg daily. Tinea: "
        "150 mg weekly for 4 to 6 weeks.",
  ped="3 to 12 mg/kg once daily depending on the infection; 6 to 12 mg/kg for invasive disease. "
      "Confirm the dose with a paediatrician.",
  maxd="800 mg per day, occasionally 1200 mg in cryptococcal disease under specialist care.",
  forms=["Tablet or capsule 50 mg / 100 mg / 150 mg / 200 mg / 400 mg",
         "Oral suspension 50 mg/5 mL", "Infusion 2 mg/mL", "Eye drops"],
  se_common=["Headache", "Nausea", "Abdominal pain", "Diarrhoea", "Rash", "Altered taste",
             "Raised liver enzymes"],
  se_serious=["Hepatotoxicity, rarely severe or fatal",
              "QT prolongation and torsades de pointes, particularly at high doses",
              "Severe skin reactions: Stevens-Johnson syndrome, toxic epidermal neerolysis, DRESS",
              "Adrenal insufficiency with prolonged high-dose use",
              "Teratogenicity with high-dose use in the first trimester: craniofacial, skeletal "
              "and cardiac anomalies have been reported",
              "Alopecia with prolonged treatment"],
  contra=["Azole hypersensitivity",
          "Concurrent terfenadine at doses of 400 mg or more",
          "Concurrent cisapride, pimozide, quinidine or erythromycin (QT risk)",
          "High-dose use in pregnancy, especially the first trimester",
          "Congenital or acquired QT prolongation (caution)"],
  warn="A single 150 mg dose for thrush is very safe and widely used, but prolonged high-dose "
       "fluconazole is a different proposition: it inhibits CYP2C9, CYP2C19 and CYP3A4 and can "
       "raise levels of warfarin, phenytoin, sulfonylureas, statins and many other drugs "
       "substantially. High-dose use in the first trimester of pregnancy has been associated with "
       "a distinctive pattern of birth defects, so it should be avoided then, although a single "
       "150 mg dose has not been shown to carry meaningful risk. QT prolongation becomes relevant "
       "at higher doses or with other QT-prolonging drugs. Rising fluconazole resistance in "
       "Candida species, including Candida auris and Candida glabrata, means culture and "
       "sensitivity matter in invasive disease.",
  inter=[("Warfarin", "Markedly enhanced anticoagulation; INR can rise steeply, so monitor closely", "major"),
         ("Phenytoin", "Raised phenytoin levels and toxicity", "major"),
         ("Sulfonylureas such as glimepiride and gliclazide", "Risk of significant hypoglycaemia", "major"),
         ("Simvastatin and atorvastatin", "Raised statin levels with risk of myopathy and rhabdomyolysis", "major"),
         ("Ciclosporin, tacrolimus, sirolimus", "Raised levels and nephrotoxicity; monitor levels", "major"),
         ("Amitriptyline and nortriptyline", "Raised levels and QT prolongation", "moderate"),
         ("QT-prolonging drugs: amiodarone, ondansetron, antipsychotics", "Additive torsades risk", "major"),
         ("Rifampicin", "Reduces fluconazole levels", "moderate"),
         ("Oral contraceptives", "Modest changes in hormone levels; clinical significance minor", "minor"),
         ("Midazolam", "Prolonged sedation", "moderate"),
         ("Carbamazepine", "Raised carbamazepine levels", "moderate")],
  food="Can be taken with or without food; absorption is excellent and unaffected by gastric pH, "
       "which is an advantage over itraconazole and ketoconazole. Avoid alcohol with prolonged "
       "courses.",
  preg="A single 150 mg dose is generally considered acceptable when needed, though many "
       "clinicians prefer topical treatment for thrush in pregnancy. High-dose or prolonged "
       "fluconazole must be avoided, particularly in the first trimester, because of a recognised "
       "pattern of congenital malformations.",
  lact="Compatible with breastfeeding; levels in milk are similar to plasma but well tolerated by "
       "the infant.",
  organ="Renal impairment: give the usual loading dose, then halve the maintenance dose if "
        "creatinine clearance is below 50 mL/min; give a full dose after each dialysis session. "
        "Use with caution and monitor liver function in hepatic impairment.",
  store="Below 30 degrees Celsius in a dry place. Store suspension as directed and shake before "
        "use.",
  od="Overdose has caused hallucinations and paranoid behaviour. Treatment is supportive with "
     "gastric lavage if early; a 3-hour haemodialysis session removes about half the drug.",
  monitor="Liver function with courses beyond a single dose, especially prolonged high-dose "
          "therapy; renal function; ECG and electrolytes where QT risk exists; INR in patients on "
          "warfarin; blood glucose in patients on sulfonylureas.",
  counsel=["A single tablet usually clears vaginal thrush; tell your doctor if symptoms persist after a few days",
           "Tell your doctor or pharmacist about every medicine you take, especially warfarin, diabetes tablets or statins",
           "Report a rash, yellowing of the eyes or dark urine",
           "Avoid it in early pregnancy unless your doctor has specifically advised a single dose",
           "If you get thrush repeatedly, ask about the cause and about longer preventive treatment"],
  price="Around Rs 15 to 40 for a single 150 mg tablet; Rs 60 to 180 for a strip of 200 mg "
        "tablets.",
  pregnancy_category="US FDA former category C; category D for high-dose use")

D("itraconazole", "Itraconazole",
  cls="Triazole antifungal",
  atc="J02AC02", rx=True, sched="Schedule H",
  alias=["itramac", "sporanox", "canditral"],
  brands_in=["Canditral", "Itraspor", "Sporanox", "Candiforce"],
  brands_gl=["Sporanox", "Tolsura"],
  treats=["Tinea corporis, cruris and pedis (ringworm)", "Onychomycosis (nail fungal infection)",
          "Allergic bronchopulmonary aspergillosis", "Chronic pulmonary aspergillosis",
          "Histoplasmosis and blastomycosis", "Sporotrichosis", "Oral and vaginal candidiasis",
          "Pityriasis versicolor"],
  uses="Itraconazole is the mainstay oral treatment for extensive or resistant ringworm and for "
       "fungal nail infection, both extremely common in India, and it has become more important as "
       "terbinafine-resistant dermatophyte infection has spread. It also treats allergic "
       "bronchopulmonary aspergillosis and the endemic mycoses, and has broader activity than "
       "fluconazole, covering Aspergillus and dermatophytes.",
  moa="Inhibits fungal CYP51 (14-alpha-demethylase), blocking ergosterol synthesis and disrupting "
      "the fungal cell membrane. Its greater lipophilicity than fluconazole gives it "
      "dermatophyte and Aspergillus activity and causes extensive accumulation in keratin, skin "
      "and nail, where it persists for weeks after treatment stops. This keratin reservoir is why "
      "pulse dosing works for nail infection. It is a potent CYP3A4 and P-glycoprotein inhibitor.",
  adult="Tinea corporis or cruris: 100 to 200 mg daily for 2 to 4 weeks, often 200 mg daily for "
        "widespread disease. Onychomycosis: 200 mg twice daily for one week per month (pulse "
        "therapy) for 2 months for fingernails and 3 to 4 months for toenails, or 200 mg daily "
        "continuously for 3 months. Allergic bronchopulmonary aspergillosis: 200 mg twice daily. "
        "Capsules must be taken with a full meal and an acidic drink.",
  ped="3 to 5 mg/kg daily; use is limited and should be under specialist guidance.",
  maxd="400 mg per day.",
  forms=["Capsule 100 mg / 200 mg", "Oral solution 10 mg/mL", "SUBA capsules (improved absorption)",
         "Infusion"],
  se_common=["Nausea", "Abdominal pain", "Diarrhoea", "Headache", "Rash", "Altered taste",
             "Raised liver enzymes", "Hypokalaemia with high doses"],
  se_serious=["Congestive heart failure, because itraconazole has a negative inotropic effect",
              "Hepatotoxicity including rare hepatic failure",
              "QT prolongation, mainly through interactions",
              "Severe drug interactions via CYP3A4 inhibition, including fatal arrhythmias with "
              "certain drugs and rhabdomyolysis with statins",
              "Peripheral neuropathy", "Hearing loss, sometimes permanent",
              "Severe hypersensitivity and Stevens-Johnson syndrome",
              "Adrenal insufficiency"],
  contra=["Azole hypersensitivity",
          "Congestive heart failure or a history of it, or ventricular dysfunction",
          "Pregnancy, and in women of childbearing potential unless effective contraception is used",
          "Concurrent simvastatin, lovastatin or atorvastatin at higher doses",
          "Concurrent cisapride, pimozide, quinidine, dofetilide, terfenadine (arrhythmia risk)",
          "Concurrent ergot alkaloids",
          "Concurrent midazolam (oral) or triazolam",
          "Concurrent colchicine in renal or hepatic impairment",
          "Concurrent eplerenone or ranolazine"],
  warn="Absorption is the practical pitfall: itraconazole capsules need gastric acid and food, so "
       "they must be taken immediately after a full meal, ideally with an acidic drink such as "
       "cola, and acid-suppressing drugs including proton pump inhibitors and antacids drastically "
       "reduce absorption and cause treatment failure. The oral solution is the opposite and should "
       "be taken on an empty stomach. The cardiac warning is important and often forgotten: "
       "itraconazole depresses myocardial contractility and must not be used in heart failure. Its "
       "potent CYP3A4 inhibition creates a long list of contraindicated combinations, and every "
       "concurrent drug must be checked. Because treatment for nail infection runs for months, "
       "liver function should be checked at baseline and periodically.",
  boxed="Do not use for onychomycosis in patients with evidence of ventricular dysfunction such as "
        "congestive heart failure. Co-administration with certain drugs is contraindicated because "
        "of the risk of serious cardiovascular events including QT prolongation, torsades de "
        "pointes, ventricular tachycardia, cardiac arrest and sudden death.",
  inter=[("Simvastatin, lovastatin", "Severe rise in statin levels with rhabdomyolysis; contraindicated", "contraindicated"),
         ("Cisapride, pimozide, quinidine, dofetilide, terfenadine", "Fatal arrhythmias; contraindicated", "contraindicated"),
         ("Ergot alkaloids", "Acute ergotism; contraindicated", "contraindicated"),
         ("Proton pump inhibitors, H2 blockers, antacids", "Markedly reduce capsule absorption and cause treatment failure", "major"),
         ("Rifampicin, phenytoin, carbamazepine", "Dramatically reduce itraconazole levels; avoid the combination", "major"),
         ("Warfarin", "Enhanced anticoagulation", "major"),
         ("Ciclosporin, tacrolimus, sirolimus", "Markedly raised levels", "major"),
         ("Oral midazolam and triazolam", "Profound prolonged sedation; contraindicated", "contraindicated"),
         ("Colchicine", "Potentially fatal toxicity, particularly in renal impairment", "major"),
         ("Calcium channel blockers", "Raised levels, negative inotropic effect and oedema", "major"),
         ("Direct oral anticoagulants", "Raised levels and bleeding risk", "major")],
  food="Capsules must be taken immediately after a full meal, with an acidic drink such as cola if "
       "gastric acid is low; the oral solution must be taken on an empty stomach. Avoid antacids "
       "and acid-reducing drugs, or separate them by at least 2 hours. Avoid grapefruit juice.",
  preg="Contraindicated in pregnancy for onychomycosis and other non-life-threatening indications. "
       "Effective contraception should continue for 2 months after stopping, given the long "
       "tissue half-life.",
  lact="Avoid; itraconazole passes into milk and has a long half-life.",
  organ="Avoid the intravenous form if creatinine clearance is below 30 mL/min. Use oral forms "
        "with caution in renal impairment. Use with caution in hepatic impairment and monitor "
        "liver function; avoid in active liver disease.",
  store="Below 25 to 30 degrees Celsius, protected from light and moisture.",
  od="Overdose experience is limited; expect gastrointestinal effects. Treatment is supportive; "
     "not removed by dialysis.",
  monitor="Baseline and periodic liver function for courses beyond a month, potassium with high "
          "doses, signs and symptoms of heart failure (breathlessness, oedema, weight gain), and "
          "a full review of concurrent medicines before starting.",
  counsel=["Take capsules straight after a full meal; on an empty stomach they may not work",
           "Avoid antacids and acid-reducing tablets, or take them several hours apart",
           "Tell your doctor at once about breathlessness, swollen ankles or sudden weight gain",
           "Tell your doctor or pharmacist about every other medicine, especially statins and heart tablets",
           "Nail infection treatment takes months to show results because the nail has to grow out",
           "Avoid pregnancy during treatment and for 2 months after"],
  price="Around Rs 150 to 400 for a strip of 10 (100 mg).",
  pregnancy_category="US FDA former category C; contraindicated for onychomycosis in pregnancy")

D("terbinafine", "Terbinafine",
  cls="Allylamine antifungal",
  atc="D01BA02", rx=True, sched="Schedule H (oral); topical OTC",
  alias=["lamisil", "terbicip", "sebifin"],
  brands_in=["Terbicip", "Sebifin", "Lamisil", "Zimig"],
  brands_gl=["Lamisil"],
  treats=["Tinea corporis, cruris and pedis (ringworm)", "Onychomycosis",
          "Tinea capitis", "Cutaneous candidiasis (topical)", "Pityriasis versicolor (topical)"],
  uses="Terbinafine is the first-line oral treatment for fungal nail infection and for extensive "
       "ringworm, with topical cream used for localised tinea and athlete's foot. It is "
       "fungicidal against dermatophytes, which gives it an advantage over the fungistatic azoles "
       "for these infections, although terbinafine-resistant Trichophyton indotineae has spread "
       "widely in India and is now a major clinical problem, often requiring itraconazole instead.",
  moa="Inhibits squalene epoxidase, an early enzyme in the fungal ergosterol pathway. This both "
      "depletes ergosterol and causes toxic intracellular accumulation of squalene, which kills "
      "the fungal cell, making terbinafine fungicidal rather than merely fungistatic against "
      "dermatophytes. Squalene epoxidase is not a cytochrome P450 enzyme, which is why terbinafine "
      "has far fewer interactions than the azoles, although it does inhibit CYP2D6.",
  adult="Tinea corporis or cruris: 250 mg once daily for 2 to 4 weeks. Tinea pedis: 250 mg daily "
        "for 2 to 6 weeks. Fingernail onychomycosis: 250 mg daily for 6 weeks. Toenail "
        "onychomycosis: 250 mg daily for 12 weeks. Topical cream: apply once or twice daily for "
        "1 to 2 weeks for tinea pedis, continuing a few days after clearance.",
  ped="Weight-based for tinea capitis: 62.5 mg daily under 20 kg, 125 mg for 20 to 40 kg, 250 mg "
      "above 40 kg, for 4 weeks. Confirm with a paediatrician.",
  maxd="250 mg per day.",
  forms=["Tablet 250 mg", "Topical cream 1 percent", "Gel", "Spray", "Topical solution"],
  se_common=["Taste disturbance or loss of taste, which can last weeks to months and occasionally "
             "does not fully recover",
             "Nausea", "Abdominal discomfort", "Diarrhoea", "Headache", "Rash",
             "Raised liver enzymes", "Local irritation with topical use"],
  se_serious=["Hepatotoxicity including rare liver failure requiring transplant",
              "Severe skin reactions: Stevens-Johnson syndrome, toxic epidermal necrolysis, DRESS, "
              "acute generalised exanthematous pustulosis",
              "Drug-induced lupus erythematosus and exacerbation of existing lupus",
              "Neutropenia and agranulocytosis", "Permanent loss of taste or smell",
              "Depression and anxiety", "Precipitation or worsening of psoriasis"],
  contra=["Terbinafine hypersensitivity",
          "Chronic or active liver disease",
          "Severe renal impairment (creatinine clearance under 50 mL/min) for oral use",
          "Systemic lupus erythematosus (relative)"],
  warn="Liver injury is the reason oral terbinafine requires baseline liver function testing "
       "before starting and repeat testing at 4 to 6 weeks for the long courses used in nail "
       "infection. It should not be given to anyone with active liver disease. Taste disturbance "
       "is common, under-warned about and genuinely distressing, occasionally persisting after "
       "treatment ends; it can cause weight loss. In India the spread of terbinafine-resistant "
       "Trichophyton indotineae means that recalcitrant or recurrent ringworm that fails "
       "terbinafine should prompt a switch to itraconazole and a review of whether a topical "
       "steroid-antifungal combination cream has been driving the resistance, since misuse of "
       "those irrational combination creams is a major contributor to the problem.",
  inter=[("CYP2D6 substrates: metoprolol, propranolol, amitriptyline, nortriptyline, fluoxetine, paroxetine, risperidone, tamoxifen", "Terbinafine inhibits CYP2D6 and raises their levels; tamoxifen activation is reduced", "major"),
         ("Rifampicin", "Reduces terbinafine levels substantially", "moderate"),
         ("Cimetidine", "Raises terbinafine levels", "moderate"),
         ("Caffeine", "Reduced clearance", "minor"),
         ("Warfarin", "Occasional INR changes; monitor", "moderate"),
         ("Ciclosporin", "Reduced ciclosporin levels", "moderate")],
  food="Can be taken with or without food. Avoid alcohol during treatment because of the hepatic "
       "risk.",
  preg="Avoid in pregnancy; fungal nail and skin infections can wait until after delivery.",
  lact="Avoid during breastfeeding; terbinafine passes into milk. Topical use is acceptable if "
       "kept away from the nipple area.",
  organ="Oral terbinafine is not recommended if creatinine clearance is below 50 mL/min. "
        "Contraindicated in chronic or active liver disease.",
  store="Below 30 degrees Celsius in a dry place, protected from light.",
  od="Overdose causes headache, nausea, epigastric pain and dizziness. Treatment is supportive "
     "with activated charcoal if early.",
  monitor="Baseline liver function before oral treatment and repeat at 4 to 6 weeks for courses "
          "longer than a month; full blood count if infection or bruising develops; and enquiry "
          "about taste change, rash and mood at review.",
  counsel=["You may lose your sense of taste for a while; tell your doctor if it is severe or does not recover",
           "Stop and seek advice if you develop yellow eyes, dark urine, persistent nausea or severe tiredness",
           "Report any widespread rash, blistering or mouth ulcers immediately",
           "Nail treatment takes months to look better because the nail must grow out",
           "Avoid alcohol during the course",
           "Avoid steroid-containing antifungal creams, which make ringworm harder to cure"],
  price="Around Rs 60 to 180 for a strip of 10 (250 mg); cream 10 g about Rs 70 to 150.",
  pregnancy_category="US FDA former category B")

D("clotrimazole", "Clotrimazole",
  cls="Imidazole antifungal (topical)",
  atc="D01AC01", rx=False, sched="OTC",
  alias=["candid", "canesten", "clotrimazol"],
  brands_in=["Candid", "Canesten", "Clop-G (combination)", "Surfaz"],
  brands_gl=["Canesten", "Lotrimin", "Mycelex"],
  treats=["Tinea corporis, cruris and pedis", "Cutaneous candidiasis", "Vaginal candidiasis",
          "Pityriasis versicolor", "Candidal nappy rash", "Oral candidiasis (lozenge)",
          "Otomycosis (fungal ear infection)"],
  uses="Clotrimazole is the standard topical antifungal for ringworm, athlete's foot, jock itch, "
       "candidal skin and nappy rash, and vaginal thrush, available over the counter as cream, "
       "powder, lotion, vaginal pessary and ear drops. It is cheap, safe and effective for "
       "localised infection, and a vaginal pessary or cream is the preferred treatment for thrush "
       "in pregnancy.",
  moa="Inhibits fungal 14-alpha-demethylase, blocking ergosterol synthesis and disrupting "
      "membrane integrity and permeability. At the higher concentrations achieved on skin it also "
      "directly damages the fungal cell membrane, so topical clotrimazole is effectively "
      "fungicidal. Systemic absorption through intact skin is negligible, which is why it is so "
      "safe.",
  adult="Skin: apply a thin layer to the affected area and about 2 cm beyond its edge, two or "
        "three times daily. Continue for 1 to 2 weeks after the rash clears, which usually means a "
        "total of 2 to 4 weeks for ringworm and up to 4 to 6 weeks for athlete's foot. Vaginal: "
        "500 mg pessary as a single dose, or 100 mg pessary nightly for 6 nights, or 1 percent "
        "cream intravaginally for 6 nights. Ear drops: 2 to 3 drops two or three times daily.",
  ped="Same topical application as adults; safe in infants for candidal nappy rash. Avoid "
      "occlusive nappies over treated skin, which increase absorption.",
  maxd="Not applicable for topical use.",
  forms=["Cream 1 percent", "Dusting powder 1 percent", "Lotion", "Vaginal pessary 100 mg / 500 mg",
         "Vaginal cream 1 percent / 2 percent", "Ear drops 1 percent", "Mouth paint", "Lozenge"],
  se_common=["Local burning, stinging or itching on application", "Mild erythema", "Dryness",
             "Vaginal irritation with pessaries"],
  se_serious=["Contact allergic dermatitis", "Severe local hypersensitivity (uncommon)",
              "Rarely, systemic hypersensitivity"],
  contra=["Clotrimazole or imidazole hypersensitivity",
          "Not for ophthalmic use"],
  warn="The commonest reason topical antifungal treatment fails is stopping too early: the rash "
       "clears before the fungus is eradicated, so treatment must continue for one to two weeks "
       "beyond visible clearance. The second common problem in India is the widespread use of "
       "irrational combination creams containing clotrimazole with a potent steroid such as "
       "beclometasone or clobetasol, often with an antibiotic. These creams suppress the "
       "appearance of ringworm while allowing it to spread, cause steroid atrophy and "
       "steroid-induced tinea incognito, and have contributed to antifungal resistance. Plain "
       "clotrimazole, not a steroid combination, is the correct treatment for ringworm. Vaginal "
       "pessaries and creams can weaken latex condoms and diaphragms.",
  inter=[("Latex condoms and diaphragms", "Vaginal cream and pessary bases can damage latex, reducing contraceptive reliability for up to 5 days", "moderate"),
         ("Topical tacrolimus or pimecrolimus", "No significant interaction, but diagnosis should be confirmed", "minor"),
         ("Oral tacrolimus or sirolimus", "Rare reports of raised levels with extensive topical or vaginal use", "minor")],
  food="Not applicable.",
  preg="Topical and vaginal clotrimazole is the preferred treatment for thrush in pregnancy, as "
       "systemic absorption is minimal. Applicators should be used with care in late pregnancy.",
  lact="Compatible with breastfeeding. Wash the cream off the nipple area before feeding if "
       "treating the breast.",
  organ="No adjustment needed; systemic absorption is negligible.",
  store="Below 25 to 30 degrees Celsius. Do not freeze. Keep pessaries in their foil wrapping "
        "until use. Discard ear drops 4 weeks after opening.",
  od="Topical overdose is not a practical concern. Accidental ingestion of cream may cause nausea; "
     "treatment is supportive.",
  monitor="Clinical response over 1 to 2 weeks. If the rash is not improving, reconsider the "
          "diagnosis, check whether a steroid-containing cream has been used, and consider skin "
          "scraping for microscopy and culture.",
  counsel=["Keep applying it for one to two weeks after the rash disappears, or it will come back",
           "Apply it a little beyond the edge of the rash, which is where the fungus is spreading",
           "Do not use creams that combine an antifungal with a steroid for ringworm; they make it worse",
           "Keep the area dry, use your own towel, and wash clothing in hot water to avoid reinfecting yourself",
           "Vaginal creams and pessaries can weaken condoms for a few days",
           "Treat family members with the same rash at the same time"],
  price="Cream 15 g around Rs 50 to 100; 500 mg vaginal pessary about Rs 60 to 120.",
  pregnancy_category="US FDA former category B (topical)")

D("acyclovir", "Aciclovir (Acyclovir)",
  cls="Nucleoside analogue antiviral",
  atc="J05AB01", rx=True, sched="Schedule H",
  alias=["acyclovir", "zovirax", "acivir"],
  brands_in=["Acivir", "Zovirax", "Herpex", "Ocuvir"],
  brands_gl=["Zovirax", "Sitavig"],
  treats=["Herpes simplex (oral and genital)", "Herpes zoster (shingles)", "Chickenpox (varicella)",
          "Herpes simplex encephalitis", "Herpetic keratitis (topical)", "Eczema herpeticum",
          "Prophylaxis of recurrent genital herpes", "Neonatal herpes"],
  uses="Aciclovir treats and suppresses herpes simplex infections of the mouth and genitals, "
       "shingles, chickenpox, and the serious forms of herpes infection such as encephalitis and "
       "neonatal disease. Starting it early matters: for shingles it should begin within 72 hours "
       "of the rash appearing to reduce pain and the risk of post-herpetic neuralgia. Suppressive "
       "treatment reduces the frequency of recurrent genital herpes and the risk of transmission.",
  moa="Aciclovir is a guanosine analogue that requires activation by viral thymidine kinase, an "
      "enzyme present only in herpesvirus-infected cells, and then by cellular kinases to "
      "aciclovir triphosphate. This competes with deoxyguanosine triphosphate for viral DNA "
      "polymerase and, once incorporated, terminates the growing DNA chain because it lacks the "
      "3-hydroxyl group needed for further elongation. The requirement for viral thymidine kinase "
      "concentrates the active drug a hundredfold in infected cells and is the reason aciclovir is "
      "remarkably non-toxic to uninfected human cells.",
  adult="Oral herpes simplex: 200 mg five times daily, or 400 mg three times daily, for 5 to 10 "
        "days. Genital herpes first episode: 400 mg three times daily for 7 to 10 days. "
        "Suppression of recurrent genital herpes: 400 mg twice daily. Shingles: 800 mg five times "
        "daily for 7 days, started within 72 hours of the rash. Chickenpox in adults: 800 mg five "
        "times daily for 7 days. Herpes encephalitis: 10 mg/kg intravenously every 8 hours for 14 "
        "to 21 days. Drink plenty of fluids throughout.",
  ped="Chickenpox: 20 mg/kg four times daily (maximum 800 mg per dose) for 5 days. Neonatal "
      "herpes: 20 mg/kg intravenously every 8 hours for 14 to 21 days. Confirm the dose with a "
      "paediatrician.",
  maxd="4 g per day orally in divided doses.",
  forms=["Tablet 200 mg / 400 mg / 800 mg", "Dispersible tablet", "Suspension 400 mg/5 mL",
         "Infusion 250 mg / 500 mg", "Eye ointment 3 percent", "Topical cream 5 percent"],
  se_common=["Nausea", "Vomiting", "Diarrhoea", "Headache", "Dizziness", "Rash", "Fatigue",
             "Local stinging with topical use"],
  se_serious=["Acute kidney injury from crystal nephropathy, particularly with rapid intravenous "
              "infusion or inadequate hydration",
              "Neurotoxicity: confusion, hallucinations, agitation, tremor, myoclonus, seizures, "
              "typically in renal impairment or the elderly",
              "Thrombotic thrombocytopenic purpura and haemolytic uraemic syndrome in severely "
              "immunocompromised patients",
              "Severe hypersensitivity", "Hepatitis", "Phlebitis at the infusion site"],
  contra=["Aciclovir or valaciclovir hypersensitivity"],
  warn="Aciclovir is excreted unchanged by the kidney and precipitates as crystals in renal "
       "tubules if the patient is dehydrated or the drug is given too fast intravenously, so "
       "generous fluid intake during oral treatment and slow infusion over at least an hour "
       "intravenously are essential. The dose must be reduced substantially in renal impairment, "
       "and failure to do so is the usual cause of aciclovir neurotoxicity, which presents as "
       "confusion, hallucinations or myoclonus and is easily mistaken for the underlying illness "
       "in an elderly patient. Timing drives benefit in shingles: after 72 hours the advantage "
       "falls away sharply, so treatment should not be delayed for investigations. Oral aciclovir "
       "is far more effective than topical cream for genital or oral herpes.",
  inter=[("Probenecid", "Reduces renal excretion and raises aciclovir levels", "moderate"),
         ("Nephrotoxic drugs: NSAIDs, aminoglycosides, ciclosporin, tacrolimus, amphotericin B", "Additive nephrotoxicity", "major"),
         ("Mycophenolate", "Mutual increase in levels", "moderate"),
         ("Theophylline", "Raised theophylline levels", "moderate"),
         ("Zidovudine", "Possible additive drowsiness and lethargy", "minor")],
  food="Can be taken with or without food. Drink plenty of water throughout the course to protect "
       "the kidneys, particularly on the high doses used for shingles.",
  preg="Considered acceptable in pregnancy and used for significant herpes infection; extensive "
       "experience has not shown an increased risk of birth defects. Suppressive treatment from "
       "36 weeks reduces the need for caesarean section in women with recurrent genital herpes.",
  lact="Compatible with breastfeeding; concentrations in milk are low relative to paediatric "
       "treatment doses.",
  organ="Renal impairment is the key adjustment. For oral treatment, reduce the frequency "
        "progressively: for example 800 mg twice daily if creatinine clearance is 10 to 25 mL/min "
        "and 800 mg once daily below 10 mL/min. Intravenous doses require careful recalculation. No "
        "hepatic adjustment.",
  store="Below 25 degrees Celsius, protected from light and moisture. Keep suspension capped and "
        "shake before use. Discard eye ointment 4 weeks after opening.",
  od="Overdose can cause crystalluria, acute kidney injury, agitation, confusion, seizures and "
     "coma. Treatment is supportive with vigorous hydration; haemodialysis removes aciclovir "
     "effectively and is used in significant overdose or renal failure.",
  monitor="Renal function before and during high-dose or intravenous treatment, hydration status, "
          "and neurological state in the elderly and in renal impairment. Clinical response and "
          "lesion healing.",
  counsel=["Start it as early as possible; for shingles it works best within the first three days of the rash",
           "Drink plenty of water while taking it, especially on the high doses",
           "Take all the doses spread through the day; the five-times-daily schedule matters",
           "Report confusion, hallucinations or jerky movements, especially if you have kidney problems",
           "The medicine controls the virus but does not remove it from the body; attacks can recur",
           "Avoid skin contact and sexual contact while blisters are present"],
  price="Around Rs 40 to 120 for a strip of 10 (400 mg); 800 mg strips about Rs 100 to 250.",
  pregnancy_category="US FDA former category B")

D("valacyclovir", "Valaciclovir (Valacyclovir)",
  cls="Nucleoside analogue antiviral (prodrug of aciclovir)",
  atc="J05AB11", rx=True, sched="Schedule H",
  alias=["valacyclovir", "valtrex", "valcivir"],
  brands_in=["Valcivir", "Valtoval", "Valavir"],
  brands_gl=["Valtrex"],
  treats=["Herpes zoster (shingles)", "Genital herpes (treatment and suppression)",
          "Cold sores (herpes labialis)", "Reduction of herpes transmission to a partner",
          "Cytomegalovirus prophylaxis after transplant"],
  uses="Valaciclovir does the same job as aciclovir but with far more convenient dosing, because "
       "it is much better absorbed. Three times daily dosing replaces five times daily for "
       "shingles, and once or twice daily suppression is possible for recurrent genital herpes. It "
       "is the only antiviral shown to reduce transmission of genital herpes to an uninfected "
       "partner, which makes it particularly useful in discordant couples.",
  moa="Valaciclovir is the L-valyl ester prodrug of aciclovir. It is rapidly and almost completely "
      "hydrolysed by first-pass intestinal and hepatic valaciclovir hydrolase to aciclovir, giving "
      "an oral bioavailability of about 55 percent compared with 15 to 20 percent for aciclovir "
      "itself. Thereafter the mechanism is identical: activation by viral thymidine kinase, then "
      "inhibition and chain termination of viral DNA polymerase.",
  adult="Shingles: 1 g three times daily for 7 days, started within 72 hours of the rash. Genital "
        "herpes first episode: 1 g twice daily for 10 days. Recurrent episode: 500 mg twice daily "
        "for 3 days. Suppression: 500 mg once daily (or 1 g daily if more than 10 recurrences a "
        "year). Reduction of transmission: 500 mg once daily. Cold sores: 2 g twice daily for one "
        "day only, started at the first tingle.",
  ped="Cold sores in children 12 and over: 2 g twice daily for one day. Chickenpox in children 2 "
      "and over: 20 mg/kg three times daily for 5 days, maximum 1 g per dose. Confirm with a "
      "paediatrician.",
  maxd="3 g per day for shingles; 4 g in the single-day cold sore regimen.",
  forms=["Tablet 500 mg / 1 g"],
  se_common=["Headache", "Nausea", "Abdominal pain", "Dizziness", "Fatigue", "Rash", "Diarrhoea"],
  se_serious=["Acute kidney injury from crystal nephropathy if dehydrated",
              "Neurotoxicity with confusion, hallucinations, agitation and seizures, mainly in "
              "renal impairment and the elderly",
              "Thrombotic thrombocytopenic purpura and haemolytic uraemic syndrome at the very "
              "high doses used in advanced HIV or after transplant",
              "Severe hypersensitivity", "Hepatitis"],
  contra=["Valaciclovir or aciclovir hypersensitivity"],
  warn="The same renal precautions apply as for aciclovir: maintain good hydration, and reduce the "
       "dose in renal impairment, because neurotoxicity in an elderly patient with unrecognised "
       "chronic kidney disease is the characteristic avoidable adverse event. Very high doses used "
       "for cytomegalovirus prophylaxis in advanced immunosuppression have caused thrombotic "
       "microangiopathy, which is not seen at standard doses. For shingles, starting within 72 "
       "hours is what determines whether the risk of post-herpetic neuralgia is reduced.",
  inter=[("Probenecid and cimetidine", "Reduce renal clearance and raise aciclovir levels", "moderate"),
         ("Nephrotoxic drugs: NSAIDs, aminoglycosides, ciclosporin, tacrolimus", "Additive nephrotoxicity", "major"),
         ("Mycophenolate", "Mutual increase in levels", "moderate")],
  food="Can be taken with or without food. Drink plenty of fluids throughout treatment.",
  preg="Considered acceptable in pregnancy; used for significant herpes infection and for "
       "suppression from 36 weeks in women with recurrent genital herpes.",
  lact="Compatible with breastfeeding.",
  organ="Renal impairment requires substantial dose reduction: for shingles, 1 g every 12 hours "
        "at creatinine clearance 30 to 49 mL/min, 1 g every 24 hours at 10 to 29 mL/min, and 500 "
        "mg every 24 hours below 10 mL/min, with dosing after dialysis. No hepatic adjustment.",
  store="Below 30 degrees Celsius in a dry place.",
  od="Overdose causes nausea, vomiting, confusion, agitation, seizures and acute kidney injury. "
     "Treatment is supportive with hydration; haemodialysis removes aciclovir effectively.",
  monitor="Renal function before and during treatment in older patients and anyone with kidney "
          "disease; hydration; neurological state; and clinical response.",
  counsel=["Start it within three days of a shingles rash appearing for the best effect",
           "For a cold sore, take it at the very first tingle; the whole course is just one day",
           "Drink plenty of water during treatment",
           "Report confusion, hallucinations or unusual jerking movements",
           "If you take it to prevent passing herpes to a partner, it reduces but does not remove the risk; keep using condoms",
           "Tell your doctor about kidney problems so the dose can be lowered"],
  price="Around Rs 150 to 450 for a strip of 10 (500 mg).",
  pregnancy_category="US FDA former category B")

D("oseltamivir", "Oseltamivir",
  cls="Neuraminidase inhibitor antiviral",
  atc="J05AH02", rx=True, sched="Schedule H1",
  alias=["tamiflu", "fluvir", "antiflu"],
  brands_in=["Fluvir", "Antiflu", "Tamiflu", "Natflu"],
  brands_gl=["Tamiflu"],
  treats=["Influenza A and B treatment", "Influenza prophylaxis after exposure",
          "H1N1 swine flu", "Avian influenza (H5N1)"],
  uses="Oseltamivir treats influenza and is used for post-exposure prophylaxis in high-risk "
       "contacts. Benefit depends almost entirely on timing: started within 48 hours of symptom "
       "onset it shortens illness by about a day and reduces complications in high-risk patients, "
       "while started later it has little effect. It is prioritised for those at risk of severe "
       "influenza: pregnant women, young children, the elderly, and people with chronic lung, "
       "heart, kidney, liver or immune disease, and for anyone hospitalised with influenza.",
  moa="Oseltamivir is a prodrug hydrolysed by hepatic esterases to oseltamivir carboxylate, which "
      "inhibits the influenza neuraminidase enzyme. Neuraminidase cleaves sialic acid residues to "
      "release newly formed virions from the host cell surface and to allow the virus to penetrate "
      "respiratory mucus. Inhibiting it leaves virions aggregated at the cell surface, limiting "
      "spread through the respiratory tract. Because it acts on release rather than entry, "
      "treatment must begin while viral replication is still active, which is why the 48-hour "
      "window matters so much.",
  adult="Treatment: 75 mg twice daily for 5 days, started within 48 hours of symptom onset. "
        "Prophylaxis: 75 mg once daily for 10 days after exposure, or for the duration of an "
        "outbreak. Hospitalised or severe cases may be treated for longer under specialist advice.",
  ped="Weight-based twice daily for 5 days: 30 mg for 15 kg or less, 45 mg for over 15 to 23 kg, "
      "60 mg for over 23 to 40 kg, and 75 mg above 40 kg. Infants under 1 year: 3 mg/kg twice "
      "daily. Confirm the dose with a paediatrician.",
  maxd="150 mg per day for treatment; higher doses are used in severe cases under specialist care.",
  forms=["Capsule 30 mg / 45 mg / 75 mg", "Oral suspension 6 mg/mL"],
  se_common=["Nausea and vomiting, which are the commonest effects and are reduced by taking it "
             "with food", "Headache", "Abdominal pain", "Diarrhoea", "Insomnia", "Dizziness"],
  se_serious=["Neuropsychiatric events: delirium, confusion, abnormal behaviour, self-injury and "
              "hallucinations, reported mainly in children and adolescents in Japan and often "
              "difficult to separate from influenza encephalopathy itself",
              "Severe skin reactions: Stevens-Johnson syndrome, toxic epidermal necrolysis, "
              "erythema multiforme",
              "Anaphylaxis", "Hepatitis"],
  contra=["Oseltamivir hypersensitivity"],
  warn="The decisive factor is how early treatment starts, so a suspected influenza case in a "
       "high-risk patient should be treated on clinical grounds without waiting for test results. "
       "Nausea and vomiting are common and taking the capsule with food substantially reduces "
       "them. Parents of children and adolescents should be told to watch for sudden confusion, "
       "abnormal behaviour or hallucinations and to seek advice, while recognising that influenza "
       "itself can cause these. Oseltamivir is not a substitute for annual influenza vaccination, "
       "which remains the primary preventive measure, and it has no activity against other "
       "respiratory viruses including the common cold or COVID-19.",
  inter=[("Live attenuated influenza vaccine", "Antiviral may reduce vaccine effectiveness; separate by 2 weeks before or 48 hours after", "moderate"),
         ("Probenecid", "Raises oseltamivir carboxylate levels by halving renal clearance", "moderate"),
         ("Warfarin", "Occasional INR changes reported; monitor", "minor")],
  food="Take with food to reduce nausea and vomiting, which is the commonest reason patients stop "
       "it.",
  preg="Considered acceptable and in fact recommended in pregnancy, because pregnant women are at "
       "substantially higher risk of severe influenza and its complications. Treatment should not "
       "be withheld on account of pregnancy.",
  lact="Compatible with breastfeeding; very little passes into milk.",
  organ="Renal impairment: reduce to 30 mg twice daily if creatinine clearance is 30 to 60 mL/min, "
        "30 mg once daily at 10 to 30 mL/min, and give a single 30 mg dose after each dialysis "
        "session in end-stage disease. No hepatic adjustment for mild to moderate impairment.",
  store="Below 25 degrees Celsius. Refrigerate the reconstituted suspension and use within 17 "
        "days, or 10 days at room temperature; shake before each dose.",
  od="Single doses up to 1 g have caused nausea and vomiting without other effects. Treatment is "
     "supportive.",
  monitor="Clinical response, hydration, and neuropsychiatric symptoms in children and "
          "adolescents. Renal function in at-risk patients.",
  counsel=["Start it within two days of symptoms beginning; after that it helps much less",
           "Take it with food to reduce nausea",
           "Finish the 5-day course even if you feel better",
           "Watch for sudden confusion or odd behaviour in children and seek advice if it occurs",
           "It treats influenza only, not colds or other viruses",
           "The annual flu vaccine is the better protection; ask about it once you recover"],
  price="Around Rs 250 to 600 for a strip of 10 (75 mg).",
  pregnancy_category="US FDA former category C")

D("hydroxychloroquine", "Hydroxychloroquine",
  cls="Antimalarial and disease-modifying antirheumatic drug (4-aminoquinoline)",
  atc="P01BA02", rx=True, sched="Schedule H",
  alias=["hcq", "hcqs", "plaquenil"],
  brands_in=["HCQS", "Hydroquin", "Oxcq", "Zyq"],
  brands_gl=["Plaquenil"],
  treats=["Rheumatoid arthritis", "Systemic lupus erythematosus", "Discoid lupus",
          "Sjogren syndrome", "Antiphospholipid syndrome (adjunct)",
          "Malaria prophylaxis and treatment in sensitive areas", "Porphyria cutanea tarda"],
  uses="Hydroxychloroquine's main modern use is as a disease-modifying drug in rheumatoid "
       "arthritis and especially in systemic lupus erythematosus, where it reduces flares, "
       "protects against organ damage and improves survival, and is continued lifelong including "
       "through pregnancy. It is also used for Sjogren syndrome and as an adjunct in "
       "antiphospholipid syndrome, and retains a role in malaria prophylaxis where chloroquine "
       "sensitivity persists.",
  moa="Hydroxychloroquine is a weak base that concentrates in acidic lysosomes and raises their "
      "pH. This interferes with antigen processing and presentation, inhibits toll-like receptor "
      "7 and 9 signalling and the cytosolic DNA sensor cGAS, and reduces production of type I "
      "interferon and other cytokines, which is the basis of its effect in lupus. In the malaria "
      "parasite it accumulates in the digestive vacuole and inhibits haem polymerisation, so toxic "
      "free haem accumulates and kills the parasite. Binding to melanin in the retinal pigment "
      "epithelium underlies the cumulative retinal toxicity.",
  adult="Rheumatoid arthritis and lupus: 200 to 400 mg daily, not exceeding 5 mg/kg of actual body "
        "weight per day, which is the dose limit that minimises retinal risk. Malaria prophylaxis: "
        "400 mg once weekly, starting 1 to 2 weeks before travel and continuing for 4 weeks after "
        "return. Take with food. Benefit in rheumatic disease takes 2 to 6 months to appear.",
  ped="Rheumatic disease: 5 mg/kg/day of actual body weight, maximum 400 mg daily. Malaria "
      "prophylaxis: 6.5 mg/kg weekly, maximum 400 mg.",
  maxd="400 mg per day, and no more than 5 mg/kg per day of actual body weight.",
  forms=["Tablet 200 mg", "Tablet 300 mg / 400 mg"],
  se_common=["Nausea", "Abdominal cramps", "Diarrhoea", "Headache", "Rash", "Itching",
             "Hair lightening or thinning", "Blurred vision on starting (usually transient)"],
  se_serious=["Irreversible retinopathy with bull's eye maculopathy and permanent central vision "
              "loss, related to daily dose per kilogram and cumulative duration",
              "Cardiomyopathy and conduction defects with long-term use",
              "QT prolongation and arrhythmia",
              "Severe hypoglycaemia, even in people without diabetes",
              "Myopathy and neuromyopathy",
              "Haemolysis in G6PD deficiency",
              "Aplastic anaemia and agranulocytosis (rare)",
              "Severe skin reactions including DRESS and acute generalised exanthematous pustulosis",
              "Psychosis and mood change",
              "Fatal overdose in children after as little as one or two tablets"],
  contra=["4-aminoquinoline hypersensitivity",
          "Pre-existing maculopathy or retinopathy",
          "Long-term use in children (relative)",
          "Known QT prolongation (caution)"],
  warn="Retinal toxicity is the reason hydroxychloroquine requires lifelong ophthalmic "
       "surveillance. Risk depends on the daily dose relative to body weight, so dosing must not "
       "exceed 5 mg/kg/day, and on cumulative duration, rising appreciably after 5 years. A "
       "baseline eye examination within the first year and annual screening with optical coherence "
       "tomography and visual fields from year 5 (earlier with renal impairment, high dose, "
       "tamoxifen use or existing retinal disease) is standard. Damage is irreversible once "
       "established but is preventable if detected early, so screening appointments must be kept. "
       "Hydroxychloroquine is remarkably dangerous in overdose, and a small number of tablets can "
       "kill a toddler, so it must be stored securely. It is not an effective treatment or "
       "preventive for COVID-19, despite the attention it received, and should not be used for "
       "that purpose.",
  inter=[("Digoxin", "Raised digoxin levels", "moderate"),
         ("Insulin and oral hypoglycaemics", "Enhanced glucose lowering with risk of hypoglycaemia", "major"),
         ("QT-prolonging drugs: azithromycin, fluoroquinolones, antipsychotics, amiodarone, ondansetron", "Additive QT prolongation and arrhythmia risk", "major"),
         ("Tamoxifen", "Additive retinal toxicity; increases retinopathy risk about fivefold", "major"),
         ("Ciclosporin", "Raised ciclosporin levels", "moderate"),
         ("Antacids and kaolin", "Reduce absorption; separate by 4 hours", "moderate"),
         ("Methotrexate", "Commonly combined deliberately in rheumatoid arthritis; monitor for additive toxicity", "minor"),
         ("Amiodarone", "Additive QT and cardiomyopathy risk", "major"),
         ("Praziquantel", "Reduced praziquantel levels", "moderate")],
  food="Take with food or milk to reduce nausea, which is the commonest early side effect. "
       "Separate antacids by 4 hours.",
  preg="Compatible with pregnancy and actively recommended to continue in lupus, where stopping it "
       "increases the risk of flares, pre-eclampsia and fetal loss. Extensive experience supports "
       "its safety.",
  lact="Compatible with breastfeeding; small amounts pass into milk.",
  organ="Reduce the dose in renal impairment, where the drug accumulates and retinal risk rises. "
        "Use with caution in hepatic impairment.",
  store="Below 25 to 30 degrees Celsius in a dry place. Store securely out of reach of children, "
        "because a very small number of tablets can be fatal to a small child.",
  od="Overdose is a severe emergency with rapid onset of drowsiness, visual disturbance, "
     "cardiovascular collapse, arrhythmias, hypokalaemia, seizures and respiratory arrest, "
     "sometimes within an hour. There is no specific antidote; treatment involves early activated "
     "charcoal, high-dose diazepam, adrenaline infusion, careful potassium management and "
     "intensive care. Even a few tablets can kill a child, so any suspected paediatric ingestion "
     "requires immediate emergency assessment.",
  monitor="Baseline ophthalmic examination within the first year of starting, then annual "
          "screening with optical coherence tomography and automated visual fields from 5 years "
          "(sooner if dose exceeds 5 mg/kg/day, in renal impairment, with tamoxifen or with "
          "existing retinal disease). Full blood count, renal and liver function at baseline and "
          "periodically. Blood glucose if hypoglycaemic symptoms occur. ECG if other QT-prolonging "
          "drugs are used.",
  counsel=["Keep every eye screening appointment; eye damage is preventable but not reversible",
           "Report any blurred vision, difficulty reading, missing patches in your vision or changed colour perception",
           "It takes two to six months to work for arthritis or lupus; do not stop early",
           "Take it with food to avoid nausea",
           "Store it where a child cannot reach it; a few tablets can be fatal to a toddler",
           "In lupus, keep taking it during pregnancy unless your specialist says otherwise",
           "Report episodes of sweating, shakiness or confusion, which could be low blood sugar"],
  price="Around Rs 60 to 180 for a strip of 10 (200 mg or 400 mg).",
  pregnancy_category="US FDA former category C, but considered safe and recommended in lupus")

D("artemether_lumefantrine", "Artemether + Lumefantrine",
  cls="Artemisinin-based combination therapy (ACT) antimalarial",
  atc="P01BF01", rx=True, sched="Schedule H",
  alias=["coartem", "lumether", "act", "falcigo"],
  brands_in=["Lumether", "Falcigo Plus", "Combither", "Artether-LF"],
  brands_gl=["Coartem", "Riamet"],
  treats=["Uncomplicated Plasmodium falciparum malaria",
          "Mixed malaria infection including falciparum", "Chloroquine-resistant malaria"],
  uses="Artemether-lumefantrine is a first-line artemisinin-based combination therapy for "
       "uncomplicated falciparum malaria, recommended by WHO and used in India's national malaria "
       "programme in areas of chloroquine resistance (with artesunate plus sulfadoxine-pyrimethamine "
       "used in some regions). It is not used for malaria prophylaxis, and severe malaria requires "
       "intravenous artesunate instead.",
  moa="Artemether is an artemisinin derivative activated by intraparasitic haem iron to generate "
      "free radicals that alkylate and damage parasite proteins and membranes, producing very "
      "rapid clearance of parasites including gametocytes. Its short half-life of 2 to 3 hours "
      "means it cannot clear the infection alone. Lumefantrine, with a half-life of 3 to 6 days, "
      "interferes with haem detoxification and eliminates the residual parasites, preventing "
      "recrudescence. Pairing a fast-acting short half-life drug with a slow-acting long half-life "
      "partner is the principle behind all artemisinin combination therapy and protects the "
      "artemisinin component from resistance.",
  adult="Six doses over 3 days for patients 35 kg and above: four tablets (80/480 mg) at hour 0, "
        "then at 8, 24, 36, 48 and 60 hours. Each dose must be taken with a fatty meal, milk or "
        "milk-based drink, because lumefantrine absorption depends on fat and is otherwise poor "
        "enough to cause treatment failure. If vomiting occurs within an hour, the dose should be "
        "repeated.",
  ped="Weight-band dosing of the same six-dose schedule: 1 tablet per dose for 5 to under 15 kg, "
      "2 tablets for 15 to under 25 kg, 3 tablets for 25 to under 35 kg and 4 tablets at 35 kg "
      "and above. Dispersible tablets are available for children. Not recommended under 5 kg.",
  maxd="24 tablets total across the 3-day course in adults.",
  forms=["Tablet 20 mg artemether / 120 mg lumefantrine",
         "Dispersible tablet 20/120 mg", "Tablet 80/480 mg"],
  se_common=["Headache", "Dizziness", "Loss of appetite", "Nausea and vomiting", "Abdominal pain",
             "Palpitations", "Muscle and joint pain", "Cough", "Fatigue", "Sleep disturbance"],
  se_serious=["QT prolongation, particularly with other QT-prolonging drugs",
              "Severe hypersensitivity and angioedema",
              "Post-artesunate delayed haemolysis (more associated with intravenous artesunate)",
              "Hepatitis", "Severe skin reactions"],
  contra=["Hypersensitivity to artemether, lumefantrine or related compounds",
          "Severe malaria, which requires parenteral artesunate",
          "First trimester of pregnancy (relative; artesunate-based alternatives may be preferred, "
          "though WHO now permits ACT in the first trimester when it is the best available option)",
          "Known congenital QT prolongation or family history of sudden death",
          "Concurrent drugs that prolong the QT interval",
          "Concurrent strong CYP3A4 inducers or inhibitors (caution)"],
  warn="The single most important practical point is that lumefantrine needs dietary fat to be "
       "absorbed: taking the tablets without food, milk or a fatty snack can halve blood levels "
       "and cause treatment failure and recrudescent malaria, so patients must be told explicitly "
       "to take each dose with milk or a meal even when they feel too unwell to eat. All six doses "
       "must be completed over the full three days, since stopping when the fever settles leaves "
       "residual parasites. This combination treats uncomplicated malaria only: anyone with "
       "impaired consciousness, convulsions, jaundice, severe anaemia, bleeding, breathlessness, "
       "inability to take oral medication or very high parasitaemia has severe malaria and needs "
       "intravenous artesunate urgently. Artemisinin partial resistance has emerged in Southeast "
       "Asia and more recently in parts of East Africa, making correct dosing and adherence a "
       "public health matter as well as an individual one.",
  inter=[("QT-prolonging drugs: quinine, quinidine, amiodarone, antipsychotics, macrolides, fluoroquinolones, ondansetron", "Additive QT prolongation and arrhythmia risk; avoid combining", "major"),
         ("Strong CYP3A4 inducers: rifampicin, efavirenz, carbamazepine, phenytoin", "Markedly reduced lumefantrine levels and risk of treatment failure", "major"),
         ("Strong CYP3A4 inhibitors: ketoconazole, ritonavir, clarithromycin", "Raised levels and QT risk", "major"),
         ("Hormonal contraceptives", "Possible reduced contraceptive efficacy", "moderate"),
         ("Grapefruit juice", "Raises lumefantrine levels", "moderate"),
         ("Metoprolol, imipramine, amitriptyline (CYP2D6 substrates)", "Levels may rise", "moderate")],
  food="Every dose must be taken with food containing fat, milk, or a milk-based drink. This is "
       "essential, not optional, because lumefantrine absorption is fat-dependent. Avoid grapefruit "
       "juice.",
  preg="Avoided in the first trimester where an alternative exists, though WHO guidance now "
       "accepts artemisinin-based combination therapy in the first trimester when it is the best "
       "available treatment, since untreated falciparum malaria in pregnancy carries a high risk "
       "of maternal death, miscarriage and stillbirth. Used in the second and third trimesters.",
  lact="Generally considered acceptable; limited data, but treatment of the mother is a priority.",
  organ="No specific adjustment for mild to moderate renal or hepatic impairment; use with "
        "caution and ECG monitoring in severe impairment.",
  store="Below 30 degrees Celsius in a dry place, protected from light and moisture, in the "
        "original blister.",
  od="Overdose increases the risk of QT prolongation and arrhythmia. Treatment is supportive with "
     "ECG monitoring and correction of electrolytes.",
  monitor="Parasite clearance by blood film or rapid test, haemoglobin (malaria causes anaemia and "
          "delayed haemolysis can occur), temperature, and ECG where QT risk exists. Review at 48 "
          "to 72 hours and warn the patient to return if fever recurs within a month, which may "
          "indicate treatment failure.",
  counsel=["Take every dose with milk, yoghurt or a fatty meal; without fat the medicine does not absorb properly",
           "Complete all six doses over three days even if you feel better after one",
           "If you vomit within an hour of a dose, take that dose again",
           "Return immediately if you become drowsy, confused, very breathless, start passing dark urine or cannot keep medicines down",
           "Come back if fever returns within four weeks",
           "Use mosquito nets and repellent; this treatment does not prevent a new infection"],
  price="Supplied free through India's national programme; private cost around Rs 100 to 300 per "
        "course.",
  pregnancy_category="US FDA former category C")

D("albendazole", "Albendazole",
  cls="Benzimidazole anthelmintic",
  atc="P02CA03", rx=False, sched="OTC in India for deworming",
  alias=["zentel", "albenza", "bandy"],
  brands_in=["Zentel", "Bandy", "Albezole", "Wormin"],
  brands_gl=["Albenza", "Eskazole"],
  treats=["Soil-transmitted helminths: roundworm, hookworm, whipworm", "Pinworm (threadworm)",
          "Strongyloidiasis", "Neurocysticercosis", "Hydatid disease (echinococcosis)",
          "Cutaneous larva migrans", "Giardiasis (alternative)", "Mass deworming programmes",
          "Lymphatic filariasis (with ivermectin or DEC)"],
  uses="Albendazole is the standard single-dose deworming treatment for intestinal worms and is "
       "given to millions of Indian children in National Deworming Day programmes. At much higher "
       "and prolonged doses it treats tissue parasites, notably neurocysticercosis, where "
       "Taenia solium larvae lodge in the brain and cause seizures, and hydatid cysts of the "
       "liver and lung. It is also part of mass drug administration for lymphatic filariasis.",
  moa="Binds selectively to parasite beta-tubulin and inhibits its polymerisation into "
      "microtubules. Loss of microtubules disrupts the worm's cytoskeleton, impairs glucose uptake "
      "and depletes glycogen and ATP, so the parasite is immobilised and dies. Its affinity for "
      "nematode tubulin is far higher than for mammalian tubulin, giving selectivity. Systemic "
      "absorption is low but increases several-fold when taken with a fatty meal, which is "
      "exploited deliberately for tissue parasites and is irrelevant for intestinal worms.",
  adult="Intestinal worms: 400 mg as a single dose; repeat after 2 to 3 weeks for pinworm and for "
        "heavy hookworm infection. Strongyloidiasis: 400 mg twice daily for 3 to 7 days. "
        "Neurocysticercosis: 15 mg/kg/day in two divided doses for 8 to 30 days, with "
        "corticosteroids and antiepileptics, under specialist care. Hydatid disease: 15 mg/kg/day "
        "in two divided doses in 28-day cycles, often for months. Take with a fatty meal for "
        "tissue infections.",
  ped="Children over 2 years: 400 mg single dose. Children 1 to 2 years: 200 mg single dose. "
      "Mass deworming programmes use 400 mg for children over 2 and 200 mg for ages 1 to 2.",
  maxd="800 mg per day for tissue parasites in adults (15 mg/kg/day).",
  forms=["Chewable tablet 400 mg", "Tablet 200 mg", "Oral suspension 200 mg/5 mL / 400 mg/10 mL"],
  se_common=["Abdominal pain", "Nausea", "Diarrhoea", "Headache", "Dizziness",
             "Passing visible worms in stool after treatment, which is expected"],
  se_serious=["Bone marrow suppression with neutropenia and agranulocytosis, with prolonged "
              "high-dose use",
              "Hepatotoxicity with raised transaminases, mainly with long courses",
              "Reversible alopecia with prolonged treatment",
              "Seizures or raised intracranial pressure when treating neurocysticercosis, as dying "
              "cysts provoke inflammation (which is why steroids are given alongside)",
              "Severe hypersensitivity and Stevens-Johnson syndrome",
              "Anaphylaxis from cyst rupture in hydatid disease"],
  contra=["Benzimidazole hypersensitivity", "Pregnancy, particularly the first trimester",
          "Retinal cysticercosis, where treatment can cause irreversible retinal damage"],
  warn="A single 400 mg dose for intestinal worms is extremely safe, which is why it is used in "
       "mass campaigns. The high-dose prolonged regimens used for neurocysticercosis and hydatid "
       "disease are a different matter and require full blood count and liver function monitoring "
       "every 2 weeks, because marrow suppression and hepatotoxicity do occur. Treating "
       "neurocysticercosis can worsen seizures and raise intracranial pressure as the cysts die "
       "and inflame, so it is always given with corticosteroids and antiepileptic cover and must "
       "not be started without imaging and specialist input, and eye involvement must be excluded "
       "first. Reinfection is common where sanitation is poor, so handwashing, footwear, nail "
       "hygiene and treating the whole household matter as much as the tablet.",
  inter=[("Dexamethasone", "Raises albendazole sulphoxide levels by about 50 percent; the combination is used deliberately in neurocysticercosis", "moderate"),
         ("Praziquantel", "Mutual increase in levels; often combined intentionally", "moderate"),
         ("Cimetidine", "Raises albendazole levels", "moderate"),
         ("Carbamazepine, phenytoin, phenobarbital", "Enzyme induction lowers albendazole levels and may cause treatment failure in tissue infection", "moderate"),
         ("Ritonavir", "Reduced albendazole levels", "moderate")],
  food="For intestinal worms it can be taken with or without food. For tissue parasites such as "
       "neurocysticercosis and hydatid disease it must be taken with a fatty meal, which increases "
       "absorption several-fold. Chewable tablets should be chewed or crushed for young children.",
  preg="Avoid in pregnancy, especially the first trimester. Deworming in pregnancy, where "
       "programmes recommend it, is generally deferred to the second or third trimester.",
  lact="Single doses are generally considered compatible with breastfeeding.",
  organ="No adjustment needed in renal impairment. Use with caution in hepatic impairment and "
        "monitor liver function, particularly with long courses.",
  store="Below 25 to 30 degrees Celsius in a dry place, protected from light.",
  od="Overdose of a single dose is unlikely to cause serious harm beyond gastrointestinal upset "
     "and headache. Treatment is supportive.",
  monitor="Single-dose use needs no monitoring. Prolonged high-dose therapy requires full blood "
          "count and liver function every 2 weeks, and for neurocysticercosis, neurological "
          "observation and follow-up imaging.",
  counsel=["One tablet is usually enough for ordinary worms; chew it or take it with water",
           "You may see worms in the stool afterwards, which is normal",
           "Treat the whole family at the same time and repeat in two weeks for threadworm",
           "Wash hands before eating and after the toilet, keep nails short, and wear footwear outdoors to prevent reinfection",
           "For brain or liver cysts the treatment is much longer and needs regular blood tests",
           "Avoid it if you are pregnant or might be"],
  price="Around Rs 10 to 30 for a single 400 mg tablet.",
  pregnancy_category="US FDA former category C")

D("ivermectin", "Ivermectin",
  cls="Macrocyclic lactone antiparasitic (avermectin)",
  atc="P02CF01", rx=True, sched="Schedule H",
  alias=["ivermectol", "stromectol", "ivecop"],
  brands_in=["Ivermectol", "Ivecop", "Iverhope"],
  brands_gl=["Stromectol", "Soolantra", "Sklice"],
  treats=["Scabies", "Head lice", "Strongyloidiasis", "Onchocerciasis (river blindness)",
          "Lymphatic filariasis (mass drug administration)", "Cutaneous larva migrans",
          "Crusted (Norwegian) scabies", "Rosacea (topical)", "Demodex blepharitis"],
  uses="Oral ivermectin is a convenient treatment for scabies, particularly in institutional "
       "outbreaks, in crusted scabies and when topical permethrin has failed or is impractical, "
       "and it treats strongyloidiasis and is central to mass drug administration programmes for "
       "onchocerciasis and lymphatic filariasis. Topical formulations treat head lice and "
       "papulopustular rosacea.",
  moa="Binds glutamate-gated chloride channels in invertebrate nerve and muscle cells, causing "
      "sustained chloride influx, hyperpolarisation, paralysis and death of the parasite. It also "
      "acts on invertebrate GABA-gated channels. Mammals are protected because these particular "
      "channels are confined to the central nervous system and ivermectin is actively excluded "
      "from the brain by P-glycoprotein at the blood-brain barrier, which is why neurotoxicity "
      "occurs only in massive overdose or when P-glycoprotein is inhibited.",
  adult="Scabies: 200 micrograms/kg as a single oral dose, repeated after 7 to 14 days, which is "
        "important because ivermectin does not kill eggs. Crusted scabies: multiple doses on days "
        "1, 2, 8, 9 and 15, combined with topical treatment. Strongyloidiasis: 200 micrograms/kg "
        "daily for 2 days. Onchocerciasis: 150 micrograms/kg as a single dose, repeated every 6 to "
        "12 months. Take on an empty stomach with water.",
  ped="Same weight-based dosing, 200 micrograms/kg, for children weighing 15 kg or more. Not "
      "recommended below 15 kg because of the theoretically less mature blood-brain barrier.",
  maxd="Guided by weight; typically a single dose of 200 micrograms/kg.",
  forms=["Tablet 3 mg / 6 mg / 12 mg", "Topical cream 1 percent (rosacea)",
         "Topical lotion 0.5 percent (head lice)"],
  se_common=["Dizziness", "Nausea", "Diarrhoea", "Itching, which may transiently worsen as mites die",
             "Rash", "Muscle and joint pain", "Mild fever", "Transient tachycardia"],
  se_serious=["Mazzotti reaction in onchocerciasis: fever, rash, oedema, hypotension and lymph "
              "node pain caused by dying microfilariae",
              "Severe encephalopathy in patients heavily co-infected with Loa loa, which is why "
              "Loa loa must be excluded before mass treatment in endemic regions of Central Africa",
              "Stevens-Johnson syndrome and toxic epidermal necrolysis (rare)",
              "Hepatitis", "Severe hypotension (rare)"],
  contra=["Ivermectin hypersensitivity", "Children under 15 kg body weight",
          "Pregnancy (relative, generally avoided)",
          "Conditions compromising the blood-brain barrier (caution)"],
  warn="Oral ivermectin for scabies must be given as two doses separated by one to two weeks, "
       "because it is not ovicidal and a single dose leaves eggs to hatch, which is the most "
       "common reason for apparent treatment failure. Itching often persists for two to four weeks "
       "after successful treatment as a hypersensitivity response to dead mites, and this should "
       "be explained in advance so patients do not assume the treatment has failed and re-treat "
       "unnecessarily; an emollient and an antihistamine help. All household and close contacts "
       "must be treated simultaneously and bedding and clothing laundered hot, or the infestation "
       "returns. Ivermectin is not an effective treatment or preventive for COVID-19; multiple "
       "large randomised trials found no benefit, and it should not be used for that purpose.",
  inter=[("Warfarin", "Occasional reports of raised INR; monitor", "moderate"),
         ("P-glycoprotein inhibitors such as ciclosporin, verapamil, quinidine, ritonavir", "May increase brain penetration and neurotoxicity risk", "moderate"),
         ("Benzodiazepines and other GABAergic drugs", "Theoretical additive CNS depression", "minor"),
         ("Barbiturates and valproate", "Theoretical additive GABAergic effect", "minor")],
  food="Traditionally taken on an empty stomach with water, although taking it with food "
       "increases absorption and some protocols for scabies now advise taking it with a meal. "
       "Follow the prescriber's instruction.",
  preg="Generally avoided in pregnancy because of limited data, although inadvertent exposure in "
       "mass drug administration programmes has not shown harm. Permethrin is preferred for "
       "scabies in pregnancy.",
  lact="Small amounts pass into milk; generally considered acceptable when treatment is needed, "
       "although permethrin is often preferred.",
  organ="No specific adjustment for renal impairment. Use with caution in hepatic impairment.",
  store="Below 30 degrees Celsius in a dry place, protected from light.",
  od="Overdose causes rash, oedema, headache, dizziness, nausea, vomiting, diarrhoea, ataxia, "
     "seizures and, in massive ingestion, coma. Treatment is supportive with fluids and "
     "vasopressors if needed. Veterinary formulations have caused serious poisoning in people and "
     "must never be taken.",
  monitor="Clinical response and repeat examination at 2 and 4 weeks for scabies; stool or "
          "serology for strongyloidiasis clearance; and in onchocerciasis, observation for "
          "Mazzotti reactions.",
  counsel=["You need a second dose one to two weeks later; the first dose does not kill the eggs",
           "Itching can continue for two to four weeks after the mites are dead; that does not mean it failed",
           "Everyone in the household must be treated on the same day, even without a rash",
           "Wash bedding, towels and clothing in hot water and dry on high heat, or seal them in a bag for a week",
           "Never use veterinary ivermectin products; the doses and formulations are dangerous for people",
           "It does not treat or prevent COVID-19"],
  price="Around Rs 30 to 90 for a strip of 2 to 4 tablets (12 mg).",
  pregnancy_category="US FDA former category C")

D("permethrin", "Permethrin",
  cls="Pyrethroid topical scabicide and pediculicide",
  atc="P03AC04", rx=False, sched="OTC",
  alias=["permite", "elimite", "nix"],
  brands_in=["Permite", "Scabper", "Permisol", "Lyclear"],
  brands_gl=["Elimite", "Nix", "Lyclear"],
  treats=["Scabies", "Head lice", "Pubic lice (crabs)", "Body lice"],
  uses="Permethrin 5 percent cream is the first-line treatment for scabies in most guidelines, "
       "including in pregnancy, breastfeeding and young infants, and permethrin 1 percent lotion "
       "treats head lice. It is highly effective when applied correctly, and most apparent "
       "failures are due to application errors or untreated contacts rather than resistance, "
       "although pyrethroid resistance in head lice is now widespread.",
  moa="Permethrin binds voltage-gated sodium channels in arthropod nerve membranes and delays "
      "their closure, causing prolonged sodium influx, repetitive depolarisation, paralysis and "
      "death of the mite or louse. Mammalian sodium channels have much lower affinity, and "
      "permethrin absorbed through human skin is rapidly hydrolysed by skin and liver esterases "
      "and excreted, which is why systemic toxicity is negligible and it is safe in infants and "
      "pregnancy.",
  adult="Scabies: apply 5 percent cream to the whole body from the chin and jawline downward, "
        "including between the fingers and toes, under the nails, in the navel, groin, buttock "
        "cleft, genitals and soles. Leave on for 8 to 14 hours (usually overnight) then wash off. "
        "Repeat after 7 days. Head lice: apply 1 percent lotion to damp hair and scalp, leave 10 "
        "minutes, rinse, and repeat after 7 days with wet combing between treatments.",
  ped="Same application in children. In infants and young children the scalp, temples and "
      "forehead must also be treated, because scabies affects the head in infants, unlike in "
      "adults. Safe from 2 months of age. Mittens may be needed to stop the child sucking treated "
      "hands.",
  maxd="One 30 to 60 g tube is typically enough for one adult whole-body application.",
  forms=["Cream 5 percent", "Lotion 1 percent", "Lotion 5 percent", "Shampoo"],
  se_common=["Transient burning, stinging or tingling on application", "Itching",
             "Mild erythema", "Dryness", "Numbness or tingling of the scalp with lotion"],
  se_serious=["Contact allergic dermatitis", "Severe local irritation (uncommon)",
              "Exacerbation of eczema"],
  contra=["Permethrin, pyrethroid or chrysanthemum hypersensitivity",
          "Infants under 2 months (for the 5 percent cream, use only on specialist advice)"],
  warn="Treatment failure in scabies is almost always a technique problem, so application detail "
       "matters more than the drug: the cream must cover every square centimetre of skin below the "
       "jaw, including under the fingernails and toenails, between the digits, the navel, genitals "
       "and soles, and must be reapplied to any area washed during the treatment period, such as "
       "hands after using the toilet. All household members and sexual contacts must be treated on "
       "the same day whether or not they itch, since it takes weeks for symptoms to develop after "
       "infestation. Bedding, towels and clothing used in the previous few days need hot washing "
       "and hot drying, or sealing in a plastic bag for a week. Itching commonly continues for two "
       "to four weeks after the mites are dead and does not indicate failure; repeated "
       "unnecessary applications cause irritant dermatitis that is then mistaken for persistent "
       "scabies.",
  inter=[("Topical corticosteroids", "Can mask scabies and allow it to spread; treat the scabies first, then use steroid for residual itch if needed", "moderate"),
         ("Other topical treatments on the same area", "Apply separately and avoid layering products", "minor")],
  food="Not applicable.",
  preg="Permethrin 5 percent cream is the treatment of choice for scabies in pregnancy, as "
       "systemic absorption is minimal.",
  lact="Compatible with breastfeeding. Wash the cream from the nipple and breast area before "
       "feeding, and reapply afterwards.",
  organ="No adjustment needed; systemic absorption is negligible.",
  store="Below 25 to 30 degrees Celsius. Do not freeze. Keep away from the eyes.",
  od="Ingestion may cause nausea, vomiting, headache and, in large amounts, seizures. Treatment is "
     "supportive. Avoid inducing vomiting because of the hydrocarbon vehicle.",
  monitor="Re-examine at 2 and 4 weeks. New lesions appearing after 4 weeks suggest treatment "
          "failure or reinfestation rather than residual itch.",
  counsel=["Apply it to every bit of skin from the jawline down, including between fingers and toes, under the nails, the navel, genitals and soles",
           "Leave it on overnight, 8 to 14 hours, then wash off; reapply to hands if you wash them during that time",
           "Repeat the whole treatment after one week",
           "Treat everyone in the house on the same day, even if they have no rash",
           "Wash bedding, towels and recent clothing hot and dry hot, or bag them for a week",
           "Itching can last up to a month after successful treatment; use a moisturiser and an antihistamine rather than reapplying the cream",
           "In babies, the scalp and face must be treated too"],
  price="Cream 30 g around Rs 100 to 200; lotion about Rs 120 to 250.",
  pregnancy_category="US FDA former category B")
