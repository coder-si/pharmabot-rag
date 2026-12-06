"""Batch 02 - Antibacterials."""
from _schema import D

D("amoxicillin", "Amoxicillin",
  cls="Aminopenicillin (beta-lactam antibiotic)",
  atc="J01CA04", rx=True, sched="Schedule H",
  alias=["amox", "mox", "novamox"],
  brands_in=["Mox", "Novamox", "Amoxil", "Wymox"],
  brands_gl=["Amoxil", "Trimox"],
  treats=["Throat infection (streptococcal pharyngitis)", "Ear infection (otitis media)",
          "Sinusitis", "Pneumonia (community-acquired)", "Bronchitis", "Urinary tract infection",
          "Dental abscess", "Helicobacter pylori eradication", "Skin and soft tissue infection",
          "Endocarditis prophylaxis", "Typhoid (as an option)"],
  uses="Amoxicillin is a first-line antibiotic for common bacterial infections of the ear, nose, "
       "throat, chest, urinary tract and skin, and for dental infections. It is part of standard "
       "triple therapy for Helicobacter pylori in peptic ulcer disease, and is used as a single "
       "dose before dental procedures in patients at risk of endocarditis. It works only against "
       "bacteria and has no effect on viral illnesses such as colds or flu.",
  moa="Amoxicillin binds penicillin-binding proteins in the bacterial cell wall and inhibits the "
      "final transpeptidation step of peptidoglycan cross-linking. The weakened cell wall ruptures "
      "under osmotic pressure, so the effect is bactericidal. It is destroyed by bacterial "
      "beta-lactamase enzymes, which is why resistant organisms require the addition of "
      "clavulanic acid.",
  adult="250 to 500 mg every 8 hours, or 500 to 875 mg every 12 hours, depending on the infection "
        "and its severity. Severe infection: up to 1 g every 8 hours. Helicobacter pylori: 1 g "
        "twice daily for 14 days with a proton pump inhibitor and clarithromycin. Endocarditis "
        "prophylaxis: 2 g as a single dose one hour before the procedure. Complete the full "
        "course even once you feel better.",
  ped="20 to 45 mg/kg/day in 2 or 3 divided doses for most infections; 80 to 90 mg/kg/day in two "
      "divided doses for acute otitis media or where resistant pneumococcus is a concern, up to "
      "the adult maximum. Confirm the dose and the syrup strength with a pharmacist or doctor "
      "before giving it to a child.",
  maxd="Up to 3 g per day in adults for severe infection; 4 g per day in specialist use.",
  forms=["Capsule 250 mg / 500 mg", "Tablet 500 mg / 875 mg", "Dispersible tablet 125 mg / 250 mg",
         "Dry syrup 125 mg/5 mL / 250 mg/5 mL", "Injection 250 mg / 500 mg / 1 g", "Drops 100 mg/mL"],
  se_common=["Diarrhoea", "Nausea", "Rash", "Vomiting", "Oral or vaginal candidiasis (thrush)",
             "Altered taste"],
  se_serious=["Anaphylaxis and other immediate hypersensitivity reactions",
              "Clostridioides difficile associated diarrhoea and colitis",
              "Severe skin reactions: Stevens-Johnson syndrome, toxic epidermal necrolysis, DRESS, acute generalised exanthematous pustulosis",
              "Cholestatic jaundice and hepatitis",
              "Interstitial nephritis", "Haemolytic anaemia", "Seizures at very high doses in renal failure"],
  contra=["Known penicillin hypersensitivity, which includes all penicillins",
          "Previous severe hypersensitivity to any beta-lactam, including cephalosporins or carbapenems",
          "History of amoxicillin-associated cholestatic jaundice"],
  warn="A true penicillin allergy must be identified before prescribing, because anaphylaxis can "
       "be fatal. Ask specifically about previous reactions and distinguish a genuine allergy "
       "from simple diarrhoea or nausea, which many patients mislabel as allergy. Amoxicillin "
       "given during glandular fever (infectious mononucleosis) very commonly produces a "
       "widespread rash that is not a true allergy, so a throat infection in a young adult is "
       "worth confirming first. Antibiotic courses must be completed to limit resistance, and "
       "amoxicillin is one of the most commonly misused antibiotics in India for viral colds and "
       "fevers, where it does nothing but drive resistance and cause side effects.",
  inter=[("Methotrexate", "Reduced renal clearance of methotrexate with increased toxicity", "major"),
         ("Warfarin", "Occasional INR elevation through altered gut flora; monitor INR", "moderate"),
         ("Allopurinol", "Increased frequency of rash", "moderate"),
         ("Oral contraceptives", "Theoretical reduction in efficacy through altered gut flora; additional precautions are generally advised for the course and 7 days after", "moderate"),
         ("Probenecid", "Reduces renal excretion and raises amoxicillin levels (sometimes used deliberately)", "moderate"),
         ("Live typhoid vaccine", "Antibiotics inactivate the oral live vaccine", "moderate")],
  food="Can be taken with or without food; taking it with food reduces nausea without reducing "
       "absorption. Space it apart from a probiotic if one is being taken.",
  preg="Considered safe in pregnancy and is one of the preferred antibiotics for urinary and "
       "respiratory infections in pregnant women. Extensive human data are reassuring.",
  lact="Compatible with breastfeeding. Small amounts pass into milk and may rarely cause loose "
       "stools or thrush in the infant.",
  organ="Renal impairment: reduce frequency if creatinine clearance is below 30 mL/min (every 12 "
        "hours), and every 24 hours below 10 mL/min. Dose after haemodialysis. No adjustment "
        "needed for hepatic impairment, but monitor liver function with prolonged use.",
  store="Capsules and tablets below 25 degrees Celsius in a dry place. Reconstituted dry syrup "
        "must be refrigerated and discarded after 7 days (check the label); shake well before "
        "each dose.",
  od="Overdose usually causes only gastrointestinal upset. Very large doses in renal impairment "
     "can cause crystalluria, renal injury and seizures. Treatment is supportive with good "
     "hydration; amoxicillin is removed by haemodialysis.",
  monitor="Clinical response within 48 to 72 hours. With prolonged courses check full blood count, "
          "renal and liver function. Watch for diarrhoea that becomes severe or bloody, which "
          "needs assessment for C. difficile.",
  counsel=["Finish the whole course even if you feel better after two days",
           "Tell your doctor at once about a rash, facial swelling or difficulty breathing",
           "Mild diarrhoea is common; severe or bloody diarrhoea needs medical attention",
           "It does not work for colds, flu or most sore throats caused by viruses",
           "Refrigerate the syrup after mixing and shake it before every dose",
           "Use extra contraceptive precautions if you are on the pill"],
  price="Around Rs 30 to 80 for a strip of 10 (500 mg); dry syrup about Rs 40 to 90.",
  pregnancy_category="US FDA former category B")

D("amoxicillin_clavulanate", "Amoxicillin + Clavulanic acid (Co-amoxiclav)",
  cls="Aminopenicillin with a beta-lactamase inhibitor",
  atc="J01CR02", rx=True, sched="Schedule H",
  alias=["co-amoxiclav", "augmentin", "clavam", "amoxyclav"],
  brands_in=["Augmentin", "Clavam", "Moxikind-CV", "Advent", "Megaclav"],
  brands_gl=["Augmentin", "Clavulin"],
  treats=["Sinusitis", "Acute otitis media", "Pneumonia", "Exacerbation of COPD or bronchitis",
          "Urinary tract infection", "Skin and soft tissue infection", "Animal and human bite wounds",
          "Dental abscess", "Intra-abdominal infection", "Diabetic foot infection"],
  uses="Co-amoxiclav extends amoxicillin's reach to bacteria that produce beta-lactamase, making "
       "it a workhorse for sinusitis, ear infection, chest infection, skin and bite-wound "
       "infections, urinary infections and dental abscesses that have not responded to simpler "
       "antibiotics. It is the drug of choice for animal and human bite wounds because it covers "
       "the mixed oral flora involved.",
  moa="Amoxicillin inhibits bacterial cell wall synthesis by binding penicillin-binding proteins. "
      "Clavulanic acid has almost no antibacterial activity of its own but irreversibly binds and "
      "inactivates bacterial beta-lactamase enzymes, protecting amoxicillin from degradation and "
      "restoring its activity against resistant staphylococci, Haemophilus, Moraxella, E. coli "
      "and anaerobes such as Bacteroides.",
  adult="625 mg (500/125) every 8 hours, or 1 g (875/125) every 12 hours. Severe infection: "
        "1.2 g intravenously every 8 hours. Typical course 5 to 7 days, longer for bone or "
        "dental infection. The clavulanic acid component is what limits the dose, so never "
        "double a tablet to increase the amoxicillin.",
  ped="25 to 45 mg/kg/day of the amoxicillin component in two divided doses; 80 to 90 mg/kg/day "
      "for acute otitis media using a high-ratio formulation. Use the paediatric formulation "
      "rather than splitting adult tablets, because the amoxicillin to clavulanate ratio differs. "
      "Confirm the dose with a pharmacist or doctor before giving it to a child.",
  maxd="Clavulanic acid should not exceed 375 mg per day orally in adults.",
  forms=["Tablet 375 mg (250/125)", "Tablet 625 mg (500/125)", "Tablet 1 g (875/125)",
         "Dry syrup 228.5 mg/5 mL / 457 mg/5 mL", "Injection 1.2 g / 600 mg", "Dispersible tablet"],
  se_common=["Diarrhoea, which is markedly more common than with amoxicillin alone",
             "Nausea and vomiting", "Abdominal pain", "Rash", "Candidiasis", "Headache"],
  se_serious=["Cholestatic hepatitis and jaundice, attributed to the clavulanate component and more common in men over 65 and with courses longer than 2 weeks",
              "Anaphylaxis", "Clostridioides difficile colitis",
              "Severe skin reactions including Stevens-Johnson syndrome and DRESS",
              "Interstitial nephritis", "Prolonged prothrombin time"],
  contra=["Penicillin hypersensitivity", "Previous jaundice or hepatic dysfunction caused by co-amoxiclav",
          "Severe hepatic impairment", "History of severe beta-lactam hypersensitivity"],
  warn="Diarrhoea is the usual reason patients stop this antibiotic and it is dose-related; "
       "taking it with food helps. The distinctive serious risk is cholestatic liver injury from "
       "the clavulanate, which typically appears during or shortly after treatment with itching, "
       "dark urine and jaundice and is more likely in older men and with longer courses, so "
       "courses should be kept short. In India co-amoxiclav is heavily over-prescribed for viral "
       "fevers and colds; using a broad-spectrum antibiotic when a narrow one or none at all is "
       "indicated accelerates resistance.",
  inter=[("Methotrexate", "Reduced clearance with increased toxicity", "major"),
         ("Warfarin", "INR may rise; monitor", "moderate"),
         ("Allopurinol", "Increased rash frequency", "moderate"),
         ("Oral contraceptives", "Possible reduced efficacy; use additional precautions", "moderate"),
         ("Probenecid", "Raises amoxicillin levels; not recommended with this combination", "moderate"),
         ("Mycophenolate", "Reduced mycophenolate exposure", "moderate")],
  food="Take with food or at the start of a meal: this reduces diarrhoea and nausea and improves "
       "clavulanic acid absorption.",
  preg="Considered acceptable in pregnancy when a broader-spectrum penicillin is needed. Some "
       "guidelines prefer to avoid it in preterm rupture of membranes because of an association "
       "with neonatal necrotising enterocolitis.",
  lact="Compatible with breastfeeding; monitor the infant for diarrhoea or thrush.",
  organ="Renal impairment: reduce to every 12 hours if creatinine clearance is 10 to 30 mL/min "
        "and every 24 hours below 10 mL/min; the 1 g (875/125) tablet should not be used below "
        "30 mL/min. Avoid in severe hepatic impairment and monitor liver function.",
  store="Below 25 degrees Celsius in a dry place; the clavulanate component is moisture-sensitive "
        "so keep tablets in the blister until use. Refrigerate reconstituted syrup and discard "
        "after 7 days.",
  od="Overdose causes gastrointestinal upset and fluid and electrolyte disturbance; crystalluria "
     "and renal injury can occur. Treatment is supportive with hydration; removed by "
     "haemodialysis.",
  monitor="Clinical response, liver function in older patients or courses over 10 to 14 days, "
          "renal function, and full blood count with prolonged use.",
  counsel=["Take it with food to reduce diarrhoea",
           "Finish the course; do not save leftover tablets for next time",
           "Stop and seek advice if you develop yellow eyes, dark urine, itching or pale stools",
           "Severe or bloody diarrhoea needs medical attention",
           "It will not help a cold, flu or a viral sore throat"],
  price="Around Rs 90 to 220 for a strip of 10 (625 mg).",
  pregnancy_category="US FDA former category B")

