"""Batch 01 - Analgesics, antipyretics, NSAIDs and opioid analgesics."""
from _schema import D

D("paracetamol", "Paracetamol (Acetaminophen)",
  cls="Analgesic and antipyretic (non-opioid, non-NSAID)",
  atc="N02BE01", rx=False, sched="OTC",
  alias=["acetaminophen", "pcm", "para", "apap", "tylenol"],
  brands_in=["Dolo 650", "Crocin", "Calpol", "Metacin", "Pacimol", "P-650", "Sumo", "Pyrigesic"],
  brands_gl=["Tylenol", "Panadol", "Perfalgan"],
  treats=["Fever", "Headache", "Body ache", "Mild to moderate pain", "Post-vaccination fever",
          "Dental pain", "Period pain", "Osteoarthritis pain", "Cold and flu symptoms"],
  uses="Paracetamol is used to bring down fever and to relieve mild to moderate pain such as "
       "headache, toothache, period pain, muscle and joint ache, and the aches of a cold or flu. "
       "It is the first-choice antipyretic in children, in pregnancy, and in people who cannot "
       "take NSAIDs because of stomach, kidney or bleeding problems. It relieves pain but does "
       "not reduce inflammation or swelling.",
  moa="Paracetamol inhibits prostaglandin synthesis mainly within the central nervous system "
      "(weak, largely central COX inhibition) and acts on descending serotonergic pain pathways. "
      "Its antipyretic effect comes from acting on the hypothalamic heat-regulating centre. "
      "Because its peripheral COX inhibition is weak, it has almost no anti-inflammatory effect "
      "and does not irritate the stomach lining or affect platelets the way NSAIDs do.",
  adult="Label dosing for adults and children over 12 years: 500 mg to 1 g every 4 to 6 hours as "
        "needed, with a minimum of 4 hours between doses. In India the 650 mg tablet is the most "
        "widely dispensed strength, taken every 6 to 8 hours. Do not exceed 4 g (4000 mg) in any "
        "24-hour period from all sources combined.",
  ped="Weight-based: 10 to 15 mg per kg per dose, every 4 to 6 hours, up to a maximum of 5 doses "
      "or 75 mg/kg in 24 hours, whichever is lower. Paediatric syrup is commonly 125 mg/5 mL or "
      "250 mg/5 mL, and drops 100 mg/mL. Always dose a child by current weight using the dosing "
      "device in the pack, not by a household spoon. Confirm the dose against the label on the "
      "specific product and with a pharmacist or doctor before giving it to a child.",
  maxd="Adults: 4 g (4000 mg) in 24 hours, and no more than 2 to 3 g per day if there is chronic "
       "liver disease, chronic alcohol use, malnutrition, or body weight under 50 kg. Children: "
       "75 mg/kg in 24 hours.",
  forms=["Tablet 500 mg", "Tablet 650 mg", "Dispersible tablet 125 mg / 250 mg",
         "Oral suspension 125 mg/5 mL", "Oral suspension 250 mg/5 mL", "Oral drops 100 mg/mL",
         "Suppository 80 mg / 170 mg", "IV infusion 1 g/100 mL"],
  se_common=["Nausea", "Rash (uncommon)", "Generally very well tolerated at label doses"],
  se_serious=["Hepatotoxicity (liver injury) in overdose or with chronic excess",
              "Acute liver failure after a large single overdose",
              "Severe skin reactions: Stevens-Johnson syndrome, toxic epidermal necrolysis (rare)",
              "Thrombocytopenia and agranulocytosis (very rare)"],
  contra=["Known hypersensitivity to paracetamol",
          "Severe hepatic impairment or active decompensated liver disease",
          "Concurrent use of another paracetamol-containing product (risk of accidental overdose)"],
  warn="The single most important hazard is accidental overdose, because paracetamol is hidden "
       "inside dozens of combination cold, flu and pain products. Add up every source before "
       "taking another dose. Risk of liver injury rises sharply with regular alcohol use, "
       "fasting or malnutrition, low body weight, and in chronic liver disease. Overdose is "
       "deceptive: a person can feel almost normal for the first 24 hours while liver damage is "
       "already under way, which is why any suspected overdose needs emergency assessment "
       "immediately rather than waiting for symptoms.",
  boxed="Paracetamol has been associated with acute liver failure, at times resulting in liver "
        "transplant and death. Most cases follow doses above 4 g per day or the use of more than "
        "one paracetamol-containing product at the same time.",
  inter=[("Warfarin", "Regular high-dose paracetamol (more than 2 g/day for several days) can raise INR and bleeding risk; occasional single doses are considered safe", "moderate"),
         ("Alcohol", "Chronic alcohol use induces CYP2E1 and depletes glutathione, greatly increasing the risk of liver injury even at near-normal doses", "major"),
         ("Isoniazid", "Increases formation of the toxic NAPQI metabolite, raising hepatotoxicity risk", "moderate"),
         ("Carbamazepine", "Enzyme induction increases toxic metabolite formation", "moderate"),
         ("Phenytoin", "Enzyme induction increases toxic metabolite formation and reduces analgesic effect", "moderate"),
         ("Rifampicin", "Enzyme induction increases hepatotoxicity risk", "moderate"),
         ("Metoclopramide", "Speeds gastric emptying and paracetamol absorption (used deliberately in migraine)", "minor")],
  food="Food slightly slows absorption but does not reduce the total amount absorbed, so it can "
       "be taken with or without food. Alcohol is the important one: avoid regular or heavy "
       "drinking while taking paracetamol, because the combination is the commonest route to "
       "unexpected liver injury.",
  preg="Widely regarded as the analgesic and antipyretic of choice in pregnancy at the lowest "
       "effective dose for the shortest time. Extensive human data have not shown an increased "
       "risk of major birth defects. Use at label doses and discuss prolonged use with an "
       "obstetrician.",
  lact="Compatible with breastfeeding. Only small amounts pass into breast milk and it is the "
       "preferred analgesic for a nursing mother.",
  organ="Hepatic impairment: reduce the total daily dose and lengthen the interval; avoid in "
        "severe or decompensated disease. Renal impairment: if creatinine clearance is below "
        "30 mL/min, extend the dosing interval to every 6 to 8 hours.",
  store="Store below 25 to 30 degrees Celsius in a dry place, in the original pack, away from "
        "direct sunlight. Keep suspensions tightly capped; do not freeze. Keep out of reach of "
        "children, as paediatric syrups taste pleasant and are a common cause of accidental "
        "poisoning.",
  od="Overdose is a medical emergency even when the person looks well. Early features are nausea, "
     "vomiting, sweating and abdominal pain; right upper abdominal pain and jaundice appear after "
     "24 to 72 hours as liver injury develops. The specific antidote is N-acetylcysteine, which "
     "is most effective when started within 8 hours of ingestion, so go to an emergency "
     "department straight away rather than waiting. Treatment decisions use the serum "
     "paracetamol concentration plotted against time since ingestion.",
  monitor="No routine monitoring is needed for short-term label-dose use. With long-term use, or "
          "in people with liver disease or alcohol dependence, check liver function tests. In "
          "overdose, monitor serum paracetamol level, liver enzymes, INR, creatinine and acid-base "
          "status.",
  counsel=["Never take two medicines that both contain paracetamol; read every cold and flu pack",
           "Do not exceed 4 g in 24 hours, and stay below that if you drink alcohol or weigh under 50 kg",
           "Leave at least 4 hours between doses",
           "It brings fever and pain down but does not treat the cause of the infection",
           "Seek help immediately after any suspected overdose, even if you feel completely fine",
           "For a child, dose by weight with the measuring device supplied, not a kitchen spoon"],
  price="Around Rs 10 to 35 for a strip of 10 tablets (500 mg or 650 mg); syrup 60 mL about "
        "Rs 35 to 70.",
  pregnancy_category="US FDA former category B")

