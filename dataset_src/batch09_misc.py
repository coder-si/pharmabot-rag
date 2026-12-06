"""Batch 09 - Urology, gout, haematinics, vitamins, dermatology, emergency and women's health."""
from _schema import D

D("tamsulosin", "Tamsulosin",
  cls="Selective alpha-1A adrenergic blocker", atc="G04CA02", rx=True, sched="Schedule H",
  alias=["urimax", "flomax", "veltam"],
  brands_in=["Urimax", "Veltam", "Contiflo", "Urotone"], brands_gl=["Flomax", "Flomaxtra"],
  treats=["Benign prostatic hyperplasia with lower urinary tract symptoms",
          "Medical expulsive therapy for ureteric stones", "Acute urinary retention (with catheter removal trial)",
          "Chronic prostatitis and chronic pelvic pain"],
  uses="Tamsulosin relieves the urinary symptoms of an enlarged prostate, improving flow and "
       "reducing hesitancy, straining, frequency and nocturia within days. It is also used to help "
       "lower ureteric stones pass and to improve the chance of successful voiding after a trial "
       "without catheter in acute retention. It relieves symptoms but does not shrink the prostate, "
       "so a 5-alpha reductase inhibitor such as finasteride or dutasteride is added when the "
       "gland is large.",
  moa="Selectively blocks alpha-1A adrenergic receptors, which predominate in the prostatic "
      "stroma, capsule and bladder neck, relaxing the smooth muscle there and reducing dynamic "
      "outflow obstruction. Its relative uroselectivity over the alpha-1B receptors found in "
      "vascular smooth muscle means it causes less postural hypotension than non-selective alpha "
      "blockers such as prazosin, although the effect is not absolute.",
  adult="0.4 mg once daily, taken 30 minutes after the same meal each day; may be increased to "
        "0.8 mg daily if the response is inadequate. The modified-release formulation must be "
        "swallowed whole.",
  ped="Not indicated in children.",
  maxd="0.8 mg per day.",
  forms=["Modified-release capsule or tablet 0.4 mg", "Combination with dutasteride, finasteride, "
         "solifenacin or tadalafil"],
  se_common=["Dizziness", "Retrograde or absent ejaculation, which is common and reversible",
             "Headache", "Rhinitis and nasal congestion", "Postural hypotension",
             "Fatigue", "Palpitations"],
  se_serious=["Intraoperative floppy iris syndrome during cataract surgery, which can complicate "
              "the operation and must be disclosed to the ophthalmologist beforehand",
              "Syncope, particularly with the first dose or a dose increase",
              "Priapism (rare)", "Severe hypotension with phosphodiesterase-5 inhibitors",
              "Angioedema and severe skin reactions (rare)"],
  contra=["History of orthostatic hypotension", "Severe hepatic impairment",
          "Tamsulosin hypersensitivity",
          "Caution with concurrent phosphodiesterase-5 inhibitors and other alpha blockers"],
  warn="Anyone taking tamsulosin who is due to have cataract surgery must tell the eye surgeon, "
       "because alpha blockade causes intraoperative floppy iris syndrome, which raises the risk of "
       "surgical complications and can be managed if known in advance; the effect persists for "
       "months after stopping, so the history matters even if the drug has been discontinued. "
       "First-dose dizziness and syncope are reduced by taking it after food at night. Before "
       "starting treatment for presumed prostatic symptoms, prostate cancer should be excluded by "
       "examination and PSA where appropriate, since tamsulosin relieves symptoms and could delay "
       "a cancer diagnosis. Retrograde ejaculation is common, harmless and reversible, but it "
       "alarms patients who are not warned about it and is a frequent cause of silent "
       "discontinuation.",
  inter=[("Phosphodiesterase-5 inhibitors: sildenafil, tadalafil", "Additive hypotension; start one at a low dose while on the other", "major"),
         ("Other alpha blockers", "Additive hypotension; do not combine", "major"),
         ("Strong CYP3A4 inhibitors: ketoconazole, clarithromycin, ritonavir", "Raise tamsulosin levels substantially; avoid or use the lower dose", "major"),
         ("Antihypertensives", "Additive blood pressure lowering", "moderate"),
         ("Cimetidine", "Raises tamsulosin levels", "moderate")],
  food="Take 30 minutes after the same meal each day; taking it consistently with food improves "
       "tolerability and gives predictable absorption. Swallow the capsule or modified-release "
       "tablet whole.",
  preg="Not indicated in women.", lact="Not indicated in women.",
  organ="No adjustment for mild to moderate renal impairment; caution in severe impairment. Avoid "
        "in severe hepatic impairment.",
  store="Below 30 degrees Celsius in a dry place.",
  od="Overdose causes profound hypotension and reflex tachycardia. Treatment is to lie the patient "
     "flat, give intravenous fluids and use a vasopressor if needed; dialysis is ineffective "
     "because of high protein binding.",
  monitor="Symptom score and flow improvement, blood pressure particularly on starting and after "
          "dose increases, and PSA and prostate examination as clinically indicated.",
  counsel=["Take it about half an hour after the same meal every day, ideally in the evening",
           "Stand up slowly for the first few days, as it can make you dizzy",
           "Swallow the capsule whole; do not open or crush it",
           "You may notice little or no semen at orgasm; this is harmless and reverses when the drug is stopped",
           "Tell your eye surgeon you take or have taken this medicine before any cataract operation",
           "If you take a tablet for erectile problems, mention it, as the combination can lower blood pressure",
           "It relieves symptoms but does not shrink the prostate; another tablet may be added for that"],
  price="Around Rs 80 to 200 for a strip of 10 (0.4 mg).",
  pregnancy_category="US FDA former category B")

D("finasteride", "Finasteride",
  cls="5-alpha reductase inhibitor (type II selective)", atc="G04CB01", rx=True, sched="Schedule H",
  alias=["finast", "propecia", "proscar", "finpecia"],
  brands_in=["Finast", "Finpecia", "Finax", "Fincar"], brands_gl=["Proscar", "Propecia"],
  treats=["Benign prostatic hyperplasia with an enlarged gland", "Androgenetic alopecia (male pattern hair loss)",
          "Prevention of acute urinary retention and prostate surgery",
          "Haematuria from prostatic bleeding"],
  uses="Finasteride shrinks an enlarged prostate over months, improving urinary symptoms and "
       "reducing the risk of acute retention and the need for surgery, and it is most useful when "
       "the gland is large. At the lower 1 mg dose it slows and partially reverses male pattern "
       "hair loss. Both uses require continuous treatment, since benefit is lost within months of "
       "stopping.",
  moa="Competitively inhibits type II 5-alpha reductase, the enzyme converting testosterone to the "
      "more potent dihydrotestosterone in the prostate, hair follicle and skin. Lowering "
      "intraprostatic dihydrotestosterone by about 85 percent induces epithelial apoptosis and "
      "reduces prostate volume by 20 to 30 percent over 6 to 12 months, while in the scalp it "
      "halts the follicular miniaturisation that drives androgenetic alopecia. Serum testosterone "
      "is unchanged or slightly increased, which is why libido effects are mediated by "
      "dihydrotestosterone reduction rather than hypogonadism.",
  adult="Benign prostatic hyperplasia: 5 mg once daily, with at least 6 months needed to judge "
        "benefit. Male pattern hair loss: 1 mg once daily, with 3 to 6 months before any visible "
        "change and 12 months for the full effect.",
  ped="Not indicated in children.",
  maxd="5 mg per day.",
  forms=["Tablet 1 mg", "Tablet 5 mg", "Combination with tamsulosin"],
  se_common=["Reduced libido", "Erectile dysfunction", "Reduced ejaculate volume",
             "Breast tenderness or enlargement", "Rash"],
  se_serious=["Persistent sexual dysfunction that may continue after stopping in a minority of "
              "users, described as post-finasteride syndrome, which remains debated but is "
              "acknowledged in regulatory labelling",
              "Depression and suicidal ideation, now included in product warnings",
              "Male breast cancer (rare reports)",
              "High-grade prostate cancer: finasteride reduces overall prostate cancer incidence "
              "but was associated with a small increase in high-grade tumours in prevention trials",
              "Severe hypersensitivity and angioedema"],
  contra=["Pregnancy and women of childbearing potential, including handling of crushed or broken "
          "tablets",
          "Children", "Finasteride hypersensitivity"],
  warn="Finasteride halves serum PSA within six months, so any PSA result must be doubled for "
       "interpretation in a man on treatment, and failure to adjust can mask prostate cancer; "
       "equally, a PSA that rises despite finasteride needs investigation. Women who are or may "
       "become pregnant must not handle broken or crushed tablets, because absorption can cause "
       "abnormal development of the external genitalia in a male fetus; intact coated tablets are "
       "safe to handle. Sexual side effects affect a minority, usually resolve on stopping, but in "
       "some men are reported to persist, and the possibility of depression and suicidal thoughts "
       "is now in the labelling, so men should be counselled honestly before starting, especially "
       "when the indication is cosmetic hair loss rather than a medical problem. Benefit requires "
       "continuous use: stopping leads to loss of gained hair within 6 to 12 months and regrowth of "
       "the prostate.",
  inter=[("No clinically important drug interactions", "Finasteride neither induces nor meaningfully inhibits cytochrome P450 enzymes", "minor"),
         ("Testosterone replacement", "Opposing effects; discuss with a specialist", "moderate")],
  food="Can be taken with or without food, at a consistent time each day.",
  preg="Contraindicated. Women who are or may become pregnant must not handle crushed or broken "
       "tablets because of the risk of feminisation of a male fetus.",
  lact="Not indicated in women.",
  organ="No adjustment for renal impairment. Use with caution in hepatic impairment.",
  store="Below 30 degrees Celsius in a dry place. Keep tablets intact and out of reach of children "
        "and pregnant women.",
  od="Single doses up to 400 mg have been tolerated without specific adverse effects. Treatment is "
     "supportive.",
  monitor="Symptom score and prostate size for benign prostatic hyperplasia; PSA at baseline with "
          "doubling of subsequent values for interpretation; mood; and sexual function, asked about "
          "directly.",
  counsel=["It takes at least six months for the prostate effect and three to six months for hair, so be patient",
           "The benefit lasts only while you take it; hair gained will be lost within a year of stopping",
           "Your PSA blood test result will be about half of its true value; make sure any doctor interpreting it knows you take this drug",
           "Pregnant women must not handle broken or crushed tablets",
           "Tell your doctor about reduced libido, erection difficulty, breast changes or low mood",
           "Report any breast lump or nipple discharge"],
  price="Around Rs 60 to 200 for a strip of 10 (1 mg or 5 mg).",
  pregnancy_category="US FDA former category X")