D("azithromycin", "Azithromycin",
  cls="Macrolide (azalide) antibiotic",
  atc="J01FA10", rx=True, sched="Schedule H",
  alias=["azithral", "azee", "zithromax", "azi"],
  brands_in=["Azithral", "Azee", "Aziwok", "Zithrox", "Azicip"],
  brands_gl=["Zithromax", "Z-Pak"],
  treats=["Community-acquired pneumonia", "Atypical pneumonia (Mycoplasma, Chlamydia, Legionella)",
          "Pharyngitis and tonsillitis", "Sinusitis", "Acute otitis media",
          "Chlamydia and some sexually transmitted infections", "Typhoid fever",
          "Traveller's diarrhoea", "Skin and soft tissue infection", "Trachoma",
          "Whooping cough (pertussis)", "Mycobacterium avium complex prophylaxis"],
  uses="Azithromycin is a convenient short-course antibiotic for respiratory infections, "
       "particularly atypical pneumonia, and for chlamydia, where a single 1 g dose is curative. "
       "In India it is widely used for enteric fever (typhoid) and for traveller's diarrhoea. Its "
       "long tissue half-life allows 3 to 5 day courses that keep working for days after the last "
       "tablet, which greatly improves adherence.",
  moa="Binds the 50S ribosomal subunit and blocks translocation during protein synthesis, which "
      "is bacteriostatic at usual concentrations and bactericidal at high concentrations against "
      "some organisms. It concentrates intracellularly and in tissues at many times the plasma "
      "concentration and is carried to the infection site inside phagocytes, which explains both "
      "its effectiveness against intracellular pathogens and its very long elimination half-life "
      "of 60 to 70 hours.",
  adult="Respiratory and skin infection: 500 mg once daily for 3 days, or 500 mg on day 1 then "
        "250 mg daily on days 2 to 5. Chlamydia or non-gonococcal urethritis: 1 g as a single "
        "dose. Typhoid: 500 mg to 1 g once daily for 7 days. Take once daily at the same time.",
  ped="10 mg/kg once daily for 3 days, or 10 mg/kg on day 1 then 5 mg/kg daily for 4 days. Acute "
      "otitis media: 30 mg/kg as a single dose or 10 mg/kg daily for 3 days. Confirm the dose "
      "with a pharmacist or doctor before giving it to a child.",
  maxd="500 mg per day for routine use; 1 g single dose or 1 g daily in typhoid under medical "
       "supervision.",
  forms=["Tablet 250 mg / 500 mg", "Dry syrup 100 mg/5 mL / 200 mg/5 mL", "Injection 500 mg",
         "Eye drops 1 percent", "Capsule"],
  se_common=["Diarrhoea", "Nausea", "Abdominal pain", "Vomiting", "Headache", "Altered taste"],
  se_serious=["QT interval prolongation and torsades de pointes",
              "Cholestatic hepatitis and, rarely, hepatic failure",
              "Clostridioides difficile colitis",
              "Severe hypersensitivity: angioedema, DRESS, Stevens-Johnson syndrome",
              "Infantile hypertrophic pyloric stenosis when given to neonates",
              "Reversible hearing loss with prolonged high-dose use",
              "Myasthenia gravis exacerbation"],
  contra=["Known hypersensitivity to azithromycin or any macrolide",
          "Previous cholestatic jaundice associated with azithromycin",
          "Severe hepatic impairment"],
  warn="The important safety issue is cardiac: azithromycin prolongs the QT interval and can "
       "trigger torsades de pointes, a risk that matters most in patients with existing QT "
       "prolongation, low potassium or magnesium, bradycardia, heart failure, or who take other "
       "QT-prolonging drugs such as ondansetron, fluoroquinolones, antipsychotics or "
       "hydroxychloroquine. Azithromycin was very heavily used in India for viral fevers and "
       "during the COVID-19 pandemic, and macrolide resistance has risen sharply as a result; it "
       "should be reserved for infections where it is genuinely indicated. The long half-life "
       "means side effects and interactions persist for several days after the last dose.",
  inter=[("Other QT-prolonging drugs: ondansetron, fluoroquinolones, antipsychotics, hydroxychloroquine, domperidone", "Additive QT prolongation and risk of torsades de pointes", "major"),
         ("Warfarin", "INR may rise; monitor closely", "moderate"),
         ("Digoxin", "Raised digoxin levels through altered gut flora and P-glycoprotein inhibition", "moderate"),
         ("Ciclosporin and tacrolimus", "Raised levels; monitor", "moderate"),
         ("Antacids containing aluminium or magnesium", "Reduce peak azithromycin levels; separate by 2 hours", "minor"),
         ("Statins", "Small increase in myopathy risk (much less than with clarithromycin)", "minor"),
         ("Colchicine", "Raised colchicine levels", "moderate")],
  food="Tablets can be taken with or without food; food reduces nausea. The suspension is best "
       "taken on an empty stomach, an hour before or two hours after food. Separate from antacids "
       "by two hours.",
  preg="Considered one of the safer antibiotics in pregnancy and is used for chlamydia and for "
       "respiratory infection in pregnant women.",
  lact="Compatible with breastfeeding; small amounts pass into milk and may cause loose stools in "
       "the infant.",
  organ="No dose adjustment in mild to moderate renal impairment; use with caution if creatinine "
        "clearance is below 10 mL/min. Avoid in severe hepatic impairment.",
  store="Store tablets below 30 degrees Celsius in a dry place. Reconstituted suspension should be "
        "used within the period stated on the label (usually 5 to 10 days) and shaken before each "
        "dose.",
  od="Overdose causes nausea, vomiting, diarrhoea and reversible hearing loss. Treatment is "
     "supportive; dialysis does not help.",
  monitor="Clinical response, ECG in patients at cardiac risk, liver function with prolonged use, "
          "and electrolytes (potassium and magnesium) if other QT-prolonging drugs are involved.",
  counsel=["Take it once a day at the same time and finish the short course",
           "It keeps working for several days after the last tablet, so do not expect to take it longer",
           "Separate it from antacids by about two hours",
           "Tell your doctor if you have a heart rhythm problem or take other heart or psychiatric medicines",
           "Report palpitations, fainting or yellowing of the eyes",
           "It does not treat colds, flu or dengue"],
  price="Around Rs 60 to 130 for a strip of 3 (500 mg).",
  pregnancy_category="US FDA former category B")

D("cefixime", "Cefixime",
  cls="Third-generation oral cephalosporin",
  atc="J01DD08", rx=True, sched="Schedule H",
  alias=["taxim-o", "zifi", "cefi"],
  brands_in=["Taxim-O", "Zifi", "Mahacef", "Cefolac", "Omnatax-O"],
  brands_gl=["Suprax"],
  treats=["Urinary tract infection", "Typhoid fever", "Otitis media", "Pharyngitis and tonsillitis",
          "Bronchitis", "Uncomplicated gonorrhoea (where still sensitive)", "Shigellosis"],
  uses="Cefixime is an oral third-generation cephalosporin used for urinary tract infections, "
       "typhoid fever, ear and throat infections and bronchitis. In India it is one of the most "
       "frequently prescribed oral antibiotics, often in a fixed-dose combination with "
       "azithromycin or ofloxacin, combinations that are not supported by good evidence and are "
       "discouraged by rational-prescribing guidance.",
  moa="Binds penicillin-binding proteins and inhibits peptidoglycan cross-linking in the "
      "bacterial cell wall, producing bactericidal killing. Its third-generation structure gives "
      "good stability against many beta-lactamases and strong activity against Gram-negative "
      "organisms, at the cost of weaker activity against staphylococci than first-generation "
      "cephalosporins.",
  adult="200 mg twice daily, or 400 mg once daily. Typhoid: 200 mg twice daily for 7 to 14 days. "
        "Uncomplicated gonorrhoea: 400 mg as a single dose, although rising resistance means "
        "injectable ceftriaxone is now preferred. Usual course 5 to 7 days.",
  ped="8 mg/kg/day as a single dose or in two divided doses. Typhoid in children: 15 to "
      "20 mg/kg/day in two divided doses. Confirm the dose with a pharmacist or doctor before "
      "giving it to a child.",
  maxd="400 mg per day.",
  forms=["Tablet 100 mg / 200 mg / 400 mg", "Dispersible tablet 50 mg / 100 mg",
         "Dry syrup 50 mg/5 mL / 100 mg/5 mL", "Capsule"],
  se_common=["Diarrhoea, which is the commonest complaint", "Nausea", "Abdominal pain",
             "Flatulence", "Rash", "Headache"],
  se_serious=["Clostridioides difficile colitis",
              "Anaphylaxis and severe hypersensitivity",
              "Stevens-Johnson syndrome and toxic epidermal necrolysis",
              "Cholestatic jaundice", "Acute kidney injury and interstitial nephritis",
              "Haemolytic anaemia", "Seizures in renal impairment"],
  contra=["Known cephalosporin hypersensitivity",
          "History of severe immediate hypersensitivity (anaphylaxis) to any penicillin"],
  warn="Anyone with a history of anaphylaxis to penicillin should not receive a cephalosporin "
       "without specialist advice, although the cross-reactivity rate with third-generation "
       "cephalosporins is low. Diarrhoea is common and persistent or bloody diarrhoea needs "
       "assessment for C. difficile. The wider issue in India is appropriateness: cefixime is "
       "routinely used for undifferentiated fever and viral illness, and the many fixed-dose "
       "combinations with azithromycin or ofloxacin lack evidence, add toxicity and drive "
       "resistance. Rising cefixime resistance in Salmonella typhi and in gonorrhoea is directly "
       "linked to this overuse.",
  inter=[("Warfarin", "INR may rise; monitor", "moderate"),
         ("Loop diuretics and aminoglycosides", "Additive nephrotoxicity", "moderate"),
         ("Antacids and H2 blockers", "May slightly reduce absorption", "minor"),
         ("Probenecid", "Raises cefixime levels", "moderate"),
         ("Live typhoid vaccine", "Inactivated by antibiotics", "moderate")],
  food="Can be taken with or without food; food may slightly delay absorption but improves "
       "tolerability.",
  preg="Considered acceptable in pregnancy; cephalosporins are among the preferred antibiotic "
       "classes for urinary and respiratory infection in pregnant women.",
  lact="Compatible with breastfeeding; minimal amounts enter milk.",
  organ="Renal impairment: reduce dose if creatinine clearance is below 60 mL/min; give 75 "
        "percent of the dose at 21 to 60 mL/min and 50 percent below 20 mL/min. No adjustment for "
        "hepatic impairment.",
  store="Below 25 to 30 degrees Celsius in a dry place. Reconstituted syrup is stable at room "
        "temperature for the period stated on the label (usually 14 days); shake before use.",
  od="Overdose causes gastrointestinal upset and, rarely, neurological effects including seizures "
     "in renal impairment. Treatment is supportive; haemodialysis removes some drug.",
  monitor="Clinical response within 48 to 72 hours, renal function in at-risk patients, and "
          "assessment of any severe diarrhoea.",
  counsel=["Finish the prescribed course",
           "Diarrhoea is common; report it if it is severe, watery or bloody",
           "Tell your doctor about any previous penicillin or antibiotic allergy",
           "It will not help a viral fever, cold or flu",
           "Shake the syrup well before measuring each dose"],
  price="Around Rs 90 to 200 for a strip of 10 (200 mg).",
  pregnancy_category="US FDA former category B")

D("ceftriaxone", "Ceftriaxone",
  cls="Third-generation injectable cephalosporin",
  atc="J01DD04", rx=True, sched="Schedule H",
  alias=["monocef", "rocephin", "intacef"],
  brands_in=["Monocef", "Intacef", "Oframax", "Xone"],
  brands_gl=["Rocephin"],
  treats=["Severe pneumonia", "Meningitis", "Typhoid fever", "Pyelonephritis and complicated urinary infection",
          "Gonorrhoea", "Pelvic inflammatory disease", "Septicaemia", "Bone and joint infection",
          "Surgical prophylaxis", "Spontaneous bacterial peritonitis"],
  uses="Ceftriaxone is a powerful once-daily injectable antibiotic for serious infections "
       "including meningitis, severe pneumonia, septicaemia, complicated urinary infection, "
       "typhoid and gonorrhoea. Its ability to cross the blood-brain barrier makes it a first-line "
       "choice in bacterial meningitis, and a single intramuscular dose is the standard treatment "
       "for gonorrhoea.",
  moa="Inhibits bacterial cell wall synthesis by binding penicillin-binding proteins, giving "
      "bactericidal activity. It is highly stable against most beta-lactamases, has a long half-life "
      "of 6 to 9 hours allowing once-daily dosing, achieves high cerebrospinal fluid "
      "concentrations when the meninges are inflamed, and is eliminated by both biliary and renal "
      "routes, so it needs no dose change in mild renal impairment.",
  adult="1 to 2 g once daily intravenously or intramuscularly. Meningitis: 2 g every 12 hours. "
        "Gonorrhoea: 500 mg to 1 g intramuscularly as a single dose, usually with azithromycin or "
        "doxycycline. Typhoid: 2 g once daily for 10 to 14 days. Surgical prophylaxis: 1 to 2 g "
        "as a single dose before incision.",
  ped="50 to 75 mg/kg once daily. Meningitis: 100 mg/kg/day in one or two doses (maximum 4 g per "
      "day). Must not be given to a neonate with jaundice or at the same time as any "
      "calcium-containing intravenous fluid.",
  maxd="4 g per day.",
  forms=["Injection 250 mg / 500 mg / 1 g / 2 g vials", "Combination with sulbactam or tazobactam"],
  se_common=["Pain at the injection site", "Diarrhoea", "Rash", "Transient rise in liver enzymes",
             "Eosinophilia", "Thrombophlebitis with intravenous use"],
  se_serious=["Anaphylaxis",
              "Clostridioides difficile colitis",
              "Biliary pseudolithiasis (reversible gallbladder sludge), particularly in children",
              "Immune haemolytic anaemia, which can be severe",
              "Fatal calcium-ceftriaxone precipitation in the lungs and kidneys of neonates",
              "Kernicterus in jaundiced neonates by displacing bilirubin",
              "Severe skin reactions and DRESS", "Acute kidney injury", "Neutropenia"],
  contra=["Cephalosporin hypersensitivity", "History of anaphylaxis to a penicillin",
          "Neonates with hyperbilirubinaemia, especially preterm infants",
          "Concurrent intravenous calcium-containing solutions in neonates under 28 days",
          "Lidocaine-diluted preparations must not be given intravenously"],
  warn="Two specific hazards stand out. In neonates, ceftriaxone displaces bilirubin from albumin "
       "and can cause kernicterus, and it can form fatal calcium salt precipitates if given with "
       "calcium-containing fluids, so it is avoided in jaundiced newborns and never co-administered "
       "with calcium in infants. In all ages, immune haemolytic anaemia is a rare but potentially "
       "fatal reaction that should be suspected if anaemia develops during treatment. Ceftriaxone "
       "is widely overused in Indian practice for ordinary outpatient fevers; reserving it for "
       "genuinely serious infection is essential, because loss of ceftriaxone in typhoid and in "
       "Gram-negative sepsis leaves very few alternatives.",
  inter=[("Intravenous calcium-containing solutions (including Ringer's lactate)", "Precipitation; fatal in neonates. Do not mix or give through the same line without thorough flushing", "contraindicated"),
         ("Warfarin", "INR may rise through reduced vitamin K synthesis by gut flora", "moderate"),
         ("Aminoglycosides", "Additive nephrotoxicity; also physically incompatible in the same syringe", "moderate"),
         ("Loop diuretics", "Additive nephrotoxicity", "moderate"),
         ("Live typhoid vaccine", "Inactivated by antibiotics", "moderate")],
  food="Not applicable; given by injection.",
  preg="Considered acceptable in pregnancy and widely used for serious infection including "
       "pyelonephritis in pregnant women.",
  lact="Compatible with breastfeeding; low levels in milk.",
  organ="No adjustment for mild to moderate renal impairment because of dual biliary and renal "
        "elimination. If creatinine clearance is below 10 mL/min, do not exceed 2 g per day. "
        "Reduce dose if both hepatic and renal function are impaired.",
  store="Store dry vials below 25 degrees Celsius protected from light. Reconstituted solution "
        "should be used promptly; it is stable for a limited period refrigerated as per the label. "
        "Colour may darken slightly without loss of potency.",
  od="Overdose cannot be reduced by dialysis. High concentrations may cause encephalopathy and "
     "seizures. Treatment is supportive.",
  monitor="Clinical response, full blood count (haemoglobin and neutrophils) with prolonged "
          "courses, renal and liver function, and prothrombin time in malnourished patients or "
          "those on warfarin. In children, consider ultrasound if right upper quadrant pain "
          "develops.",
  counsel=["This is an injectable antibiotic for a serious infection; complete the full course",
           "Pain or swelling at the injection site is common",
           "Report yellowing of the eyes, unusual tiredness or breathlessness",
           "Report severe or bloody diarrhoea",
           "Tell staff about any previous penicillin or antibiotic reaction"],
  price="Around Rs 25 to 90 per 1 g vial.",
  pregnancy_category="US FDA former category B")