D("ibuprofen", "Ibuprofen",
  cls="Non-steroidal anti-inflammatory drug (NSAID), propionic acid derivative",
  atc="M01AE01", rx=False, sched="OTC at low strength; higher strengths on prescription",
  alias=["brufen", "advil", "motrin", "ibugesic"],
  brands_in=["Brufen", "Ibugesic", "Combiflam (with paracetamol)", "Ibuclin", "Advil"],
  brands_gl=["Advil", "Motrin", "Nurofen"],
  treats=["Pain with inflammation", "Fever", "Period pain (dysmenorrhoea)", "Headache and migraine",
          "Dental pain", "Sprains and strains", "Rheumatoid arthritis", "Osteoarthritis",
          "Gout flare", "Back pain", "Sore throat", "Juvenile arthritis"],
  uses="Ibuprofen relieves pain, reduces inflammation and lowers fever. It is preferred over "
       "paracetamol where swelling and inflammation are part of the problem: sprains, strains, "
       "dental pain, period pain, gout and arthritis. It also works well for fever when "
       "paracetamol alone is not enough.",
  moa="Non-selective, reversible inhibition of cyclo-oxygenase COX-1 and COX-2, which blocks the "
      "conversion of arachidonic acid to prostaglandins. Reduced peripheral prostaglandin "
      "production lowers pain and inflammation; reduced hypothalamic prostaglandin production "
      "lowers fever. Inhibiting COX-1 also removes the prostaglandins that protect the stomach "
      "lining and maintain renal blood flow, which explains the gastric and kidney adverse "
      "effects.",
  adult="Label dosing: 200 to 400 mg every 4 to 6 hours as needed for pain or fever. For "
        "inflammatory conditions, prescription dosing is 1200 to 2400 mg per day in 3 or 4 "
        "divided doses. Take with or just after food. Use the lowest effective dose for the "
        "shortest duration. Over-the-counter self-treatment should not continue beyond 3 days "
        "for fever or 10 days for pain without medical review.",
  ped="Children over 3 months: 5 to 10 mg per kg per dose every 6 to 8 hours, maximum 30 to "
      "40 mg/kg/day. Not recommended under 3 months of age or under 5 kg body weight. Avoid in a "
      "dehydrated child or one who is vomiting, because of the kidney risk. Confirm the dose "
      "against the specific product label with a pharmacist or doctor before giving it to a child.",
  maxd="OTC self-care: 1200 mg per day. Under medical supervision: up to 2400 mg per day (3200 mg "
       "in some labels for rheumatoid arthritis). Children: 40 mg/kg/day.",
  forms=["Tablet 200 mg / 400 mg / 600 mg", "Sustained-release tablet 800 mg",
         "Oral suspension 100 mg/5 mL", "Topical gel 5 to 10 percent", "IV (neonatal use)"],
  se_common=["Indigestion, heartburn, epigastric pain", "Nausea", "Diarrhoea or constipation",
             "Headache", "Dizziness", "Fluid retention and mild ankle swelling", "Rash"],
  se_serious=["Gastrointestinal ulceration, bleeding and perforation, which can occur without warning",
              "Acute kidney injury, especially when dehydrated or on an ACE inhibitor plus a diuretic",
              "Raised blood pressure and worsening heart failure",
              "Increased risk of heart attack and stroke with high doses used long term",
              "Bronchospasm in people with aspirin-sensitive asthma",
              "Severe skin reactions and hypersensitivity",
              "Aseptic meningitis (rare, more often in lupus)"],
  contra=["Active or recurrent peptic ulcer or gastrointestinal bleeding",
          "History of asthma, urticaria or allergic reaction to aspirin or any NSAID",
          "Severe heart failure",
          "Severe renal impairment (creatinine clearance under 30 mL/min)",
          "Severe hepatic impairment",
          "Third trimester of pregnancy",
          "Coronary artery bypass graft surgery, in the peri-operative period",
          "Treatment of dengue or suspected dengue, where the bleeding risk matters"],
  warn="All NSAIDs carry a dose-related risk of stomach bleeding and of cardiovascular events. "
       "Risk of gastrointestinal bleeding rises with age over 65, a past ulcer, higher doses, "
       "longer use, and the combination of an NSAID with a steroid, an anticoagulant, an "
       "antiplatelet or an SSRI. In India a particular caution applies during dengue season: "
       "because NSAIDs impair platelet function, paracetamol is the correct antipyretic in "
       "suspected dengue, chikungunya or any illness with a bleeding tendency or low platelets. "
       "Taking an NSAID together with an ACE inhibitor or ARB and a diuretic is the classic "
       "triple combination that precipitates acute kidney injury.",
  boxed="NSAIDs cause an increased risk of serious cardiovascular thrombotic events, including "
        "myocardial infarction and stroke, which can be fatal. They also cause an increased risk "
        "of serious gastrointestinal bleeding, ulceration and perforation of the stomach or "
        "intestines, which can be fatal and can occur at any time without warning symptoms. "
        "Ibuprofen is contraindicated in the setting of coronary artery bypass graft surgery.",
  inter=[("Aspirin (low dose)", "Ibuprofen can blunt the cardioprotective antiplatelet effect of aspirin and adds gastrointestinal bleeding risk; separate dosing or choose another analgesic", "major"),
         ("Warfarin", "Markedly increased bleeding risk through platelet inhibition and gastric irritation", "major"),
         ("ACE inhibitors and ARBs", "Reduced antihypertensive effect and a substantially higher risk of acute kidney injury", "major"),
         ("Diuretics", "Reduced diuretic effect; with an ACE inhibitor or ARB this forms the triple whammy for kidney injury", "major"),
         ("Lithium", "Reduced renal lithium clearance leading to lithium toxicity", "major"),
         ("Methotrexate", "Reduced renal clearance of methotrexate, increasing its toxicity, especially at high doses", "major"),
         ("Corticosteroids", "Several-fold increase in the risk of peptic ulcer and gastrointestinal bleeding", "major"),
         ("SSRIs such as sertraline", "Additive impairment of platelet function, increasing gastrointestinal bleeding risk", "moderate"),
         ("Ciclosporin and tacrolimus", "Additive nephrotoxicity", "major"),
         ("Quinolone antibiotics", "May lower seizure threshold", "moderate")],
  food="Take with or immediately after food or milk to reduce stomach irritation. Avoid alcohol, "
       "which multiplies the risk of gastric bleeding.",
  preg="Avoid in the third trimester: NSAIDs can cause premature closure of the ductus "
       "arteriosus, oligohydramnios and impaired fetal renal function. Avoid from 20 weeks onward "
       "unless a specialist advises otherwise. In the first and second trimesters use only if "
       "clearly needed; paracetamol is the preferred analgesic throughout pregnancy. NSAIDs may "
       "also reduce fertility and are best avoided when trying to conceive.",
  lact="Considered compatible with breastfeeding. Very little passes into milk and it is a "
       "preferred NSAID for a nursing mother.",
  organ="Renal impairment: avoid if creatinine clearance is below 30 mL/min; use the lowest dose "
        "with monitoring in mild to moderate impairment. Hepatic impairment: reduce the dose and "
        "avoid in severe disease. Heart failure: avoid.",
  store="Store below 25 to 30 degrees Celsius, protected from light and moisture. Keep "
        "suspensions capped and do not freeze. Keep out of reach of children.",
  od="Overdose causes nausea, vomiting, abdominal pain, drowsiness, headache, nystagmus, "
     "tinnitus and, in large ingestions, metabolic acidosis, seizures, acute kidney injury and "
     "coma. There is no specific antidote; management is supportive with activated charcoal if "
     "presentation is early, fluids and monitoring of renal function and acid-base status. Seek "
     "emergency care for any substantial overdose.",
  monitor="Short courses need no monitoring. Long-term use calls for blood pressure, renal "
          "function and electrolytes, haemoglobin, and liver enzymes; consider adding a proton "
          "pump inhibitor for gastroprotection in anyone at raised gastrointestinal risk.",
  counsel=["Always take it with food or milk, never on an empty stomach",
           "Stop and seek advice if you get black stools, vomit that looks like coffee grounds, or persistent stomach pain",
           "Do not use for fever in suspected dengue; use paracetamol instead",
           "Avoid alcohol while taking it",
           "Tell your doctor if you have high blood pressure, heart, kidney or liver problems, or asthma",
           "Use the lowest dose for the shortest time that controls your symptoms"],
  price="Around Rs 15 to 45 for a strip of 10 (400 mg); suspension 60 mL about Rs 40 to 80.",
  pregnancy_category="US FDA former category C; category D in the third trimester")