D("sildenafil", "Sildenafil",
  cls="Phosphodiesterase-5 inhibitor", atc="G04BE03", rx=True, sched="Schedule H",
  alias=["viagra", "manforce", "penegra", "suhagra", "revatio"],
  brands_in=["Manforce", "Penegra", "Suhagra", "Caverta", "Silagra"], brands_gl=["Viagra", "Revatio"],
  treats=["Erectile dysfunction", "Pulmonary arterial hypertension",
          "Raynaud phenomenon (off-label)", "High-altitude pulmonary oedema prevention (off-label)"],
  uses="Sildenafil treats erectile dysfunction, working within 30 to 60 minutes and lasting about "
       "4 hours, and at lower divided doses it is a treatment for pulmonary arterial hypertension, "
       "where it improves exercise capacity. It requires sexual stimulation to produce an erection "
       "and is not an aphrodisiac. It is very widely sold in India, including through unregulated "
       "channels, which raises concerns about counterfeit products and unsupervised use in men with "
       "undiagnosed cardiovascular disease.",
  moa="Selectively inhibits phosphodiesterase type 5, the enzyme that degrades cyclic GMP in "
      "vascular smooth muscle. Sexual stimulation releases nitric oxide in the corpus cavernosum, "
      "which activates guanylate cyclase and raises cyclic GMP, relaxing smooth muscle and allowing "
      "arterial inflow and venous occlusion that produce an erection. By blocking cyclic GMP "
      "breakdown, sildenafil amplifies and prolongs this response, but because it does not generate "
      "cyclic GMP itself, sexual stimulation remains necessary. The same mechanism in pulmonary "
      "vascular smooth muscle reduces pulmonary arterial pressure.",
  adult="Erectile dysfunction: 50 mg taken about one hour before sexual activity, adjustable "
        "between 25 and 100 mg, no more than once daily. Start at 25 mg in men over 65, in hepatic "
        "or renal impairment, or on alpha blockers or CYP3A4 inhibitors. Pulmonary arterial "
        "hypertension: 20 mg three times daily. A heavy or fatty meal delays the onset.",
  ped="Not indicated for erectile dysfunction. Used in paediatric pulmonary hypertension only "
      "under specialist supervision.",
  maxd="100 mg per dose and once daily for erectile dysfunction.",
  forms=["Tablet 25 mg / 50 mg / 100 mg", "Tablet 20 mg (pulmonary hypertension)",
         "Oral suspension", "Injection"],
  se_common=["Headache", "Facial flushing", "Nasal congestion", "Dyspepsia", "Dizziness",
             "Visual disturbance with a blue tinge or light sensitivity", "Back pain", "Myalgia"],
  se_serious=["Profound, potentially fatal hypotension with nitrates in any form",
              "Priapism, an erection lasting more than 4 hours, which is a urological emergency "
              "requiring immediate treatment to prevent permanent damage",
              "Non-arteritic anterior ischaemic optic neuropathy with sudden vision loss",
              "Sudden sensorineural hearing loss",
              "Myocardial infarction and arrhythmia, usually in men with unrecognised "
              "cardiovascular disease exerting themselves",
              "Severe hypotension with alpha blockers", "Seizures (rare)"],
  contra=["Concurrent use of any nitrate, including glyceryl trinitrate, isosorbide and amyl "
          "nitrite (poppers), in any form",
          "Concurrent riociguat",
          "Recent myocardial infarction, stroke or life-threatening arrhythmia within 6 months",
          "Severe hypotension (blood pressure below 90/50) or uncontrolled hypertension",
          "Unstable angina or angina during sexual intercourse",
          "Severe heart failure", "Hereditary degenerative retinal disorders such as retinitis pigmentosa",
          "Previous non-arteritic anterior ischaemic optic neuropathy",
          "Severe hepatic impairment", "Sildenafil hypersensitivity"],
  warn="The absolute rule is that sildenafil and nitrates must never be combined, because the "
       "resulting hypotension can be fatal; this includes glyceryl trinitrate spray taken for chest "
       "pain and recreational amyl nitrite, and men must be told to disclose sildenafil use to "
       "emergency staff if they develop chest pain, since nitrate treatment must then be withheld "
       "for 24 hours. Erectile dysfunction is frequently the first symptom of vascular disease, "
       "so a man presenting with it should have his blood pressure, glucose, lipids and "
       "cardiovascular risk assessed rather than simply receiving a prescription, and should be "
       "asked whether he can manage the exertion of intercourse without angina. Priapism lasting "
       "more than four hours needs emergency urological care to avoid permanent erectile damage. "
       "Sudden visual or hearing loss requires immediate discontinuation and assessment. In India "
       "the very large market in unregulated and counterfeit sildenafil means patients should be "
       "advised to obtain it through a proper pharmacy with a prescription.",
  inter=[("Nitrates in any form, including glyceryl trinitrate and amyl nitrite", "Catastrophic hypotension; absolutely contraindicated", "contraindicated"),
         ("Riociguat", "Severe hypotension; contraindicated", "contraindicated"),
         ("Alpha blockers such as tamsulosin", "Additive hypotension; start one at the lowest dose while on the other and separate dosing", "major"),
         ("Strong CYP3A4 inhibitors: ritonavir, ketoconazole, itraconazole, clarithromycin", "Markedly raise sildenafil levels; use 25 mg and limit frequency, or avoid", "major"),
         ("Rifampicin and other inducers", "Substantially reduce sildenafil effect", "moderate"),
         ("Other antihypertensives", "Additive blood pressure lowering", "moderate"),
         ("Grapefruit juice", "Raises sildenafil levels", "moderate"),
         ("Other PDE5 inhibitors", "Do not combine", "major")],
  food="A heavy or high-fat meal delays absorption and onset by up to an hour, so taking it on a "
       "relatively empty stomach gives a faster effect. Alcohol in quantity impairs erectile "
       "function and adds to hypotension. Avoid grapefruit juice.",
  preg="Not indicated in women for erectile dysfunction. Used in specialist settings for pulmonary "
       "hypertension in pregnancy.",
  lact="Not generally indicated.",
  organ="Start at 25 mg if creatinine clearance is below 30 mL/min. Start at 25 mg in hepatic "
        "impairment and avoid in severe disease.",
  store="Below 30 degrees Celsius in a dry place.",
  od="Overdose causes headache, flushing, dizziness, visual disturbance and hypotension. Treatment "
     "is supportive; dialysis is ineffective because of high protein binding.",
  monitor="Blood pressure, cardiovascular risk assessment, response and tolerability, and enquiry "
          "about visual or hearing symptoms. Treat the underlying causes of erectile dysfunction "
          "including diabetes, hypertension, smoking, alcohol, obesity, depression and relationship "
          "factors.",
  counsel=["Never take it with any nitrate medicine for chest pain, or with amyl nitrite poppers; the combination can be fatal",
           "If you get chest pain, tell the emergency team that you have taken this tablet, because they must not give you nitrates for 24 hours",
           "Take it about an hour before sex, on a relatively empty stomach, and not more than once a day",
           "It needs sexual stimulation to work; it is not an aphrodisiac",
           "Go to hospital immediately if an erection lasts more than four hours",
           "Stop it and seek urgent care for sudden loss of vision or hearing",
           "Erectile difficulty can be an early sign of heart or blood vessel disease; get your blood pressure, sugar and cholesterol checked",
           "Buy it only from a proper pharmacy; counterfeit products are common"],
  price="Around Rs 40 to 200 for a strip of 4 (50 mg or 100 mg).",
  pregnancy_category="US FDA former category B")

D("allopurinol", "Allopurinol",
  cls="Xanthine oxidase inhibitor (urate-lowering)", atc="M04AA01", rx=True, sched="Schedule H",
  alias=["zyloric", "zyloprim", "ciploric"],
  brands_in=["Zyloric", "Ciploric", "Logout", "Alpurase"], brands_gl=["Zyloprim", "Aloprim"],
  treats=["Chronic gout and prevention of gout flares", "Recurrent uric acid kidney stones",
          "Tumour lysis syndrome prophylaxis", "Hyperuricaemia with chronic kidney disease",
          "Lesch-Nyhan syndrome"],
  uses="Allopurinol is the first-line long-term treatment to prevent gout attacks by lowering serum "
       "uric acid, and with sustained treatment it dissolves tophi and stops recurrent flares "
       "altogether. It also prevents uric acid kidney stones and is used before chemotherapy to "
       "prevent tumour lysis syndrome. It does not treat an acute attack and can make one worse if "
       "started during a flare without anti-inflammatory cover.",
  moa="Allopurinol and its active metabolite oxypurinol inhibit xanthine oxidase, the enzyme that "
      "converts hypoxanthine to xanthine and xanthine to uric acid. Blocking the final steps of "
      "purine catabolism lowers serum and urinary uric acid while raising the more soluble "
      "precursors, which are readily excreted. Lowering serum urate below the saturation point of "
      "about 6 mg/dL allows existing monosodium urate crystal deposits in joints and tophi to "
      "dissolve gradually over months to years.",
  adult="Start 100 mg once daily (50 mg in chronic kidney disease), increasing by 100 mg every 2 to "
        "4 weeks guided by serum uric acid, to a target below 6 mg/dL, or below 5 mg/dL where "
        "tophi are present. Usual maintenance 300 to 600 mg daily; doses up to 900 mg are used when "
        "needed. Prophylactic colchicine or an NSAID should be given for the first 3 to 6 months to "
        "prevent flares triggered by falling urate. Never start during an acute attack unless "
        "anti-inflammatory cover is already in place; never stop it during a flare if the patient is "
        "already established on it.",
  ped="Used mainly in tumour lysis prophylaxis and enzyme disorders: 10 mg/kg/day in divided doses "
      "under specialist supervision.",
  maxd="900 mg per day; much lower in renal impairment.",
  forms=["Tablet 100 mg / 300 mg", "Injection (as allopurinol sodium)"],
  se_common=["Rash, which occurs in 2 to 5 percent and must always be taken seriously",
             "Nausea", "Diarrhoea", "Headache", "Altered taste",
             "Paradoxical gout flare in the first months of treatment"],
  se_serious=["Allopurinol hypersensitivity syndrome, a severe reaction with rash, fever, "
              "eosinophilia, hepatitis and renal failure that carries significant mortality",
              "Stevens-Johnson syndrome and toxic epidermal necrolysis, strongly associated with "
              "the HLA-B*58:01 allele, which is considerably more frequent in Han Chinese, Thai, "
              "Korean and some Indian populations",
              "DRESS syndrome", "Bone marrow suppression and agranulocytosis",
              "Hepatotoxicity", "Interstitial nephritis",
              "Severe toxicity when combined with azathioprine or mercaptopurine"],
  contra=["Allopurinol hypersensitivity or previous severe cutaneous reaction",
          "Acute gout attack as the moment of initiation without anti-inflammatory cover (relative)",
          "Concurrent azathioprine or mercaptopurine at normal doses"],
  warn="Any rash developing on allopurinol must prompt immediate cessation and medical review, "
       "because allopurinol is one of the leading drug causes of Stevens-Johnson syndrome and toxic "
       "epidermal necrolysis, and continuing through a mild rash can allow progression to a "
       "life-threatening reaction. Risk is strongly linked to the HLA-B*58:01 allele, which is "
       "common enough in several Asian populations that screening is recommended in some guidelines, "
       "and to starting at too high a dose, which is why the start-low-go-slow approach matters. "
       "The interaction with azathioprine and mercaptopurine is potentially fatal: allopurinol "
       "blocks their metabolism and can cause profound myelosuppression, so the thiopurine dose must "
       "be cut to about a quarter or the combination avoided. Patients must understand that "
       "allopurinol may provoke gout flares in the first months, that this is expected and not a "
       "sign of failure, that prophylactic colchicine covers this period, and that the drug must be "
       "continued through a flare once established rather than stopped. Dose must be reduced in "
       "renal impairment.",
  inter=[("Azathioprine and mercaptopurine", "Allopurinol blocks their inactivation causing severe, potentially fatal myelosuppression; reduce the thiopurine to 25 percent of the dose or avoid the combination", "major"),
         ("Warfarin", "May enhance the anticoagulant effect; monitor INR", "moderate"),
         ("ACE inhibitors and thiazide diuretics", "Increased risk of hypersensitivity reactions, and thiazides raise urate", "moderate"),
         ("Amoxicillin and ampicillin", "Increased frequency of rash", "moderate"),
         ("Ciclosporin", "Raised ciclosporin levels", "moderate"),
         ("Theophylline", "Raised theophylline levels at high allopurinol doses", "moderate"),
         ("Capecitabine", "Reduced efficacy; avoid", "major")],
  food="Take with or after food with plenty of water, at least 2 litres daily, to reduce the risk "
       "of xanthine stones. Dietary measures help: reduce alcohol especially beer, fructose-sweetened "
       "drinks, organ meats and shellfish, and lose weight if overweight, although diet alone "
       "rarely controls gout.",
  preg="Limited data; generally avoided unless the benefit is clear, and gout is uncommon in women "
       "of childbearing age.",
  lact="Passes into milk; generally avoided but sometimes used when necessary.",
  organ="Dose reduction in renal impairment is important: start at 50 mg and titrate slowly against "
        "urate, since oxypurinol accumulates. No specific hepatic adjustment but monitor liver "
        "enzymes.",
  store="Below 25 to 30 degrees Celsius in a dry place.",
  od="Overdose causes nausea, vomiting, diarrhoea and dizziness; large ingestions can cause renal "
     "impairment. Treatment is supportive with hydration; haemodialysis removes allopurinol and "
     "oxypurinol.",
  monitor="Serum uric acid every 2 to 4 weeks during titration and then every 6 to 12 months, "
          "aiming below 6 mg/dL; renal and liver function; full blood count; and prompt review of "
          "any rash.",
  counsel=["Stop the tablet and contact your doctor the same day if you develop any rash; this drug can rarely cause a serious skin reaction",
           "You may get more gout attacks in the first few months; this is expected as the crystals dissolve, and you will usually be given another tablet to prevent it",
           "Do not stop allopurinol during a gout attack once you are established on it; treat the attack separately",
           "It is a long-term, usually lifelong medicine; stopping it brings the attacks back",
           "Drink plenty of water, at least two litres a day",
           "Tell your doctor if you take azathioprine or mercaptopurine; the combination needs a much lower dose",
           "Cut down on beer, spirits, sugary drinks, organ meats and shellfish, and lose weight if you can"],
  price="Around Rs 25 to 80 for a strip of 10 (100 mg).",
  pregnancy_category="US FDA former category C")