D("cefuroxime", "Cefuroxime",
  cls="Second-generation cephalosporin",
  atc="J01DC02", rx=True, sched="Schedule H",
  alias=["ceftum", "zinacef", "zinnat"],
  brands_in=["Ceftum", "Supacef", "Pulmocef", "Altacef"],
  brands_gl=["Zinacef", "Ceftin", "Zinnat"],
  treats=["Sinusitis", "Otitis media", "Pharyngitis", "Bronchitis and pneumonia",
          "Urinary tract infection", "Skin and soft tissue infection", "Early Lyme disease",
          "Surgical prophylaxis"],
  uses="Cefuroxime bridges first and third generation cephalosporins, retaining useful activity "
       "against staphylococci while covering Haemophilus influenzae and Moraxella, which makes it "
       "suitable for respiratory tract infections, sinusitis, otitis media, urinary infections and "
       "skin infections. The injection is commonly used for surgical prophylaxis.",
  moa="Bactericidal inhibition of bacterial cell wall peptidoglycan cross-linking through binding "
      "to penicillin-binding proteins. Its second-generation structure confers greater "
      "beta-lactamase stability than first-generation agents while keeping better Gram-positive "
      "activity than third-generation agents.",
  adult="Oral (cefuroxime axetil): 250 to 500 mg twice daily with food. Intravenous or "
        "intramuscular: 750 mg to 1.5 g every 8 hours. Surgical prophylaxis: 1.5 g before "
        "incision. Usual course 5 to 10 days.",
  ped="20 to 30 mg/kg/day orally in two divided doses, up to 500 mg twice daily. Intravenous: 30 "
      "to 100 mg/kg/day in three or four divided doses. Confirm the dose with a pharmacist or "
      "doctor before giving it to a child.",
  maxd="1 g per day orally; 6 g per day intravenously.",
  forms=["Tablet 250 mg / 500 mg", "Dry syrup 125 mg/5 mL", "Injection 250 mg / 750 mg / 1.5 g"],
  se_common=["Diarrhoea", "Nausea", "Vomiting", "Rash", "Transient rise in liver enzymes",
             "Eosinophilia", "Injection site reactions"],
  se_serious=["Clostridioides difficile colitis", "Anaphylaxis",
              "Stevens-Johnson syndrome and toxic epidermal necrolysis",
              "Haemolytic anaemia", "Acute kidney injury and interstitial nephritis",
              "Neutropenia and thrombocytopenia", "Jarisch-Herxheimer reaction when treating Lyme disease"],
  contra=["Cephalosporin hypersensitivity", "History of anaphylaxis to a penicillin"],
  warn="Oral cefuroxime axetil requires food for adequate absorption, and taking it on an empty "
       "stomach substantially reduces blood levels and can lead to treatment failure. The tablets "
       "are notably bitter and must be swallowed whole rather than crushed. Standard "
       "cephalosporin cautions on hypersensitivity and C. difficile apply.",
  inter=[("Antacids, H2 blockers and proton pump inhibitors", "Raise gastric pH and reduce oral absorption of cefuroxime axetil; separate doses", "moderate"),
         ("Warfarin", "INR may rise; monitor", "moderate"),
         ("Aminoglycosides and loop diuretics", "Additive nephrotoxicity", "moderate"),
         ("Probenecid", "Raises cefuroxime levels", "moderate")],
  food="Oral tablets must be taken with or just after food to achieve adequate absorption. "
       "Swallow whole; do not crush.",
  preg="Considered acceptable in pregnancy.",
  lact="Compatible with breastfeeding.",
  organ="Reduce intravenous frequency if creatinine clearance is below 20 mL/min; reduce oral "
        "dose below 30 mL/min. No hepatic adjustment.",
  store="Below 25 to 30 degrees Celsius in a dry place; protect from light. Refrigerate "
        "reconstituted suspension and shake before use.",
  od="Overdose may cause cerebral irritation and seizures. Treatment is supportive; levels can be "
     "reduced by haemodialysis.",
  monitor="Clinical response, renal function, full blood count with long courses.",
  counsel=["Always take the tablet with food, or it may not work properly",
           "Swallow it whole; it tastes very bitter if crushed",
           "Finish the full course",
           "Report severe diarrhoea, rash or swelling",
           "Space it apart from antacids and acid-reducing medicines"],
  price="Around Rs 150 to 320 for a strip of 10 (500 mg).",
  pregnancy_category="US FDA former category B")

D("cephalexin", "Cefalexin (Cephalexin)",
  cls="First-generation cephalosporin",
  atc="J01DB01", rx=True, sched="Schedule H",
  alias=["cephalexin", "keflex", "sporidex"],
  brands_in=["Sporidex", "Ceff", "Phexin", "Alcephin"],
  brands_gl=["Keflex"],
  treats=["Skin and soft tissue infection", "Cellulitis", "Streptococcal pharyngitis",
          "Urinary tract infection", "Bone and joint infection", "Dental infection",
          "Mastitis", "Prophylaxis of recurrent urinary infection"],
  uses="Cefalexin is a reliable, inexpensive oral antibiotic for skin and soft-tissue infections "
       "including cellulitis and infected wounds, for streptococcal throat infection, and for "
       "simple urinary tract infections. Its good activity against staphylococci and streptococci "
       "makes it a first choice for skin infections, and it is often used as low-dose prophylaxis "
       "for recurrent urinary infection and is a preferred antibiotic for mastitis in "
       "breastfeeding women.",
  moa="Binds penicillin-binding proteins and inhibits peptidoglycan cross-linking, giving "
      "bactericidal activity. First-generation cephalosporins have the strongest Gram-positive "
      "activity of the class, covering Staphylococcus aureus (not MRSA) and Streptococcus "
      "species, with limited Gram-negative cover.",
  adult="250 to 500 mg every 6 to 8 hours, or 500 mg to 1 g every 12 hours for skin infection. "
        "Prophylaxis of recurrent urinary infection: 125 to 250 mg at night. Usual course 5 to "
        "10 days, longer for bone infection.",
  ped="25 to 50 mg/kg/day in two to four divided doses; up to 75 to 100 mg/kg/day for severe "
      "infection. Confirm the dose with a pharmacist or doctor before giving it to a child.",
  maxd="4 g per day.",
  forms=["Capsule 250 mg / 500 mg", "Tablet 500 mg", "Dry syrup 125 mg/5 mL / 250 mg/5 mL",
         "Drops"],
  se_common=["Diarrhoea", "Nausea", "Abdominal pain", "Rash", "Candidiasis", "Headache",
             "Dizziness"],
  se_serious=["Clostridioides difficile colitis", "Anaphylaxis",
              "Stevens-Johnson syndrome and toxic epidermal necrolysis",
              "Interstitial nephritis", "Haemolytic anaemia", "Cholestatic jaundice",
              "Neutropenia"],
  contra=["Cephalosporin hypersensitivity", "History of anaphylaxis to a penicillin"],
  warn="Well tolerated and one of the safer antibiotics, with the usual cephalosporin cautions "
       "about hypersensitivity in penicillin-allergic patients and about C. difficile diarrhoea. "
       "It has no activity against MRSA, so a skin infection that fails to improve on cefalexin "
       "should prompt consideration of resistant Staphylococcus aureus and a culture. The dose "
       "must be reduced in renal impairment.",
  inter=[("Metformin", "Cefalexin can raise metformin levels by competing for renal tubular secretion", "moderate"),
         ("Warfarin", "INR may rise; monitor", "moderate"),
         ("Probenecid", "Raises cefalexin levels", "moderate"),
         ("Aminoglycosides", "Additive nephrotoxicity", "moderate"),
         ("Zinc supplements", "Reduce cefalexin absorption; separate by 3 hours", "minor")],
  food="Can be taken with or without food; food reduces stomach upset without affecting "
       "absorption materially.",
  preg="Considered safe in pregnancy and commonly used for urinary and skin infection in "
       "pregnant women.",
  lact="Compatible with breastfeeding and is a preferred choice for treating mastitis.",
  organ="Renal impairment: extend the interval if creatinine clearance is below 30 mL/min "
        "(every 8 to 12 hours), and to every 12 to 24 hours below 15 mL/min. No hepatic "
        "adjustment.",
  store="Below 25 degrees Celsius in a dry place. Refrigerate reconstituted syrup and discard "
        "after 14 days; shake well before each dose.",
  od="Overdose causes nausea, vomiting, diarrhoea and haematuria. Treatment is supportive; "
     "haemodialysis removes the drug.",
  monitor="Clinical response, renal function in at-risk patients, full blood count with "
          "prolonged use.",
  counsel=["Finish the full course even if the infection looks better",
           "Take it at evenly spaced intervals through the day",
           "Report severe diarrhoea, rash or swelling of the face",
           "Tell your doctor about any penicillin allergy",
           "Refrigerate the syrup after it is mixed"],
  price="Around Rs 60 to 140 for a strip of 10 (500 mg).",
  pregnancy_category="US FDA former category B")

D("ciprofloxacin", "Ciprofloxacin",
  cls="Fluoroquinolone antibiotic (second generation)",
  atc="J01MA02", rx=True, sched="Schedule H",
  alias=["cipro", "ciplox", "cifran"],
  brands_in=["Ciplox", "Cifran", "Ciprobid", "Zoxan"],
  brands_gl=["Cipro", "Ciproxin"],
  treats=["Complicated urinary tract infection and pyelonephritis", "Prostatitis",
          "Bacterial gastroenteritis and traveller's diarrhoea", "Typhoid fever (where sensitive)",
          "Bone and joint infection", "Pseudomonas infection", "Anthrax post-exposure prophylaxis",
          "Bacterial conjunctivitis and otitis externa (topical)", "Intra-abdominal infection"],
  uses="Ciprofloxacin is a broad-spectrum antibiotic with particularly strong Gram-negative and "
       "anti-pseudomonal activity, used for complicated urinary and kidney infections, "
       "prostatitis, bone and joint infection, bacterial diarrhoea and some abdominal infections. "
       "Eye and ear drops are used for conjunctivitis and otitis externa. Because of serious "
       "class-wide adverse effects it should now be reserved for infections where safer "
       "alternatives are not suitable.",
  moa="Inhibits bacterial DNA gyrase (topoisomerase II) and topoisomerase IV, the enzymes that "
      "manage DNA supercoiling during replication. Blocking them causes double-strand DNA breaks "
      "and rapid bactericidal killing, with concentration-dependent activity. The same class of "
      "enzymes in human mitochondria is thought to contribute to the tendonopathy and "
      "neurotoxicity seen with fluoroquinolones.",
  adult="250 to 750 mg twice daily depending on the infection. Uncomplicated urinary infection: "
        "250 mg twice daily for 3 days. Pyelonephritis: 500 mg twice daily for 7 days. Bone and "
        "joint infection: 750 mg twice daily for several weeks. Intravenous: 400 mg every 8 to "
        "12 hours.",
  ped="Generally avoided in children because of the risk of cartilage and tendon injury, and used "
      "only when there is no alternative, for example complicated urinary infection or "
      "Pseudomonas infection in cystic fibrosis, at 20 to 30 mg/kg/day in two divided doses under "
      "specialist supervision.",
  maxd="1.5 g per day orally.",
  forms=["Tablet 250 mg / 500 mg / 750 mg", "Infusion 200 mg / 400 mg", "Eye drops 0.3 percent",
         "Ear drops", "Combination with tinidazole or ornidazole"],
  se_common=["Nausea", "Diarrhoea", "Abdominal discomfort", "Headache", "Dizziness",
             "Insomnia", "Rash", "Altered taste"],
  se_serious=["Tendinitis and tendon rupture, classically the Achilles tendon, which can occur "
              "within days of starting and up to months after stopping",
              "Peripheral neuropathy, which may be irreversible",
              "Central nervous system effects: confusion, agitation, psychosis, seizures, delirium",
              "Aortic aneurysm and dissection", "QT prolongation and torsades de pointes",
              "Clostridioides difficile colitis",
              "Tendon and cartilage injury in children and adolescents",
              "Hypoglycaemia and hyperglycaemia, sometimes severe",
              "Myasthenia gravis exacerbation", "Hepatotoxicity", "Photosensitivity",
              "Retinal detachment (association reported)"],
  contra=["Fluoroquinolone hypersensitivity", "History of tendon disorder related to a fluoroquinolone",
          "Myasthenia gravis",
          "Children and adolescents, except where there is no alternative",
          "Pregnancy and breastfeeding (relative)",
          "Concurrent tizanidine (contraindicated)"],
  warn="Fluoroquinolones carry a boxed warning for disabling and potentially irreversible adverse "
       "reactions involving tendons, muscles, joints, peripheral nerves and the central nervous "
       "system, which can occur together and after only a few doses. Regulators now advise "
       "against using them for uncomplicated sinusitis, bronchitis or uncomplicated urinary "
       "infection when another antibiotic will do. The risk of tendon rupture is highest in "
       "people over 60, on corticosteroids, or with a transplant. In India widespread "
       "over-the-counter use of ciprofloxacin for diarrhoea and fever has driven very high "
       "resistance rates in Salmonella typhi and E. coli, to the point that it is no longer "
       "reliable for typhoid in much of the country. Exercise should be avoided during treatment "
       "if any joint or tendon pain develops, and the drug stopped at the first sign of tendon "
       "pain, numbness or confusion.",
  boxed="Fluoroquinolones have been associated with disabling and potentially irreversible serious "
        "adverse reactions including tendinitis and tendon rupture, peripheral neuropathy and "
        "central nervous system effects. They may exacerbate muscle weakness in patients with "
        "myasthenia gravis. Reserve for infections with no alternative treatment options.",
  inter=[("Tizanidine", "Ciprofloxacin markedly raises tizanidine levels causing severe hypotension and sedation; contraindicated", "contraindicated"),
         ("Theophylline", "Greatly increased theophylline levels with risk of seizures and arrhythmia", "major"),
         ("Antacids, iron, zinc, calcium, sucralfate, multivitamins and dairy", "Chelation markedly reduces absorption; take ciprofloxacin 2 hours before or 6 hours after", "major"),
         ("Warfarin", "INR may rise substantially; monitor closely", "major"),
         ("NSAIDs", "May increase the risk of seizures", "moderate"),
         ("Corticosteroids", "Substantially increased risk of tendon rupture", "major"),
         ("QT-prolonging drugs", "Additive risk of torsades de pointes", "major"),
         ("Sulfonylureas and insulin", "Risk of severe hypoglycaemia", "moderate"),
         ("Caffeine", "Reduced clearance, more jitteriness and insomnia", "minor"),
         ("Methotrexate", "Reduced clearance with increased toxicity", "moderate")],
  food="Avoid taking it with milk, yoghurt, calcium-fortified juice, antacids, iron or zinc "
       "supplements, which bind the drug and can abolish its absorption. Take it 2 hours before "
       "or 6 hours after any of these, with plenty of water. Limit caffeine. Avoid strong sunlight.",
  preg="Generally avoided in pregnancy because of concerns about fetal cartilage development, "
       "although observational data have not confirmed harm. Safer alternatives are preferred.",
  lact="Generally avoided; if a single dose is unavoidable, breastfeeding can usually continue "
       "with monitoring. Safer alternatives are preferred.",
  organ="Renal impairment: reduce to 250 to 500 mg every 12 to 24 hours if creatinine clearance "
        "is below 30 mL/min. Use with caution in hepatic impairment.",
  store="Below 25 to 30 degrees Celsius, protected from light and moisture. Eye and ear drops "
        "should be discarded 4 weeks after opening.",
  od="Overdose can cause renal injury with crystalluria, seizures and psychosis. Treatment is "
     "supportive with good hydration; dialysis removes little drug.",
  monitor="Clinical response, renal function, blood glucose in diabetic patients, and active "
          "enquiry about tendon pain, numbness, tingling or mood or cognitive change at every "
          "review. Monitor INR closely in patients on warfarin.",
  counsel=["Stop the medicine and contact your doctor immediately if you get pain, swelling or "
           "snapping in a tendon such as the Achilles, or numbness, tingling, confusion or severe anxiety",
           "Do not take it within 2 hours of milk, antacids, iron, zinc or calcium supplements",
           "Drink plenty of water throughout the course",
           "Avoid strenuous exercise during treatment and for a while after",
           "Protect your skin from strong sunlight",
           "Ask your doctor whether a different antibiotic would be safer for a simple infection"],
  price="Around Rs 40 to 100 for a strip of 10 (500 mg).",
  pregnancy_category="US FDA former category C")