D("aspirin", "Aspirin (Acetylsalicylic acid)",
  cls="NSAID (salicylate); antiplatelet agent at low dose",
  atc="B01AC06", rx=False, sched="OTC",
  alias=["acetylsalicylic acid", "asa", "disprin", "ecosprin"],
  brands_in=["Ecosprin", "Disprin", "Aspirin", "Loprin", "Dolo-Aspirin"],
  brands_gl=["Bayer Aspirin", "Bufferin"],
  treats=["Secondary prevention of heart attack and stroke", "Acute coronary syndrome",
          "Acute ischaemic stroke", "After coronary stent placement", "Pain and fever (higher doses)",
          "Kawasaki disease", "Pericarditis", "Pre-eclampsia prevention in high-risk pregnancy"],
  uses="At low dose (75 to 150 mg daily) aspirin is an antiplatelet drug used to prevent heart "
       "attacks and strokes in people who already have cardiovascular disease, and to prevent "
       "stent thrombosis. In acute chest pain from a suspected heart attack, a chewed 300 mg "
       "tablet is a standard first-aid measure. At higher doses (300 to 900 mg) it relieves pain "
       "and fever and reduces inflammation, although other NSAIDs are usually preferred for that. "
       "Low-dose aspirin is also used from early pregnancy in women at high risk of pre-eclampsia.",
  moa="Aspirin irreversibly acetylates cyclo-oxygenase. In platelets, which have no nucleus and "
      "cannot make new enzyme, a single dose blocks thromboxane A2 production for the platelet's "
      "whole 7 to 10 day lifespan, which is why a small daily dose gives a lasting antiplatelet "
      "effect. At higher doses it also inhibits COX-2 in tissues, giving analgesic, antipyretic "
      "and anti-inflammatory effects, and at the same time removes the protective prostaglandins "
      "of the gastric mucosa.",
  adult="Antiplatelet (secondary prevention): 75 to 150 mg once daily, most commonly 75 mg in "
        "India as enteric-coated Ecosprin. Suspected acute myocardial infarction: 300 mg chewed "
        "once, then 75 mg daily. Analgesic or antipyretic: 300 to 900 mg every 4 to 6 hours, "
        "maximum 4 g per day. Pre-eclampsia prevention: 75 to 150 mg at night from 12 weeks of "
        "gestation, on specialist advice.",
  ped="Aspirin is not used as a routine analgesic or antipyretic in children or teenagers under "
      "16 because of the risk of Reye's syndrome, a rare but often fatal encephalopathy with "
      "liver failure that follows aspirin use during a viral illness such as flu or chickenpox. "
      "It is used in children only for specific indications under specialist care, chiefly "
      "Kawasaki disease and some cardiac conditions.",
  maxd="Analgesic use: 4 g per day. Antiplatelet use: 150 mg per day; doses above this give no "
       "extra antiplatelet benefit but more bleeding.",
  forms=["Enteric-coated tablet 75 mg / 150 mg", "Dispersible tablet 300 mg", "Tablet 325 mg",
         "Tablet 500 mg"],
  se_common=["Dyspepsia and heartburn", "Nausea", "Easy bruising", "Prolonged bleeding from cuts",
             "Mild occult blood loss from the gut"],
  se_serious=["Gastrointestinal ulceration and bleeding, sometimes without warning",
              "Intracranial haemorrhage", "Bronchospasm in aspirin-sensitive asthma",
              "Reye's syndrome in children during a viral illness",
              "Salicylate toxicity in overdose", "Anaphylaxis and urticaria",
              "Worsening of gout by reducing uric acid excretion at analgesic doses"],
  contra=["Active peptic ulcer or gastrointestinal bleeding",
          "Aspirin or NSAID hypersensitivity, including aspirin-induced asthma",
          "Children and adolescents under 16 with a viral illness (Reye's syndrome risk)",
          "Haemophilia and other bleeding disorders; severe thrombocytopenia",
          "Severe renal or hepatic impairment",
          "Third trimester of pregnancy at analgesic doses",
          "Dengue or any illness with a bleeding tendency"],
  warn="Bleeding is the defining risk and it is lifelong while the drug continues. Combining "
       "aspirin with another antiplatelet, an anticoagulant or an NSAID multiplies that risk. "
       "Enteric coating reduces dyspepsia but does not remove the risk of serious bleeding. "
       "Aspirin must be stopped, usually 5 to 7 days beforehand, for many surgical and dental "
       "procedures, but never stop it on your own after a stent or a recent heart attack, because "
       "abrupt withdrawal can precipitate a thrombotic event: ask the cardiologist who prescribed "
       "it. Routine aspirin purely for primary prevention in otherwise healthy adults is no "
       "longer recommended, because for most people the bleeding risk outweighs the benefit.",
  boxed="NSAID class warning: increased risk of serious gastrointestinal bleeding, ulceration "
        "and perforation. Aspirin additionally carries a specific association with Reye's "
        "syndrome when given to children or teenagers during a viral illness.",
  inter=[("Warfarin and other anticoagulants", "Greatly increased risk of major and intracranial bleeding; only combined when a specialist judges the benefit to outweigh it", "major"),
         ("Clopidogrel, ticagrelor, prasugrel", "Dual antiplatelet therapy is often intentional after a stent, but bleeding risk is substantially higher", "major"),
         ("Ibuprofen and other NSAIDs", "Added bleeding and ulcer risk; ibuprofen can also blunt aspirin's cardioprotective effect", "major"),
         ("Methotrexate", "Reduced renal excretion of methotrexate with increased toxicity", "major"),
         ("ACE inhibitors and diuretics", "Reduced antihypertensive and diuretic effect; higher risk of renal impairment", "moderate"),
         ("Oral hypoglycaemics and insulin", "High-dose salicylates can enhance the glucose-lowering effect", "moderate"),
         ("Valproate", "Displacement from protein binding raises free valproate levels", "moderate"),
         ("Alcohol", "Markedly increased gastric bleeding risk", "major"),
         ("Probenecid", "Salicylates antagonise the uricosuric effect", "moderate")],
  food="Take with or after food to limit stomach irritation; enteric-coated tablets should be "
       "swallowed whole and not crushed or chewed, except for the 300 mg dispersible tablet used "
       "in a suspected heart attack, which must be chewed for speed. Avoid alcohol.",
  preg="Low-dose aspirin (75 to 150 mg) is used deliberately in pregnancy to prevent "
       "pre-eclampsia in high-risk women and is considered safe for that purpose. Analgesic "
       "doses should be avoided, particularly in the third trimester, because of premature "
       "ductus arteriosus closure, impaired fetal renal function and increased bleeding at "
       "delivery.",
  lact="Avoid regular analgesic doses while breastfeeding because of the theoretical risk of "
       "Reye's syndrome and platelet effects in the infant; occasional low-dose use is generally "
       "considered acceptable. Paracetamol or ibuprofen are preferred analgesics for a nursing "
       "mother.",
  organ="Avoid in severe renal impairment (creatinine clearance under 30 mL/min) and in severe "
        "hepatic impairment or cirrhosis. Use with caution and monitoring in milder impairment.",
  store="Store below 25 degrees Celsius in a dry place. Aspirin hydrolyses in damp conditions; a "
        "vinegary smell of acetic acid means the tablets have degraded and should be discarded. "
        "Keep in the original blister until use.",
  od="Salicylate poisoning causes tinnitus and deafness, nausea and vomiting, hyperventilation, "
     "sweating, dehydration, a mixed respiratory alkalosis and metabolic acidosis, and in severe "
     "cases confusion, seizures, pulmonary oedema and coma. It is a serious emergency. Management "
     "includes activated charcoal if early, intravenous fluids, urinary alkalinisation with "
     "sodium bicarbonate, correction of potassium and glucose, and haemodialysis in severe "
     "poisoning. Seek emergency care immediately.",
  monitor="Low-dose use needs no routine blood tests. Watch for signs of bleeding, check "
          "haemoglobin if anaemia is suspected, and monitor renal function in older people or "
          "those on interacting drugs. In poisoning, monitor salicylate levels, arterial blood "
          "gases and electrolytes.",
  counsel=["Take it with food; swallow enteric-coated tablets whole",
           "Report black or tarry stools, coffee-ground vomit, or unusual bruising promptly",
           "Never give aspirin to a child or teenager with fever, flu or chickenpox",
           "Do not stop it on your own if you have had a stent or heart attack; ask your cardiologist first",
           "Tell every dentist and surgeon that you take aspirin",
           "Use paracetamol, not aspirin, for fever during dengue season"],
  price="Around Rs 5 to 20 for a strip of 14 (75 mg enteric-coated).",
  pregnancy_category="US FDA former category C; category D at full dose in the third trimester")

D("diclofenac", "Diclofenac",
  cls="NSAID, acetic acid derivative (relatively COX-2 preferential)",
  atc="M01AB05", rx=True, sched="Prescription (topical forms OTC)",
  alias=["voveran", "voltaren", "diclo"],
  brands_in=["Voveran", "Dynapar", "Diclonac", "Volini (topical)", "Reactin"],
  brands_gl=["Voltaren", "Cataflam"],
  treats=["Osteoarthritis", "Rheumatoid arthritis", "Ankylosing spondylitis",
          "Acute musculoskeletal pain", "Post-operative pain", "Renal colic", "Period pain",
          "Gout flare", "Dental pain", "Migraine"],
  uses="Diclofenac is a potent anti-inflammatory analgesic used for arthritis, back and joint "
       "pain, soft-tissue injury, post-operative and dental pain, period pain and renal colic. "
       "The intramuscular injection is widely used in India for acute severe pain such as renal "
       "colic. Topical gel is used for localised joint and soft-tissue pain with far less "
       "systemic exposure.",
  moa="Non-selective but COX-2 preferential inhibition of cyclo-oxygenase, reducing prostaglandin "
      "synthesis and thereby inflammation, pain and fever. Its relatively greater COX-2 "
      "selectivity explains both its strong anti-inflammatory action and its comparatively higher "
      "cardiovascular risk among the older NSAIDs.",
  adult="Oral: 50 mg two or three times daily, or 75 mg twice daily; sustained-release 75 to "
        "100 mg once daily. Maximum 150 mg per day. Intramuscular: 75 mg once or twice daily by "
        "deep gluteal injection for no more than 2 days. Topical gel: apply 2 to 4 g to the "
        "affected area 3 or 4 times daily. Suppository 100 mg at night. Always use the lowest "
        "effective dose for the shortest possible time.",
  ped="Not recommended under 14 years in most labels. Specialist use in juvenile idiopathic "
      "arthritis is 1 to 3 mg/kg/day in divided doses.",
  maxd="150 mg per day orally; 150 mg per day including injection.",
  forms=["Tablet 50 mg", "Sustained-release tablet 75 mg / 100 mg", "Injection 25 mg/mL (3 mL ampoule)",
         "Topical gel 1 percent / 1.16 percent", "Suppository 100 mg", "Eye drops 0.1 percent",
         "Transdermal patch"],
  se_common=["Dyspepsia and epigastric pain", "Nausea", "Diarrhoea", "Headache", "Dizziness",
             "Raised liver enzymes", "Rash", "Injection site pain"],
  se_serious=["Gastrointestinal ulceration, bleeding and perforation",
              "Myocardial infarction and stroke, with the highest cardiovascular risk among the traditional NSAIDs",
              "Hepatotoxicity, including rare severe hepatitis",
              "Acute kidney injury and interstitial nephritis",
              "Severe skin reactions: Stevens-Johnson syndrome and toxic epidermal necrolysis",
              "Bronchospasm in aspirin-sensitive asthma",
              "Anaphylaxis after intramuscular injection"],
  contra=["Active peptic ulcer or gastrointestinal bleeding",
          "Established ischaemic heart disease, cerebrovascular disease, peripheral arterial disease or heart failure (NYHA class II to IV)",
          "Aspirin or NSAID hypersensitivity",
          "Severe hepatic or renal impairment",
          "Third trimester of pregnancy",
          "Coronary artery bypass graft surgery, peri-operatively",
          "Suspected dengue or any bleeding tendency"],
  warn="Diclofenac carries the highest cardiovascular risk of the traditional NSAIDs and several "
       "regulators now restrict it in anyone with established cardiovascular disease. It is also "
       "more hepatotoxic than most NSAIDs, so liver enzymes should be checked if treatment "
       "continues beyond a few weeks. Gastrointestinal bleeding risk is the usual NSAID concern "
       "and is higher in the elderly and with steroids, anticoagulants or SSRIs. Intramuscular "
       "injection should be short-term only and can rarely cause anaphylaxis or injection-site "
       "necrosis.",
  boxed="NSAIDs cause an increased risk of serious cardiovascular thrombotic events, including "
        "myocardial infarction and stroke, which can be fatal, and an increased risk of serious "
        "gastrointestinal bleeding, ulceration and perforation, which can occur at any time "
        "without warning. Contraindicated in the setting of coronary artery bypass graft surgery.",
  inter=[("Warfarin and anticoagulants", "Greatly increased bleeding risk", "major"),
         ("Low-dose aspirin", "Added gastrointestinal bleeding risk with no cardiovascular benefit", "major"),
         ("ACE inhibitors, ARBs and diuretics", "Reduced effect and markedly increased risk of acute kidney injury", "major"),
         ("Lithium", "Raised lithium levels and toxicity", "major"),
         ("Methotrexate", "Reduced clearance and increased methotrexate toxicity", "major"),
         ("Corticosteroids", "Much higher ulcer and bleeding risk", "major"),
         ("Ciclosporin and tacrolimus", "Additive nephrotoxicity", "major"),
         ("Other NSAIDs", "No added benefit, additive toxicity; never combine two NSAIDs", "major"),
         ("SSRIs", "Additive bleeding risk", "moderate")],
  food="Take with or after food. Avoid alcohol. Topical gel should not be applied to broken skin "
       "or covered with an occlusive dressing.",
  preg="Avoid, especially from 20 weeks and absolutely in the third trimester, because of "
       "premature ductus arteriosus closure, oligohydramnios and fetal renal impairment. "
       "Paracetamol is the preferred analgesic in pregnancy.",
  lact="Small amounts pass into breast milk; short-term use is generally considered acceptable "
       "but ibuprofen is preferred for a nursing mother.",
  organ="Avoid in severe renal impairment (creatinine clearance under 30 mL/min). Avoid in "
        "severe hepatic impairment; monitor liver enzymes in mild to moderate disease.",
  store="Store below 25 degrees Celsius, protected from light. Keep injections in the original "
        "carton; do not freeze. Keep gel away from the eyes.",
  od="Overdose causes vomiting, abdominal pain, drowsiness, dizziness, tinnitus and, less often, "
     "convulsions, acute kidney injury and hepatic damage. No specific antidote; treatment is "
     "supportive with activated charcoal if early, fluids, and monitoring of renal and hepatic "
     "function. Seek emergency care.",
  monitor="Baseline and periodic blood pressure, renal function, electrolytes, liver enzymes and "
          "haemoglobin for treatment beyond a few weeks. Review cardiovascular risk before "
          "starting.",
  counsel=["Take with food and never on an empty stomach",
           "Tell your doctor at once about black stools, coffee-ground vomit, chest pain or breathlessness",
           "Do not combine with another NSAID or with aspirin unless a doctor directs it",
           "Avoid alcohol",
           "If you have heart disease or have had a stroke, ask whether a safer painkiller suits you better",
           "Use topical gel for a single painful joint to reduce whole-body side effects"],
  price="Around Rs 15 to 40 for a strip of 10 (50 mg); gel 30 g about Rs 90 to 150.",
  pregnancy_category="US FDA former category C; category D in the third trimester")