D("colchicine", "Colchicine",
  cls="Anti-inflammatory alkaloid (tubulin inhibitor)", atc="M04AC01", rx=True, sched="Schedule H",
  alias=["colchicina", "zycolchin", "colcrys"],
  brands_in=["Zycolchin", "Goutnil", "Colchicine IP"], brands_gl=["Colcrys", "Mitigare"],
  treats=["Acute gout attack", "Prophylaxis of gout flares when starting urate-lowering therapy",
          "Familial Mediterranean fever", "Pericarditis and recurrent pericarditis",
          "Behcet disease", "Pseudogout (calcium pyrophosphate arthritis)",
          "Secondary cardiovascular prevention (emerging use)"],
  uses="Colchicine treats an acute gout attack and, at low dose, prevents the flares that occur "
       "when urate-lowering therapy is started. It is also effective in acute and recurrent "
       "pericarditis, familial Mediterranean fever and Behcet disease, and low-dose colchicine has "
       "shown benefit in reducing cardiovascular events in coronary disease. Its narrow therapeutic "
       "index and dangerous interactions mean dosing must be precise.",
  moa="Binds tubulin and prevents microtubule polymerisation, which disrupts neutrophil "
      "chemotaxis, adhesion, migration and phagocytosis, and inhibits assembly of the NLRP3 "
      "inflammasome, thereby reducing interleukin-1 beta release triggered by monosodium urate "
      "crystals. This interrupts the inflammatory cascade of gout without affecting urate levels at "
      "all. Microtubule disruption in rapidly dividing cells such as the gut epithelium and bone "
      "marrow explains the diarrhoea and, in toxicity, the myelosuppression.",
  adult="Acute gout: 1.2 mg at once then 0.6 mg one hour later (maximum 1.8 mg on day one), or in "
        "the common Indian regimen 0.5 mg two or three times daily; the older high-dose regimens "
        "continued until diarrhoea developed are obsolete and dangerous. Prophylaxis while starting "
        "allopurinol: 0.5 mg once or twice daily for 3 to 6 months. Pericarditis: 0.5 mg twice "
        "daily (once daily if under 70 kg) for 3 months.",
  ped="Familial Mediterranean fever under specialist care only; otherwise not used.",
  maxd="1.8 mg on the first day of an acute attack; 1.2 mg daily for prophylaxis. Doses must be "
       "reduced substantially in renal or hepatic impairment and with interacting drugs.",
  forms=["Tablet 0.5 mg / 0.6 mg"],
  se_common=["Diarrhoea, which is dose-limiting and the most frequent effect", "Nausea",
             "Vomiting", "Abdominal cramps", "Loss of appetite"],
  se_serious=["Colchicine toxicity, a multisystem illness with severe diarrhoea, dehydration, "
              "bone marrow failure, rhabdomyolysis, hepatic and renal failure, arrhythmia and "
              "multi-organ failure, which has a high mortality and for which there is no antidote",
              "Myelosuppression with agranulocytosis and aplastic anaemia",
              "Myopathy and rhabdomyolysis, especially with statins or in renal impairment",
              "Peripheral neuropathy with long-term use",
              "Fatal interactions with strong CYP3A4 or P-glycoprotein inhibitors, particularly "
              "clarithromycin, in renal impairment",
              "Alopecia and azoospermia with prolonged use"],
  contra=["Concurrent strong CYP3A4 or P-glycoprotein inhibitors in patients with renal or hepatic "
          "impairment: clarithromycin, ketoconazole, itraconazole, ritonavir, ciclosporin",
          "Severe renal impairment combined with severe hepatic impairment",
          "Blood dyscrasias", "Colchicine hypersensitivity"],
  warn="Colchicine has a very narrow margin between effect and toxicity, and overdose, whether "
       "deliberate or through a drug interaction, is frequently fatal with no antidote available. "
       "The most dangerous practical scenario is an elderly patient with chronic kidney disease "
       "taking colchicine who is prescribed clarithromycin, which has caused deaths; every "
       "prescription must therefore be checked against renal function and concurrent drugs. The "
       "historical practice of dosing to diarrhoea is obsolete, since low-dose regimens are equally "
       "effective and far safer, and diarrhoea should be treated as a signal to stop rather than a "
       "therapeutic endpoint. Colchicine does not lower uric acid and is not a substitute for "
       "allopurinol. Patients must be told the exact dose and never to repeat doses because the "
       "pain has not settled, and that total dose matters because the drug accumulates in tissues.",
  inter=[("Clarithromycin and erythromycin", "Potentially fatal colchicine toxicity, especially in renal impairment; avoid the combination", "contraindicated"),
         ("Ketoconazole, itraconazole, ritonavir", "Markedly raise colchicine levels and risk fatal toxicity", "contraindicated"),
         ("Ciclosporin", "Raises colchicine levels and adds nephrotoxicity and myopathy risk", "major"),
         ("Statins", "Additive myopathy and rhabdomyolysis risk", "major"),
         ("Verapamil and diltiazem", "Raise colchicine levels", "major"),
         ("Grapefruit juice", "Raises colchicine levels", "moderate"),
         ("Digoxin", "Additive myopathy risk", "moderate"),
         ("Fibrates", "Additive myopathy risk", "moderate")],
  food="Can be taken with or without food; food reduces nausea. Avoid grapefruit juice. Maintain "
       "fluid intake, particularly if diarrhoea occurs.",
  preg="Generally considered acceptable for familial Mediterranean fever where it prevents "
       "amyloidosis, and data in that setting are reassuring; otherwise avoided.",
  lact="Passes into milk in small amounts; considered acceptable with monitoring of the infant for "
       "diarrhoea.",
  organ="Dose must be substantially reduced in renal impairment and the drug avoided or used with "
        "extreme caution if creatinine clearance is below 30 mL/min. Reduce the dose in hepatic "
        "impairment. Not removed by dialysis.",
  store="Below 25 to 30 degrees Celsius in a dry place, out of reach of children, because overdose "
        "is frequently fatal and the therapeutic dose is small.",
  od="Colchicine overdose is a life-threatening emergency with a characteristic triphasic course: "
     "gastrointestinal phase with severe vomiting and diarrhoea and hypovolaemic shock in the first "
     "24 hours; multi-organ failure with bone marrow suppression, arrhythmia, renal and hepatic "
     "failure and rhabdomyolysis over days 2 to 7; and recovery with rebound leucocytosis and "
     "alopecia. There is no antidote and dialysis does not help. Treatment is aggressive supportive "
     "care in intensive care. Any suspected overdose requires immediate hospital transfer even if "
     "the patient initially appears well.",
  monitor="Symptom response, full blood count, renal and liver function, and creatine kinase if "
          "muscle symptoms occur. Review renal function and all concurrent drugs before each "
          "prescription.",
  counsel=["Take exactly the dose prescribed and do not take extra because the pain has not settled; this medicine is dangerous in excess",
           "Stop it and contact your doctor if you develop diarrhoea or vomiting",
           "Tell every doctor you take colchicine before any new medicine, especially antibiotics such as clarithromycin",
           "It treats the attack but does not lower uric acid; you need a separate tablet for that",
           "Avoid grapefruit juice",
           "Keep it well out of reach of children; even a small number of tablets can be fatal",
           "Report muscle pain or weakness"],
  price="Around Rs 40 to 120 for a strip of 10 (0.5 mg).",
  pregnancy_category="US FDA former category C")