D("levofloxacin", "Levofloxacin",
  cls="Fluoroquinolone antibiotic (third generation, respiratory quinolone)",
  atc="J01MA12", rx=True, sched="Schedule H",
  alias=["levoflox", "levaquin", "lquin"],
  brands_in=["Levoflox", "Levotas", "Glevo", "L-Cin"],
  brands_gl=["Levaquin", "Tavanic"],
  treats=["Community-acquired pneumonia", "Acute bacterial sinusitis", "Exacerbation of chronic bronchitis",
          "Complicated urinary tract infection and pyelonephritis", "Prostatitis",
          "Skin and soft tissue infection", "Multidrug-resistant tuberculosis (second-line)",
          "Plague and anthrax"],
  uses="Levofloxacin is a respiratory fluoroquinolone with good activity against Streptococcus "
       "pneumoniae as well as Gram-negative and atypical organisms, making it useful in "
       "community-acquired pneumonia, sinusitis and bronchitis exacerbations when first-line "
       "agents are unsuitable. It is also used for complicated urinary infections and prostatitis, "
       "and is an important second-line drug in multidrug-resistant tuberculosis.",
  moa="Inhibits bacterial DNA gyrase and topoisomerase IV, causing DNA strand breaks and "
      "concentration-dependent bactericidal killing. Being the active L-isomer of ofloxacin, it "
      "has about twice the potency and improved Gram-positive and pneumococcal activity compared "
      "with earlier quinolones, with excellent oral bioavailability of nearly 100 percent and "
      "good lung penetration.",
  adult="500 mg once daily for most infections; 750 mg once daily for severe pneumonia or "
        "complicated skin infection. Uncomplicated urinary infection: 250 mg once daily for 3 "
        "days. Prostatitis: 500 mg once daily for 28 days. Multidrug-resistant tuberculosis: 750 "
        "mg to 1 g once daily under specialist supervision.",
  ped="Not recommended in children except for specific indications such as drug-resistant "
      "tuberculosis or plague, under specialist supervision, because of cartilage and tendon "
      "toxicity.",
  maxd="750 mg to 1 g per day.",
  forms=["Tablet 250 mg / 500 mg / 750 mg", "Infusion 500 mg/100 mL", "Eye drops 0.5 percent",
         "Oral solution"],
  se_common=["Nausea", "Diarrhoea", "Headache", "Insomnia", "Dizziness", "Constipation", "Rash"],
  se_serious=["Tendinitis and tendon rupture", "Peripheral neuropathy, potentially irreversible",
              "CNS effects: seizures, psychosis, confusion, delirium, suicidal ideation",
              "QT prolongation and torsades de pointes", "Aortic aneurysm and dissection",
              "Clostridioides difficile colitis", "Hepatotoxicity, rarely fulminant",
              "Severe hypoglycaemia and hyperglycaemia",
              "Myasthenia gravis exacerbation", "Severe skin reactions and DRESS",
              "Photosensitivity", "Tendon and cartilage injury in children"],
  contra=["Fluoroquinolone hypersensitivity", "Previous fluoroquinolone-related tendon disorder",
          "Myasthenia gravis", "Epilepsy (relative)", "Children and adolescents",
          "Pregnancy and breastfeeding (relative)"],
  warn="The fluoroquinolone class boxed warning applies in full: disabling, potentially permanent "
       "tendon, nerve, joint and central nervous system injury can follow even a short course, so "
       "levofloxacin should not be used for sinusitis, bronchitis or uncomplicated urinary "
       "infection unless nothing else is suitable. Reports of severe hypoglycaemia, sometimes with "
       "coma, mean diabetic patients on sulfonylureas or insulin need close glucose monitoring. "
       "Aortic aneurysm risk means caution in older patients with hypertension or known "
       "aneurysmal disease. Resistance in India is substantial after years of liberal use.",
  boxed="Disabling and potentially irreversible serious adverse reactions, including tendinitis "
        "and tendon rupture, peripheral neuropathy and central nervous system effects; "
        "exacerbation of myasthenia gravis. Reserve for infections with no alternative treatment "
        "options.",
  inter=[("Antacids, iron, zinc, calcium, sucralfate, multivitamins", "Chelation reduces absorption; take levofloxacin 2 hours before or after", "major"),
         ("Warfarin", "INR may rise; monitor closely", "major"),
         ("Corticosteroids", "Greatly increased tendon rupture risk", "major"),
         ("QT-prolonging drugs including ondansetron, antipsychotics, amiodarone", "Additive torsades risk", "major"),
         ("Sulfonylureas and insulin", "Risk of severe hypoglycaemia", "major"),
         ("NSAIDs", "Increased seizure risk", "moderate"),
         ("Ciclosporin", "Levels may rise", "moderate"),
         ("Theophylline", "Less interaction than ciprofloxacin but monitor", "moderate")],
  food="Can be taken with or without food, but keep it well apart from antacids, iron, zinc, "
       "calcium supplements and sucralfate. Drink plenty of water. Avoid strong sun exposure.",
  preg="Avoid in pregnancy unless no alternative exists.",
  lact="Generally avoided; a safer alternative is preferred.",
  organ="Renal impairment: 250 to 500 mg every 24 to 48 hours if creatinine clearance is 20 to "
        "49 mL/min, and every 48 hours below 20 mL/min. No hepatic adjustment, but monitor liver "
        "function.",
  store="Below 25 to 30 degrees Celsius, protected from light. Discard eye drops 4 weeks after "
        "opening.",
  od="Overdose causes CNS depression, confusion, seizures, nausea and QT prolongation. Treatment "
     "is supportive with ECG monitoring; not effectively dialysed.",
  monitor="Clinical response, blood glucose in diabetic patients, renal and liver function, ECG "
          "in those at cardiac risk, and direct enquiry at each visit about tendon pain, "
          "numbness, tingling, mood change or confusion.",
  counsel=["Stop and contact your doctor straight away for tendon pain or swelling, numbness, "
           "tingling, confusion, severe anxiety or low mood",
           "Separate it from antacids, iron, zinc and calcium by at least 2 hours",
           "If you have diabetes, check your glucose more often; severe lows have been reported",
           "Avoid strenuous exercise and strong sunlight during the course",
           "Drink plenty of fluids",
           "Ask whether a narrower antibiotic would be safer for a mild infection"],
  price="Around Rs 70 to 160 for a strip of 10 (500 mg).",
  pregnancy_category="US FDA former category C")

D("ofloxacin", "Ofloxacin",
  cls="Fluoroquinolone antibiotic",
  atc="J01MA01", rx=True, sched="Schedule H",
  alias=["oflox", "zanocin", "o2"],
  brands_in=["Oflox", "Zanocin", "O2", "Oflomac", "Zenflox"],
  brands_gl=["Floxin", "Tarivid"],
  treats=["Bacterial diarrhoea and dysentery", "Urinary tract infection", "Prostatitis",
          "Bacterial conjunctivitis and otitis externa (topical)", "Pelvic inflammatory disease",
          "Leprosy (second-line)", "Drug-resistant tuberculosis (second-line)"],
  uses="Ofloxacin is used for urinary tract infections, prostatitis, bacterial diarrhoea and some "
       "pelvic infections, and very widely in India in fixed-dose combination with ornidazole for "
       "diarrhoea. Eye and ear drops are used for bacterial conjunctivitis, corneal ulcer and "
       "otitis externa. The oral combinations for diarrhoea are a major source of unnecessary "
       "antibiotic exposure, since most acute diarrhoea is viral or self-limiting and needs only "
       "oral rehydration.",
  moa="Inhibits bacterial DNA gyrase and topoisomerase IV, producing DNA strand breaks and "
      "bactericidal killing. Ofloxacin is a racemic mixture of which the levo-isomer "
      "(levofloxacin) carries the activity.",
  adult="200 to 400 mg twice daily. Uncomplicated urinary infection: 200 mg twice daily for 3 "
        "days. Prostatitis: 300 mg twice daily for up to 6 weeks. Eye drops: 1 to 2 drops every 2 "
        "to 4 hours for the first 2 days, then four times daily.",
  ped="Not recommended systemically in children because of cartilage and tendon toxicity. Topical "
      "eye and ear drops are used in children under medical direction.",
  maxd="800 mg per day.",
  forms=["Tablet 200 mg / 400 mg", "Eye drops 0.3 percent", "Ear drops 0.3 percent",
         "Combination with ornidazole or metronidazole", "Infusion"],
  se_common=["Nausea", "Diarrhoea", "Headache", "Dizziness", "Insomnia", "Rash",
             "Transient stinging with eye drops"],
  se_serious=["Tendinitis and tendon rupture", "Peripheral neuropathy", "Seizures and psychosis",
              "QT prolongation", "Clostridioides difficile colitis", "Hepatotoxicity",
              "Severe skin reactions", "Photosensitivity", "Dysglycaemia",
              "Myasthenia gravis exacerbation", "Aortic aneurysm and dissection"],
  contra=["Fluoroquinolone hypersensitivity", "Previous quinolone tendon disorder",
          "Myasthenia gravis", "Epilepsy (relative)", "Children and adolescents (systemic use)",
          "Pregnancy and breastfeeding"],
  warn="The fluoroquinolone class warning on disabling tendon, nerve and central nervous system "
       "injury applies. The specific Indian concern is the enormous use of ofloxacin-ornidazole "
       "combinations for ordinary diarrhoea: these are not recommended by standard guidance, "
       "expose patients to quinolone toxicity for a usually self-limiting illness, and have driven "
       "high resistance in enteric organisms. Oral rehydration solution, zinc in children, and "
       "time are the correct treatment for most acute diarrhoea.",
  boxed="Fluoroquinolone class warning for disabling and potentially irreversible tendon, "
        "peripheral nerve and central nervous system adverse reactions, and exacerbation of "
        "myasthenia gravis.",
  inter=[("Antacids, iron, zinc, calcium, sucralfate", "Chelation reduces absorption; separate by 2 hours", "major"),
         ("Warfarin", "INR may rise", "major"),
         ("Corticosteroids", "Increased tendon rupture risk", "major"),
         ("QT-prolonging drugs", "Additive arrhythmia risk", "major"),
         ("NSAIDs", "Increased seizure risk", "moderate"),
         ("Theophylline", "Raised theophylline levels", "moderate"),
         ("Antidiabetic drugs", "Risk of hypoglycaemia", "moderate")],
  food="Take on an empty stomach or with food, but keep it apart from antacids, iron, zinc and "
       "calcium by 2 hours. Avoid strong sunlight.",
  preg="Avoid in pregnancy.", lact="Avoid during breastfeeding.",
  organ="Renal impairment: halve the dose if creatinine clearance is 20 to 50 mL/min and give "
        "200 mg every 24 hours below 20 mL/min. Reduce dose in severe hepatic impairment.",
  store="Below 25 to 30 degrees Celsius, protected from light. Discard eye and ear drops 4 weeks "
        "after opening.",
  od="Overdose causes dizziness, confusion, drowsiness, nausea and seizures. Supportive treatment.",
  monitor="Clinical response, enquiry about tendon and neurological symptoms, blood glucose in "
          "diabetes, renal and liver function.",
  counsel=["Stop and seek advice for tendon pain, numbness, tingling or confusion",
           "Keep it 2 hours apart from antacids, iron and calcium",
           "For diarrhoea, oral rehydration solution matters more than the antibiotic; ask whether you need it at all",
           "Avoid strong sun",
           "Do not touch the dropper tip to your eye, and discard drops a month after opening"],
  price="Around Rs 50 to 120 for a strip of 10 (200 mg).",
  pregnancy_category="US FDA former category C")