D("aceclofenac", "Aceclofenac",
  cls="NSAID, acetic acid derivative (prodrug of diclofenac)",
  atc="M01AB16", rx=True, sched="Prescription",
  alias=["hifenac", "zerodol", "acenac"],
  brands_in=["Zerodol", "Hifenac", "Acenac", "Zerodol-SP", "Aceclo"],
  brands_gl=["Airtal", "Preservex"],
  treats=["Osteoarthritis", "Rheumatoid arthritis", "Ankylosing spondylitis",
          "Acute musculoskeletal and dental pain", "Low back pain", "Period pain"],
  uses="Aceclofenac is widely prescribed in India for osteoarthritis, rheumatoid arthritis, "
       "ankylosing spondylitis, back pain, dental pain and soft-tissue injury. It is frequently "
       "dispensed in fixed-dose combinations with paracetamol and with serratiopeptidase.",
  moa="Aceclofenac is largely a prodrug: it is metabolised to diclofenac and to "
      "4-hydroxyaceclofenac, which inhibit cyclo-oxygenase and reduce prostaglandin synthesis. It "
      "also suppresses interleukin-1 mediated cartilage matrix degradation, which is the "
      "rationale for its use in osteoarthritis.",
  adult="100 mg twice daily with food. Sustained-release 200 mg once daily. Use the lowest "
        "effective dose for the shortest duration.",
  ped="Not recommended in children; safety and efficacy have not been established.",
  maxd="200 mg per day.",
  forms=["Tablet 100 mg", "Sustained-release tablet 200 mg",
         "Combination tablet with paracetamol 325 mg", "Topical gel", "Oral suspension"],
  se_common=["Dyspepsia and abdominal pain", "Nausea", "Diarrhoea", "Dizziness",
             "Raised liver enzymes", "Rash"],
  se_serious=["Gastrointestinal bleeding, ulceration and perforation",
              "Hepatotoxicity", "Acute kidney injury", "Cardiovascular thrombotic events",
              "Severe hypersensitivity and skin reactions", "Bronchospasm in aspirin-sensitive asthma"],
  contra=["Active peptic ulcer or gastrointestinal bleeding",
          "NSAID or aspirin hypersensitivity",
          "Severe heart failure, ischaemic heart disease, cerebrovascular or peripheral arterial disease",
          "Severe hepatic or renal impairment",
          "Third trimester of pregnancy",
          "Suspected dengue or bleeding tendency"],
  warn="The whole NSAID class warning applies: gastrointestinal bleeding, cardiovascular events, "
       "kidney injury and hepatotoxicity. Because aceclofenac is converted to diclofenac, its "
       "cardiovascular caution mirrors diclofenac's. Check liver enzymes if used for more than a "
       "few weeks. Avoid stacking it with another NSAID, and remember that many Indian "
       "combination products already contain paracetamol, so added paracetamol can lead to "
       "accidental overdose.",
  inter=[("Warfarin and anticoagulants", "Increased bleeding risk", "major"),
         ("ACE inhibitors, ARBs, diuretics", "Reduced effect and higher risk of acute kidney injury", "major"),
         ("Methotrexate", "Increased methotrexate toxicity", "major"),
         ("Lithium", "Raised lithium levels", "major"),
         ("Corticosteroids", "Increased ulcer and bleeding risk", "major"),
         ("Other NSAIDs", "Additive toxicity with no benefit", "major"),
         ("Antidiabetic drugs", "Blood glucose may be altered; monitor", "minor")],
  food="Take with or just after food. Avoid alcohol.",
  preg="Avoid, particularly in the third trimester. Paracetamol is preferred in pregnancy.",
  lact="Avoid; data in breastfeeding are limited. Ibuprofen is a better-studied choice.",
  organ="Avoid in severe renal or hepatic impairment; reduce dose and monitor in milder disease.",
  store="Store below 30 degrees Celsius in a dry place, protected from light.",
  od="Features resemble diclofenac overdose: vomiting, abdominal pain, drowsiness, dizziness, "
     "tinnitus, and in large ingestions renal and hepatic injury. Supportive treatment only; "
     "seek emergency care.",
  monitor="Blood pressure, renal function, liver enzymes and haemoglobin with prolonged use.",
  counsel=["Take with food",
           "Report black stools, coffee-ground vomit or severe stomach pain immediately",
           "Check whether your tablet already contains paracetamol before taking any extra",
           "Avoid alcohol",
           "Do not take with another anti-inflammatory painkiller"],
  price="Around Rs 25 to 70 for a strip of 10 (100 mg).")