D("ferrous_sulfate", "Ferrous sulfate (Iron supplement)",
  cls="Oral iron salt (haematinic)", atc="B03AA07", rx=False, sched="OTC",
  alias=["iron tablets", "ferrous ascorbate", "fefol", "orofer", "ferium"],
  brands_in=["Fefol", "Orofer XT", "Autrin", "Dexorange", "Livogen", "Ferium XT"],
  brands_gl=["Feosol", "Ferro-Gradumet", "Slow Fe"],
  treats=["Iron deficiency anaemia", "Iron deficiency without anaemia", "Anaemia of pregnancy",
          "Heavy menstrual bleeding with iron deficiency", "Nutritional anaemia in children",
          "Post-haemorrhage iron replacement", "National anaemia prophylaxis programmes"],
  uses="Oral iron treats and prevents iron deficiency anaemia, which is extraordinarily common in "
       "India, affecting a majority of pregnant women and young children in many surveys. It is "
       "supplied through national programmes as iron and folic acid tablets and syrup. Correcting "
       "iron deficiency improves fatigue, exercise capacity, cognitive function in children and "
       "pregnancy outcomes, but the cause of the deficiency must always be sought, because in "
       "adults it may be gastrointestinal blood loss from cancer.",
  moa="Iron is absorbed as ferrous iron in the duodenum and upper jejunum via the divalent metal "
      "transporter DMT1, a process enhanced by gastric acid and ascorbic acid, which keep iron in "
      "the reduced ferrous state, and inhibited by phytates, tannins, calcium and the "
      "iron-regulatory hormone hepcidin. Absorbed iron is incorporated into haem for haemoglobin "
      "synthesis in erythroid precursors, restoring oxygen-carrying capacity. Only a small "
      "proportion of an oral dose is absorbed, and absorption becomes less efficient as stores are "
      "replenished.",
  adult="Treatment of iron deficiency anaemia: 100 to 200 mg of elemental iron daily, which "
        "corresponds to one 200 mg ferrous sulfate tablet (65 mg elemental iron) two or three times "
        "daily, though current evidence favours a single daily dose or alternate-day dosing, which "
        "gives equal or better absorption with far fewer side effects because it avoids the "
        "hepcidin rise that follows a dose. Pregnancy prophylaxis in India: one iron and folic acid "
        "tablet daily containing 60 mg elemental iron and 500 micrograms folic acid. Continue for "
        "3 months after haemoglobin normalises to replenish stores.",
  ped="3 to 6 mg/kg/day of elemental iron in one or two divided doses for deficiency anaemia. "
      "Prophylaxis in India: 1 mL of iron and folic acid syrup twice weekly for infants from 6 "
      "months, as per national guidance. Confirm the dose with a paediatrician.",
  maxd="About 200 mg elemental iron daily for treatment; more does not improve absorption.",
  forms=["Tablet ferrous sulfate 200 mg (65 mg elemental iron)",
         "Ferrous fumarate, gluconate and ascorbate preparations", "Carbonyl iron",
         "Iron polymaltose complex", "Syrup and drops", "Combination with folic acid, "
         "vitamin B12, zinc and vitamin C"],
  se_common=["Black stools, which is expected and harmless", "Constipation", "Nausea",
             "Epigastric discomfort", "Metallic taste", "Diarrhoea", "Teeth staining with liquid "
             "preparations"],
  se_serious=["Acute iron poisoning in children, which is one of the commonest causes of fatal "
              "childhood poisoning and can follow ingestion of a modest number of adult tablets",
              "Gastrointestinal ulceration and stricture with sustained-release preparations lodging "
              "in the gut",
              "Iron overload in haemochromatosis or thalassaemia if given inappropriately",
              "Severe hypersensitivity (rare with oral iron)"],
  contra=["Haemochromatosis and iron overload", "Anaemia not due to iron deficiency, including "
          "thalassaemia trait and sideroblastic anaemia",
          "Repeated blood transfusion dependence", "Active peptic ulceration (relative)",
          "Known hypersensitivity"],
  warn="Iron tablets are a leading cause of fatal poisoning in small children, because they look "
       "like sweets and a handful of adult tablets can kill a toddler, so they must be stored in "
       "child-resistant containers out of reach, and any suspected ingestion needs immediate "
       "emergency assessment. In adults, iron deficiency is a symptom rather than a diagnosis: in "
       "men and postmenopausal women it demands investigation for gastrointestinal blood loss, and "
       "treating the anaemia without finding the cause can delay diagnosis of colorectal cancer. "
       "Side effects are the main reason people stop iron, and much of this is avoidable, because "
       "single daily or alternate-day dosing is at least as effective as three-times-daily dosing "
       "and far better tolerated. Absorption is markedly reduced by tea, coffee, milk, calcium "
       "tablets, antacids and proton pump inhibitors, and improved by vitamin C or a citrus source, "
       "so timing advice matters: a common Indian pitfall is taking iron with morning tea, which "
       "largely abolishes absorption. Black stools are expected; bleeding should not be attributed "
       "to iron without assessment.",
  inter=[("Levothyroxine", "Iron markedly reduces levothyroxine absorption; separate by at least 4 hours", "major"),
         ("Tetracyclines and fluoroquinolones", "Mutual chelation abolishes absorption of both; separate by at least 2 to 3 hours", "major"),
         ("Antacids, proton pump inhibitors, H2 blockers", "Raise gastric pH and reduce iron absorption", "moderate"),
         ("Calcium supplements and dairy", "Reduce iron absorption; separate doses", "moderate"),
         ("Tea, coffee and tannin-rich drinks", "Can reduce absorption by more than half; avoid within an hour of the dose", "major"),
         ("Vitamin C", "Enhances absorption; often co-formulated deliberately", "minor"),
         ("Methyldopa, penicillamine, bisphosphonates, carbidopa-levodopa", "Reduced absorption of these drugs", "moderate"),
         ("Zinc supplements", "Mutual interference with absorption", "moderate")],
  food="Best absorbed on an empty stomach about an hour before food, with water or a vitamin C "
       "source such as lemon water or orange juice. If nausea is a problem, taking it with a small "
       "amount of food is an acceptable compromise. Avoid taking it with tea, coffee, milk, calcium "
       "tablets or antacids, and keep it well away from thyroid tablets.",
  preg="Recommended in pregnancy, where requirements rise substantially; iron and folic acid "
       "supplementation is standard in Indian antenatal care and reduces low birth weight and "
       "maternal anaemia.",
  lact="Compatible with and often needed during breastfeeding.",
  organ="Use with caution in chronic kidney disease, where oral iron is often poorly absorbed and "
        "intravenous iron may be needed, particularly alongside erythropoiesis-stimulating agents. "
        "No specific hepatic adjustment, but avoid in iron overload states.",
  store="Below 25 to 30 degrees Celsius in a dry place, in a child-resistant container well out of "
        "reach of children. Keep liquid preparations capped and give them with a straw or dropper "
        "to limit tooth staining.",
  od="Acute iron overdose is a serious emergency, particularly in children, with an early "
     "gastrointestinal phase of vomiting and bloody diarrhoea, an apparent recovery phase, then "
     "metabolic acidosis, hepatic failure, shock and coagulopathy, and late gastric scarring. "
     "Management includes serum iron measurement, supportive care and intravenous desferrioxamine "
     "chelation. Any suspected paediatric ingestion must go to hospital immediately even if the "
     "child seems well.",
  monitor="Haemoglobin at 2 to 4 weeks, expecting a rise of about 1 to 2 g/dL per month if the "
          "diagnosis and absorption are correct; ferritin at the end of treatment to confirm stores "
          "are replete; and investigation of the underlying cause in all adults. Failure of "
          "haemoglobin to rise suggests non-adherence, poor absorption, continued bleeding or a "
          "wrong diagnosis.",
  counsel=["Take it on an empty stomach with water or something citrus such as lemon or orange juice, which helps absorption",
           "Do not take it with tea, coffee, milk, calcium tablets or antacids; tea in particular stops it working",
           "Black stools are completely normal with iron tablets",
           "One tablet a day, or even every other day, is often absorbed as well as three a day and causes far fewer side effects; discuss this with your doctor",
           "Increase fibre and fluids for constipation",
           "Keep the tablets locked away from children; an overdose can kill a small child",
           "Keep taking it for about three months after your blood count is normal to rebuild your stores",
           "Keep it at least four hours away from thyroid tablets"],
  price="Around Rs 10 to 60 per strip; supplied free through national programmes.",
  pregnancy_category="US FDA former category A")

D("cholecalciferol", "Cholecalciferol (Vitamin D3)",
  cls="Vitamin D analogue (fat-soluble vitamin)", atc="A11CC05", rx=False, sched="OTC",
  alias=["vitamin d", "vitamin d3", "calcirol", "uprise d3", "d-rise"],
  brands_in=["Calcirol", "Uprise-D3", "D-Rise", "Tayo 60K", "Rocaltrol (calcitriol, different)"],
  brands_gl=["Vitamin D3", "Drisdol (D2)"],
  treats=["Vitamin D deficiency and insufficiency", "Rickets", "Osteomalacia",
          "Osteoporosis prevention and treatment (with calcium)", "Hypoparathyroidism (with calcitriol)",
          "Chronic kidney disease bone disease", "Fall prevention in the elderly"],
  uses="Cholecalciferol corrects vitamin D deficiency, which is extremely widespread in India "
       "despite abundant sunshine, because of skin pigmentation, limited sun exposure, air "
       "pollution, covering clothing and low dietary intake. Deficiency causes rickets in children, "
       "osteomalacia with bone pain and muscle weakness in adults, and contributes to osteoporosis "
       "and falls. It is given with calcium for bone health and is one of the most commonly "
       "prescribed supplements in Indian practice, often as a weekly or monthly high-dose sachet.",
  moa="Cholecalciferol is hydroxylated in the liver to 25-hydroxyvitamin D, the storage form "
      "measured in blood tests, and then in the kidney by 1-alpha-hydroxylase to the active hormone "
      "calcitriol. Calcitriol binds the nuclear vitamin D receptor and increases intestinal "
      "absorption of calcium and phosphate, promotes renal calcium reabsorption, and together with "
      "parathyroid hormone mobilises calcium from bone, maintaining the calcium-phosphate product "
      "needed for bone mineralisation. It also has widespread effects on muscle function and "
      "immune regulation.",
  adult="Deficiency treatment in India: 60,000 international units once weekly for 6 to 8 weeks, "
        "then maintenance of 60,000 units monthly, or 1000 to 2000 units daily. Maintenance and "
        "prevention: 800 to 2000 units daily. Take the sachet or capsule with a fat-containing meal "
        "to aid absorption. Recheck the 25-hydroxyvitamin D level after about 3 months if "
        "clinically indicated.",
  ped="Nutritional rickets: 2000 units daily for 3 months, or 60,000 units weekly for 6 weeks "
      "depending on age and protocol, followed by 400 to 600 units daily maintenance, always with "
      "adequate calcium. Infants: 400 units daily from birth, which is recommended for all "
      "breastfed infants. Confirm the dose with a paediatrician, as very high single doses in "
      "infants have caused hypercalcaemia.",
  maxd="Maintenance intake should generally not exceed 4000 units daily long term without "
       "monitoring; high-dose intermittent regimens are used for repletion, not maintenance.",
  forms=["Sachet of granules 60,000 IU", "Capsule or tablet 1000 / 2000 / 60,000 IU",
         "Oral solution and drops 400 IU per drop", "Injection",
         "Combination with calcium carbonate or citrate"],
  se_common=["Generally very well tolerated at recommended doses", "Mild nausea or constipation "
             "at high doses"],
  se_serious=["Hypercalcaemia from excessive dosing, causing nausea, vomiting, constipation, "
              "polyuria, thirst, confusion, renal impairment and arrhythmia",
              "Nephrocalcinosis and renal stones",
              "Hypercalcaemia in sarcoidosis, tuberculosis and other granulomatous disease, where "
              "macrophages convert vitamin D to its active form without normal feedback control",
              "Vitamin D toxicity from repeated high-dose dosing errors, which has occurred in "
              "India from inappropriate frequent use of 60,000 unit sachets"],
  contra=["Hypercalcaemia", "Hypervitaminosis D", "Nephrolithiasis with hypercalciuria (relative)",
          "Granulomatous disease such as sarcoidosis and active tuberculosis without monitoring",
          "Williams syndrome", "Known hypersensitivity"],
  warn="The main risk now comes from over-supplementation rather than deficiency. The 60,000 unit "
       "sachet is intended as a weekly or monthly dose, and cases of serious vitamin D toxicity with "
       "hypercalcaemia and renal injury have occurred in India when patients, or occasionally "
       "prescriptions, used it daily or several times a week for long periods, so the frequency must "
       "be stated unambiguously on the prescription and understood by the patient. Vitamin D should "
       "be given with adequate calcium intake, because correcting vitamin D in the face of very low "
       "calcium intake can worsen bone disease. In granulomatous conditions such as sarcoidosis and "
       "active tuberculosis, which are relevant in India, vitamin D can cause hypercalcaemia even at "
       "modest doses because macrophages activate it without normal regulation. Vitamin D treats "
       "bone disease and deficiency; the enthusiasm for very high doses to prevent cancer, "
       "infection or cardiovascular disease is not supported by trial evidence.",
  inter=[("Thiazide diuretics", "Reduce urinary calcium excretion and increase the risk of hypercalcaemia", "moderate"),
         ("Digoxin", "Hypercalcaemia increases digoxin toxicity", "major"),
         ("Orlistat, cholestyramine, mineral oil", "Reduce absorption of fat-soluble vitamin D", "moderate"),
         ("Phenytoin, carbamazepine, rifampicin, phenobarbital", "Enzyme induction increases vitamin D catabolism and raises requirements", "moderate"),
         ("Corticosteroids", "Reduce calcium absorption and antagonise vitamin D", "moderate"),
         ("Calcium supplements", "Additive risk of hypercalcaemia at high doses; usually combined deliberately", "moderate"),
         ("Ketoconazole", "Inhibits activation of vitamin D", "moderate")],
  food="Take with a meal containing some fat, which substantially improves absorption of this "
       "fat-soluble vitamin. Adequate dietary calcium from milk, curd, paneer, ragi, sesame and "
       "green leafy vegetables matters alongside the supplement. Sensible sun exposure of about 15 "
       "to 30 minutes on the arms and face several times a week helps, though it is often "
       "insufficient in urban India.",
  preg="Recommended in pregnancy; deficiency is associated with maternal osteomalacia and neonatal "
       "rickets and hypocalcaemia. Usual supplementation is 400 to 2000 units daily, with higher "
       "repletion doses when deficiency is documented.",
  lact="Recommended during breastfeeding. Breast milk is low in vitamin D, so breastfed infants "
       "should receive 400 units daily directly.",
  organ="In chronic kidney disease, renal 1-alpha-hydroxylation is impaired, so active analogues "
        "such as calcitriol or alfacalcidol may be needed instead of or in addition to "
        "cholecalciferol. Use with caution in hepatic impairment.",
  store="Below 25 to 30 degrees Celsius, protected from light and moisture. Keep sachets dry.",
  od="Chronic excess causes hypervitaminosis D with hypercalcaemia: nausea, vomiting, weakness, "
     "polyuria, thirst, confusion, renal impairment, nephrocalcinosis and arrhythmia, developing "
     "over weeks to months. Treatment involves stopping vitamin D and calcium, rehydration with "
     "intravenous saline, and in severe cases corticosteroids or bisphosphonates. Because vitamin D "
     "is stored in fat, hypercalcaemia can persist for weeks after stopping.",
  monitor="Serum 25-hydroxyvitamin D where clinically indicated, about 3 months after starting "
          "repletion; serum calcium in anyone on high-dose therapy, with granulomatous disease or "
          "on a thiazide; renal function; and clear documentation and patient understanding of "
          "dosing frequency.",
  counsel=["If you have been given a 60,000 unit sachet, be absolutely clear whether it is weekly or monthly; taking it daily can be harmful",
           "Take it with a meal that contains some fat or oil, which helps absorption",
           "Make sure you also get enough calcium from milk, curd, paneer, ragi and green leafy vegetables",
           "Some sensible sun exposure helps, but in cities it is often not enough on its own",
           "Report nausea, vomiting, excessive thirst, passing a lot of urine or confusion, which can mean calcium is too high",
           "Tell your doctor if you have sarcoidosis, tuberculosis or kidney stones",
           "Breastfed babies need their own vitamin D drops of 400 units daily"],
  price="Sachet of 60,000 IU around Rs 20 to 40; daily tablets about Rs 50 to 150 per strip.",
  pregnancy_category="US FDA former category C at high doses, A at recommended intake")