D("doxycycline", "Doxycycline",
  cls="Tetracycline antibiotic",
  atc="J01AA02", rx=True, sched="Schedule H",
  alias=["doxy", "doxt", "vibramycin"],
  brands_in=["Doxt", "Doxy-1", "Microdox", "Biodoxi", "Doxt-SL"],
  brands_gl=["Vibramycin", "Doryx", "Oracea"],
  treats=["Scrub typhus and rickettsial fever", "Leptospirosis", "Acne vulgaris and rosacea",
          "Chlamydia and pelvic inflammatory disease", "Community-acquired and atypical pneumonia",
          "Malaria prophylaxis", "Lyme disease", "Cholera", "Brucellosis",
          "COPD exacerbation", "Melioidosis eradication"],
  uses="Doxycycline is a versatile broad-spectrum antibiotic. In India it is especially important "
       "as the treatment of choice for scrub typhus and other rickettsial fevers and for "
       "leptospirosis, both common causes of acute undifferentiated fever in the monsoon. It is "
       "also a mainstay of long-term acne treatment, treats chlamydia and pelvic inflammatory "
       "disease, covers atypical pneumonia, and is used for malaria prophylaxis in travellers.",
  moa="Binds reversibly to the 30S bacterial ribosomal subunit and blocks attachment of "
      "aminoacyl-tRNA to the messenger RNA complex, inhibiting protein synthesis. The effect is "
      "bacteriostatic. Doxycycline also has anti-inflammatory and matrix-metalloproteinase "
      "inhibiting properties independent of its antibacterial action, which is why sub-antimicrobial "
      "doses help acne and rosacea.",
  adult="200 mg on the first day (as one dose or two 100 mg doses), then 100 mg once or twice "
        "daily. Scrub typhus: 100 mg twice daily for 7 days. Chlamydia: 100 mg twice daily for 7 "
        "days. Acne: 50 to 100 mg daily for 6 to 12 weeks. Malaria prophylaxis: 100 mg daily, "
        "started 1 to 2 days before travel and continued for 4 weeks after leaving. Always take "
        "with a full glass of water and stay upright for 30 minutes.",
  ped="Avoided under 8 years because of permanent dental staining and effects on bone growth, "
      "except for serious infections such as scrub typhus, rickettsial disease or severe "
      "leptospirosis where the benefit clearly outweighs the risk. Short courses in young "
      "children carry a much lower staining risk than was once believed. Dose 2 to 4 mg/kg/day in "
      "one or two divided doses. Confirm with a paediatrician before use.",
  maxd="200 mg per day for most indications.",
  forms=["Capsule 100 mg", "Tablet 100 mg", "Dispersible tablet", "Delayed-release tablet",
         "Combination with lactic acid bacillus", "Injection"],
  se_common=["Nausea and vomiting", "Oesophageal irritation and pain on swallowing",
             "Photosensitivity with easy sunburn", "Diarrhoea", "Candidiasis", "Headache"],
  se_serious=["Oesophageal ulceration if taken without enough water or lying down",
              "Severe photosensitivity reactions",
              "Benign intracranial hypertension with headache and visual disturbance",
              "Clostridioides difficile colitis", "Hepatotoxicity",
              "Permanent tooth discoloration and enamel hypoplasia in young children",
              "Severe skin reactions including DRESS and Stevens-Johnson syndrome",
              "Oesophagitis and gastric ulceration"],
  contra=["Tetracycline hypersensitivity", "Pregnancy, especially the second and third trimesters",
          "Children under 8 years, except for serious rickettsial or leptospiral infection",
          "Severe hepatic impairment"],
  warn="The practical problem with doxycycline is how it must be taken: swallowed with a full "
       "glass of water, sitting or standing, and not immediately before lying down, because the "
       "capsule can lodge in the oesophagus and cause painful ulceration. Photosensitivity is "
       "pronounced, so sunscreen and covered clothing matter during treatment, particularly with "
       "long acne courses. It must not be taken with milk, antacids, iron or calcium, which bind "
       "it and prevent absorption. In pregnancy it is avoided because of fetal tooth and bone "
       "effects. In a patient with acute undifferentiated fever in India, however, early "
       "doxycycline can be lifesaving in scrub typhus, so it should not be withheld while waiting "
       "for confirmation in a suggestive case.",
  inter=[("Antacids, iron, zinc, calcium, magnesium, dairy products", "Chelation markedly reduces absorption; separate by 2 to 3 hours", "major"),
         ("Warfarin", "Enhanced anticoagulant effect; monitor INR", "major"),
         ("Oral contraceptives", "Possible reduced efficacy; additional precautions advised", "moderate"),
         ("Carbamazepine, phenytoin, rifampicin, barbiturates", "Enzyme induction shortens doxycycline half-life and reduces its effect", "moderate"),
         ("Isotretinoin and other retinoids", "Additive risk of benign intracranial hypertension; avoid the combination", "major"),
         ("Penicillins", "Bacteriostatic action may antagonise bactericidal penicillins (clinically minor)", "minor"),
         ("Methoxyflurane", "Risk of fatal nephrotoxicity", "contraindicated")],
  food="Take with a full glass of water while upright, and avoid lying down for at least 30 "
       "minutes. Food and a small amount of milk reduce nausea and only modestly reduce "
       "absorption, so taking it with a light meal is acceptable, but keep it well away from "
       "antacids, iron, calcium supplements and large quantities of dairy.",
  preg="Contraindicated, particularly after the first trimester, because of permanent "
       "discoloration of developing teeth, effects on bone growth, and reports of maternal "
       "hepatotoxicity.",
  lact="Short courses are generally considered acceptable since calcium in milk limits infant "
       "absorption, but prolonged use should be avoided.",
  organ="No dose adjustment is needed in renal impairment, which makes doxycycline a useful "
        "tetracycline in kidney disease. Use with caution and reduce dose in hepatic impairment.",
  store="Below 25 degrees Celsius, protected from light and moisture. Degraded tetracyclines can "
        "be nephrotoxic, so do not use expired capsules.",
  od="Overdose causes nausea, vomiting and hepatic injury. Treatment is supportive; dialysis does "
     "not help. Discard expired stock rather than taking it.",
  monitor="Clinical response; liver function with prolonged use; visual symptoms or persistent "
          "headache should prompt assessment for intracranial hypertension; INR in patients on "
          "warfarin.",
  counsel=["Take it with a big glass of water, sitting or standing up, and do not lie down for half an hour",
           "Use sunscreen and cover up; your skin will burn much more easily",
           "Keep it 2 to 3 hours apart from milk, antacids, iron and calcium tablets",
           "Report painful swallowing, persistent headache or blurred vision",
           "For acne, it takes 6 to 12 weeks to show its full effect",
           "For malaria prophylaxis, keep taking it for 4 weeks after you return"],
  price="Around Rs 25 to 70 for a strip of 10 (100 mg).",
  pregnancy_category="US FDA former category D")

D("metronidazole", "Metronidazole",
  cls="Nitroimidazole antimicrobial (antibacterial and antiprotozoal)",
  atc="J01XD01", rx=True, sched="Schedule H",
  alias=["flagyl", "metrogyl", "metro"],
  brands_in=["Flagyl", "Metrogyl", "Aristogyl", "Metron"],
  brands_gl=["Flagyl", "Metrogel"],
  treats=["Amoebiasis (amoebic dysentery and liver abscess)", "Giardiasis", "Trichomoniasis",
          "Bacterial vaginosis", "Anaerobic bacterial infection", "Dental and periodontal infection",
          "Clostridioides difficile colitis", "Helicobacter pylori eradication",
          "Intra-abdominal and pelvic infection", "Diabetic foot and surgical wound infection"],
  uses="Metronidazole is the standard treatment for amoebiasis, giardiasis, trichomoniasis and "
       "bacterial vaginosis, and covers anaerobic bacteria in abdominal, pelvic, dental and "
       "deep-tissue infections. It is heavily used in India for amoebic dysentery and liver "
       "abscess. It is also part of some Helicobacter pylori regimens and is used for "
       "Clostridioides difficile colitis.",
  moa="Metronidazole diffuses into the cell and is reduced by ferredoxin-like electron transport "
      "proteins present only in anaerobic bacteria and protozoa. The resulting nitro radical "
      "anions damage DNA and cause strand breakage and cell death. Because the activating "
      "reduction needs an anaerobic environment, aerobic organisms and human cells are largely "
      "unaffected, which gives the drug its selectivity.",
  adult="Amoebiasis: 400 to 800 mg three times daily for 5 to 10 days. Giardiasis: 400 mg three "
        "times daily for 5 to 7 days, or 2 g once daily for 3 days. Trichomoniasis: 2 g as a "
        "single dose, or 400 mg twice daily for 7 days, treating the partner too. Bacterial "
        "vaginosis: 400 mg twice daily for 7 days. Anaerobic infection: 400 mg three times daily, "
        "or 500 mg intravenously every 8 hours.",
  ped="Amoebiasis: 35 to 50 mg/kg/day in three divided doses for 7 to 10 days. Giardiasis: 15 "
      "mg/kg/day in three divided doses for 5 to 7 days. Anaerobic infection: 20 to 30 mg/kg/day. "
      "Confirm the dose with a pharmacist or doctor before giving it to a child.",
  maxd="4 g per day; usual maximum 2.4 g per day.",
  forms=["Tablet 200 mg / 400 mg", "Suspension 100 mg/5 mL (as benzoate)", "Infusion 500 mg/100 mL",
         "Vaginal gel 0.75 percent", "Topical gel 1 percent", "Suppository"],
  se_common=["Metallic taste, which is characteristic", "Nausea", "Anorexia", "Headache",
             "Furred tongue and dry mouth", "Dark or reddish-brown urine, which is harmless",
             "Abdominal cramps"],
  se_serious=["Peripheral neuropathy with prolonged or high-dose use, which may persist",
              "Central nervous system toxicity: encephalopathy, cerebellar ataxia, seizures",
              "Disulfiram-like reaction with alcohol: flushing, vomiting, tachycardia, hypotension",
              "Aseptic meningitis", "Pancreatitis", "Neutropenia", "Optic neuropathy",
              "Severe hypersensitivity and Stevens-Johnson syndrome"],
  contra=["Nitroimidazole hypersensitivity", "First trimester of pregnancy for high-dose single-dose regimens",
          "Alcohol use during treatment and for 48 hours after (72 hours for tinidazole)",
          "Concurrent disulfiram", "Active neurological disease (relative)"],
  warn="Alcohol must be avoided completely during treatment and for at least 48 hours afterwards, "
       "because metronidazole inhibits aldehyde dehydrogenase and can produce an unpleasant and "
       "occasionally dangerous disulfiram-like reaction with flushing, vomiting and collapse. "
       "Patients should be warned explicitly, including about alcohol-containing tonics and cough "
       "syrups. Courses longer than about 10 days, or repeated courses, risk peripheral "
       "neuropathy, which may not fully reverse, so duration should be kept to what the infection "
       "requires. Dark urine is harmless and should be mentioned in advance so it does not alarm "
       "the patient.",
  inter=[("Alcohol", "Disulfiram-like reaction with flushing, vomiting, tachycardia and hypotension; avoid during treatment and for 48 hours after", "major"),
         ("Warfarin", "Marked potentiation of anticoagulation; INR can rise sharply, so monitor closely and often reduce the warfarin dose", "major"),
         ("Lithium", "Raised lithium levels and toxicity", "major"),
         ("Phenytoin", "Raised phenytoin levels", "moderate"),
         ("Disulfiram", "Risk of acute psychosis and confusion; do not combine", "contraindicated"),
         ("Phenobarbital and rifampicin", "Enzyme induction reduces metronidazole levels", "moderate"),
         ("Busulfan", "Greatly increased busulfan toxicity", "major"),
         ("Ciclosporin", "Raised ciclosporin levels", "moderate"),
         ("5-fluorouracil", "Increased toxicity", "moderate")],
  food="Take with or after food to reduce nausea and the metallic taste. Alcohol in any form must "
       "be avoided during treatment and for 48 hours after the last dose.",
  preg="Avoid high-dose single-dose regimens in the first trimester. Standard courses are used in "
       "the second and third trimesters when clearly indicated, for example for bacterial "
       "vaginosis or trichomoniasis, and large observational datasets have not shown an increase "
       "in birth defects.",
  lact="Metronidazole passes into milk and gives it a bitter taste. For a single 2 g dose, "
       "expressing and discarding milk for 12 to 24 hours is often advised; standard divided-dose "
       "courses are generally considered compatible with monitoring of the infant.",
  organ="No adjustment in renal impairment, although metabolites accumulate in dialysis patients. "
        "Reduce the dose by half in severe hepatic impairment or decompensated cirrhosis.",
  store="Below 25 degrees Celsius, protected from light. Keep infusion bags in the outer carton. "
        "Shake suspension before use.",
  od="Overdose causes nausea, vomiting, ataxia and disorientation; very large doses can cause "
     "seizures and peripheral neuropathy. Treatment is supportive; haemodialysis removes the drug.",
  monitor="Clinical response; with courses over 10 days check full blood count and enquire "
          "specifically about numbness or tingling in the hands and feet; liver function in "
          "hepatic disease; INR closely in patients on warfarin.",
  counsel=["Do not drink any alcohol during the course or for two days afterwards; the reaction can be severe",
           "A metallic taste and dark urine are common and harmless",
           "Take it with food to reduce nausea",
           "Report numbness or tingling in your hands or feet, which means the drug should be reviewed",
           "For trichomoniasis your sexual partner needs treatment too",
           "Finish the course"],
  price="Around Rs 15 to 40 for a strip of 10 (400 mg).",
  pregnancy_category="US FDA former category B")