D("naproxen", "Naproxen",
  cls="NSAID, propionic acid derivative (long-acting)",
  atc="M01AE02", rx=True, sched="Prescription (OTC at low strength in some countries)",
  alias=["naprosyn", "aleve", "naprox"],
  brands_in=["Naprosyn", "Xenobid", "Naxdom (with domperidone)", "Napra"],
  brands_gl=["Aleve", "Naprosyn", "Anaprox"],
  treats=["Rheumatoid arthritis", "Osteoarthritis", "Ankylosing spondylitis", "Gout flare",
          "Period pain", "Migraine", "Tendinitis and bursitis", "Acute musculoskeletal pain"],
  uses="Naproxen is a longer-acting NSAID suited to conditions needing steady all-day "
       "anti-inflammatory cover, such as rheumatoid arthritis, ankylosing spondylitis and "
       "osteoarthritis. It is a good choice for acute gout and for period pain, and is often used "
       "for menstrual migraine. Twice-daily dosing improves adherence compared with shorter-acting "
       "NSAIDs.",
  moa="Non-selective reversible inhibition of COX-1 and COX-2, reducing prostaglandin synthesis. "
      "Its long half-life of 12 to 17 hours allows twice-daily dosing. Among non-selective NSAIDs "
      "naproxen has the most reassuring cardiovascular safety profile, which is why it is often "
      "preferred when a patient has cardiovascular risk but still needs an NSAID.",
  adult="250 to 500 mg twice daily. Acute gout: 750 mg once, then 250 mg every 8 hours until the "
        "attack settles. Period pain: 500 mg once, then 250 mg every 6 to 8 hours. Maximum "
        "1000 mg per day for chronic use, 1250 mg on the first day of an acute condition.",
  ped="Juvenile idiopathic arthritis in children over 2 years: 10 mg/kg/day in two divided doses, "
      "under specialist supervision. Not recommended as a general analgesic in young children.",
  maxd="1000 mg per day for maintenance; up to 1250 mg on day one of an acute problem.",
  forms=["Tablet 250 mg / 500 mg", "Sustained-release tablet 500 mg / 1000 mg",
         "Oral suspension 125 mg/5 mL", "Combination with esomeprazole or domperidone"],
  se_common=["Dyspepsia and heartburn", "Nausea", "Abdominal pain", "Headache", "Dizziness",
             "Drowsiness", "Fluid retention", "Tinnitus"],
  se_serious=["Gastrointestinal ulceration, bleeding and perforation",
              "Acute kidney injury", "Raised blood pressure and heart failure decompensation",
              "Cardiovascular thrombotic events (lowest risk among non-selective NSAIDs)",
              "Hepatotoxicity", "Severe skin reactions", "Aseptic meningitis (rare)"],
  contra=["Active peptic ulcer or gastrointestinal bleeding",
          "Aspirin or NSAID hypersensitivity, including aspirin-sensitive asthma",
          "Severe heart failure", "Severe renal impairment", "Severe hepatic impairment",
          "Third trimester of pregnancy", "Coronary artery bypass graft surgery, peri-operatively",
          "Suspected dengue or bleeding tendency"],
  warn="Standard NSAID cautions on bleeding, kidney and cardiovascular risk apply. Because its "
       "half-life is long, adverse effects persist longer after the last dose than with "
       "ibuprofen. Dose must be reduced and monitored in older people, who are more prone to "
       "gastrointestinal bleeding and renal impairment. Naproxen is often the preferred NSAID "
       "when cardiovascular risk is a concern, but it still carries a meaningful bleeding risk.",
  boxed="NSAID class boxed warning for serious cardiovascular thrombotic events and for serious "
        "gastrointestinal bleeding, ulceration and perforation, which can occur without warning.",
  inter=[("Warfarin and anticoagulants", "Increased bleeding risk", "major"),
         ("Low-dose aspirin", "Additive gastrointestinal risk", "major"),
         ("ACE inhibitors, ARBs, diuretics", "Reduced effect and risk of acute kidney injury", "major"),
         ("Lithium", "Raised lithium concentration and toxicity", "major"),
         ("Methotrexate", "Increased methotrexate toxicity", "major"),
         ("Corticosteroids", "Increased ulcer risk", "major"),
         ("SSRIs", "Additive bleeding risk", "moderate"),
         ("Probenecid", "Raises naproxen levels", "moderate")],
  food="Take with food, milk or an antacid to reduce stomach upset. Avoid alcohol. Take with a "
       "full glass of water and stay upright for a while afterwards.",
  preg="Avoid from 20 weeks and absolutely in the third trimester. Not recommended while trying "
       "to conceive. Paracetamol is preferred in pregnancy.",
  lact="Small amounts enter milk; short-term use is probably acceptable but ibuprofen is "
       "preferred because of naproxen's long half-life.",
  organ="Avoid if creatinine clearance is below 30 mL/min. Reduce dose and monitor in hepatic "
        "impairment; avoid in severe disease.",
  store="Store below 25 to 30 degrees Celsius in a dry place, protected from light.",
  od="Overdose causes drowsiness, dizziness, nausea, vomiting, epigastric pain, tinnitus, and in "
     "severe cases seizures, metabolic acidosis and acute kidney injury. Treatment is supportive; "
     "activated charcoal if early. Seek emergency care.",
  monitor="Blood pressure, renal function, electrolytes, haemoglobin and liver enzymes with "
          "prolonged use; consider gastroprotection with a proton pump inhibitor.",
  counsel=["Take with food and a full glass of water",
           "Report black stools, coffee-ground vomit or persistent stomach pain at once",
           "It stays in the body longer than ibuprofen, so do not take extra doses",
           "Avoid alcohol and other NSAIDs",
           "Tell your doctor about heart, kidney, liver or stomach problems before starting"],
  price="Around Rs 40 to 110 for a strip of 10 (500 mg).",
  pregnancy_category="US FDA former category C; category D in the third trimester")

D("mefenamic_acid", "Mefenamic acid",
  cls="NSAID, fenamate class",
  atc="M01AG01", rx=True, sched="Prescription",
  alias=["meftal", "mefenamic", "ponstan"],
  brands_in=["Meftal", "Meftal Spas (with dicyclomine)", "Mefkind", "Ponstan"],
  brands_gl=["Ponstel", "Ponstan"],
  treats=["Period pain (dysmenorrhoea)", "Heavy menstrual bleeding (menorrhagia)", "Fever in children",
          "Mild to moderate pain", "Headache", "Dental pain", "Rheumatoid and osteoarthritis pain"],
  uses="Mefenamic acid is particularly used for period pain and heavy menstrual bleeding, where "
       "it both relieves cramps and reduces menstrual blood loss. In India it is also widely used "
       "as a paediatric antipyretic suspension and in combination with dicyclomine for abdominal "
       "cramps. It relieves mild to moderate pain generally.",
  moa="Inhibits cyclo-oxygenase, reducing prostaglandin synthesis, and in addition antagonises "
      "prostaglandin receptors. Reducing endometrial prostaglandin production both decreases "
      "uterine contractions, easing cramps, and reduces menstrual blood loss by about a third.",
  adult="500 mg three times daily with food, started at the onset of menstruation and continued "
        "for up to 3 days for period pain, or through the heavy days for menorrhagia. For general "
        "pain, 500 mg initially then 250 mg every 6 hours, for no more than 7 days.",
  ped="Children over 6 months as an antipyretic or analgesic: 4 to 6.5 mg/kg per dose every 6 to "
      "8 hours for no more than 7 days. Mefenamic acid has been linked with seizures in children "
      "in overdose, so dosing must follow the label exactly. Confirm the dose with a pharmacist "
      "or doctor before giving it to a child.",
  maxd="1500 mg per day in adults; treatment courses should be short.",
  forms=["Tablet 250 mg / 500 mg", "Oral suspension 50 mg/5 mL / 100 mg/5 mL",
         "Combination with dicyclomine", "Combination with paracetamol"],
  se_common=["Diarrhoea, which is characteristic of this NSAID", "Dyspepsia and abdominal pain",
             "Nausea", "Headache", "Dizziness", "Drowsiness", "Rash"],
  se_serious=["Gastrointestinal bleeding and ulceration",
              "Autoimmune haemolytic anaemia with prolonged use",
              "Acute kidney injury and interstitial nephritis",
              "Seizures, especially in overdose",
              "Severe skin reactions including toxic epidermal necrolysis",
              "Cardiovascular thrombotic events"],
  contra=["Active peptic ulcer or inflammatory bowel disease",
          "Aspirin or NSAID hypersensitivity",
          "Significant renal or hepatic impairment",
          "Severe heart failure", "Third trimester of pregnancy",
          "Suspected dengue or bleeding tendency"],
  warn="Diarrhoea is common enough that it often limits treatment and should prompt stopping the "
       "drug, because continued use with diarrhoea can progress to colitis. Courses should be "
       "kept to about 7 days; prolonged use has been associated with haemolytic anaemia and "
       "renal injury. Overdose carries a notable risk of seizures, more so than with other "
       "NSAIDs, so paediatric syrups must be stored safely and measured precisely.",
  boxed="NSAID class boxed warning for cardiovascular thrombotic events and for serious "
        "gastrointestinal bleeding, ulceration and perforation.",
  inter=[("Warfarin and anticoagulants", "Increased bleeding risk", "major"),
         ("ACE inhibitors, ARBs, diuretics", "Reduced effect and risk of acute kidney injury", "major"),
         ("Lithium", "Raised lithium levels", "major"),
         ("Methotrexate", "Increased methotrexate toxicity", "major"),
         ("Corticosteroids", "Increased ulcer risk", "major"),
         ("Other NSAIDs", "Additive toxicity", "major"),
         ("Quinolones", "Possible additive lowering of the seizure threshold", "moderate")],
  food="Always take with or just after food, as it is more irritant to the gut than most NSAIDs. "
       "Avoid alcohol.",
  preg="Avoid, particularly in the third trimester. Paracetamol is the analgesic of choice in "
       "pregnancy.",
  lact="Small amounts pass into milk; short-term use is generally considered acceptable, but "
       "ibuprofen is preferred.",
  organ="Avoid in significant renal or hepatic impairment.",
  store="Store below 30 degrees Celsius in a dry place, protected from light. Shake suspensions "
        "before use and keep them out of reach of children.",
  od="Overdose can cause seizures, which may be the first sign, along with vomiting, abdominal "
     "pain, drowsiness and acute kidney injury. Seizure risk makes this a priority emergency, "
     "particularly in children. Treatment is supportive with benzodiazepines for seizures and "
     "activated charcoal if early. Seek emergency care immediately.",
  monitor="Full blood count if used for more than a week (haemolytic anaemia), renal function, "
          "and liver enzymes. Stop the drug if diarrhoea or rash develops.",
  counsel=["Take with food",
           "Stop the medicine and tell your doctor if you develop diarrhoea or a rash",
           "For period pain, start it as the period begins and take it for only a few days",
           "Keep the paediatric syrup locked away and measure it with the supplied device",
           "Avoid alcohol and other anti-inflammatory painkillers"],
  price="Around Rs 20 to 50 for a strip of 10 (500 mg); suspension 60 mL about Rs 40 to 80.")