D("mupirocin", "Mupirocin",
  cls="Topical antibacterial (pseudomonic acid)", atc="D06AX09", rx=True, sched="Schedule H",
  alias=["bactroban", "t-bact", "supirocin"],
  brands_in=["T-Bact", "Supirocin", "Bactroban", "Mupinase"], brands_gl=["Bactroban", "Centany"],
  treats=["Impetigo", "Infected eczema and infected wounds", "Folliculitis and furunculosis",
          "Secondary skin infection", "Nasal carriage of Staphylococcus aureus including MRSA",
          "Decolonisation before surgery"],
  uses="Mupirocin ointment or cream treats localised bacterial skin infection, particularly "
       "impetigo and infected eczema, and nasal mupirocin eradicates Staphylococcus aureus carriage "
       "from the nostrils, which is used before certain operations and in recurrent boils or MRSA "
       "decolonisation. It is highly active against staphylococci and streptococci including MRSA, "
       "which is why its use should be restricted to preserve that activity.",
  moa="Reversibly and specifically inhibits bacterial isoleucyl-transfer RNA synthetase, preventing "
      "incorporation of isoleucine into bacterial proteins and halting protein synthesis. Because "
      "this enzyme differs structurally from the mammalian equivalent, mupirocin has no effect on "
      "human cells. Its unique mechanism means there is no cross-resistance with other antibiotic "
      "classes. It is rapidly inactivated systemically, so it is suitable only for topical use.",
  adult="Apply a small amount to the affected area three times daily for 5 to 10 days; impetigo "
        "usually responds within 3 to 5 days. Nasal ointment for decolonisation: apply to the "
        "inside of each nostril twice daily for 5 days, pressing the sides of the nose together "
        "afterwards to spread it. Do not use for more than 10 days continuously.",
  ped="Same topical application; the nasal formulation is used from 1 year of age. Safe in children "
      "and infants for localised skin infection.",
  maxd="Not applicable; apply thinly and avoid use over large areas, particularly in renal "
       "impairment, because the polyethylene glycol base can be absorbed.",
  forms=["Ointment 2 percent", "Cream 2 percent", "Nasal ointment 2 percent"],
  se_common=["Local burning or stinging on application", "Itching", "Dryness",
             "Nasal irritation with the nasal preparation", "Taste disturbance from nasal use"],
  se_serious=["Contact allergic dermatitis", "Systemic absorption of the polyethylene glycol base "
              "when applied to large areas of broken skin, which can cause renal toxicity in renal "
              "impairment",
              "Emergence of mupirocin resistance with repeated or prolonged use",
              "Severe hypersensitivity (rare)"],
  contra=["Mupirocin hypersensitivity", "Application to large areas of damaged skin or burns in "
          "patients with moderate to severe renal impairment, because of the polyethylene glycol "
          "vehicle",
          "Ophthalmic use"],
  warn="Mupirocin should be reserved for localised infection and for decolonisation rather than "
       "used as a general-purpose skin antibiotic, because resistance develops with repeated and "
       "prolonged use and mupirocin is one of the few agents reliably active against MRSA in the "
       "nose. Courses should not exceed 10 days, and recurrent use for the same problem should "
       "prompt a search for an underlying cause such as eczema, diabetes, nasal carriage or "
       "scabies rather than repeated prescriptions. The ointment base contains polyethylene glycol, "
       "which can be absorbed and is nephrotoxic if applied to extensive broken skin in someone "
       "with kidney disease, so the cream formulation is preferred for larger or raw areas. It must "
       "not be used in or near the eyes.",
  inter=[("Other topical preparations on the same site", "Dilution and reduced effect; apply separately", "minor"),
         ("Chloramphenicol eye preparations", "Antagonism reported; do not combine on the same site", "moderate")],
  food="Not applicable.",
  preg="Considered acceptable in pregnancy because systemic absorption from intact skin is "
       "negligible.",
  lact="Compatible with breastfeeding. Wash it off the nipple area before feeding if treating "
       "cracked nipples.",
  organ="Avoid applying to large areas of broken skin in moderate to severe renal impairment "
        "because of the polyethylene glycol base; use the cream rather than the ointment.",
  store="Below 25 degrees Celsius. Do not freeze. Discard the tube after the course; do not keep "
        "part-used tubes for future self-treatment.",
  od="Topical overdose is not a practical concern. Accidental ingestion may cause nausea; treatment "
     "is supportive.",
  monitor="Clinical response within 3 to 5 days. If the lesion is not improving, consider "
          "resistance, a wrong diagnosis such as fungal infection or eczema, or the need for oral "
          "antibiotics and a swab for culture.",
  counsel=["Apply a thin layer three times a day and wash your hands before and after",
           "Use it for no more than 10 days; it is not a cream to keep and reuse for every skin problem",
           "Keep it away from the eyes",
           "Cover impetigo lesions and keep towels and bedding separate, as it spreads easily, especially among children",
           "A child with impetigo can usually return to school 48 hours after starting treatment or when lesions have crusted",
           "If it keeps coming back, ask your doctor to look for an underlying cause",
           "Finish the course and then discard the tube"],
  price="Ointment 5 g around Rs 90 to 180.", pregnancy_category="US FDA former category B")

D("betamethasone_topical", "Betamethasone (topical corticosteroid)",
  cls="Potent topical corticosteroid", atc="D07AC01", rx=True, sched="Schedule H",
  alias=["betnovate", "betnesol", "diprovate", "beclate"],
  brands_in=["Betnovate", "Diprovate", "Betnesol", "Betagel"], brands_gl=["Betnovate", "Diprosone", "Diprolene"],
  treats=["Eczema and atopic dermatitis", "Psoriasis", "Contact and allergic dermatitis",
          "Lichen planus and lichen simplex", "Discoid lupus erythematosus", "Seborrhoeic dermatitis",
          "Insect bite reactions", "Keloid and hypertrophic scars (intralesional)"],
  uses="Topical betamethasone is a potent corticosteroid used for inflammatory skin conditions "
       "including eczema, psoriasis and contact dermatitis, applied for short courses to control "
       "flares. It is effective and inexpensive, but it is also one of the most misused medicines "
       "in India, where potent steroid creams, often in irrational combinations with antifungals "
       "and antibiotics, are sold over the counter and used as fairness creams or for ringworm, "
       "causing widespread steroid damage to skin and contributing to antifungal resistance.",
  moa="Binds the cytosolic glucocorticoid receptor in keratinocytes, fibroblasts, Langerhans cells "
      "and infiltrating leucocytes, and the activated receptor alters gene transcription to "
      "suppress pro-inflammatory cytokines, chemokines and adhesion molecules through NF-kappa-B "
      "inhibition, while inducing anti-inflammatory proteins. The result is reduced inflammation, "
      "vasoconstriction, reduced capillary permeability and antiproliferative effects on "
      "keratinocytes. The same antiproliferative and vasoconstrictive effects on prolonged use "
      "cause dermal atrophy, telangiectasia and striae.",
  adult="Apply a thin film once or twice daily to the affected area only, for the shortest period "
        "needed, typically 1 to 2 weeks; psoriasis of the scalp or thick plaques may need longer "
        "under supervision. Use the fingertip unit guide to judge quantity. Step down to a weaker "
        "steroid or an emollient as the condition improves. Do not use on the face, groin, axillae "
        "or under occlusion unless specifically directed.",
  ped="Potent steroids should be used in children only on specialist or careful medical advice, "
      "for short periods and small areas, because children have a higher surface area to weight "
      "ratio and absorb proportionally more, with risk of growth suppression and adrenal "
      "suppression. Mild steroids such as hydrocortisone 1 percent are preferred for children's "
      "faces and nappy areas.",
  maxd="Generally no more than 45 to 50 g per week of the 0.1 percent preparation in an adult, and "
       "much less for children or for prolonged use.",
  forms=["Cream 0.05 percent / 0.1 percent", "Ointment 0.1 percent", "Lotion", "Scalp application",
         "Combination with neomycin, gentamicin, clotrimazole, miconazole or salicylic acid"],
  se_common=["Skin thinning and atrophy with prolonged use", "Burning or stinging on application",
             "Telangiectasia (visible small blood vessels)", "Striae (stretch marks)",
             "Acneiform eruption and perioral dermatitis", "Hypertrichosis",
             "Hypopigmentation of treated skin", "Folliculitis"],
  se_serious=["Steroid-induced rosacea and perioral dermatitis, particularly from facial use",
              "Tinea incognito: ringworm masked and worsened by steroid application, which is "
              "extremely common in India and makes the fungal infection extensive and hard to treat",
              "Topical steroid withdrawal syndrome with burning, redness and rebound flare after "
              "prolonged misuse, particularly on the face",
              "Adrenal suppression and Cushing syndrome from extensive or prolonged application, "
              "especially in children or under occlusion",
              "Glaucoma and cataract from periocular use",
              "Secondary bacterial, fungal or viral infection",
              "Growth suppression in children"],
  contra=["Untreated bacterial, fungal, viral or parasitic skin infection, including ringworm, "
          "impetigo, herpes simplex and scabies",
          "Acne, rosacea and perioral dermatitis", "Use as a skin-lightening or fairness cream",
          "Application to broken or ulcerated skin",
          "Infants under 1 year (relative)", "Known hypersensitivity"],
  warn="Misuse of potent topical steroids is a major public health problem in India and deserves "
       "direct counselling. These creams must never be used for ringworm or any fungal infection: "
       "they temporarily reduce the redness and itch while allowing the fungus to spread, producing "
       "tinea incognito that is extensive, atypical and far harder to treat, and the widely sold "
       "combination creams containing a potent steroid with an antifungal have contributed "
       "substantially to terbinafine-resistant dermatophyte infection. They must also never be used "
       "as fairness or skin-lightening creams, a very common misuse that causes permanent skin "
       "thinning, visible vessels, acne, facial hair and a painful withdrawal reaction when stopped. "
       "On the face, groin and in children, only mild steroids should be used and only briefly. "
       "Patients should be taught the fingertip unit so they apply enough to work but not more, "
       "should use emollients generously alongside, and should have a clear stopping point rather "
       "than an open-ended supply.",
  inter=[("Topical antifungals in fixed-dose combination", "The steroid worsens fungal infection; plain antifungal should be used for ringworm", "major"),
         ("Occlusive dressings", "Greatly increase absorption and the risk of local and systemic effects", "major"),
         ("Other topical steroids", "Additive effect and risk; do not layer products", "moderate"),
         ("Ritonavir and itraconazole", "Can raise systemic steroid levels with extensive use", "moderate")],
  food="Not applicable. Emollients should be applied generously and can be used at the same time, "
       "separated by 15 to 30 minutes from the steroid.",
  preg="Short-term use on small areas is considered acceptable; avoid extensive or prolonged "
       "application.",
  lact="Compatible with breastfeeding; avoid application to the nipple area, or wash it off "
       "thoroughly before feeding.",
  organ="No specific adjustment, but extensive application in any patient increases systemic "
        "absorption.",
  store="Below 25 degrees Celsius. Do not freeze. Keep the tube closed. Do not retain part-used "
        "tubes for self-treatment of future unrelated rashes.",
  od="Excessive or prolonged application causes local atrophy and systemic steroid effects "
     "including adrenal suppression. Management is gradual withdrawal, substituting a weaker "
     "steroid and emollients, with dermatological advice for topical steroid withdrawal reactions.",
  monitor="Clinical response over 1 to 2 weeks, skin thickness and signs of atrophy or "
          "telangiectasia at treated sites, quantity used over time, and growth in children. "
          "Reassess the diagnosis if the rash is not improving, especially considering fungal "
          "infection.",
  counsel=["Use it thinly, only on the affected skin, once or twice a day, for the short course your doctor has set",
           "Never use this cream for ringworm or any fungal infection; it makes the fungus spread and much harder to cure",
           "Never use it as a fairness or skin-lightening cream; it permanently damages the skin",
           "Do not use it on the face, groin or armpits unless your doctor specifically said to",
           "Use a moisturiser generously alongside it; the moisturiser is the long-term treatment and the steroid is for flares",
           "Do not keep the tube to use on any future rash",
           "If the rash is not getting better in a week or two, go back to your doctor rather than continuing"],
  price="Cream 15 g around Rs 30 to 90.", pregnancy_category="US FDA former category C")