D("nitrofurantoin", "Nitrofurantoin",
  cls="Nitrofuran antibacterial (urinary antiseptic)",
  atc="J01XE01", rx=True, sched="Schedule H",
  alias=["nitrofurantoin", "martifur", "macrobid", "niftran"],
  brands_in=["Niftran", "Martifur", "Nitrofur", "Uvamin"],
  brands_gl=["Macrobid", "Macrodantin", "Furadantin"],
  treats=["Uncomplicated lower urinary tract infection (cystitis)",
          "Prophylaxis of recurrent urinary tract infection",
          "Asymptomatic bacteriuria in pregnancy"],
  uses="Nitrofurantoin is a first-line treatment for uncomplicated bladder infection in women, "
       "recommended ahead of broader-spectrum antibiotics because resistance remains low and it "
       "spares the gut flora. It is also used as long-term low-dose prophylaxis for recurrent "
       "urinary infection, and is one of the preferred antibiotics for urinary infection in "
       "pregnancy up to about 36 weeks. It only works in the bladder and is not suitable for "
       "kidney infection or any systemic infection.",
  moa="Nitrofurantoin is reduced by bacterial flavoproteins to multiple reactive intermediates "
      "that attack ribosomal proteins, DNA, cell wall synthesis and energy metabolism "
      "simultaneously. Because it damages several targets at once, bacterial resistance has been "
      "slow to develop over decades of use. It is rapidly concentrated in urine and achieves very "
      "little tissue or plasma concentration, which is exactly why it treats cystitis effectively "
      "but cannot treat pyelonephritis or sepsis.",
  adult="Acute cystitis: 100 mg twice daily (modified-release) for 5 days, or 50 to 100 mg four "
        "times daily (immediate release) for 5 to 7 days. Prophylaxis: 50 to 100 mg once at "
        "bedtime. Always take with food.",
  ped="Children over 3 months: 3 mg/kg/day in four divided doses for treatment; 1 to 2 mg/kg at "
      "night for prophylaxis. Contraindicated under 3 months of age. Confirm the dose with a "
      "pharmacist or doctor before giving it to a child.",
  maxd="400 mg per day for treatment.",
  forms=["Capsule 50 mg / 100 mg", "Modified-release capsule 100 mg", "Tablet 100 mg",
         "Oral suspension 25 mg/5 mL"],
  se_common=["Nausea", "Vomiting", "Headache", "Dark yellow or brown urine, which is harmless",
             "Loss of appetite", "Dizziness"],
  se_serious=["Acute pulmonary reaction with fever, cough and breathlessness, usually within the first week",
              "Chronic pulmonary fibrosis with long-term prophylactic use, which can be irreversible",
              "Peripheral neuropathy, especially in renal impairment, diabetes, anaemia or vitamin B deficiency",
              "Haemolytic anaemia in glucose-6-phosphate dehydrogenase (G6PD) deficiency",
              "Hepatotoxicity including chronic active hepatitis",
              "Severe hypersensitivity reactions"],
  contra=["Creatinine clearance below 45 mL/min, because urinary concentrations become inadequate "
          "while systemic toxicity rises (some guidance permits short courses down to 30 mL/min)",
          "Infants under 3 months",
          "Pregnancy at term (from 36 weeks), during labour and delivery, because of neonatal haemolysis",
          "Known G6PD deficiency",
          "Previous nitrofurantoin-associated pulmonary or hepatic reaction",
          "Suspected pyelonephritis or any systemic infection"],
  warn="The crucial prescribing rule is renal function: nitrofurantoin needs good kidney function "
       "to concentrate in urine, so it fails to work and becomes more toxic when creatinine "
       "clearance falls below about 45 mL/min, which matters particularly in older patients. Two "
       "distinct lung reactions occur: an acute hypersensitivity pneumonitis in the first week, "
       "which resolves on stopping, and an insidious pulmonary fibrosis with months or years of "
       "prophylactic use, which may not. Anyone on long-term prophylaxis needs periodic review of "
       "lung symptoms, liver function and the continued need for the drug. It must not be used "
       "for a kidney infection, because it does not reach the renal tissue.",
  inter=[("Antacids containing magnesium trisilicate", "Reduce nitrofurantoin absorption; separate doses", "moderate"),
         ("Probenecid and sulfinpyrazone", "Reduce urinary excretion, lowering efficacy and raising systemic toxicity", "moderate"),
         ("Quinolone antibiotics", "Possible antagonism of antibacterial effect", "moderate"),
         ("Live typhoid vaccine", "Inactivated by antibiotics", "moderate")],
  food="Must be taken with food or milk: this substantially improves absorption and greatly "
       "reduces nausea, which is otherwise the commonest reason patients stop it.",
  preg="One of the preferred antibiotics for urinary infection in pregnancy during the first and "
       "second trimesters and into the third, but it should be avoided from about 36 weeks, during "
       "labour and at delivery, because of the risk of haemolytic anaemia in the newborn.",
  lact="Generally compatible with breastfeeding, but avoid in the first month of life and in "
       "infants with G6PD deficiency.",
  organ="Contraindicated below a creatinine clearance of 45 mL/min (some guidance allows short "
        "courses to 30 mL/min). Use with caution in hepatic impairment; stop if liver enzymes "
        "rise.",
  store="Below 25 degrees Celsius in a dry place, protected from light in the original container.",
  od="Overdose causes vomiting, which is partly protective. Treatment is supportive with high "
     "fluid intake; the drug is dialysable.",
  monitor="Clinical response in 48 to 72 hours for cystitis. For long-term prophylaxis: review "
          "every 3 to 6 months with enquiry about cough or breathlessness, liver function tests, "
          "and a check that prophylaxis is still needed.",
  counsel=["Always take it with food or milk; it works better and causes far less nausea",
           "Your urine will turn dark yellow or brown, which is normal",
           "Report any new cough, breathlessness or chest pain straight away",
           "Report numbness or tingling in your hands or feet",
           "It treats bladder infections only; tell your doctor if you develop fever or back pain",
           "If you are on it long term, keep your review appointments"],
  price="Around Rs 60 to 160 for a strip of 10 (100 mg).",
  pregnancy_category="US FDA former category B, avoid at term")

D("cotrimoxazole", "Co-trimoxazole (Sulfamethoxazole + Trimethoprim)",
  cls="Folate synthesis inhibitor combination (sulfonamide plus diaminopyrimidine)",
  atc="J01EE01", rx=True, sched="Schedule H",
  alias=["septran", "bactrim", "tmp-smx", "trimethoprim sulfamethoxazole", "septrin"],
  brands_in=["Septran", "Bactrim", "Ciplin", "Oriprim"],
  brands_gl=["Bactrim", "Septra", "Co-trimoxazole"],
  treats=["Pneumocystis jirovecii pneumonia (treatment and prophylaxis)", "Urinary tract infection",
          "Nocardiosis", "Melioidosis", "Toxoplasmosis (alternative)",
          "MRSA skin and soft tissue infection", "Shigellosis", "Prophylaxis in HIV and transplant patients",
          "Chronic bronchitis exacerbation", "Traveller's diarrhoea"],
  uses="Co-trimoxazole is the treatment and prophylaxis of choice for Pneumocystis pneumonia in "
       "immunocompromised patients, a central part of HIV care. It also treats urinary infections, "
       "community-acquired MRSA skin infections, nocardiosis and melioidosis. In India it remains "
       "an inexpensive and useful option, though resistance in E. coli and Salmonella is now high.",
  moa="A sequential blockade of the bacterial folate pathway. Sulfamethoxazole is a "
      "para-aminobenzoic acid analogue that inhibits dihydropteroate synthase, while trimethoprim "
      "inhibits dihydrofolate reductase at the next step. Blocking two consecutive steps makes the "
      "combination bactericidal where each component alone is only bacteriostatic, and slows the "
      "emergence of resistance. Human cells use preformed dietary folate and have a dihydrofolate "
      "reductase with far lower affinity for trimethoprim, which gives selectivity, though not "
      "complete sparing, hence the folate-related side effects.",
  adult="Standard: 960 mg (double strength: 800 mg sulfamethoxazole plus 160 mg trimethoprim) "
        "twice daily. Urinary infection: 960 mg twice daily for 3 to 7 days. Pneumocystis "
        "treatment: 15 to 20 mg/kg/day of trimethoprim in 3 or 4 divided doses for 21 days. "
        "Pneumocystis prophylaxis: 960 mg once daily or 480 mg daily, or 960 mg three times a week.",
  ped="6 to 12 mg/kg/day of trimethoprim component in two divided doses. Pneumocystis "
      "prophylaxis: 150 mg/m2/day of trimethoprim. Contraindicated under 6 weeks of age. Confirm "
      "the dose with a pharmacist or doctor before giving it to a child.",
  maxd="Guided by the trimethoprim component and indication; high-dose Pneumocystis regimens are "
       "used only under supervision.",
  forms=["Tablet 480 mg (400/80)", "Double-strength tablet 960 mg (800/160)",
         "Suspension 240 mg/5 mL", "Infusion"],
  se_common=["Nausea and vomiting", "Rash, which is common", "Diarrhoea", "Loss of appetite",
             "Headache", "Itching", "Raised serum creatinine without true renal injury"],
  se_serious=["Severe skin reactions: Stevens-Johnson syndrome, toxic epidermal necrolysis, DRESS, "
              "which are more frequent than with most antibiotics",
              "Hyperkalaemia, especially with high doses, renal impairment or ACE inhibitors",
              "Bone marrow suppression: megaloblastic anaemia, neutropenia, thrombocytopenia",
              "Haemolytic anaemia in G6PD deficiency",
              "Acute kidney injury and interstitial nephritis", "Hepatotoxicity",
              "Hypoglycaemia", "Aseptic meningitis", "Kernicterus in neonates"],
  contra=["Sulfonamide or trimethoprim hypersensitivity",
          "Megaloblastic anaemia due to folate deficiency",
          "Severe renal impairment (creatinine clearance under 15 mL/min) unless monitored",
          "Severe hepatic impairment",
          "Infants under 6 weeks of age",
          "Pregnancy at term and the first trimester (relative)",
          "Known G6PD deficiency",
          "Concurrent dofetilide"],
  warn="Three risks deserve emphasis. First, co-trimoxazole causes severe cutaneous adverse "
       "reactions more often than most antibiotics, so any rash during treatment should prompt "
       "stopping the drug and seeking advice rather than continuing. Second, it causes "
       "hyperkalaemia through a trimethoprim effect on the distal tubule, which can be dangerous "
       "when combined with an ACE inhibitor, an ARB, spironolactone or renal impairment, a "
       "combination that has caused sudden deaths in older patients. Third, it rises serum "
       "creatinine by blocking tubular secretion without necessarily harming the kidney, which "
       "can be mistaken for renal injury. Folic acid supplementation reduces the haematological "
       "effects with long-term use.",
  inter=[("ACE inhibitors, ARBs, spironolactone, potassium supplements", "Serious and sometimes fatal hyperkalaemia, particularly in the elderly", "major"),
         ("Warfarin", "Marked potentiation of anticoagulation; INR can rise steeply", "major"),
         ("Methotrexate", "Additive antifolate effect with severe myelosuppression; avoid the combination", "contraindicated"),
         ("Phenytoin", "Raised phenytoin levels", "moderate"),
         ("Sulfonylureas", "Risk of hypoglycaemia", "moderate"),
         ("Ciclosporin", "Reduced ciclosporin levels and additive nephrotoxicity", "moderate"),
         ("Digoxin", "Raised digoxin levels", "moderate"),
         ("Dofetilide", "QT prolongation; contraindicated", "contraindicated"),
         ("Azathioprine", "Additive myelosuppression", "major"),
         ("Amiodarone", "QT prolongation", "major")],
  food="Take with food and a full glass of water; maintain a good fluid intake throughout the "
       "course to reduce the risk of crystalluria.",
  preg="Avoid in the first trimester, where the antifolate effect raises concern about neural "
       "tube defects, and at term, because of the risk of neonatal kernicterus and haemolysis. "
       "If used in pregnancy, give folic acid supplementation.",
  lact="Avoid in the first month of life, in premature infants, in jaundiced infants and in G6PD "
       "deficiency; otherwise generally considered acceptable.",
  organ="Renal impairment: halve the dose if creatinine clearance is 15 to 30 mL/min; avoid below "
        "15 mL/min unless levels can be monitored. Avoid in severe hepatic impairment.",
  store="Below 25 degrees Celsius, protected from light. Shake suspension before use.",
  od="Overdose causes nausea, vomiting, dizziness, confusion and bone marrow suppression, and can "
     "cause crystalluria and renal failure. Treatment includes fluids, alkalinisation of urine, "
     "folinic acid (calcium folinate) for marrow suppression, and haemodialysis in severe cases.",
  monitor="Full blood count and electrolytes, especially potassium, in prolonged courses, in the "
          "elderly and in anyone on an ACE inhibitor or ARB; renal and liver function; and prompt "
          "review of any rash. Consider folic acid 5 mg weekly with long-term use.",
  counsel=["Stop the tablets and contact your doctor immediately if you develop any rash, mouth "
           "ulcers, blistering or peeling skin",
           "Drink plenty of water throughout the course",
           "Take it with food",
           "Tell your doctor if you take blood pressure tablets, water tablets or warfarin",
           "Report unusual bruising, sore throat, fever or extreme tiredness",
           "Finish the course and attend any blood test appointments"],
  price="Around Rs 15 to 45 for a strip of 10 (960 mg).",
  pregnancy_category="US FDA former category C, D at term")

D("clarithromycin", "Clarithromycin",
  cls="Macrolide antibiotic",
  atc="J01FA09", rx=True, sched="Schedule H",
  alias=["claribid", "biaxin", "crixan"],
  brands_in=["Claribid", "Crixan", "Clarimac", "Monoclar"],
  brands_gl=["Biaxin", "Klaricid"],
  treats=["Helicobacter pylori eradication", "Community-acquired pneumonia", "Atypical pneumonia",
          "Pharyngitis and tonsillitis", "Sinusitis", "Otitis media",
          "Skin and soft tissue infection", "Mycobacterium avium complex infection"],
  uses="Clarithromycin is a key component of triple therapy for Helicobacter pylori eradication in "
       "peptic ulcer disease, and treats respiratory tract infections including atypical pneumonia, "
       "sinusitis, pharyngitis and skin infections. It is used in mycobacterial infections such as "
       "Mycobacterium avium complex and in some leprosy regimens.",
  moa="Binds the 50S ribosomal subunit, blocking translocation and inhibiting bacterial protein "
      "synthesis, which is bacteriostatic. Its 14-hydroxy metabolite is also active and adds "
      "activity against Haemophilus influenzae. Clarithromycin is a potent inhibitor of CYP3A4 and "
      "of P-glycoprotein, which is the source of its many and sometimes dangerous drug "
      "interactions.",
  adult="250 to 500 mg twice daily, or modified release 500 mg once daily. Helicobacter pylori: "
        "500 mg twice daily for 14 days with amoxicillin and a proton pump inhibitor. Usual course "
        "7 to 14 days.",
  ped="15 mg/kg/day in two divided doses, maximum 500 mg twice daily. Confirm the dose with a "
      "pharmacist or doctor before giving it to a child.",
  maxd="1 g per day.",
  forms=["Tablet 250 mg / 500 mg", "Modified-release tablet 500 mg", "Dry syrup 125 mg/5 mL",
         "Injection 500 mg"],
  se_common=["Bitter or metallic taste, which is characteristic and often troublesome",
             "Nausea", "Diarrhoea", "Abdominal pain", "Headache", "Altered smell"],
  se_serious=["QT prolongation and torsades de pointes",
              "Hepatotoxicity including cholestatic hepatitis and rare hepatic failure",
              "Clostridioides difficile colitis",
              "Severe drug interactions through CYP3A4 inhibition, including statin-induced rhabdomyolysis and colchicine toxicity",
              "Increased cardiovascular mortality reported with use in coronary artery disease",
              "Severe skin reactions and DRESS", "Hypoglycaemia with sulfonylureas",
              "Myasthenia gravis exacerbation", "Confusion and hallucinations, mainly in the elderly"],
  contra=["Macrolide hypersensitivity",
          "Concurrent use of simvastatin or lovastatin (rhabdomyolysis risk)",
          "Concurrent ergot alkaloids (ergotism)",
          "Concurrent terfenadine, astemizole, cisapride, pimozide (arrhythmia)",
          "Concurrent colchicine in renal or hepatic impairment (fatal toxicity reported)",
          "History of QT prolongation or ventricular arrhythmia",
          "Electrolyte disturbance with low potassium or magnesium",
          "Severe hepatic impairment with renal impairment",
          "Pregnancy (relative)"],
  warn="Clarithromycin's interaction profile is its defining hazard: as a strong CYP3A4 inhibitor "
       "it can raise levels of statins to the point of rhabdomyolysis, of colchicine to fatal "
       "toxicity in renal impairment, of calcium channel blockers causing profound hypotension and "
       "renal failure in the elderly, and of many other drugs. Every concurrent medicine must be "
       "checked before prescribing. It also prolongs the QT interval, and observational data have "
       "suggested increased cardiovascular mortality when used in patients with coronary artery "
       "disease, so azithromycin or another agent is often preferred in that group. The persistent "
       "bitter taste is the commonest reason patients stop taking it.",
  inter=[("Simvastatin and lovastatin", "Severe rise in statin levels with rhabdomyolysis; contraindicated. Atorvastatin should be dose-reduced and rosuvastatin or pravastatin preferred", "contraindicated"),
         ("Colchicine", "Potentially fatal colchicine toxicity, especially with renal impairment", "contraindicated"),
         ("Ergot alkaloids", "Acute ergotism with vasospasm and ischaemia", "contraindicated"),
         ("Calcium channel blockers such as amlodipine, verapamil, diltiazem", "Profound hypotension, bradycardia and acute kidney injury, particularly in the elderly", "major"),
         ("Warfarin", "Marked rise in INR and bleeding risk", "major"),
         ("Digoxin", "Raised digoxin levels and toxicity", "major"),
         ("Midazolam and other benzodiazepines", "Prolonged and deepened sedation", "major"),
         ("Ciclosporin and tacrolimus", "Raised levels and nephrotoxicity", "major"),
         ("QT-prolonging drugs", "Additive torsades risk", "major"),
         ("Sulfonylureas and insulin", "Risk of severe hypoglycaemia", "moderate"),
         ("Rifampicin", "Reduces clarithromycin levels markedly", "moderate"),
         ("Theophylline", "Raised theophylline levels", "moderate")],
  food="Immediate-release tablets can be taken with or without food; modified-release tablets "
       "should be taken with food. Avoid grapefruit juice, which adds to CYP3A4 inhibition.",
  preg="Generally avoided in pregnancy, particularly in the first trimester, where some data "
       "suggest a possible increase in miscarriage and malformation. Azithromycin or amoxicillin "
       "are preferred.",
  lact="Small amounts pass into milk; generally considered acceptable but azithromycin is often "
       "preferred.",
  organ="Renal impairment: halve the dose if creatinine clearance is below 30 mL/min. Avoid in "
        "severe hepatic impairment, particularly if renal function is also impaired.",
  store="Below 25 to 30 degrees Celsius in a dry place. Reconstituted suspension should not be "
        "refrigerated (it becomes very viscous) and should be used within 14 days.",
  od="Overdose causes nausea, vomiting, diarrhoea, abdominal pain and, in large ingestions, "
     "altered mental state and QT prolongation. Treatment is supportive; not removed by dialysis.",
  monitor="Clinical response, liver function, ECG and electrolytes in patients at cardiac risk, "
          "and INR in patients on warfarin. Review every concurrent drug for interactions before "
          "starting.",
  counsel=["A bitter metallic taste is common and goes when the course ends",
           "Tell your doctor or pharmacist every other medicine you take, including statins and heart tablets",
           "Avoid grapefruit juice",
           "Report palpitations, fainting, severe muscle pain or weakness, or yellowing of the eyes",
           "Finish the course, especially if it is for a stomach ulcer infection"],
  price="Around Rs 120 to 300 for a strip of 10 (500 mg).",
  pregnancy_category="US FDA former category C")