D("etoricoxib", "Etoricoxib",
  cls="NSAID, selective COX-2 inhibitor (coxib)",
  atc="M01AH05", rx=True, sched="Prescription",
  alias=["etoshine", "nucoxia", "arcoxia", "etody"],
  brands_in=["Nucoxia", "Etoshine", "Etody", "Torycox"],
  brands_gl=["Arcoxia"],
  treats=["Osteoarthritis", "Rheumatoid arthritis", "Ankylosing spondylitis", "Acute gout",
          "Acute dental and post-operative pain", "Chronic low back pain"],
  uses="Etoricoxib is a once-daily selective COX-2 inhibitor used for osteoarthritis, rheumatoid "
       "arthritis, ankylosing spondylitis, acute gout and acute dental pain. Its main advantage "
       "is a substantially lower risk of stomach ulceration and bleeding than non-selective "
       "NSAIDs, which makes it useful for patients who need an anti-inflammatory but have a "
       "history of dyspepsia or ulcer.",
  moa="Selectively inhibits COX-2, the isoform induced at sites of inflammation, while largely "
      "sparing COX-1 and therefore the protective prostaglandins of the gastric mucosa and the "
      "thromboxane-mediated platelet aggregation. Sparing platelet COX-1 is why it does not "
      "increase bleeding, and also why it offers no cardioprotection and shifts the "
      "prostacyclin-thromboxane balance in a prothrombotic direction.",
  adult="Osteoarthritis: 30 to 60 mg once daily. Rheumatoid arthritis and ankylosing spondylitis: "
        "60 to 90 mg once daily. Acute gout: 120 mg once daily for a maximum of 8 days. Acute "
        "dental pain: 90 mg once daily for up to 3 days. Use the lowest effective dose for the "
        "shortest time.",
  ped="Not recommended under 16 years.",
  maxd="120 mg per day, and only for short-term acute conditions such as gout; chronic use should "
       "not exceed 60 to 90 mg per day.",
  forms=["Tablet 30 mg / 60 mg / 90 mg / 120 mg", "Combination with paracetamol or thiocolchicoside"],
  se_common=["Raised blood pressure, which is more prominent than with other NSAIDs",
             "Ankle swelling and fluid retention", "Dyspepsia", "Headache", "Dizziness",
             "Raised liver enzymes"],
  se_serious=["Hypertension, sometimes severe and requiring the drug to be stopped",
              "Myocardial infarction, stroke and heart failure",
              "Gastrointestinal ulceration and bleeding (lower risk than non-selective NSAIDs, not zero)",
              "Acute kidney injury", "Hepatotoxicity",
              "Severe hypersensitivity and skin reactions including Stevens-Johnson syndrome"],
  contra=["Established ischaemic heart disease, cerebrovascular disease, peripheral arterial disease",
          "Congestive heart failure (NYHA class II to IV)",
          "Blood pressure persistently above 140/90 mmHg that is not adequately controlled",
          "Active peptic ulcer or gastrointestinal bleeding",
          "Severe hepatic impairment (Child-Pugh score 10 or more)",
          "Creatinine clearance under 30 mL/min",
          "Inflammatory bowel disease", "Pregnancy and breastfeeding",
          "Aspirin or NSAID hypersensitivity"],
  warn="Blood pressure is the signature problem with etoricoxib: it raises blood pressure more "
       "than other NSAIDs, so blood pressure must be checked within two weeks of starting and "
       "periodically thereafter, and the drug must not be started in anyone whose blood pressure "
       "is uncontrolled. The cardiovascular caution is dose- and duration-dependent and the drug "
       "is contraindicated in established cardiovascular disease. It gives less gastric "
       "protection advantage once low-dose aspirin is added, since aspirin reintroduces the "
       "COX-1 effect.",
  boxed="NSAID class warning: increased risk of serious cardiovascular thrombotic events, "
        "including myocardial infarction and stroke, and of serious gastrointestinal events. "
        "Contraindicated for peri-operative pain in coronary artery bypass graft surgery.",
  inter=[("Warfarin", "Modest INR increase; monitor INR closely when starting or stopping", "moderate"),
         ("ACE inhibitors, ARBs, diuretics", "Reduced antihypertensive effect and risk of renal impairment", "major"),
         ("Lithium", "Raised lithium levels", "major"),
         ("Methotrexate", "Increased methotrexate toxicity at high doses", "moderate"),
         ("Rifampicin", "Reduces etoricoxib levels by about 65 percent", "moderate"),
         ("Oral contraceptives", "Etoricoxib raises ethinylestradiol levels; consider thrombotic risk", "moderate"),
         ("Low-dose aspirin", "Negates the gastrointestinal advantage of COX-2 selectivity", "moderate")],
  food="Can be taken with or without food, though food delays the onset slightly, so for acute "
       "pain take it on an empty stomach. Avoid alcohol.",
  preg="Contraindicated in pregnancy.",
  lact="Contraindicated during breastfeeding.",
  organ="Contraindicated if creatinine clearance is below 30 mL/min. In hepatic impairment, "
        "maximum 60 mg daily for Child-Pugh 5 to 6, 30 mg daily for Child-Pugh 7 to 9, and "
        "contraindicated at 10 or above.",
  store="Store below 30 degrees Celsius in a dry place, protected from light and moisture.",
  od="Overdose may cause hypertension, gastrointestinal bleeding, renal impairment and "
     "respiratory depression. No specific antidote; etoricoxib is not dialysable. Treatment is "
     "supportive. Seek emergency care.",
  monitor="Blood pressure within 2 weeks of starting and regularly thereafter; renal function, "
          "liver enzymes and signs of fluid retention.",
  counsel=["Have your blood pressure checked about two weeks after starting, and tell your doctor if it rises",
           "Report ankle swelling, breathlessness, chest pain or sudden weight gain",
           "It is gentler on the stomach than other anti-inflammatories but not completely safe; still report stomach pain or black stools",
           "Do not use it if you have heart disease or have had a stroke",
           "Take it once a day at the same time"],
  price="Around Rs 60 to 160 for a strip of 10 (60 mg or 90 mg).")