D("adrenaline", "Adrenaline (Epinephrine)",
  cls="Alpha and beta adrenergic agonist (catecholamine)", atc="C01CA24", rx=True, sched="Schedule H",
  alias=["epinephrine", "epipen", "adrenalin"],
  brands_in=["Adrenaline Injection IP", "Epipen", "Adrenor"], brands_gl=["EpiPen", "Auvi-Q", "Adrenaclick"],
  treats=["Anaphylaxis", "Cardiac arrest", "Severe acute asthma unresponsive to other treatment",
          "Angioedema with airway compromise", "Severe croup (nebulised)",
          "Local vasoconstriction with local anaesthetics", "Symptomatic bradycardia and "
          "hypotension in shock"],
  uses="Adrenaline is the first and only definitive treatment for anaphylaxis, and it must be given "
       "immediately by intramuscular injection into the outer thigh without waiting for other "
       "measures. It is also used in cardiac arrest, in nebulised form for severe croup, and added "
       "to local anaesthetics to prolong their effect. Antihistamines and steroids are adjuncts in "
       "anaphylaxis and never substitutes for adrenaline, and delay in giving adrenaline is the "
       "single most important factor in anaphylaxis deaths.",
  moa="A non-selective agonist at alpha-1, alpha-2, beta-1 and beta-2 adrenergic receptors. In "
      "anaphylaxis each action is therapeutically essential: alpha-1 stimulation causes "
      "vasoconstriction that reverses hypotension and reduces mucosal oedema in the larynx; beta-1 "
      "stimulation increases cardiac rate and contractility; and beta-2 stimulation produces "
      "bronchodilatation and, importantly, stabilises mast cells and basophils to reduce further "
      "mediator release. No other single drug does all of these, which is why nothing substitutes "
      "for it.",
  adult="Anaphylaxis: 0.5 mg (0.5 mL of 1 mg/mL, that is 1 in 1000) intramuscularly into the "
        "anterolateral thigh, repeated every 5 minutes if there is no improvement. Auto-injectors "
        "deliver 0.3 mg. Cardiac arrest: 1 mg of 1 in 10,000 intravenously every 3 to 5 minutes. "
        "Nebulised for croup: 0.5 mg/kg of 1 in 1000 up to 5 mL. Intravenous adrenaline for "
        "anaphylaxis is reserved for specialist settings with monitoring, because of the risk of "
        "arrhythmia from dosing errors.",
  ped="Anaphylaxis intramuscular dose: 0.15 mg for children under 6 years or under 25 kg "
      "(auto-injector 0.15 mg), 0.3 mg for 6 to 12 years, and 0.5 mg above 12 years. Dose by weight "
      "at 0.01 mg/kg. Cardiac arrest: 0.01 mg/kg intravenously.",
  maxd="Repeated as clinically required; there is no fixed ceiling in anaphylaxis or cardiac "
       "arrest.",
  forms=["Injection 1 mg/mL (1 in 1000) ampoule", "Injection 0.1 mg/mL (1 in 10,000) prefilled "
         "syringe", "Auto-injector 0.15 mg / 0.3 mg / 0.5 mg", "Nebuliser solution",
         "With local anaesthetics"],
  se_common=["Palpitations and tachycardia", "Tremor", "Anxiety and a feeling of impending doom",
             "Headache", "Pallor", "Sweating", "Nausea", "Dizziness",
             "Transient rise in blood pressure"],
  se_serious=["Arrhythmia including ventricular tachycardia and fibrillation, mainly with "
              "intravenous administration or dosing errors",
              "Myocardial ischaemia and infarction, particularly in older patients with coronary "
              "disease",
              "Severe hypertension and intracranial haemorrhage",
              "Pulmonary oedema", "Tissue necrosis if extravasated or injected into a digit",
              "Hyperglycaemia and lactic acidosis",
              "Accidental digital injection from an auto-injector, causing vasospasm"],
  contra=["There is no absolute contraindication to adrenaline in anaphylaxis or cardiac arrest, "
          "because the condition is immediately life-threatening and nothing else works",
          "Relative cautions in ischaemic heart disease, severe hypertension and thyrotoxicosis "
          "apply only to non-emergency use"],
  warn="The critical message is that adrenaline must be given early and intramuscularly into the "
       "outer mid-thigh for anaphylaxis, and that hesitation is far more dangerous than the drug. "
       "There is no contraindication in a genuine anaphylactic reaction, including in pregnancy, "
       "cardiac disease or the elderly. Antihistamines and hydrocortisone work too slowly to "
       "treat airway or circulatory compromise and must never delay adrenaline. The subcutaneous "
       "route and the deltoid are inferior and should not be used. After adrenaline is given, the "
       "patient must be laid flat with legs raised (or sat up if breathing is the main problem), "
       "must not be stood up, since standing has precipitated fatal cardiac arrest in anaphylaxis, "
       "and must be taken to hospital and observed for several hours because of biphasic reactions. "
       "Patients at risk should carry two auto-injectors, know how and when to use them, and have "
       "them in date; the commonest reasons for failure are the device being left at home, out of "
       "date or used incorrectly. Intravenous adrenaline for anaphylaxis outside a monitored "
       "setting has caused deaths from dosing confusion between 1 in 1000 and 1 in 10,000.",
  inter=[("Non-selective beta blockers such as propranolol", "Blunt the response to adrenaline and can cause unopposed alpha-mediated severe hypertension and reflex bradycardia; larger adrenaline doses and glucagon may be needed", "major"),
         ("Tricyclic antidepressants and MAO inhibitors", "Markedly enhanced pressor response and arrhythmia risk", "major"),
         ("Alpha blockers", "Blunt the vasoconstrictor response", "moderate"),
         ("Digoxin and other proarrhythmic drugs", "Increased arrhythmia risk", "moderate"),
         ("Volatile anaesthetics", "Increased arrhythmia risk", "moderate"),
         ("Antidiabetic drugs", "Adrenaline raises blood glucose", "moderate")],
  food="Not applicable.",
  preg="Adrenaline must be given for anaphylaxis in pregnancy without hesitation; untreated "
       "anaphylaxis is far more dangerous to mother and fetus.",
  lact="Compatible; not orally absorbed by the infant.",
  organ="No adjustment; it is used in emergencies regardless of organ function.",
  store="Below 25 degrees Celsius, protected from light, in the original carton. Do not refrigerate "
        "or freeze auto-injectors. Adrenaline oxidises on exposure to light and air, so a solution "
        "that is pink, brown or contains a precipitate must be discarded. Check the expiry date of "
        "auto-injectors regularly and replace them; a device in a hot car or direct sun degrades "
        "faster, which matters in the Indian climate.",
  od="Overdose causes severe hypertension, tachyarrhythmia, pulmonary oedema, cerebral haemorrhage "
     "and myocardial infarction. Management is supportive with short-acting alpha blockade such as "
     "phentolamine for severe hypertension and a short-acting beta blocker for arrhythmia, in "
     "intensive care.",
  monitor="Response of airway, breathing and circulation; blood pressure, pulse and rhythm; and "
          "observation in hospital for at least 6 to 12 hours after anaphylaxis because of biphasic "
          "reactions. Referral to an allergy service, provision of two auto-injectors, an "
          "anaphylaxis action plan and training for the patient and family.",
  counsel=["If you have anaphylaxis, use your adrenaline injector immediately into the outer thigh, through clothing if necessary, before anything else",
           "Call for an ambulance straight away even if you feel better, because the reaction can come back",
           "Lie flat with your legs raised, or sit up if breathing is the main problem; do not stand up or walk",
           "Carry two auto-injectors at all times and check the expiry dates",
           "Make sure family, friends, teachers or colleagues know where it is and how to use it",
           "Antihistamines and steroid tablets are not a substitute; adrenaline is the only treatment that works fast enough",
           "Keep the device out of direct sunlight and heat, and never in a car on a hot day",
           "Get an allergy referral to identify the trigger and have a written action plan"],
  price="Adrenaline ampoule around Rs 15 to 40; auto-injectors are considerably more expensive and "
        "not always easily available in India.",
  pregnancy_category="US FDA former category C, but given without hesitation in anaphylaxis")