D("clindamycin", "Clindamycin",
  cls="Lincosamide antibiotic",
  atc="J01FF01", rx=True, sched="Schedule H",
  alias=["dalacin", "clindac", "cleocin"],
  brands_in=["Dalacin C", "Clindac A (topical)", "Clincin", "Clindamac"],
  brands_gl=["Cleocin", "Dalacin"],
  treats=["Dental and odontogenic infection", "Skin and soft tissue infection including MRSA",
          "Necrotising fasciitis (with other agents)", "Aspiration pneumonia and lung abscess",
          "Bacterial vaginosis (topical)", "Acne vulgaris (topical)",
          "Toxoplasmosis and Pneumocystis (alternative regimens)", "Osteomyelitis",
          "Endocarditis prophylaxis in penicillin allergy"],
  uses="Clindamycin covers Gram-positive organisms including community-acquired MRSA and most "
       "anaerobes, which makes it valuable for dental infections, skin and soft tissue infections, "
       "aspiration pneumonia, lung abscess and bone infection, and as an alternative for "
       "endocarditis prophylaxis in penicillin-allergic patients. Its ability to suppress toxin "
       "production makes it an adjunct in necrotising soft tissue infection and toxic shock. "
       "Topical clindamycin is widely used for acne and bacterial vaginosis.",
  moa="Binds the 50S ribosomal subunit at a site overlapping the macrolide binding site and "
      "inhibits peptide bond formation, which is bacteriostatic. It also suppresses bacterial "
      "toxin synthesis and protein A and M protein expression in streptococci, an effect "
      "independent of killing that underlies its use in toxin-mediated disease. It penetrates bone "
      "and abscesses well but does not cross the blood-brain barrier.",
  adult="Oral: 150 to 450 mg every 6 hours. Intravenous: 600 to 900 mg every 8 hours. Dental "
        "infection: 300 mg every 6 to 8 hours. Endocarditis prophylaxis: 600 mg as a single dose. "
        "Topical gel or lotion for acne: apply twice daily. Vaginal cream: one applicator at "
        "bedtime for 3 to 7 days. Always take oral capsules with a full glass of water.",
  ped="Oral: 8 to 25 mg/kg/day in three or four divided doses. Intravenous: 20 to 40 mg/kg/day in "
      "three or four divided doses. Confirm the dose with a pharmacist or doctor before giving it "
      "to a child.",
  maxd="1.8 g per day orally; 2.7 g per day intravenously, up to 4.8 g in life-threatening "
       "infection.",
  forms=["Capsule 150 mg / 300 mg", "Injection 150 mg/mL", "Topical gel or lotion 1 percent",
         "Vaginal cream 2 percent", "Oral solution"],
  se_common=["Diarrhoea, which is frequent", "Nausea", "Vomiting", "Abdominal pain",
             "Metallic taste", "Rash", "Local irritation or dryness with topical use"],
  se_serious=["Clostridioides difficile associated diarrhoea and pseudomembranous colitis, for which "
              "clindamycin carries the highest risk of any commonly used antibiotic",
              "Oesophageal irritation and ulceration if swallowed without water",
              "Severe skin reactions including Stevens-Johnson syndrome, toxic epidermal necrolysis and DRESS",
              "Hepatotoxicity", "Neutropenia and thrombocytopenia",
              "Anaphylaxis", "Cardiac arrest with rapid intravenous injection"],
  contra=["Clindamycin or lincomycin hypersensitivity",
          "History of antibiotic-associated colitis (relative)",
          "Inflammatory bowel disease (caution)"],
  warn="Clindamycin is the classic cause of Clostridioides difficile colitis, which can develop "
       "during treatment or weeks afterwards and can be severe or fatal. Any diarrhoea that is "
       "persistent, watery, bloody, or accompanied by fever or abdominal pain must be reported "
       "promptly and the drug stopped; antimotility drugs such as loperamide should be avoided "
       "because they can worsen the colitis. Capsules must be swallowed with a full glass of water "
       "while upright, as they can cause oesophageal ulceration. Intravenous clindamycin must be "
       "infused slowly, never given as a rapid bolus.",
  boxed="Clostridioides difficile associated diarrhoea and colitis, including fatal cases, have "
        "been reported with clindamycin. It should be reserved for serious infections where less "
        "toxic antimicrobials are inappropriate.",
  inter=[("Neuromuscular blocking agents", "Enhanced neuromuscular blockade; relevant during anaesthesia", "major"),
         ("Erythromycin and macrolides", "Antagonism at overlapping ribosomal binding sites; avoid combining", "moderate"),
         ("Loperamide and other antimotility drugs", "Can worsen C. difficile colitis; avoid if diarrhoea develops", "major"),
         ("Strong CYP3A4 inducers such as rifampicin", "Reduce clindamycin levels", "moderate"),
         ("Strong CYP3A4 inhibitors", "Raise clindamycin levels", "moderate")],
  food="Take capsules with a full glass of water, sitting or standing, to avoid oesophageal "
       "irritation. Food can be taken with it and does not materially affect absorption.",
  preg="Considered acceptable in pregnancy when indicated; used for bacterial vaginosis and for "
       "group B streptococcus prophylaxis in penicillin-allergic women.",
  lact="Passes into milk; generally considered acceptable but monitor the infant for diarrhoea or "
       "blood in the stool.",
  organ="No dose adjustment in renal impairment. Reduce dose and monitor in severe hepatic "
        "impairment.",
  store="Below 25 to 30 degrees Celsius. Do not refrigerate the oral solution, which thickens. "
        "Keep topical preparations away from the eyes and mucous membranes.",
  od="Overdose is not well characterised; expect gastrointestinal effects. Treatment is "
     "supportive; haemodialysis is ineffective.",
  monitor="Bowel habit throughout and after the course, full blood count and liver function with "
          "prolonged use, and clinical response.",
  counsel=["Report diarrhoea at once, especially if it is watery, bloody or comes with fever; do not take an anti-diarrhoeal",
           "Swallow capsules with a full glass of water and stay upright for a while",
           "Diarrhoea can start even weeks after finishing the course; mention the antibiotic to any doctor you see",
           "For acne gel, expect several weeks before improvement and keep it out of the eyes",
           "Finish the full course"],
  price="Around Rs 150 to 400 for a strip of 10 (300 mg); topical gel about Rs 90 to 150.",
  pregnancy_category="US FDA former category B")

D("linezolid", "Linezolid",
  cls="Oxazolidinone antibiotic",
  atc="J01XX08", rx=True, sched="Schedule H",
  alias=["linospan", "zyvox", "lizolid"],
  brands_in=["Linospan", "Lizolid", "Linid", "Linoxide"],
  brands_gl=["Zyvox"],
  treats=["MRSA infection", "Vancomycin-resistant enterococcal infection",
          "Hospital-acquired and community-acquired pneumonia with resistant Gram-positives",
          "Complicated skin and soft tissue infection", "Diabetic foot infection",
          "Drug-resistant tuberculosis (second-line)", "Bone and joint infection"],
  uses="Linezolid is reserved for serious infections caused by resistant Gram-positive bacteria, "
       "notably MRSA and vancomycin-resistant enterococci, and is used in complicated skin "
       "infections, diabetic foot infection, resistant pneumonia and bone infection. It is also an "
       "important second-line drug in multidrug- and extensively drug-resistant tuberculosis. Its "
       "near-complete oral bioavailability means intravenous and oral doses are identical, which "
       "allows early discharge on oral therapy.",
  moa="Binds the 23S portion of the 50S ribosomal subunit and prevents formation of the 70S "
      "initiation complex, blocking bacterial protein synthesis at the very first step. This "
      "unique binding site means no cross-resistance with other protein synthesis inhibitors. It "
      "is bacteriostatic against enterococci and staphylococci and bactericidal against "
      "streptococci. Linezolid is also a weak reversible monoamine oxidase inhibitor, which is the "
      "source of its serotonergic and tyramine interactions.",
  adult="600 mg every 12 hours, orally or intravenously, for 10 to 14 days (up to 28 days for "
        "some indications). Drug-resistant tuberculosis: 600 mg once daily, sometimes reduced to "
        "300 mg daily for tolerability, under specialist supervision for many months.",
  ped="Children: 10 mg/kg every 8 hours (every 12 hours in those over 12 years), maximum 600 mg "
      "per dose. Confirm the dose with a specialist before giving it to a child.",
  maxd="1.2 g per day.",
  forms=["Tablet 600 mg", "Infusion 600 mg/300 mL", "Oral suspension 100 mg/5 mL"],
  se_common=["Nausea", "Diarrhoea", "Headache", "Taste disturbance", "Tongue discoloration",
             "Oral or vaginal candidiasis", "Dizziness"],
  se_serious=["Thrombocytopenia and anaemia, which are dose and duration dependent and common "
              "after about 2 weeks of treatment",
              "Myelosuppression with pancytopenia",
              "Peripheral neuropathy, which may be irreversible, and optic neuropathy with vision "
              "loss, both seen with courses beyond 28 days",
              "Serotonin syndrome with serotonergic drugs",
              "Lactic acidosis", "Hypertensive crisis with tyramine-rich food or sympathomimetics",
              "Hypoglycaemia in diabetic patients", "Clostridioides difficile colitis",
              "Seizures"],
  contra=["Linezolid hypersensitivity",
          "Concurrent or recent (within 2 weeks) monoamine oxidase inhibitor use",
          "Uncontrolled hypertension, phaeochromocytoma, thyrotoxicosis or carcinoid (unless monitored)",
          "Concurrent serotonergic drugs unless the benefit is judged to outweigh the risk and the patient is monitored"],
  warn="Three issues govern linezolid use. Haematological toxicity, chiefly thrombocytopenia, "
       "appears after about 2 weeks and requires weekly full blood counts throughout treatment. "
       "Neuropathy, both peripheral and optic, is the limiting toxicity of long courses such as "
       "those used in drug-resistant tuberculosis, and any visual blurring, colour vision change "
       "or numbness demands immediate review, since optic neuropathy can cause permanent vision "
       "loss. Third, linezolid is a weak MAO inhibitor: combining it with an SSRI, SNRI, "
       "tramadol, triptan or pethidine risks serotonin syndrome, and tyramine-rich foods or "
       "decongestants risk a hypertensive reaction. These interactions are easily overlooked "
       "because linezolid is thought of purely as an antibiotic. It should be reserved for "
       "resistant organisms; its casual use in India for ordinary infections both wastes a "
       "last-line drug and exposes patients to real toxicity.",
  inter=[("SSRIs, SNRIs, tricyclics, mirtazapine, trazodone", "Serotonin syndrome; avoid or monitor very closely with antidepressant washout where feasible", "major"),
         ("Tramadol, pethidine, fentanyl", "Serotonin syndrome", "major"),
         ("Monoamine oxidase inhibitors", "Contraindicated; severe hypertensive and serotonergic reactions", "contraindicated"),
         ("Triptans such as sumatriptan", "Serotonin syndrome", "major"),
         ("Sympathomimetics: pseudoephedrine, phenylephrine, dopamine, adrenaline", "Exaggerated pressor response and hypertensive crisis", "major"),
         ("Tyramine-rich foods: aged cheese, soy sauce, tap beer, fermented foods", "Hypertensive reaction; limit intake to under 100 mg tyramine per meal", "moderate"),
         ("Rifampicin", "Reduces linezolid exposure substantially", "moderate"),
         ("Insulin and oral hypoglycaemics", "Risk of hypoglycaemia", "moderate")],
  food="Can be taken with or without food. Limit tyramine-rich foods such as aged cheeses, "
       "fermented soy products, soy sauce, draught beer and red wine.",
  preg="Limited human data; use only if clearly needed and no alternative exists.",
  lact="Limited data; generally avoided, or the infant monitored closely if treatment is essential.",
  organ="No dose adjustment in renal impairment, though metabolites accumulate; give after "
        "dialysis. No adjustment in mild to moderate hepatic impairment; data lacking in severe "
        "disease.",
  store="Below 25 degrees Celsius, protected from light and moisture. Keep infusion bags in the "
        "overwrap until use.",
  od="Overdose experience is limited; supportive care is recommended. Haemodialysis removes about "
     "30 percent of a dose.",
  monitor="Weekly full blood count throughout treatment, and more often with pre-existing "
          "cytopenias or courses beyond 2 weeks. For long courses, baseline and periodic visual "
          "acuity and colour vision testing, and direct enquiry about numbness or tingling. Blood "
          "pressure, blood glucose in diabetes, and lactate if unexplained acidosis or vomiting "
          "develops.",
  counsel=["Attend every blood test; this medicine can lower your platelets and blood count",
           "Report any blurred vision, change in colour vision or numbness and tingling immediately",
           "Tell your doctor about any antidepressant, migraine or strong painkiller you take",
           "Avoid aged cheese, soy sauce, fermented foods and draught beer during the course",
           "Avoid over-the-counter decongestants",
           "Finish the course and keep your follow-up appointments"],
  price="Around Rs 400 to 900 for a strip of 10 (600 mg).",
  pregnancy_category="US FDA former category C")