D("tramadol", "Tramadol",
  cls="Centrally acting opioid analgesic with monoamine reuptake inhibition",
  atc="N02AX02", rx=True, sched="Schedule H1 (India); controlled substance", controlled=True,
  alias=["ultracet", "tramazac", "contramal"],
  brands_in=["Tramazac", "Contramal", "Ultracet (with paracetamol)", "Domadol", "Tramacip"],
  brands_gl=["Ultram", "Tramal", "Ultracet"],
  treats=["Moderate to moderately severe acute pain", "Post-operative pain",
          "Chronic cancer pain", "Neuropathic pain", "Osteoarthritis pain unresponsive to NSAIDs",
          "Renal colic", "Back pain"],
  uses="Tramadol treats moderate to moderately severe pain that has not responded to paracetamol "
       "or an NSAID. It is used post-operatively, in cancer pain, in some neuropathic pain and in "
       "severe musculoskeletal pain. It is often combined with paracetamol, which allows a lower "
       "opioid dose. It is weaker than morphine but also less constipating and less respiratory "
       "depressant at usual doses.",
  moa="Dual mechanism. The parent drug and its active M1 metabolite are weak agonists at the mu "
      "opioid receptor, with M1 about 200 times more potent than tramadol itself. At the same time "
      "tramadol inhibits reuptake of serotonin and noradrenaline, enhancing descending inhibitory "
      "pain pathways. Conversion to M1 depends on CYP2D6, so poor metabolisers get poor pain "
      "relief and ultra-rapid metabolisers are at risk of opioid toxicity. The serotonergic "
      "action explains both its usefulness in neuropathic pain and its risks of seizures and "
      "serotonin syndrome.",
  adult="Immediate release: 50 to 100 mg every 4 to 6 hours as needed. Start at 50 mg in opioid-naive "
        "patients and in the elderly. Sustained release: 100 to 200 mg twice daily. Maximum 400 mg "
        "per day, and 300 mg per day over the age of 75.",
  ped="Not recommended under 12 years. Contraindicated under 12, and under 18 after "
      "tonsillectomy or adenoidectomy, because of the risk of fatal respiratory depression in "
      "children who are ultra-rapid CYP2D6 metabolisers.",
  maxd="400 mg per day; 300 mg per day if over 75 years; 200 mg per day in moderate renal or "
       "hepatic impairment.",
  forms=["Capsule or tablet 50 mg", "Sustained-release tablet 100 mg", "Injection 50 mg/mL",
         "Drops", "Combination tablet with paracetamol 325 mg (37.5 mg tramadol)"],
  se_common=["Nausea and vomiting, which are the commonest reasons for stopping", "Dizziness",
             "Constipation", "Drowsiness", "Dry mouth", "Sweating", "Headache"],
  se_serious=["Seizures, particularly with higher doses, head injury, epilepsy or other serotonergic or seizure-threshold-lowering drugs",
              "Serotonin syndrome when combined with SSRIs, SNRIs, triptans, linezolid or MAO inhibitors",
              "Respiratory depression, especially in ultra-rapid metabolisers, children, the elderly or with other sedatives",
              "Dependence, tolerance and a withdrawal syndrome on stopping",
              "Hyponatraemia and SIADH", "Hypoglycaemia", "Anaphylaxis"],
  contra=["Acute intoxication with alcohol, hypnotics, opioids or psychotropic drugs",
          "Current or recent (within 14 days) use of a monoamine oxidase inhibitor",
          "Uncontrolled epilepsy",
          "Severe respiratory depression or acute severe asthma",
          "Children under 12 years",
          "Under 18 after tonsillectomy or adenoidectomy",
          "Severe hepatic or renal impairment (creatinine clearance under 10 mL/min) for sustained-release forms",
          "Breastfeeding"],
  warn="Tramadol is a controlled drug in India under Schedule H1 and carries a real risk of "
       "dependence, which is often underestimated because it is seen as a mild opioid. Two "
       "specific hazards set it apart from other opioids: it lowers the seizure threshold, and it "
       "can precipitate serotonin syndrome when combined with antidepressants, triptans or "
       "linezolid, a combination that is easy to overlook. Because pain relief depends on CYP2D6 "
       "conversion, response varies widely between individuals. Stopping abruptly after prolonged "
       "use causes both an opioid withdrawal syndrome and an atypical withdrawal with anxiety, "
       "paraesthesia and confusion, so it should be tapered.",
  boxed="Risk of addiction, abuse and misuse; life-threatening respiratory depression; accidental "
        "ingestion, which can be fatal especially in children; ultra-rapid metabolism of tramadol "
        "and other risk factors for life-threatening respiratory depression in children; "
        "neonatal opioid withdrawal syndrome; interactions with CYP450 drugs; risks from "
        "concomitant use with benzodiazepines or other CNS depressants.",
  inter=[("SSRIs and SNRIs such as sertraline, fluoxetine, venlafaxine, duloxetine", "Serotonin syndrome and increased seizure risk", "major"),
         ("MAO inhibitors", "Contraindicated; risk of severe serotonin syndrome and hypertensive crisis", "contraindicated"),
         ("Linezolid", "Serotonergic interaction; risk of serotonin syndrome", "major"),
         ("Triptans such as sumatriptan", "Additive serotonergic effect", "moderate"),
         ("Benzodiazepines, alcohol, other CNS depressants", "Profound sedation and respiratory depression", "major"),
         ("Carbamazepine", "Markedly reduces tramadol levels and its effect", "moderate"),
         ("Ondansetron", "May reduce tramadol analgesia", "moderate"),
         ("Warfarin", "Occasional INR elevation; monitor", "moderate"),
         ("Bupropion", "Additive lowering of the seizure threshold", "major"),
         ("Quinidine, fluoxetine, paroxetine (CYP2D6 inhibitors)", "Block conversion to the active M1 metabolite, reducing analgesia", "moderate")],
  food="Can be taken with or without food; taking it with food reduces nausea. Alcohol must be "
       "avoided because of additive sedation and respiratory depression.",
  preg="Avoid in pregnancy unless clearly necessary. Prolonged use in the third trimester can "
       "cause neonatal opioid withdrawal syndrome.",
  lact="Not recommended during breastfeeding; tramadol and its active metabolite pass into milk "
       "and have caused sedation and respiratory depression in infants.",
  organ="Renal impairment: if creatinine clearance is under 30 mL/min, extend the interval to "
        "every 12 hours with a maximum of 200 mg per day; avoid sustained-release forms. Hepatic "
        "impairment: 50 mg every 12 hours in cirrhosis; avoid in severe disease.",
  store="Store below 30 degrees Celsius in a dry place, protected from light. Being a Schedule H1 "
        "drug it must be kept securely, records of supply retained by the pharmacy, and it must "
        "never be shared with anyone else.",
  od="Overdose causes pinpoint pupils, respiratory depression, coma, seizures and cardiovascular "
     "collapse. Naloxone reverses the opioid component of respiratory depression but may not "
     "reverse seizures and can itself increase seizure risk; benzodiazepines are used for "
     "seizures. Haemodialysis removes little drug. Any suspected overdose is an emergency "
     "requiring immediate hospital care.",
  monitor="Pain relief and function, sedation and respiratory rate (especially at initiation and "
          "after dose increases), bowel habit, signs of dependence or escalating use, serum "
          "sodium with prolonged use, and a careful review of every other serotonergic drug the "
          "patient takes.",
  counsel=["Do not drive or operate machinery until you know how it affects you",
           "Never drink alcohol or take sleeping tablets with it",
           "Tell your doctor about any antidepressant, migraine medicine or linezolid you take",
           "Do not increase the dose on your own, and do not stop suddenly after long use",
           "Expect constipation; drink fluids and ask about a laxative",
           "Keep it locked away: a single tablet can be dangerous to a child",
           "Seek urgent help for agitation, fever, shivering, twitching or confusion, which can signal serotonin syndrome"],
  price="Around Rs 30 to 90 for a strip of 10 (50 mg).",
  pregnancy_category="US FDA former category C")

D("morphine", "Morphine",
  cls="Strong opioid analgesic (mu receptor agonist)",
  atc="N02AA01", rx=True, sched="Narcotic Drugs and Psychotropic Substances Act (India); strictly controlled",
  controlled=True,
  alias=["morphine sulphate", "mst", "oramorph"],
  brands_in=["Morcontin", "Morphine Sulphate IP", "Rilimorph"],
  brands_gl=["MST Continus", "Oramorph", "Kadian", "Avinza"],
  treats=["Severe cancer pain", "Severe acute pain", "Post-operative pain",
          "Myocardial infarction pain", "Acute pulmonary oedema", "Breathlessness in palliative care",
          "Pain in terminal illness"],
  uses="Morphine is the reference strong opioid for severe pain, above all in cancer and "
       "palliative care, where oral sustained-release morphine is a mainstay of the WHO pain "
       "ladder. It is used for severe acute pain, post-operative pain and the pain of myocardial "
       "infarction, and in palliative care it also relieves intractable breathlessness and "
       "reduces the distress of acute pulmonary oedema.",
  moa="Agonist at mu opioid receptors in the brain, spinal cord and gut. Central mu activation "
      "reduces the perception of pain and the emotional reaction to it, and at the dorsal horn it "
      "reduces transmission of nociceptive signals. The same receptor action in the brainstem "
      "depresses the respiratory centre's response to carbon dioxide, which is the mechanism of "
      "fatal overdose, and in the gut it slows transit and causes constipation.",
  adult="Opioid-naive adults, oral immediate release: 5 to 10 mg every 4 hours, titrated to "
        "effect. Sustained release: the total 24-hour requirement divided into two doses every 12 "
        "hours, with immediate-release morphine available for breakthrough pain at about one "
        "sixth of the daily dose. Subcutaneous or intramuscular: 5 to 10 mg every 4 hours. "
        "Intravenous: 2 to 5 mg slowly, titrated. In cancer pain there is no fixed ceiling dose; "
        "the correct dose is the one that controls pain with tolerable side effects, reached by "
        "careful titration.",
  ped="Specialist use only, dosed by weight: oral 0.2 to 0.5 mg/kg every 4 hours; intravenous "
      "0.05 to 0.1 mg/kg. Neonates and infants are far more sensitive to respiratory depression "
      "and need much lower doses with continuous monitoring.",
  maxd="No absolute ceiling in opioid-tolerant cancer pain; the dose is titrated against pain and "
       "side effects. In opioid-naive patients, escalate only under supervision.",
  forms=["Tablet immediate release 10 mg", "Sustained-release tablet 10 mg / 30 mg / 60 mg / 100 mg",
         "Oral solution 10 mg/5 mL", "Injection 10 mg/mL and 15 mg/mL", "Suppository"],
  se_common=["Constipation, which is near universal and does not improve with time",
             "Nausea and vomiting, usually settling in a few days", "Drowsiness and sedation",
             "Dry mouth", "Itching", "Urinary retention", "Sweating", "Miosis (small pupils)"],
  se_serious=["Respiratory depression, the dose-limiting and potentially fatal effect",
              "Profound sedation and coma",
              "Hypotension", "Dependence, tolerance and withdrawal on abrupt cessation",
              "Opioid-induced neurotoxicity: myoclonus, hyperalgesia, delirium, usually with accumulation in renal failure",
              "Neonatal opioid withdrawal syndrome after use in pregnancy",
              "Adrenal insufficiency and hypogonadism with long-term use"],
  contra=["Acute respiratory depression", "Acute or severe bronchial asthma in an unmonitored setting",
          "Paralytic ileus or suspected bowel obstruction",
          "Severe hepatic impairment", "Head injury with raised intracranial pressure (relative)",
          "Concurrent or recent MAO inhibitor use",
          "Known hypersensitivity"],
  warn="Respiratory depression is the hazard that defines morphine, and it is greatly increased "
       "by combining it with benzodiazepines, alcohol, gabapentinoids or any other sedative. "
       "Accumulation of the active metabolite morphine-6-glucuronide in renal impairment causes "
       "delayed, prolonged toxicity, so the dose must be reduced and the interval lengthened in "
       "kidney disease. Constipation must be anticipated and treated prophylactically with a "
       "laxative from the first dose. Morphine is a narcotic under India's NDPS Act, and supply, "
       "storage and records are tightly regulated; in palliative care, however, the fear of "
       "addiction should not prevent adequate pain relief in a patient with a serious illness. "
       "Tolerance to analgesia develops, but so does tolerance to respiratory depression, which "
       "is why high doses are safe in opioid-tolerant patients but dangerous in anyone opioid-naive.",
  boxed="Risk of addiction, abuse and misuse, which can lead to overdose and death; "
        "life-threatening respiratory depression; accidental ingestion, especially by children, "
        "which can be fatal; neonatal opioid withdrawal syndrome; profound sedation, respiratory "
        "depression, coma and death with concomitant use of benzodiazepines or other CNS "
        "depressants.",
  inter=[("Benzodiazepines and Z-drugs", "Profound sedation, respiratory depression, coma and death; combine only when unavoidable, at reduced doses", "major"),
         ("Alcohol", "Additive CNS and respiratory depression", "major"),
         ("Gabapentin and pregabalin", "Increased risk of respiratory depression and of opioid-related death", "major"),
         ("MAO inhibitors", "Risk of severe hypertension, hyperpyrexia and coma", "contraindicated"),
         ("Other opioids", "Additive respiratory depression; mixed agonist-antagonists such as pentazocine can precipitate withdrawal", "major"),
         ("Antipsychotics and antihistamines", "Additive sedation and hypotension", "moderate"),
         ("Rifampicin", "Reduces morphine levels and effect", "moderate"),
         ("Metoclopramide", "Morphine antagonises its prokinetic effect", "minor")],
  food="Can be taken with or without food. Sustained-release tablets must be swallowed whole: "
       "crushing or chewing them releases the entire dose at once and can be fatal. Alcohol must "
       "be avoided absolutely.",
  preg="Use only if clearly needed. Prolonged use in pregnancy causes neonatal opioid withdrawal "
       "syndrome, which needs to be anticipated and managed at delivery. Use during labour can "
       "depress neonatal respiration.",
  lact="Small amounts pass into milk. Short-term use at low doses is generally acceptable with "
       "observation of the infant for drowsiness and poor feeding; avoid repeated high doses.",
  organ="Renal impairment: reduce the dose and extend the interval, because the active metabolite "
        "accumulates and causes prolonged sedation and respiratory depression; many clinicians "
        "switch to fentanyl or buprenorphine in advanced renal failure. Hepatic impairment: "
        "reduce dose; avoid in severe disease.",
  store="Store below 25 degrees Celsius, protected from light, in a locked cupboard as required "
        "for a narcotic drug. Return unused supplies to the pharmacy. Never share or keep leftover "
        "opioids at home where a child or another adult could take them.",
  od="Overdose produces the classic triad of pinpoint pupils, depressed respiration and coma, "
     "often with hypotension, cold clammy skin and bradycardia. It is immediately "
     "life-threatening. Call emergency services, support the airway and breathing, and give "
     "naloxone, repeated as needed because its duration of action is shorter than morphine's, "
     "particularly with sustained-release preparations which require prolonged observation or an "
     "infusion.",
  monitor="Pain score and function, respiratory rate and sedation score (especially in the first "
          "24 to 72 hours and after every dose increase), bowel habit, renal function, and signs "
          "of neurotoxicity such as myoclonus or delirium. Review the total daily dose and the "
          "need for continued treatment regularly.",
  counsel=["Take a laxative from the day you start; constipation is expected, not optional",
           "Nausea and drowsiness usually settle within a few days",
           "Swallow slow-release tablets whole; never crush, break or chew them",
           "Do not drink alcohol or take sleeping tablets, and tell your doctor about every other medicine",
           "Do not drive while the dose is being adjusted or while you feel drowsy",
           "Keep it locked away from children and never give it to anyone else",
           "Do not stop suddenly after weeks of use; the dose needs to be reduced gradually"],
  price="Around Rs 40 to 160 per strip depending on strength; availability is restricted to "
        "licensed outlets.",
  pregnancy_category="US FDA former category C")