D("tranexamic_acid", "Tranexamic acid",
  cls="Antifibrinolytic (lysine analogue)", atc="B02AA02", rx=True, sched="Schedule H",
  alias=["txa", "trapic", "cyklokapron", "pause"],
  brands_in=["Trapic", "Pause", "Texid", "Clip"], brands_gl=["Cyklokapron", "Lysteda"],
  treats=["Heavy menstrual bleeding (menorrhagia)", "Trauma with significant haemorrhage",
          "Post-partum haemorrhage", "Surgical bleeding prophylaxis",
          "Epistaxis", "Dental extraction in patients with bleeding disorders",
          "Hereditary angioedema prophylaxis", "Melasma (topical and oral, off-label)"],
  uses="Tranexamic acid reduces bleeding by stabilising clots and is used for heavy periods, where "
       "it cuts menstrual blood loss by about a third to a half, and in trauma and post-partum "
       "haemorrhage, where the CRASH-2 and WOMAN trials showed it reduces death from bleeding when "
       "given early. It is also used in surgery to reduce transfusion requirements and for "
       "epistaxis and dental bleeding. In India it is additionally used off-label, often orally, "
       "for melasma.",
  moa="Tranexamic acid is a synthetic lysine analogue that competitively binds the lysine-binding "
      "sites on plasminogen and plasmin, preventing them from attaching to fibrin. Because "
      "plasminogen must bind fibrin to be efficiently activated to plasmin, blocking these sites "
      "inhibits fibrinolysis and stabilises clots that have already formed. It does not promote "
      "clot formation, which is why its thrombotic risk is lower than often assumed, but it does "
      "prevent the dissolution of existing clot, which is the basis of both its benefit and its "
      "caution in patients with active thrombosis.",
  adult="Heavy menstrual bleeding: 1 g three times daily for up to 4 days, started at the onset of "
        "bleeding; it should not be taken continuously through the cycle. Trauma: 1 g intravenously "
        "over 10 minutes as soon as possible and within 3 hours of injury, then 1 g over 8 hours; "
        "benefit falls sharply with delay and may be harmful after 3 hours. Post-partum "
        "haemorrhage: 1 g intravenously within 3 hours of birth. Surgical use: 10 to 15 mg/kg before "
        "incision.",
  ped="15 to 25 mg/kg per dose two or three times daily, or 10 to 15 mg/kg intravenously, under "
      "specialist direction.",
  maxd="Up to 4 g daily in divided doses for short periods.",
  forms=["Tablet 500 mg", "Injection 100 mg/mL (500 mg in 5 mL)", "Mouthwash",
         "Topical formulations", "Combination with mefenamic acid"],
  se_common=["Nausea", "Vomiting", "Diarrhoea", "Headache", "Dizziness",
             "Transient hypotension if injected rapidly", "Nasal and sinus symptoms"],
  se_serious=["Venous and arterial thrombosis including deep vein thrombosis, pulmonary embolism, "
              "myocardial infarction and stroke, particularly in patients already at thrombotic risk",
              "Seizures, dose-related and seen mainly with high intravenous doses in cardiac surgery",
              "Visual disturbance and retinal artery or vein occlusion with prolonged use",
              "Acute kidney injury and ureteric clot obstruction in upper urinary tract bleeding",
              "Severe hypersensitivity (rare)",
              "Colour vision change requiring discontinuation"],
  contra=["Active thromboembolic disease: deep vein thrombosis, pulmonary embolism, arterial thrombosis",
          "History of thrombosis or a known thrombophilia (relative)",
          "Subarachnoid haemorrhage",
          "Active intravascular coagulation",
          "Severe renal impairment without dose adjustment",
          "Acquired colour vision defect",
          "Haematuria from an upper urinary tract source, where clot retention and obstruction may "
          "occur",
          "Concurrent combined hormonal contraception (relative, because of additive thrombotic risk)",
          "Tranexamic acid hypersensitivity"],
  warn="Timing determines benefit in trauma and obstetric haemorrhage: given within the first hour "
       "it saves lives, by three hours the benefit has largely disappeared, and beyond that it may "
       "increase bleeding deaths, so it is an early treatment rather than a late rescue. For heavy "
       "periods it should be taken only during the bleeding days, not continuously, and it does not "
       "treat the cause, so persistent menorrhagia needs investigation for fibroids, "
       "adenomyosis, bleeding disorders or endometrial pathology, particularly in women over 45 or "
       "with intermenstrual bleeding. Thrombotic risk, though lower than often feared, is real in "
       "patients with a history of thrombosis, thrombophilia or concurrent combined hormonal "
       "contraception, and such patients need individual assessment. Dose reduction is required in "
       "renal impairment. Any visual disturbance or change in colour vision on treatment should "
       "prompt stopping the drug. The widespread off-label oral use for melasma in India lacks "
       "strong safety data for prolonged courses and should be a considered dermatological decision "
       "rather than casual self-medication.",
  inter=[("Combined hormonal contraceptives", "Additive thrombotic risk; use with caution and consider alternatives", "major"),
         ("Factor IX complex and anti-inhibitor coagulant concentrates", "Increased thrombotic risk", "major"),
         ("Tretinoin (all-trans retinoic acid)", "Increased thrombotic risk", "major"),
         ("Hormone replacement therapy", "Additive thrombotic risk", "moderate"),
         ("Anticoagulants", "Opposing effects; combination needs specialist assessment", "moderate")],
  food="Can be taken with or without food. Adequate hydration is sensible, particularly with "
       "urinary tract bleeding.",
  preg="Used in post-partum haemorrhage and in pregnancy when bleeding requires treatment; it "
       "crosses the placenta but is used because the maternal benefit is clear.",
  lact="Small amounts pass into milk; short-term use is considered acceptable.",
  organ="Dose reduction is required in renal impairment, roughly proportional to the fall in "
        "creatinine clearance, because the drug is renally excreted; avoid or substantially reduce "
        "in severe impairment. No hepatic adjustment.",
  store="Below 25 to 30 degrees Celsius, protected from light.",
  od="Overdose may cause nausea, vomiting, hypotension, dizziness and seizures. Treatment is "
     "supportive; haemodialysis removes the drug.",
  monitor="Bleeding response, and in heavy menstrual bleeding, haemoglobin and ferritin with "
          "investigation of the underlying cause. Visual function with prolonged use. Renal "
          "function for dosing. Vigilance for symptoms of thrombosis.",
  counsel=["For heavy periods, take it only on the days you are bleeding, up to four days, not all month",
           "It reduces the bleeding but does not treat the cause; make sure the cause has been looked into",
           "Tell your doctor if you have ever had a clot in the leg or lung, a stroke or a heart attack",
           "If you take the combined contraceptive pill, mention it, as the combination increases clot risk",
           "Stop it and tell your doctor about any change in your vision or colour vision",
           "Report leg pain or swelling, chest pain or sudden breathlessness immediately",
           "In an injury or after childbirth, this medicine works best when given in the first hour"],
  price="Around Rs 60 to 180 for a strip of 10 (500 mg).",
  pregnancy_category="US FDA former category B")

D("levonorgestrel_ec", "Levonorgestrel (Emergency contraceptive pill)",
  cls="Progestogen emergency contraceptive", atc="G03AD01", rx=False, sched="OTC in India",
  alias=["i-pill", "unwanted 72", "plan b", "morning after pill", "ecp"],
  brands_in=["i-Pill", "Unwanted 72", "Preventol", "No-Will"], brands_gl=["Plan B One-Step", "Levonelle"],
  treats=["Emergency contraception after unprotected intercourse",
          "Emergency contraception after contraceptive failure such as a split condom or missed pills"],
  uses="Levonorgestrel 1.5 mg is an emergency contraceptive taken as a single dose as soon as "
       "possible after unprotected intercourse, licensed for use within 72 hours and retaining some "
       "effect up to 96 hours, with efficacy falling substantially with every passing day. It is "
       "not an abortion pill, does not end an established pregnancy, and is not intended as a "
       "regular contraceptive method. It is freely available over the counter in India.",
  moa="The predominant mechanism is inhibition or delay of ovulation by suppressing the "
      "luteinising hormone surge, which is why it works only if taken before ovulation has "
      "occurred and fails if the surge has already begun. It may also thicken cervical mucus and "
      "alter tubal transport. It does not prevent implantation of a fertilised egg and has no "
      "effect on an established pregnancy, which is the key point distinguishing it from "
      "medical abortion.",
  adult="1.5 mg as a single oral dose, taken as soon as possible and ideally within 12 hours, "
        "licensed up to 72 hours after unprotected intercourse. If vomiting occurs within 3 hours, "
        "the dose should be repeated. A double dose of 3 mg is advised for women weighing over "
        "about 70 to 80 kg or with a BMI above 26, in whom efficacy is reduced, and for women "
        "taking enzyme-inducing drugs, although a copper intrauterine device or ulipristal is "
        "preferable in those situations.",
  ped="Can be used by adolescents, with the same dosing. Access should not be refused on grounds "
      "of age, though safeguarding considerations and an opportunity to discuss ongoing "
      "contraception and sexual health should be part of the consultation.",
  maxd="A single 1.5 mg dose per episode; it can be used more than once in a cycle if necessary, "
       "although repeated use indicates an urgent need for reliable ongoing contraception.",
  forms=["Tablet 1.5 mg", "Tablet 0.75 mg (two tablets taken together)"],
  se_common=["Nausea", "Vomiting", "Abdominal pain", "Fatigue", "Headache", "Dizziness",
             "Breast tenderness", "Menstrual disturbance with the next period coming earlier or "
             "later than expected", "Spotting"],
  se_serious=["Failure of contraception with resulting pregnancy, which is why a pregnancy test is "
              "needed if the next period is more than a week late",
              "Ectopic pregnancy, which must be considered in any woman with abdominal pain after "
              "emergency contraception failure",
              "Severe hypersensitivity (rare)"],
  contra=["Known or suspected established pregnancy, in which it is ineffective rather than harmful",
          "Severe hepatic impairment (relative)",
          "Levonorgestrel hypersensitivity",
          "Not a contraindication but important: it is not suitable as a regular contraceptive "
          "method"],
  warn="Timing is everything: the sooner it is taken the better it works, and efficacy drops sharply "
       "after 24 hours and substantially by 72 hours, so there is no reason to delay. It does not "
       "work if ovulation has already happened, which is why a copper intrauterine device, "
       "effective up to 5 days and far more reliable regardless of cycle timing, is the most "
       "effective emergency option and should be offered where available. Efficacy is reduced at "
       "higher body weight. It provides no protection against sexually transmitted infections, and "
       "an episode of unprotected intercourse is an opportunity to discuss testing. It does not "
       "protect against pregnancy from intercourse occurring after it is taken, so a barrier method "
       "or starting regular contraception is needed for the rest of the cycle. Repeated reliance on "
       "emergency contraception, which is common in India given its easy availability, is both less "
       "effective and more disruptive than any regular method, and the consultation should always "
       "include a discussion of ongoing contraception. A pregnancy test is necessary if the next "
       "period is more than a week late or is unusually light.",
  inter=[("Enzyme-inducing drugs: rifampicin, carbamazepine, phenytoin, efavirenz, St John's wort", "Substantially reduce levonorgestrel levels and efficacy; a copper intrauterine device is preferred, or a double 3 mg dose if not", "major"),
         ("Ulipristal acetate", "Each reduces the effectiveness of the other; do not use both, and do not start progestogen contraception for 5 days after ulipristal", "major"),
         ("Ciclosporin", "Levonorgestrel may raise ciclosporin levels", "moderate"),
         ("Hormonal contraception started afterwards", "Can be started immediately after levonorgestrel, with 7 days of additional barrier precautions", "minor")],
  food="Can be taken with or without food. Taking it with a light snack may reduce nausea. If "
       "vomiting occurs within 3 hours, another dose is needed.",
  preg="Not effective in an established pregnancy and not harmful to it; it is not an abortifacient. "
       "If pregnancy occurs despite it, there is no evidence of fetal harm.",
  lact="Compatible with breastfeeding; levonorgestrel passes into milk in small amounts and is "
       "considered safe. Some guidance suggests expressing and discarding milk for 8 hours, though "
       "most consider this unnecessary.",
  organ="No specific renal adjustment. Avoid in severe hepatic impairment.",
  store="Below 25 to 30 degrees Celsius in a dry place, protected from light.",
  od="Overdose has not been associated with serious effects beyond nausea, vomiting and withdrawal "
     "bleeding. Treatment is supportive.",
  monitor="A pregnancy test if the next period is more than 7 days late, lighter than usual or "
          "absent; consideration of sexually transmitted infection testing; and initiation of a "
          "reliable ongoing contraceptive method.",
  counsel=["Take it as soon as you can; it works much better in the first 24 hours and much less well by 72 hours",
           "It is not an abortion pill and will not harm or end an existing pregnancy",
           "If you vomit within three hours, you need to take another dose",
           "It does not protect you for the rest of the cycle; use condoms or start a regular method",
           "Your next period may come earlier or later than usual, and may be heavier or lighter",
           "Do a pregnancy test if your period is more than a week late",
           "It gives no protection against sexually transmitted infections; consider getting tested",
           "If you weigh more than about 70 to 80 kg or take epilepsy or tuberculosis medicines, it works less well; ask about a copper coil instead",
           "Repeated use is not a good contraceptive plan; talk to a doctor about a reliable ongoing method"],
  price="Around Rs 70 to 120 per tablet.",
  pregnancy_category="Not applicable; ineffective in established pregnancy")