D("vancomycin", "Vancomycin",
  cls="Glycopeptide antibiotic",
  atc="J01XA01", rx=True, sched="Schedule H",
  alias=["vanco", "vancocin"],
  brands_in=["Vancocin CP", "Vancomycin HCl", "Vanlid"],
  brands_gl=["Vancocin", "Firvanq"],
  treats=["MRSA bacteraemia and endocarditis", "Severe MRSA pneumonia and skin infection",
          "Clostridioides difficile colitis (oral)", "Febrile neutropenia with Gram-positive cover",
          "Meningitis caused by resistant pneumococcus", "Bone and joint infection",
          "Surgical prophylaxis in penicillin allergy"],
  uses="Intravenous vancomycin is a mainstay for serious MRSA infections including bacteraemia, "
       "endocarditis, pneumonia and bone infection, and for severe Gram-positive infection in "
       "penicillin-allergic patients. Oral vancomycin is not absorbed and is used specifically to "
       "treat Clostridioides difficile colitis in the gut lumen, where it is now first-line for "
       "severe disease.",
  moa="Binds with high affinity to the D-alanyl-D-alanine terminus of peptidoglycan precursors, "
      "sterically blocking transglycosylation and transpeptidation and so preventing cell wall "
      "polymerisation. It is bactericidal against most Gram-positive organisms but acts slowly. "
      "Resistance in enterococci arises from substitution to D-alanyl-D-lactate, which lowers "
      "binding affinity a thousand-fold. The molecule is too large to cross the Gram-negative "
      "outer membrane, hence no Gram-negative activity, and it is not absorbed from the gut.",
  adult="Intravenous: 15 to 20 mg/kg every 8 to 12 hours based on actual body weight, often with "
        "a loading dose of 25 to 30 mg/kg in severe infection, then adjusted to achieve a trough "
        "of 10 to 20 mg/L or an AUC/MIC of 400 to 600. Infuse each dose over at least 60 minutes. "
        "Oral for C. difficile: 125 mg four times daily for 10 days, increased to 500 mg four "
        "times daily in fulminant disease.",
  ped="Intravenous: 40 to 60 mg/kg/day in three or four divided doses, with therapeutic drug "
      "monitoring. Neonatal dosing depends on gestational and postnatal age. Specialist "
      "supervision required.",
  maxd="Guided by therapeutic drug monitoring rather than a fixed ceiling; commonly up to 2 g per "
       "dose and 4 g per day with careful monitoring.",
  forms=["Injection 500 mg / 1 g vials", "Capsule 125 mg / 250 mg (oral, for C. difficile)",
         "Oral solution"],
  se_common=["Infusion-related flushing of the face and upper body with rapid infusion "
             "(vancomycin flushing reaction, formerly red man syndrome)",
             "Phlebitis at the infusion site", "Nausea", "Taste disturbance (oral)",
             "Fever and chills"],
  se_serious=["Nephrotoxicity, particularly with high troughs, prolonged therapy, or combined with piperacillin-tazobactam or an aminoglycoside",
              "Ototoxicity with hearing loss and tinnitus, usually irreversible",
              "Vancomycin flushing reaction, which can include hypotension and, rarely, cardiac arrest with very rapid infusion",
              "Neutropenia and thrombocytopenia",
              "DRESS and linear IgA bullous dermatosis",
              "Clostridioides difficile infection (with intravenous use)"],
  contra=["Vancomycin hypersensitivity",
          "Previous hearing loss attributed to vancomycin (relative)"],
  warn="Vancomycin must be infused slowly over at least an hour: faster infusion releases "
       "histamine and causes the flushing reaction with itching, erythema of the face and trunk "
       "and sometimes hypotension, which is an infusion-rate problem rather than a true allergy "
       "and usually allows treatment to continue at a slower rate with an antihistamine. Dosing "
       "must be individualised by weight and renal function with therapeutic drug monitoring, "
       "because both underdosing (treatment failure in MRSA bacteraemia) and overdosing "
       "(nephrotoxicity and ototoxicity) carry serious consequences. The combination of "
       "vancomycin with piperacillin-tazobactam is associated with a notably higher rate of acute "
       "kidney injury than vancomycin with other beta-lactams. Oral and intravenous vancomycin "
       "are not interchangeable: oral is not absorbed and treats only gut infection, while "
       "intravenous does not reach the gut lumen and cannot treat C. difficile colitis.",
  inter=[("Aminoglycosides such as gentamicin and amikacin", "Additive nephrotoxicity and ototoxicity", "major"),
         ("Piperacillin-tazobactam", "Substantially increased risk of acute kidney injury", "major"),
         ("Loop diuretics", "Additive ototoxicity and nephrotoxicity", "moderate"),
         ("Amphotericin B, ciclosporin, contrast media, NSAIDs", "Additive nephrotoxicity", "major"),
         ("Neuromuscular blocking agents", "Enhanced blockade", "moderate"),
         ("Anaesthetic agents", "Increased risk of infusion reactions and hypotension during anaesthesia", "moderate")],
  food="Intravenous use is unaffected by food. Oral capsules for C. difficile can be taken with "
       "or without food.",
  preg="Used when needed for serious infection; crosses the placenta. Monitor levels carefully to "
       "minimise fetal exposure to high concentrations.",
  lact="Poorly absorbed from the infant gut, so breastfeeding is generally considered acceptable.",
  organ="Renal impairment: the interval must be extended substantially and dosing guided entirely "
        "by levels; in anuric patients a dose may last several days. No hepatic adjustment needed.",
  store="Dry vials below 25 degrees Celsius. Reconstituted and diluted solutions should be used "
        "promptly or refrigerated per the label. Oral solution requires refrigeration.",
  od="Overdose increases the risk of nephrotoxicity and ototoxicity. Treatment is supportive with "
     "maintenance of renal function; high-flux haemodialysis and haemoperfusion remove modest "
     "amounts.",
  monitor="Serum vancomycin trough or AUC-guided levels, serum creatinine and urine output at "
          "least every 2 to 3 days and daily in unstable patients, full blood count weekly, and "
          "enquiry about tinnitus or hearing change. Audiometry for prolonged courses in at-risk "
          "patients.",
  counsel=["The flushing and itching that can occur during the drip is caused by infusing it too "
           "quickly and can usually be managed by slowing the infusion",
           "Blood tests are needed to get the dose exactly right; they are not optional",
           "Report any ringing in the ears, hearing change or dizziness immediately",
           "Report a big drop in urine output",
           "Capsules taken by mouth treat only a bowel infection and do not treat infection elsewhere"],
  price="Around Rs 150 to 500 per 500 mg vial; oral capsules are considerably more expensive.",
  pregnancy_category="US FDA former category C")

D("gentamicin", "Gentamicin",
  cls="Aminoglycoside antibiotic",
  atc="J01GB03", rx=True, sched="Schedule H",
  alias=["genticyn", "garamycin", "gentamycin"],
  brands_in=["Genticyn", "Gentasporin", "Garamycin", "Gentacip"],
  brands_gl=["Garamycin", "Gentak"],
  treats=["Gram-negative sepsis", "Pyelonephritis and complicated urinary infection",
          "Neonatal sepsis", "Infective endocarditis (synergy with a beta-lactam)",
          "Intra-abdominal infection", "Bacterial conjunctivitis and skin infection (topical)",
          "Febrile neutropenia", "Pseudomonas infection"],
  uses="Gentamicin is a potent, inexpensive antibiotic against aerobic Gram-negative bacilli "
       "including Pseudomonas, used in Gram-negative sepsis, kidney infection, neonatal sepsis and "
       "intra-abdominal infection, usually combined with a beta-lactam. Low-dose gentamicin is "
       "added to a beta-lactam for synergy in enterococcal and staphylococcal endocarditis. "
       "Topical preparations treat eye and skin infections.",
  moa="Binds irreversibly to the 30S ribosomal subunit, causing misreading of messenger RNA and "
      "premature termination of protein synthesis, and also damages the bacterial cell membrane. "
      "Killing is concentration-dependent and rapid, with a prolonged post-antibiotic effect, "
      "which is the rationale for once-daily high-dose regimens. Uptake into bacteria is "
      "oxygen-dependent, so aminoglycosides are inactive against anaerobes and work poorly in "
      "acidic abscess cavities. Accumulation in renal proximal tubular cells and in cochlear and "
      "vestibular hair cells explains the dose-limiting toxicities.",
  adult="Once-daily (extended-interval) regimen: 5 to 7 mg/kg once daily, adjusted by levels. "
        "Conventional regimen: 3 to 5 mg/kg/day in three divided doses. Endocarditis synergy: 1 "
        "mg/kg every 8 hours or 3 mg/kg once daily. Courses should be kept as short as possible, "
        "ideally under 7 days. Dosing uses adjusted body weight in obesity.",
  ped="Children: 5 to 7.5 mg/kg/day once daily or in divided doses, guided by levels. Neonatal "
      "dosing depends on gestational and postnatal age and requires specialist calculation and "
      "monitoring.",
  maxd="Determined by therapeutic drug monitoring rather than a fixed ceiling.",
  forms=["Injection 40 mg/mL (2 mL ampoule), 80 mg, 20 mg paediatric", "Eye drops 0.3 percent",
         "Eye ointment", "Topical cream 0.1 percent"],
  se_common=["Nausea", "Vomiting", "Rash", "Injection site discomfort",
             "Transient rise in serum creatinine"],
  se_serious=["Nephrotoxicity, usually non-oliguric and reversible if detected early",
              "Irreversible ototoxicity: cochlear damage causing permanent high-frequency hearing "
              "loss, and vestibular damage causing permanent imbalance and oscillopsia",
              "Neuromuscular blockade and respiratory paralysis, especially with magnesium or "
              "neuromuscular blockers or in myasthenia gravis",
              "Hypomagnesaemia, hypokalaemia and hypocalcaemia",
              "Fetal ototoxicity with use in pregnancy", "Anaphylaxis"],
  contra=["Aminoglycoside hypersensitivity", "Myasthenia gravis",
          "Pregnancy, except where no alternative exists",
          "Pre-existing significant hearing or vestibular loss (relative)",
          "Concurrent use of other ototoxic or nephrotoxic drugs where avoidable"],
  warn="Ototoxicity is the most consequential risk because it is permanent: cochlear damage "
       "causes irreversible high-frequency hearing loss and vestibular damage causes lasting "
       "imbalance that can be profoundly disabling. It is related to cumulative exposure and "
       "duration, so courses must be as short as possible, levels monitored, and any tinnitus, "
       "hearing change, dizziness or unsteadiness treated as a reason to stop. Nephrotoxicity is "
       "usually reversible but demands at least alternate-day creatinine measurement. Trough "
       "levels matter more than peaks for toxicity, which is why once-daily dosing, allowing a "
       "long drug-free interval, is both effective and less toxic than divided dosing. Patients "
       "with mitochondrial 12S rRNA mutations can lose hearing after a single dose, so a family "
       "history of aminoglycoside-related deafness is important to ask about.",
  boxed="Potential for ototoxicity and nephrotoxicity; neuromuscular blockade and respiratory "
        "paralysis; avoid concurrent or sequential use of other neurotoxic or nephrotoxic drugs; "
        "monitor renal and eighth cranial nerve function; aminoglycosides cross the placenta and "
        "can cause irreversible bilateral congenital deafness.",
  inter=[("Vancomycin", "Additive nephrotoxicity and ototoxicity", "major"),
         ("Loop diuretics such as furosemide", "Markedly increased ototoxicity", "major"),
         ("Amphotericin B, ciclosporin, cisplatin, contrast media, NSAIDs", "Additive nephrotoxicity", "major"),
         ("Neuromuscular blocking agents and magnesium sulphate", "Potentiated neuromuscular blockade with risk of respiratory paralysis", "major"),
         ("Beta-lactams", "Synergy is used deliberately, but the drugs are physically incompatible and must not be mixed in the same syringe or line", "moderate"),
         ("Cephalosporins", "Possible additive nephrotoxicity", "moderate")],
  food="Not applicable for injection. Topical and ophthalmic use is unaffected by food.",
  preg="Avoid in pregnancy. Aminoglycosides cross the placenta and have caused irreversible "
       "congenital bilateral deafness. Use only for life-threatening infection with no "
       "alternative.",
  lact="Poorly absorbed orally by the infant; breastfeeding is generally considered acceptable.",
  organ="Renal impairment: the dosing interval must be extended substantially and dosing guided "
        "entirely by levels; many clinicians avoid aminoglycosides altogether in significant "
        "renal impairment. No hepatic adjustment.",
  store="Below 25 degrees Celsius, protected from light. Discard eye drops 4 weeks after opening.",
  od="Overdose increases nephrotoxicity, ototoxicity and neuromuscular blockade. Treatment is "
     "supportive; haemodialysis effectively removes gentamicin and is used in severe overdose or "
     "renal failure. Calcium salts can reverse neuromuscular blockade.",
  monitor="Serum gentamicin levels (pre-dose trough and, for conventional dosing, peak), serum "
          "creatinine and electrolytes at baseline and at least every 2 to 3 days, urine output, "
          "magnesium, and direct enquiry about tinnitus, hearing change, dizziness or "
          "unsteadiness at every review. Baseline audiometry for courses expected to exceed a "
          "week.",
  counsel=["Tell the team immediately if you notice ringing in the ears, any change in hearing, "
           "dizziness or unsteadiness on your feet; these can become permanent",
           "Blood tests to measure the drug level and your kidney function are essential",
           "Report a drop in how much urine you pass",
           "Mention any family history of deafness after antibiotics",
           "Courses are kept deliberately short for your safety"],
  price="Around Rs 10 to 30 per 80 mg ampoule; eye drops about Rs 20 to 40.",
  pregnancy_category="US FDA former category D")