D("codeine", "Codeine phosphate",
  cls="Weak opioid analgesic and antitussive (prodrug of morphine)",
  atc="R05DA04", rx=True, sched="Schedule H1 / NDPS-regulated in combination syrups (India)",
  controlled=True,
  alias=["codeine", "co-codamol", "codeine linctus"],
  brands_in=["Codistar (with chlorpheniramine)", "Corex (restricted)", "Ascoril C", "Codeine Phosphate IP"],
  brands_gl=["Co-codamol", "Tylenol with Codeine", "Panadeine"],
  treats=["Mild to moderate pain", "Dry irritating cough (adults)", "Diarrhoea (unlicensed use)",
          "Pain not relieved by paracetamol alone"],
  uses="Codeine relieves mild to moderate pain, usually combined with paracetamol as co-codamol, "
       "and suppresses a dry irritating cough in adults. In India, codeine-containing cough "
       "syrups are tightly regulated because of widespread misuse. It is also sometimes used to "
       "control chronic diarrhoea.",
  moa="Codeine itself has very little affinity for opioid receptors. About 5 to 10 percent is "
      "converted by CYP2D6 to morphine, which provides essentially all of the analgesic effect. "
      "This genetic dependence is clinically critical: roughly 7 to 10 percent of people of "
      "European descent are poor metabolisers who get almost no pain relief, while ultra-rapid "
      "metabolisers convert far more and can develop morphine toxicity from ordinary doses. The "
      "antitussive effect is a direct central action on the cough centre in the medulla.",
  adult="Pain: 30 to 60 mg every 4 to 6 hours, maximum 240 mg per day, usually as a combination "
        "with paracetamol. Cough: 15 to 30 mg three or four times daily, for no more than a few "
        "days. Use for the shortest time possible, ideally no more than 3 days for acute pain.",
  ped="Contraindicated under 12 years for any indication, and contraindicated as a cough "
      "suppressant under 18. Contraindicated in anyone under 18 after tonsillectomy or "
      "adenoidectomy for obstructive sleep apnoea. These restrictions follow deaths from "
      "respiratory depression in children who were ultra-rapid CYP2D6 metabolisers.",
  maxd="240 mg per day in adults.",
  forms=["Tablet 15 mg / 30 mg / 60 mg", "Combination with paracetamol (co-codamol 8/500, 30/500)",
         "Linctus 15 mg/5 mL", "Combination cough syrups"],
  se_common=["Constipation, which is prominent", "Nausea", "Drowsiness", "Dizziness", "Dry mouth",
             "Headache"],
  se_serious=["Respiratory depression, especially in ultra-rapid metabolisers, children and with other sedatives",
              "Dependence and a recognised pattern of misuse of codeine-containing syrups",
              "Medication-overuse headache with regular use for headache",
              "Severe constipation and paralytic ileus", "Adrenal insufficiency with prolonged use"],
  contra=["Children under 12 years", "Anyone under 18 for cough, or after tonsillectomy or adenoidectomy",
          "Known or suspected CYP2D6 ultra-rapid metaboliser status",
          "Breastfeeding", "Acute respiratory depression", "Paralytic ileus",
          "Acute alcohol intoxication", "Head injury with raised intracranial pressure",
          "Concurrent MAO inhibitor use"],
  warn="Codeine's effect is genetically unpredictable, which makes it a poor choice when reliable "
       "analgesia matters. It must not be given to children under 12, nor used for cough under 18. "
       "It is contraindicated in breastfeeding, after infant deaths caused by morphine "
       "accumulating in the milk of ultra-rapid metaboliser mothers. Codeine-containing cough "
       "syrups are a well-documented drug of misuse in India and their sale is restricted; "
       "prolonged or escalating use should be treated as a warning sign. Regular use for headache "
       "causes medication-overuse headache, and constipation should be anticipated from the first "
       "dose.",
  boxed="Death related to ultra-rapid metabolism of codeine to morphine; addiction, abuse and "
        "misuse; life-threatening respiratory depression; accidental ingestion; neonatal opioid "
        "withdrawal syndrome; risks from concomitant use with benzodiazepines or other CNS "
        "depressants. Contraindicated in children for cough and cold and after tonsillectomy or "
        "adenoidectomy.",
  inter=[("Benzodiazepines, alcohol, other CNS depressants", "Profound sedation and respiratory depression", "major"),
         ("CYP2D6 inhibitors such as fluoxetine, paroxetine, quinidine, bupropion", "Block conversion to morphine, so codeine does not relieve pain", "moderate"),
         ("MAO inhibitors", "Risk of severe reactions; avoid within 14 days", "contraindicated"),
         ("Other opioids", "Additive respiratory depression", "major"),
         ("Antimuscarinics and loperamide", "Additive constipation and risk of ileus", "moderate"),
         ("Metoclopramide and domperidone", "Codeine antagonises their prokinetic effect", "minor")],
  food="Can be taken with or without food; food reduces nausea. Avoid alcohol completely.",
  preg="Avoid, particularly near term. Prolonged use causes neonatal opioid withdrawal syndrome "
       "and use in labour can depress neonatal breathing.",
  lact="Contraindicated. Morphine formed from codeine concentrates in breast milk and has caused "
       "fatal respiratory depression in breastfed infants of ultra-rapid metaboliser mothers.",
  organ="Reduce dose in renal impairment, where the active metabolites accumulate, and in hepatic "
        "impairment, where conversion and clearance are both altered. Avoid in severe disease.",
  store="Store below 25 degrees Celsius, protected from light, in a secure place. Codeine syrups "
        "are restricted products that must be kept away from children and never shared.",
  od="Overdose causes drowsiness, pinpoint pupils, respiratory depression, hypotension and coma, "
     "and in combination products also paracetamol-induced liver injury, which must be assessed "
     "separately. Naloxone reverses the opioid effect and should be given with airway support. "
     "Any overdose is an emergency.",
  monitor="Pain or cough response, sedation and respiratory rate, bowel habit, duration of use "
          "and any escalation of dose. In combination products, count the total daily paracetamol.",
  counsel=["Take a laxative alongside it and drink plenty of fluids",
           "Do not drive until you know how it affects you; never combine it with alcohol",
           "If your combination tablet contains paracetamol, do not take any other paracetamol product",
           "Never give it to a child under 12, or for cough to anyone under 18",
           "Do not use it while breastfeeding",
           "Use it for a few days only; tell your doctor if you feel you need it for longer"],
  price="Around Rs 20 to 60 per strip of 10 for combination tablets; syrups are restricted.",
  pregnancy_category="US FDA former category C")