D("n_acetylcysteine", "N-acetylcysteine (Acetylcysteine)",
  cls="Antidote and mucolytic (glutathione precursor)", atc="V03AB23", rx=True, sched="Schedule H",
  alias=["nac", "mucomix", "parvolex", "fluimucil"],
  brands_in=["Mucomix", "Acetadote", "Antoxipan", "Effizinc"], brands_gl=["Acetadote", "Mucomyst", "Cetylev"],
  treats=["Paracetamol (acetaminophen) overdose", "Mucolysis in cystic fibrosis and bronchiectasis",
          "Prevention of contrast-induced nephropathy (debated)",
          "Acute liver failure of non-paracetamol cause (adjunct)",
          "Dry eye (topical)", "Meconium ileus"],
  uses="N-acetylcysteine is the specific antidote for paracetamol poisoning and is the reason "
       "paracetamol overdose is survivable when treated promptly. It is most effective within 8 "
       "hours of ingestion but is still given much later, including in established liver failure, "
       "where it improves outcomes. Separately it is used as a mucolytic to thin tenacious "
       "secretions and has been used, with mixed evidence, to prevent contrast nephropathy.",
  moa="N-acetylcysteine is a precursor of cysteine and therefore of glutathione. In paracetamol "
      "overdose, the normal conjugation pathways saturate and more paracetamol is oxidised by "
      "CYP2E1 to the reactive metabolite NAPQI, which is normally detoxified by conjugation with "
      "glutathione. Once hepatic glutathione is depleted below about 30 percent, NAPQI binds "
      "hepatocyte proteins and causes centrilobular necrosis. N-acetylcysteine replenishes "
      "glutathione stores, provides an alternative substrate for direct NAPQI conjugation, and in "
      "late presentations has additional antioxidant, anti-inflammatory and microcirculatory "
      "benefits. As a mucolytic, its free sulfhydryl group reduces the disulfide bonds that "
      "cross-link mucus glycoproteins, lowering viscosity.",
  adult="Paracetamol overdose, intravenous: the standard regimen is 150 mg/kg over 1 hour, then "
        "50 mg/kg over 4 hours, then 100 mg/kg over 16 hours, with local protocols now often using "
        "a simplified two-bag regimen that reduces infusion reactions. Treatment should start "
        "immediately in a significant overdose without waiting for levels if presentation is late "
        "or the ingestion is staggered. Mucolytic: 600 mg once or twice daily orally, or nebulised "
        "solution. Exact antidote dosing must follow the treating hospital's protocol and a "
        "paracetamol nomogram.",
  ped="Same weight-based antidote regimen with fluid volumes adjusted to avoid hyponatraemia from "
      "excessive free water, which is a specific hazard in small children. Must follow a paediatric "
      "protocol.",
  maxd="Determined by weight-based antidote protocols; infusions are continued as long as needed in "
       "liver failure.",
  forms=["Injection 200 mg/mL", "Effervescent tablet 600 mg", "Sachet of granules 200 mg / 600 mg",
         "Nebuliser solution 20 percent", "Eye drops"],
  se_common=["Nausea and vomiting, particularly with oral administration, which has an unpleasant "
             "sulphurous taste",
             "Flushing", "Rash", "Mild hypotension during infusion", "Bronchospasm with nebulised "
             "use"],
  se_serious=["Anaphylactoid reaction during intravenous infusion, with flushing, urticaria, "
              "wheeze, hypotension and occasionally angioedema, which is rate-related and usually "
              "managed by pausing the infusion, giving an antihistamine and restarting more slowly "
              "rather than abandoning the antidote",
              "Hyponatraemia from excessive hypotonic fluid, particularly in children",
              "Severe bronchospasm in asthmatic patients receiving nebulised acetylcysteine",
              "Rarely, true anaphylaxis"],
  contra=["Acetylcysteine hypersensitivity, although a previous anaphylactoid reaction is not an "
          "absolute contraindication when the antidote is needed, since it can be given with "
          "premedication and a slower rate",
          "Caution in asthma for nebulised use"],
  warn="In paracetamol poisoning the overriding principle is to start treatment early and not to "
       "be deterred by an apparently well patient, because the first 24 hours are typically "
       "asymptomatic while hepatic injury is developing, and the antidote is nearly completely "
       "protective within 8 hours while becoming progressively less effective thereafter. Treatment "
       "should begin without waiting for levels in a staggered overdose, a late presentation or when "
       "the timing is uncertain. The infusion reaction seen in the first hour is an anaphylactoid "
       "histamine release related to the infusion rate rather than true allergy, and the correct "
       "response is to pause, treat with an antihistamine and restart at a slower rate rather than "
       "to withhold a life-saving antidote. Any patient who has taken a paracetamol overdose needs "
       "both medical treatment and mental health assessment, and because paracetamol is in so many "
       "combination products, accidental overdose from doubling up on cold remedies is common and "
       "should be asked about specifically.",
  inter=[("Activated charcoal", "May adsorb oral acetylcysteine; intravenous administration avoids this issue", "moderate"),
         ("Nitroglycerin", "Enhanced hypotension and headache", "moderate"),
         ("Carbamazepine", "Acetylcysteine may reduce its levels", "minor")],
  food="Oral acetylcysteine can be mixed with juice or soft drink to improve the taste. Nausea is "
       "common; antiemetics such as ondansetron are often needed.",
  preg="Used without hesitation in paracetamol overdose in pregnancy; it crosses the placenta and "
       "protects the fetal liver, and treating the mother is the priority.",
  lact="Compatible; treatment should not be withheld.",
  organ="No specific adjustment, though fluid volumes need care in renal impairment and in small "
        "children. Continued in hepatic failure as part of supportive management.",
  store="Below 25 degrees Celsius, protected from light. Solutions may develop a purple tint, which "
        "does not affect potency. Use opened vials promptly.",
  od="Excessive acetylcysteine can cause nausea, vomiting and, through excessive hypotonic fluid, "
     "hyponatraemia and seizures, particularly in children. Management involves correcting fluid "
     "and electrolytes.",
  monitor="Serum paracetamol concentration plotted against time since ingestion, liver "
          "transaminases, INR and prothrombin time, creatinine, venous or arterial pH and lactate, "
          "and blood glucose. Repeat INR and transaminases at the end of the infusion to decide "
          "whether to continue. Mental health assessment in every deliberate overdose.",
  counsel=["If you or anyone else has taken too much paracetamol, go to hospital immediately even if you feel completely well; the damage is silent at first",
           "This antidote works best within the first eight hours, so do not wait for symptoms",
           "Flushing, a rash or wheeze during the drip is usually caused by the infusion speed and is managed by slowing it, not by stopping treatment",
           "Count every medicine containing paracetamol, including cold and flu remedies, when working out how much was taken",
           "If you took it deliberately, you will also be offered support and someone to talk to, which is an important part of treatment"],
  price="Injection around Rs 100 to 300 per vial; oral sachets about Rs 100 to 250.",
  pregnancy_category="US FDA former category B")

D("zinc_sulfate", "Zinc (Zinc sulfate / gluconate / acetate)",
  cls="Trace element supplement", atc="A12CB01", rx=False, sched="OTC",
  alias=["zinc", "zincovit", "zinconia", "zinc supplement"],
  brands_in=["Zinconia", "Zincovit (multivitamin)", "Z&D", "Zinc Sulphate Dispersible IP"],
  brands_gl=["Zinc Sulfate", "Galzin"],
  treats=["Acute diarrhoea in children (with ORS)", "Zinc deficiency",
          "Acrodermatitis enteropathica", "Wilson disease (zinc acetate)",
          "Delayed wound healing with deficiency", "Growth faltering with deficiency",
          "Adjunct in severe acute malnutrition"],
  uses="Zinc given alongside oral rehydration salts is standard treatment for acute diarrhoea in "
       "children, shortening the episode by about a day, reducing stool volume and, importantly, "
       "reducing the number of further diarrhoeal episodes over the following two to three months. "
       "It is a core component of India's diarrhoea management programme. It also treats zinc "
       "deficiency, which is common in children with repeated infections and poor diets, and zinc "
       "acetate is used as maintenance therapy in Wilson disease.",
  moa="Zinc is an essential cofactor for more than 300 enzymes and a structural component of zinc "
      "finger transcription factors, and it is central to cell division, protein synthesis, immune "
      "function, growth and wound healing. In diarrhoea it improves absorption of water and "
      "electrolytes, promotes regeneration of intestinal epithelium, increases brush border enzyme "
      "levels and enhances both cellular and humoral immune responses to the infecting organism. "
      "In Wilson disease, zinc induces intestinal metallothionein, which preferentially binds "
      "copper and prevents its absorption.",
  adult="Zinc deficiency: 15 to 45 mg of elemental zinc daily. Wilson disease maintenance: 50 mg of "
        "elemental zinc three times daily on an empty stomach, under specialist supervision.",
  ped="Acute diarrhoea: 20 mg of elemental zinc once daily for 14 days for children aged 6 months "
      "to 5 years, and 10 mg daily for infants under 6 months. The full 14 days matters, because "
      "much of the benefit is in preventing recurrence over the following months, and parents "
      "commonly stop once the diarrhoea settles. Dispersible tablets can be dissolved in a small "
      "amount of breast milk, ORS or clean water.",
  maxd="Adults should generally not exceed about 40 mg of elemental zinc daily long term without "
       "supervision, because of copper deficiency risk.",
  forms=["Dispersible tablet 20 mg elemental zinc", "Syrup 20 mg/5 mL", "Capsule",
         "Zinc acetate 25 mg / 50 mg (Wilson disease)", "Numerous multivitamin combinations"],
  se_common=["Nausea and vomiting, particularly if taken on an empty stomach", "Metallic taste",
             "Abdominal discomfort", "Diarrhoea at high doses"],
  se_serious=["Copper deficiency with anaemia, neutropenia and myelopathy from prolonged high-dose "
              "supplementation",
              "Impaired iron absorption with long-term high doses",
              "Reduced immune function paradoxically at very high intakes",
              "Gastric erosion with large doses on an empty stomach",
              "Loss of smell with intranasal zinc preparations, which should not be used"],
  contra=["Known zinc hypersensitivity",
          "Caution with prolonged high-dose use because of copper depletion"],
  warn="For childhood diarrhoea the two things that matter are giving zinc alongside ORS rather "
       "than instead of it, and completing the full 14 days even after the diarrhoea has stopped, "
       "since the reduction in subsequent episodes is a major part of the benefit and is lost if "
       "treatment is stopped early. Vomiting after the first dose is common if given on an empty "
       "stomach and is reduced by giving it with or after a feed; a vomited dose should be "
       "repeated. Antibiotics and antimotility drugs are not indicated for most acute childhood "
       "diarrhoea and should not displace ORS and zinc. Long-term high-dose zinc, which people "
       "sometimes take for immunity, causes copper deficiency with anaemia and neurological "
       "problems, so doses above about 40 mg daily should not be continued indefinitely. "
       "Intranasal zinc products have caused permanent loss of smell and should be avoided.",
  inter=[("Tetracyclines and fluoroquinolones", "Mutual chelation reduces absorption of both; separate by at least 2 hours", "major"),
         ("Iron supplements", "Mutual interference with absorption; separate doses", "moderate"),
         ("Calcium and phytate-rich foods", "Reduce zinc absorption", "moderate"),
         ("Copper", "Zinc reduces copper absorption, which is therapeutic in Wilson disease and a hazard otherwise", "moderate"),
         ("Penicillamine", "Reduced absorption of both; separate doses", "moderate"),
         ("Thiazide diuretics", "Increase urinary zinc loss", "minor")],
  food="For children with diarrhoea, give it with or just after a feed to reduce vomiting, and "
       "continue normal feeding and breastfeeding throughout. For zinc deficiency, taking it with "
       "food reduces nausea although absorption is slightly better on an empty stomach. Separate "
       "from iron, calcium and certain antibiotics.",
  preg="Zinc supplementation is used in deficiency and as part of micronutrient supplementation in "
       "pregnancy; high doses should be avoided.",
  lact="Compatible with breastfeeding; requirements are increased during lactation.",
  organ="Use with caution in renal impairment, where zinc can accumulate. No specific hepatic "
        "adjustment except in Wilson disease, where dosing is specialist-directed.",
  store="Below 25 to 30 degrees Celsius in a dry place. Keep dispersible tablets in the blister "
        "until use, as they absorb moisture.",
  od="Acute zinc overdose causes nausea, vomiting, abdominal pain, diarrhoea and, in large "
     "ingestions, gastric corrosion, renal and hepatic injury. Chronic excess causes copper "
     "deficiency with anaemia and neutropenia. Treatment is supportive, with chelation in severe "
     "acute poisoning.",
  monitor="For childhood diarrhoea, completion of the 14-day course and clinical recovery. For "
          "prolonged supplementation, full blood count and copper status. Growth in children with "
          "deficiency.",
  counsel=["Give zinc every day for the full 14 days, even after the diarrhoea has stopped; it reduces the chance of the child getting diarrhoea again over the next few months",
           "Give it together with ORS, not instead of it",
           "Give it with or just after a feed to reduce vomiting, and repeat the dose if the child vomits it up",
           "Keep breastfeeding and keep offering food during the diarrhoea",
           "Dissolve the dispersible tablet in a little breast milk, ORS or clean water",
           "Most childhood diarrhoea does not need antibiotics; ORS and zinc are the treatment",
           "Adults should not take high-dose zinc for months on end, as it causes copper deficiency"],
  price="Around Rs 10 to 30 for a strip of 10 dispersible tablets; often supplied free in national "
        "programmes.",
  pregnancy_category="US FDA former category C at high doses")
