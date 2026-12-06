"""Batch 08 - Psychiatric and neurological agents."""
from _schema import D

D("sertraline", "Sertraline",
  cls="Selective serotonin reuptake inhibitor (SSRI) antidepressant",
  atc="N06AB06", rx=True, sched="Schedule H",
  alias=["zoloft", "serta", "daxid", "serlift"],
  brands_in=["Daxid", "Serlift", "Serta", "Zosert", "Sertima"], brands_gl=["Zoloft", "Lustral"],
  treats=["Major depressive disorder", "Generalised anxiety disorder", "Panic disorder",
          "Obsessive compulsive disorder", "Post-traumatic stress disorder", "Social anxiety disorder",
          "Premenstrual dysphoric disorder", "Premature ejaculation (off-label)"],
  uses="Sertraline is a first-line antidepressant and anti-anxiety medicine, effective in "
       "depression, generalised anxiety, panic disorder, obsessive compulsive disorder, "
       "post-traumatic stress disorder and social anxiety. It is often preferred because it has a "
       "relatively favourable interaction profile, is safe in cardiac disease and is among the "
       "better-studied antidepressants in pregnancy and breastfeeding.",
  moa="Selectively inhibits the presynaptic serotonin transporter (SERT), blocking reuptake of "
      "serotonin from the synaptic cleft and increasing serotonergic neurotransmission. The "
      "immediate increase in synaptic serotonin does not explain the clinical effect, which takes "
      "two to six weeks and is attributed to downstream adaptations including desensitisation of "
      "presynaptic 5-HT1A autoreceptors, increased BDNF expression and enhanced hippocampal "
      "neuroplasticity. Sertraline also has mild dopamine reuptake inhibition, which may "
      "contribute to its activating quality.",
  adult="Depression and OCD: start 50 mg once daily, increasing by 50 mg at intervals of at least "
        "one week to a usual range of 50 to 200 mg daily. Panic disorder, PTSD and social anxiety: "
        "start 25 mg daily for a week to reduce initial anxiety, then 50 mg and titrate. Take at "
        "the same time daily, with food if it causes nausea. Continue for at least 6 to 12 months "
        "after remission of a first episode, and taper over weeks when stopping.",
  ped="Obsessive compulsive disorder in children 6 to 12 years: start 25 mg daily; 13 to 17 years: "
      "start 50 mg daily. Antidepressant use in under-18s requires specialist supervision with "
      "close monitoring for suicidal ideation.",
  maxd="200 mg per day.",
  forms=["Tablet 25 mg / 50 mg / 100 mg", "Oral concentrate"],
  se_common=["Nausea, especially in the first two weeks", "Diarrhoea", "Insomnia or somnolence",
             "Headache", "Dry mouth", "Increased sweating", "Tremor",
             "Sexual dysfunction including delayed ejaculation and reduced libido, which is common "
             "and often persists through treatment", "Initial increase in anxiety or agitation",
             "Reduced appetite"],
  se_serious=["Suicidal thoughts and behaviour, particularly in people under 25 and in the first "
              "weeks of treatment or after a dose change",
              "Serotonin syndrome, especially in combination with other serotonergic drugs",
              "Hyponatraemia from SIADH, mainly in the elderly",
              "Increased bleeding risk, particularly with NSAIDs or anticoagulants",
              "Precipitation of mania or hypomania in undiagnosed bipolar disorder",
              "QT prolongation (less than with citalopram)",
              "Discontinuation syndrome on abrupt stopping",
              "Seizures (rare)", "Angle-closure glaucoma", "Bruxism"],
  contra=["Concurrent or recent monoamine oxidase inhibitor use (14-day washout required)",
          "Concurrent pimozide", "Concurrent linezolid or methylene blue",
          "Sertraline hypersensitivity",
          "Uncontrolled mania"],
  warn="Several points need explaining before starting, because misunderstanding them is the main "
       "reason people stop prematurely. The antidepressant effect takes two to six weeks, while "
       "nausea and jitteriness come in the first days, so patients must be told that feeling worse "
       "before better is common and transient. There is a recognised increase in suicidal thoughts "
       "and self-harm in the first weeks, particularly in people under 25, so close review in that "
       "period is essential and family should be asked to watch for worsening agitation or "
       "hopelessness. Sertraline must never be combined with a monoamine oxidase inhibitor, and "
       "combining it with tramadol, linezolid, triptans, or St John's wort risks serotonin "
       "syndrome, which presents with agitation, fever, shivering, tremor, hyperreflexia and "
       "diarrhoea and is a medical emergency. Sexual side effects are common, frequently "
       "unreported because patients are embarrassed, and worth asking about directly, since they "
       "are a major cause of covert non-adherence. The drug must be tapered over several weeks "
       "rather than stopped suddenly, to avoid a discontinuation syndrome with dizziness, "
       "electric-shock sensations, irritability and flu-like symptoms. Screen for a history of "
       "mania before starting, because an SSRI can precipitate a manic episode in bipolar disorder.",
  boxed="Antidepressants increased the risk of suicidal thinking and behaviour in children, "
        "adolescents and young adults in short-term studies. Monitor closely for clinical "
        "worsening, suicidality or unusual changes in behaviour, especially during the initial few "
        "months of therapy or at times of dose changes.",
  inter=[("Monoamine oxidase inhibitors", "Fatal serotonin syndrome; contraindicated with a 14-day washout each way", "contraindicated"),
         ("Linezolid and methylene blue", "Serotonin syndrome; contraindicated", "contraindicated"),
         ("Pimozide", "Raised pimozide levels with QT prolongation; contraindicated", "contraindicated"),
         ("Tramadol", "Serotonin syndrome and increased seizure risk", "major"),
         ("Triptans such as sumatriptan", "Serotonin syndrome risk, though the combination is often used with caution", "moderate"),
         ("NSAIDs, aspirin, warfarin, clopidogrel", "Additive bleeding risk, particularly gastrointestinal", "major"),
         ("Other serotonergic drugs: SNRIs, St John's wort, lithium, ondansetron", "Serotonin syndrome", "major"),
         ("Warfarin", "Modest INR increase; monitor", "moderate"),
         ("Diuretics and carbamazepine", "Additive hyponatraemia risk", "moderate"),
         ("Pre-existing QT-prolonging drugs", "Additive QT effect", "moderate")],
  food="Can be taken with or without food; taking it with food reduces nausea. Avoid St John's "
       "wort. Alcohol should be limited, as it worsens depression and adds sedation.",
  preg="Sertraline is among the preferred antidepressants in pregnancy, with extensive reassuring "
       "data. Untreated moderate to severe depression carries real risks to mother and baby, so "
       "treatment should not be stopped reflexively; use near term may cause transient neonatal "
       "adaptation symptoms and a small increase in persistent pulmonary hypertension of the "
       "newborn has been debated.",
  lact="Sertraline is the antidepressant of choice during breastfeeding, with the lowest milk "
       "transfer of the SSRIs.",
  organ="No adjustment for renal impairment. Reduce the dose or extend the interval in hepatic "
        "impairment; avoid in severe disease.",
  store="Below 25 to 30 degrees Celsius in a dry place.",
  od="Overdose in isolation is usually not fatal and causes nausea, vomiting, tremor, agitation, "
     "tachycardia and sometimes serotonin syndrome or seizures. Treatment is supportive with "
     "activated charcoal if early. Any overdose in a depressed patient requires mental health "
     "assessment as well as medical care.",
  monitor="Mood, anxiety and function; suicidal ideation at 1 to 2 weeks and regularly thereafter, "
          "especially in young people; sodium in elderly patients after 2 to 4 weeks; weight; "
          "sexual function; and signs of mania.",
  counsel=["It takes two to six weeks to work; nausea and restlessness in the first week are common and settle",
           "Tell someone close to you to watch for worsening mood or agitation in the first few weeks and contact your doctor if it happens",
           "Do not stop it suddenly; it needs reducing gradually over weeks",
           "Tell your doctor about sexual side effects; they are common and there are ways to manage them",
           "Never combine it with tramadol, St John's wort or an MAOI without medical advice",
           "Seek urgent help for agitation with fever, shivering, twitching or confusion",
           "Avoid ibuprofen-type painkillers; they add to bleeding risk",
           "Continue it for at least six to twelve months after you feel well, to prevent relapse"],
  price="Around Rs 40 to 140 for a strip of 10 (50 mg).",
  pregnancy_category="US FDA former category C")

D("escitalopram", "Escitalopram",
  cls="SSRI antidepressant", atc="N06AB10", rx=True, sched="Schedule H",
  alias=["nexito", "lexapro", "cipralex", "escita"],
  brands_in=["Nexito", "Escitalent", "Cipralex", "Rexipra", "S-Pram"], brands_gl=["Lexapro", "Cipralex"],
  treats=["Major depressive disorder", "Generalised anxiety disorder", "Panic disorder",
          "Social anxiety disorder", "Obsessive compulsive disorder"],
  uses="Escitalopram is a widely used first-line SSRI for depression and anxiety disorders, "
       "generally well tolerated with a simple once-daily dose and relatively few drug "
       "interactions. It is particularly favoured for generalised anxiety disorder.",
  moa="The active S-enantiomer of citalopram and the most selective of the SSRIs for the serotonin "
      "transporter, with additional allosteric binding at a second site on the transporter that "
      "may enhance and prolong inhibition. Increased synaptic serotonin leads, over weeks, to "
      "receptor adaptation and neuroplastic changes that produce the clinical effect.",
  adult="Start 5 to 10 mg once daily, increasing to 10 to 20 mg daily after at least a week. "
        "Elderly patients and those with hepatic impairment should not exceed 10 mg daily.",
  ped="Adolescents 12 years and over with depression: 10 mg daily under specialist supervision.",
  maxd="20 mg per day; 10 mg per day in the elderly or hepatic impairment.",
  forms=["Tablet 5 mg / 10 mg / 15 mg / 20 mg", "Oral drops",
         "Combination with clonazepam (widely marketed in India)"],
  se_common=["Nausea", "Insomnia or somnolence", "Increased sweating", "Fatigue", "Dry mouth",
             "Sexual dysfunction", "Reduced appetite", "Yawning", "Initial anxiety increase"],
  se_serious=["Suicidal thoughts and behaviour, especially under 25 and early in treatment",
              "QT interval prolongation, which is dose-dependent and the reason the maximum dose is "
              "capped at 20 mg and at 10 mg in the elderly",
              "Serotonin syndrome", "Hyponatraemia", "Increased bleeding risk",
              "Precipitation of mania", "Discontinuation syndrome",
              "Seizures", "Angle-closure glaucoma"],
  contra=["Concurrent or recent MAO inhibitor use", "Concurrent pimozide",
          "Congenital long QT syndrome or significant QT prolongation",
          "Concurrent linezolid or methylene blue", "Escitalopram hypersensitivity"],
  warn="Escitalopram is distinguished among SSRIs by a clear dose-dependent QT prolongation, which "
       "is why the maximum dose is 20 mg and only 10 mg in people over 65 or with hepatic "
       "impairment, and why an ECG is advisable in patients with cardiac disease, electrolyte "
       "disturbance or on other QT-prolonging drugs. Otherwise the SSRI class issues apply: the "
       "therapeutic effect takes weeks while side effects come first; suicidal ideation can "
       "increase early, particularly in young people; it must never be combined with an MAO "
       "inhibitor; serotonin syndrome can occur with tramadol, linezolid or triptans; sodium should "
       "be checked in the elderly; bleeding risk rises with NSAIDs and anticoagulants; and the drug "
       "must be tapered rather than stopped abruptly. The fixed-dose combination with clonazepam, "
       "widely sold in India, risks unintended long-term benzodiazepine dependence and should be "
       "used only short term with a plan to withdraw the clonazepam.",
  boxed="Antidepressants increased the risk of suicidal thinking and behaviour in children, "
        "adolescents and young adults. Monitor closely for clinical worsening and suicidality, "
        "especially during initial treatment and dose changes.",
  inter=[("MAO inhibitors, linezolid, methylene blue", "Serotonin syndrome; contraindicated", "contraindicated"),
         ("Pimozide", "QT prolongation; contraindicated", "contraindicated"),
         ("QT-prolonging drugs: amiodarone, antipsychotics, macrolides, fluoroquinolones, ondansetron, hydroxychloroquine", "Additive QT prolongation and torsades risk", "major"),
         ("Tramadol", "Serotonin syndrome and seizure risk", "major"),
         ("NSAIDs, aspirin, anticoagulants", "Increased bleeding risk", "major"),
         ("Omeprazole and cimetidine", "Raise escitalopram levels through CYP2C19 inhibition", "moderate"),
         ("Diuretics", "Additive hyponatraemia", "moderate"),
         ("Triptans and other serotonergic drugs", "Serotonin syndrome", "major")],
  food="Can be taken with or without food. Avoid St John's wort and limit alcohol.",
  preg="Used in pregnancy when needed, though sertraline has more extensive data. Untreated severe "
       "depression carries its own risks and treatment decisions should be individualised.",
  lact="Passes into milk in small amounts; sertraline is generally preferred, but escitalopram is "
       "considered acceptable if already effective.",
  organ="No adjustment for mild to moderate renal impairment; caution if creatinine clearance is "
        "below 30 mL/min. Maximum 10 mg daily in hepatic impairment.",
  store="Below 25 to 30 degrees Celsius in a dry place.",
  od="Overdose causes dizziness, tremor, nausea, somnolence, tachycardia, QT prolongation, "
     "arrhythmia, seizures and serotonin syndrome. ECG monitoring is important because of the QT "
     "effect. Treatment is supportive, and mental health assessment is required.",
  monitor="Mood and suicidal ideation early in treatment, ECG in patients at cardiac risk or on "
          "other QT-prolonging drugs, sodium in the elderly, sexual function, and signs of mania.",
  counsel=["Allow two to six weeks for the full effect; early side effects usually settle",
           "The maximum dose is 20 mg, or 10 mg if you are over 65, because higher doses affect heart rhythm",
           "Do not stop it suddenly; it needs tapering",
           "Tell your doctor about all other medicines, especially antibiotics and heart tablets, because of heart rhythm interactions",
           "Report sexual side effects rather than stopping the tablet",
           "Seek urgent help for agitation with fever, shivering or confusion",
           "If your tablet also contains clonazepam, ask your doctor about a plan to stop that part, as it can be habit-forming"],
  price="Around Rs 50 to 160 for a strip of 10 (10 mg).",
  pregnancy_category="US FDA former category C")

D("amitriptyline", "Amitriptyline",
  cls="Tricyclic antidepressant", atc="N06AA09", rx=True, sched="Schedule H",
  alias=["tryptomer", "elavil", "amitone"],
  brands_in=["Tryptomer", "Amitone", "Sarotena", "Eliwel"], brands_gl=["Elavil", "Endep"],
  treats=["Neuropathic pain including diabetic neuropathy and postherpetic neuralgia",
          "Migraine prophylaxis", "Chronic tension-type headache", "Fibromyalgia",
          "Major depression (less used now)", "Nocturnal enuresis in children",
          "Irritable bowel syndrome", "Insomnia associated with chronic pain"],
  uses="Amitriptyline is now used far more often for chronic pain than for depression. It is a "
       "first-line option for neuropathic pain, migraine and tension headache prophylaxis, "
       "fibromyalgia and functional gut pain, at doses much lower than antidepressant doses. Its "
       "sedating quality is exploited for patients whose pain disturbs sleep. It is cheap and "
       "effective but poorly tolerated at higher doses and dangerous in overdose.",
  moa="Inhibits reuptake of both serotonin and noradrenaline, which enhances descending inhibitory "
      "pain pathways from the brainstem to the spinal dorsal horn, the main mechanism of its "
      "analgesic effect. It also blocks sodium channels and NMDA receptors, contributing to "
      "analgesia. Its many additional receptor actions explain its side effects: potent muscarinic "
      "blockade causes dry mouth, constipation, blurred vision and urinary retention; histamine H1 "
      "blockade causes sedation and weight gain; and alpha-1 adrenergic blockade causes postural "
      "hypotension. Sodium and potassium channel blockade in the heart is what makes overdose "
      "cardiotoxic.",
  adult="Neuropathic pain, migraine or headache prophylaxis: start 10 mg at night (5 mg in the "
        "elderly), increasing slowly every one to two weeks to 25 to 75 mg at night as tolerated; "
        "most benefit occurs at 25 to 50 mg. Depression: 75 to 150 mg daily, now rarely used as "
        "first-line. Take 1 to 2 hours before bedtime to limit morning hangover. Allow 4 to 6 weeks "
        "at an adequate dose before judging the analgesic effect.",
  ped="Nocturnal enuresis in children over 6: 10 to 25 mg at night for short periods, now rarely "
      "used. Not recommended as an antidepressant in children.",
  maxd="150 mg per day for depression; usually 75 mg or less for pain.",
  forms=["Tablet 10 mg / 25 mg / 50 mg / 75 mg", "Oral solution"],
  se_common=["Dry mouth", "Drowsiness and morning grogginess", "Constipation", "Weight gain",
             "Blurred vision", "Dizziness and postural hypotension", "Urinary hesitancy",
             "Sweating", "Tachycardia", "Metallic taste"],
  se_serious=["Cardiac arrhythmia and conduction block, with marked cardiotoxicity in overdose",
              "Severe anticholinergic toxicity: urinary retention, ileus, delirium",
              "Acute angle-closure glaucoma precipitation",
              "Orthostatic hypotension causing falls and fractures in the elderly",
              "Suicidal ideation early in antidepressant treatment",
              "Serotonin syndrome in combination with other serotonergic drugs",
              "Seizures", "Hyponatraemia",
              "Precipitation of mania", "Hepatotoxicity (rare)",
              "Discontinuation syndrome on abrupt withdrawal"],
  contra=["Recent myocardial infarction", "Arrhythmia, particularly heart block or QT prolongation",
          "Concurrent or recent MAO inhibitor use (14-day washout)",
          "Severe hepatic impairment", "Narrow-angle glaucoma",
          "Prostatic hypertrophy with urinary retention", "Mania",
          "Children for depression", "Amitriptyline hypersensitivity"],
  warn="Amitriptyline is one of the most dangerous commonly prescribed medicines in overdose, "
       "because tricyclic poisoning causes seizures, refractory hypotension and wide-complex "
       "arrhythmias, and a relatively small quantity can be lethal; this matters when prescribing "
       "to anyone at risk of self-harm, and quantities dispensed should reflect that. In older "
       "adults the anticholinergic and hypotensive effects cause confusion, urinary retention, "
       "constipation and falls, and it appears on standard lists of drugs to avoid in the elderly, "
       "so starting at 5 to 10 mg and titrating very slowly is important. Patients must understand "
       "that when prescribed for pain, the drug is being used at a low dose for its pain-modulating "
       "effect and not because the doctor thinks the pain is psychological, a misunderstanding that "
       "frequently causes people to stop it. Daytime grogginess is reduced by taking the dose "
       "earlier in the evening rather than at bedtime. It must be tapered when stopping.",
  boxed="Antidepressants increased the risk of suicidal thinking and behaviour in children, "
        "adolescents and young adults. Monitor closely, especially at initiation and dose changes. "
        "Amitriptyline is not approved for use in paediatric patients for depression.",
  inter=[("MAO inhibitors", "Hyperpyrexia, convulsions and death; contraindicated with 14-day washout", "contraindicated"),
         ("SSRIs, SNRIs, tramadol, linezolid", "Serotonin syndrome and raised tricyclic levels", "major"),
         ("QT-prolonging drugs", "Additive arrhythmia risk", "major"),
         ("Anticholinergics: oxybutynin, hyoscine, antihistamines, antipsychotics", "Additive anticholinergic toxicity with delirium, retention and ileus", "major"),
         ("Alcohol, benzodiazepines, opioids", "Profound additive sedation", "major"),
         ("Fluoxetine, paroxetine, bupropion, terbinafine (CYP2D6 inhibitors)", "Markedly raise amitriptyline levels and toxicity", "major"),
         ("Antihypertensives", "Additive postural hypotension", "moderate"),
         ("Adrenaline and noradrenaline", "Enhanced pressor response", "moderate"),
         ("Carbamazepine and rifampicin", "Reduce amitriptyline levels", "moderate")],
  food="Can be taken with or without food. Avoid alcohol. Increase fibre and fluid to counter "
       "constipation, and use sugar-free gum or saliva substitutes for dry mouth.",
  preg="Used when necessary; data are reasonably reassuring but SSRIs are better studied. "
       "Neonatal withdrawal and anticholinergic effects can occur with use near term.",
  lact="Low levels pass into milk; generally considered acceptable at low pain doses with "
       "observation of the infant.",
  organ="Reduce the dose in renal impairment. Avoid in severe hepatic impairment and reduce the "
        "dose in milder disease.",
  store="Below 25 to 30 degrees Celsius in a dry place, protected from light. Store securely, "
        "because overdose is dangerous and a small number of tablets can seriously harm a child.",
  od="Tricyclic overdose is a life-threatening emergency. Features include anticholinergic "
     "toxicity, drowsiness progressing to coma, seizures, hypotension, QRS widening, ventricular "
     "arrhythmia and cardiac arrest. Management includes airway protection, activated charcoal if "
     "early, intravenous sodium bicarbonate for QRS widening and arrhythmia, benzodiazepines for "
     "seizures, fluids and vasopressors, and intensive care. Flumazenil must be avoided. Any "
     "suspected tricyclic overdose requires immediate hospital transfer.",
  monitor="Pain and sleep response, blood pressure sitting and standing, heart rate, bowel and "
          "bladder function, weight, mood and suicidal ideation, and an ECG before starting in "
          "older patients or those with cardiac risk factors.",
  counsel=["When used for pain or migraine, the dose is much lower than for depression; it does not mean your pain is imagined",
           "Take it one to two hours before bed rather than at bedtime, to reduce morning grogginess",
           "Expect a dry mouth and constipation; drink water, chew sugar-free gum and increase fibre",
           "Stand up slowly, especially at first and if you are older",
           "Allow four to six weeks at a steady dose before deciding whether it helps",
           "Do not drink alcohol with it, and do not stop it suddenly",
           "Keep it locked away; an overdose of this medicine is very dangerous, especially for children"],
  price="Around Rs 15 to 60 for a strip of 10 (25 mg).",
  pregnancy_category="US FDA former category C")

D("alprazolam", "Alprazolam",
  cls="Short-acting benzodiazepine (anxiolytic)", atc="N05BA12", rx=True,
  sched="Schedule H1 (India); controlled substance", controlled=True,
  alias=["xanax", "alprax", "restyl", "trika"],
  brands_in=["Alprax", "Restyl", "Trika", "Zolax"], brands_gl=["Xanax", "Niravam"],
  treats=["Panic disorder", "Short-term relief of severe anxiety", "Anxiety with depression",
          "Acute situational anxiety", "Premedication before procedures"],
  uses="Alprazolam gives rapid relief of severe anxiety and panic and is used for short-term "
       "treatment while a longer-term therapy such as an SSRI and psychological treatment take "
       "effect. It works within an hour, which is both its value and its hazard, because that "
       "rapid onset drives psychological reinforcement and dependence. It is heavily misused and "
       "over-prescribed in India, where it is a Schedule H1 drug requiring a recorded prescription.",
  moa="Binds the benzodiazepine site at the interface of alpha and gamma subunits of the GABA-A "
      "receptor, a ligand-gated chloride channel. This allosterically increases the frequency of "
      "channel opening in response to GABA, enhancing chloride influx, hyperpolarising the neuron "
      "and amplifying GABAergic inhibition throughout the central nervous system. The anxiolytic "
      "effect comes principally from limbic and amygdala circuits. Chronic use causes receptor "
      "downregulation and uncoupling, which produces tolerance and, on withdrawal, a rebound "
      "hyperexcitable state.",
  adult="Anxiety: 0.25 to 0.5 mg two or three times daily, for the shortest possible period, "
        "ideally no more than 2 to 4 weeks including a taper. Panic disorder: 0.5 to 1 mg three "
        "times daily, occasionally higher under psychiatric supervision. Start at 0.25 mg twice "
        "daily in the elderly or in hepatic impairment. Taper by no more than 0.25 mg every few "
        "days to a week when stopping.",
  ped="Not recommended in children.",
  maxd="4 mg per day for panic disorder under specialist care; far lower for anxiety.",
  forms=["Tablet 0.25 mg / 0.5 mg / 1 mg", "Extended-release tablet", "Orally disintegrating tablet"],
  se_common=["Drowsiness and sedation", "Dizziness", "Impaired coordination and unsteadiness",
             "Memory impairment and difficulty concentrating", "Slurred speech",
             "Fatigue", "Reduced libido", "Dry mouth"],
  se_serious=["Dependence and a withdrawal syndrome that can include seizures, which is more severe "
              "than with longer-acting benzodiazepines because of the short half-life",
              "Respiratory depression and death when combined with opioids or alcohol",
              "Falls and fractures in the elderly", "Anterograde amnesia",
              "Paradoxical disinhibition, agitation and aggression",
              "Road traffic accidents from impaired driving",
              "Rebound anxiety and panic between doses",
              "Delirium and cognitive impairment in older adults",
              "Neonatal floppy infant syndrome and withdrawal after use in pregnancy"],
  contra=["Myasthenia gravis", "Severe respiratory insufficiency or acute respiratory depression",
          "Sleep apnoea syndrome", "Acute narrow-angle glaucoma",
          "Severe hepatic impairment", "Concurrent strong CYP3A4 inhibitors such as ketoconazole "
          "or itraconazole",
          "Alcohol or drug dependence (relative)", "Benzodiazepine hypersensitivity"],
  warn="Alprazolam's short half-life makes it the benzodiazepine most associated with "
       "inter-dose rebound anxiety, dose escalation and a difficult withdrawal, so it is a poor "
       "choice for anything other than brief use. Dependence can develop within weeks, and "
       "withdrawal after regular use can cause severe anxiety, insomnia, tremor, perceptual "
       "disturbance and seizures, so it must never be stopped abruptly after more than a few weeks; "
       "withdrawal is managed by switching to a long-acting benzodiazepine such as diazepam and "
       "tapering very slowly over months. The combination with opioids is lethal and carries a "
       "boxed warning: profound sedation and respiratory depression account for a large share of "
       "overdose deaths. Driving is significantly impaired, including the morning after a "
       "night-time dose. In older adults it causes falls, fractures and delirium and should "
       "generally be avoided. Patients should be told at the outset that this is a short-term "
       "medicine with an exit plan, and that definitive treatment for anxiety and panic is an SSRI "
       "plus cognitive behavioural therapy.",
  boxed="Concomitant use of benzodiazepines and opioids may result in profound sedation, "
        "respiratory depression, coma and death; reserve concomitant prescribing for patients with "
        "no alternative. The continued use of benzodiazepines may lead to clinically significant "
        "physical dependence, and abrupt discontinuation or rapid dose reduction may precipitate "
        "acute withdrawal reactions, which can be life-threatening. Risks of abuse, misuse and "
        "addiction can lead to overdose and death.",
  inter=[("Opioids", "Profound sedation, respiratory depression and death; avoid the combination", "major"),
         ("Alcohol", "Severe additive CNS and respiratory depression", "major"),
         ("Strong CYP3A4 inhibitors: ketoconazole, itraconazole, clarithromycin, ritonavir", "Markedly raise alprazolam levels; contraindicated or require dose reduction", "major"),
         ("Other sedatives: antihistamines, antipsychotics, Z-drugs, gabapentinoids", "Additive sedation and respiratory depression", "major"),
         ("Carbamazepine, rifampicin, St John's wort", "Reduce alprazolam levels and may precipitate withdrawal", "moderate"),
         ("Fluvoxamine and fluoxetine", "Raise alprazolam levels", "moderate"),
         ("Grapefruit juice", "Raises alprazolam levels", "moderate")],
  food="Can be taken with or without food. Alcohol must be avoided completely. Avoid grapefruit "
       "juice.",
  preg="Avoid. Use in late pregnancy causes neonatal sedation, floppy infant syndrome and "
       "withdrawal; first-trimester use has been associated with a small increase in malformations "
       "in some studies.",
  lact="Not recommended; passes into milk and causes infant sedation, poor feeding and weight loss.",
  organ="Reduce the dose in renal impairment. Reduce substantially in hepatic impairment and avoid "
        "in severe liver disease.",
  store="Below 25 to 30 degrees Celsius in a dry place. Being a Schedule H1 controlled drug it must "
        "be stored securely, the prescription record retained by the pharmacy, and it must never be "
        "shared.",
  od="Overdose causes drowsiness, confusion, ataxia, slurred speech and, with alcohol or opioids, "
     "respiratory depression, coma and death. Flumazenil reverses it but can precipitate seizures "
     "in dependent patients or with co-ingested tricyclics, so it is used cautiously. Supportive "
     "care with airway protection is the mainstay. Any overdose requires emergency assessment.",
  monitor="Degree of sedation, cognitive function, falls risk, signs of tolerance or escalating "
          "use, and explicit review of the duration of treatment and the withdrawal plan at every "
          "visit. Avoid repeat prescriptions without review.",
  counsel=["This is a short-term medicine; plan with your doctor from the start how and when you will stop it",
           "Never drink alcohol with it, and never take it with opioid painkillers",
           "Do not drive until you know how it affects you, including the morning after a night dose",
           "Do not increase the dose yourself, and do not stop suddenly after several weeks; it must be reduced gradually",
           "It can affect memory and concentration",
           "Lasting treatment for anxiety and panic comes from an antidepressant and talking therapy, not from this tablet",
           "Keep it secure and never give it to anyone else"],
  price="Around Rs 20 to 60 for a strip of 10 to 15 (0.25 mg or 0.5 mg).",
  pregnancy_category="US FDA former category D")

D("clonazepam", "Clonazepam",
  cls="Long-acting benzodiazepine (antiepileptic and anxiolytic)",
  atc="N03AE01", rx=True, sched="Schedule H1 (India); controlled substance", controlled=True,
  alias=["clonotril", "rivotril", "klonopin", "lonazep"],
  brands_in=["Clonotril", "Lonazep", "Rivotril", "Zapiz"], brands_gl=["Klonopin", "Rivotril"],
  treats=["Panic disorder", "Myoclonic and absence seizures", "Status epilepticus (adjunct)",
          "Restless legs syndrome", "REM sleep behaviour disorder", "Acute mania (adjunct)",
          "Severe anxiety", "Alcohol withdrawal (alternative)"],
  uses="Clonazepam is used as an antiepileptic for myoclonic and absence seizures, for panic "
       "disorder, for REM sleep behaviour disorder and restless legs, and as short-term adjunctive "
       "treatment in severe anxiety or acute mania. Its longer half-life gives smoother cover than "
       "alprazolam with less inter-dose rebound, but it still causes dependence and sedation. In "
       "India it is very widely co-prescribed with antidepressants as a fixed-dose combination, "
       "which carries a real risk of unintended long-term use.",
  moa="Positive allosteric modulation of the GABA-A receptor at the benzodiazepine site, increasing "
      "the frequency of chloride channel opening and enhancing GABAergic inhibition. Its "
      "antiepileptic effect in myoclonic and absence seizures also involves suppression of "
      "thalamocortical burst firing and some serotonergic effects. A half-life of 30 to 40 hours "
      "gives prolonged action and accumulation with repeated dosing.",
  adult="Panic disorder: 0.25 mg twice daily, increasing to 1 mg daily, occasionally up to 4 mg. "
        "Epilepsy: start 0.5 mg at night, increasing gradually to 2 to 8 mg daily in divided doses. "
        "Restless legs or REM sleep behaviour disorder: 0.25 to 1 mg at night. Taper slowly when "
        "stopping.",
  ped="Epilepsy in children: 0.01 to 0.03 mg/kg/day in divided doses, increasing slowly under "
      "specialist supervision to a maximum of 0.2 mg/kg/day.",
  maxd="20 mg per day for epilepsy under specialist care; 4 mg per day for panic disorder.",
  forms=["Tablet 0.25 mg / 0.5 mg / 1 mg / 2 mg", "Orally disintegrating tablet",
         "Combination with escitalopram, paroxetine or propranolol"],
  se_common=["Drowsiness and sedation", "Fatigue", "Dizziness", "Impaired coordination",
             "Memory and concentration difficulty", "Increased salivation in children",
             "Behavioural change and irritability in children", "Depression"],
  se_serious=["Dependence and withdrawal, including withdrawal seizures",
              "Respiratory depression, particularly with opioids or in respiratory disease",
              "Falls and fractures in the elderly", "Paradoxical aggression and disinhibition",
              "Worsening depression and suicidal ideation",
              "Increased bronchial secretions in children, risking aspiration",
              "Tolerance to the antiepileptic effect over months",
              "Neonatal withdrawal and floppy infant syndrome"],
  contra=["Severe respiratory insufficiency", "Sleep apnoea", "Myasthenia gravis",
          "Acute narrow-angle glaucoma", "Severe hepatic impairment",
          "Alcohol or drug dependence (relative)", "Benzodiazepine hypersensitivity"],
  warn="The main hazards are dependence and the ease with which short-term use becomes indefinite, "
       "which is particularly relevant in India where clonazepam is bundled with antidepressants in "
       "fixed-dose combinations that patients then take for years. Any such combination should have "
       "a documented plan to withdraw the benzodiazepine after a few weeks once the antidepressant "
       "takes effect. Withdrawal after prolonged use can cause seizures and must be managed by very "
       "slow tapering, often over months. Combination with opioids causes fatal respiratory "
       "depression and carries a boxed warning. Tolerance to the antiepileptic effect develops in a "
       "substantial minority, limiting long-term use in epilepsy. In children, increased bronchial "
       "and salivary secretions can be problematic, and behavioural disturbance is common. In older "
       "adults the fall, fracture and delirium risks make it a drug to avoid where possible.",
  boxed="Concomitant use with opioids may result in profound sedation, respiratory depression, coma "
        "and death. Continued use may lead to physical dependence, and abrupt discontinuation or "
        "rapid dose reduction may precipitate life-threatening withdrawal reactions. Risks of "
        "abuse, misuse and addiction can lead to overdose and death.",
  inter=[("Opioids", "Profound sedation, respiratory depression and death", "major"),
         ("Alcohol", "Severe additive CNS depression", "major"),
         ("Other sedatives, antipsychotics, antihistamines, gabapentinoids", "Additive sedation and respiratory depression", "major"),
         ("Phenytoin, carbamazepine, phenobarbital", "Mutual interactions; clonazepam levels fall and phenytoin levels may change", "moderate"),
         ("Valproate", "Reported to precipitate absence status in some patients", "moderate"),
         ("Strong CYP3A4 inhibitors", "Raise clonazepam levels", "moderate"),
         ("Rifampicin", "Reduces clonazepam levels", "moderate")],
  food="Can be taken with or without food. Alcohol must be avoided.",
  preg="Avoid where possible. Use near term causes neonatal sedation, floppy infant syndrome and "
       "withdrawal. In epilepsy, the risks of uncontrolled seizures must be weighed against drug "
       "risks with specialist input.",
  lact="Passes into milk and can cause infant sedation, apnoea and poor feeding; generally avoided "
       "or the infant monitored closely.",
  organ="Reduce the dose in renal impairment. Reduce substantially and avoid in severe hepatic "
        "impairment.",
  store="Below 25 to 30 degrees Celsius in a dry place. As a Schedule H1 controlled drug it must be "
        "stored securely and never shared.",
  od="Overdose causes drowsiness, ataxia, confusion, hyporeflexia and, especially with alcohol or "
     "opioids, respiratory depression and coma. Flumazenil can reverse it but risks seizures in "
     "dependent or epileptic patients. Supportive care with airway management is the mainstay.",
  monitor="Sedation, cognition, falls risk, mood, seizure control if used for epilepsy, signs of "
          "tolerance or escalation, and at every visit an explicit review of whether the "
          "benzodiazepine is still needed and what the taper plan is.",
  counsel=["This medicine is habit-forming; agree a plan with your doctor for how long you will take it",
           "If it is combined with your antidepressant in one tablet, ask about stopping the clonazepam part after a few weeks",
           "Never stop it suddenly after regular use; stopping abruptly can cause fits",
           "Never combine it with alcohol or opioid painkillers",
           "Do not drive until you know how it affects you; it stays in the body a long time",
           "Report low mood, unusual aggression or memory problems",
           "Keep it secure and never share it"],
  price="Around Rs 20 to 70 for a strip of 10 (0.5 mg).",
  pregnancy_category="US FDA former category D")

D("gabapentin", "Gabapentin",
  cls="Gabapentinoid (alpha-2-delta calcium channel ligand)",
  atc="N03AX12", rx=True, sched="Schedule H",
  alias=["gabapin", "neurontin", "gabantin"],
  brands_in=["Gabapin", "Gabantin", "Neurontin", "Gabaneuron"], brands_gl=["Neurontin", "Gralise"],
  treats=["Peripheral neuropathic pain", "Diabetic neuropathy", "Postherpetic neuralgia",
          "Focal epilepsy (adjunct)", "Restless legs syndrome", "Sciatica and radicular pain",
          "Hot flushes (off-label)", "Chronic pruritus (off-label)"],
  uses="Gabapentin treats neuropathic pain from diabetic neuropathy, shingles, nerve compression "
       "and sciatica, and is used as add-on treatment for focal epilepsy and for restless legs "
       "syndrome. It is very widely prescribed in India, often in fixed-dose combinations with "
       "nortriptyline or methylcobalamin for diabetic neuropathy. Its evidence base for "
       "non-neuropathic low back pain and sciatica is weak, and it is frequently used for "
       "indications where it does not help.",
  moa="Despite its name, gabapentin does not act on GABA receptors. It binds the alpha-2-delta "
      "auxiliary subunit of voltage-gated calcium channels in the dorsal root ganglion and dorsal "
      "horn, reducing trafficking of the channel to the membrane and so decreasing presynaptic "
      "calcium influx and release of excitatory neurotransmitters including glutamate, substance P "
      "and calcitonin gene-related peptide. This dampens central sensitisation, which is why it "
      "works in neuropathic rather than nociceptive pain. Its absorption depends on the saturable "
      "L-amino acid transporter in the gut, so bioavailability falls as the dose rises, giving "
      "non-linear pharmacokinetics.",
  adult="Start 300 mg at night (100 mg in the elderly or frail), increasing over days to 300 mg "
        "three times daily, then titrating to effect up to 1800 to 3600 mg daily in three divided "
        "doses. Allow a trial of at least 4 to 8 weeks at an adequate dose before concluding it has "
        "failed, and taper over at least a week when stopping.",
  ped="Focal epilepsy in children over 6 years: 10 to 15 mg/kg/day increasing to 25 to 35 mg/kg/day "
      "in three divided doses, under specialist supervision.",
  maxd="3600 mg per day in three divided doses.",
  forms=["Capsule or tablet 100 mg / 300 mg / 400 mg / 600 mg / 800 mg",
         "Sustained-release tablet", "Combination with nortriptyline or methylcobalamin"],
  se_common=["Drowsiness and sedation", "Dizziness and unsteadiness", "Peripheral oedema",
             "Weight gain", "Fatigue", "Blurred or double vision", "Tremor", "Dry mouth",
             "Difficulty concentrating"],
  se_serious=["Respiratory depression, particularly in combination with opioids, in the elderly, "
              "or with respiratory disease or renal impairment",
              "Severe sedation and falls",
              "Misuse and dependence, increasingly recognised, particularly among people with a "
              "history of substance use",
              "DRESS and severe hypersensitivity reactions",
              "Suicidal ideation (antiepileptic class effect)",
              "Withdrawal syndrome with anxiety, insomnia, sweating and pain on abrupt cessation",
              "Rhabdomyolysis (rare)", "Anaphylaxis and angioedema"],
  contra=["Gabapentin hypersensitivity",
          "Caution rather than contraindication in renal impairment, respiratory disease, elderly "
          "patients and concurrent opioid use"],
  warn="Two issues have changed how gabapentin should be prescribed. First, the combination with "
       "opioids causes respiratory depression and has been associated with opioid-related deaths, "
       "so co-prescription needs a clear reason, lower doses and explicit warning. Second, "
       "gabapentin is misused for its sedative and euphoriant effects and has been reclassified as "
       "a controlled drug in several countries; a history of substance misuse should prompt "
       "caution. Dose must be reduced substantially in renal impairment, because gabapentin is "
       "cleared entirely by the kidney, and failure to do so causes marked sedation, confusion and "
       "myoclonus in elderly patients with unrecognised chronic kidney disease, which is a common "
       "avoidable adverse event. The drug must be titrated slowly to limit dizziness and "
       "drowsiness, given an adequate trial before being judged ineffective, and tapered rather "
       "than stopped abruptly. It should be stopped if it is not helping rather than continued "
       "indefinitely, which happens often.",
  inter=[("Opioids", "Additive respiratory depression and sedation with increased risk of death; reduce doses and warn the patient", "major"),
         ("Alcohol, benzodiazepines, other sedatives", "Additive CNS and respiratory depression", "major"),
         ("Antacids containing aluminium or magnesium", "Reduce gabapentin absorption by about 20 percent; take gabapentin at least 2 hours after the antacid", "moderate"),
         ("Morphine", "Raises gabapentin levels as well as adding sedation", "major"),
         ("Naproxen", "Modest increase in gabapentin absorption", "minor")],
  food="Can be taken with or without food. Separate from antacids by at least 2 hours. Avoid "
       "alcohol.",
  preg="Limited data; use only if clearly needed, with folic acid supplementation and specialist "
       "input if used for epilepsy.",
  lact="Passes into milk in small amounts; generally considered acceptable with monitoring of the "
       "infant for sedation and poor feeding.",
  organ="Dose reduction in renal impairment is essential and substantial: for example up to 1400 mg "
        "daily at creatinine clearance 30 to 59 mL/min, 700 mg daily at 15 to 29 mL/min, and 300 mg "
        "daily or on alternate days below 15 mL/min, with a supplementary dose after each dialysis "
        "session. No hepatic adjustment needed.",
  store="Below 25 to 30 degrees Celsius in a dry place.",
  od="Overdose causes drowsiness, slurred speech, double vision, lethargy and diarrhoea, and in "
     "large ingestions with other sedatives, coma and respiratory depression. Treatment is "
     "supportive; gabapentin is removed by haemodialysis, which is useful in renal failure.",
  monitor="Pain and function, degree of sedation and dizziness, renal function for dose adjustment, "
          "weight and peripheral oedema, mood and suicidal ideation, and a decision point at 4 to "
          "8 weeks about whether the drug is actually helping.",
  counsel=["The dose is built up slowly to limit dizziness and drowsiness; stay with it through the first week or two",
           "Do not drive until you know how it affects you, and avoid alcohol",
           "Tell your doctor about kidney problems, because the dose must be much lower",
           "Be particularly careful if you also take strong painkillers; the combination can slow your breathing",
           "Keep antacids at least two hours apart from this medicine",
           "Give it four to eight weeks at a proper dose before deciding it does not work, and tell your doctor if it is not helping so it can be stopped",
           "Do not stop it suddenly; reduce it gradually"],
  price="Around Rs 50 to 180 for a strip of 10 (300 mg).",
  pregnancy_category="US FDA former category C")

D("pregabalin", "Pregabalin",
  cls="Gabapentinoid (alpha-2-delta calcium channel ligand)",
  atc="N03AX16", rx=True, sched="Schedule H",
  alias=["lyrica", "pregalin", "pregeb", "nurokind-pg"],
  brands_in=["Pregalin", "Pregeb", "Lyrica", "Maxgalin", "Nervup PG"], brands_gl=["Lyrica"],
  treats=["Peripheral and central neuropathic pain", "Diabetic peripheral neuropathy",
          "Postherpetic neuralgia", "Fibromyalgia", "Generalised anxiety disorder",
          "Focal epilepsy (adjunct)", "Spinal cord injury pain", "Sciatica"],
  uses="Pregabalin treats neuropathic pain, fibromyalgia and generalised anxiety disorder, and is "
       "used as add-on therapy in focal epilepsy. Compared with gabapentin it has linear "
       "pharmacokinetics and higher potency, allowing twice-daily dosing and a more predictable "
       "response. It is extremely widely prescribed in India for diabetic neuropathy and back pain, "
       "including in many fixed-dose combinations, often for indications such as mechanical low "
       "back pain where the evidence does not support it.",
  moa="Binds with high affinity to the alpha-2-delta subunit of voltage-gated calcium channels in "
      "the central nervous system, reducing channel trafficking and presynaptic calcium influx, "
      "which decreases release of glutamate, noradrenaline and substance P. The result is reduced "
      "neuronal excitability and dampened central sensitisation. Unlike gabapentin its absorption "
      "is not saturable, so plasma levels rise proportionally with dose, giving dose-proportional "
      "pharmacokinetics and more reliable titration.",
  adult="Neuropathic pain: start 75 mg twice daily (or 25 to 50 mg twice daily in the elderly), "
        "increasing after 3 to 7 days to 150 mg twice daily, and if needed to 300 mg twice daily. "
        "Generalised anxiety disorder: 150 to 600 mg daily in two or three divided doses. "
        "Fibromyalgia: 300 to 450 mg daily. Taper over at least a week when stopping.",
  ped="Not recommended under 18 years except in specialist epilepsy practice.",
  maxd="600 mg per day.",
  forms=["Capsule 25 mg / 50 mg / 75 mg / 150 mg / 300 mg", "Sustained-release tablet",
         "Numerous combinations with methylcobalamin, nortriptyline, duloxetine, etoricoxib"],
  se_common=["Dizziness", "Drowsiness and sedation", "Weight gain, which can be substantial",
             "Peripheral oedema", "Dry mouth", "Blurred vision", "Difficulty concentrating",
             "Euphoria", "Unsteadiness and ataxia", "Constipation"],
  se_serious=["Respiratory depression, especially with opioids, in the elderly, in respiratory "
              "disease or renal impairment",
              "Misuse, dependence and a withdrawal syndrome; pregabalin has significant abuse "
              "potential and is a controlled drug in several countries",
              "Severe sedation leading to falls and road accidents",
              "Suicidal ideation and behaviour",
              "Angioedema and severe hypersensitivity",
              "Heart failure exacerbation in the elderly",
              "Rhabdomyolysis (rare)", "Visual field defects (rare)"],
  contra=["Pregabalin hypersensitivity",
          "Caution rather than contraindication in renal impairment, heart failure, respiratory "
          "disease, a history of substance misuse and concurrent opioid use"],
  warn="Pregabalin has clear abuse potential, producing euphoria and dissociation at higher doses, "
       "and misuse is well documented including in India; it should be prescribed with caution to "
       "anyone with a history of substance use, with attention to escalating requests for early "
       "refills. The combination with opioids causes respiratory depression and has contributed to "
       "overdose deaths. Dose reduction in renal impairment is essential because pregabalin is "
       "excreted unchanged by the kidney, and the usual starting dose given to an elderly patient "
       "with reduced renal function causes marked sedation, confusion and ataxia. Weight gain and "
       "peripheral oedema are common and sometimes substantial, and oedema can be mistaken for "
       "heart failure. Patients should be told to expect dizziness for the first week, not to "
       "drive until they know their response, to taper rather than stop abruptly, and that the "
       "drug should be discontinued if it is not providing clear benefit after an adequate trial "
       "rather than continued indefinitely.",
  inter=[("Opioids", "Additive respiratory depression and sedation with increased mortality risk", "major"),
         ("Alcohol, benzodiazepines, other sedatives", "Additive CNS and respiratory depression", "major"),
         ("Thiazolidinediones such as pioglitazone", "Additive fluid retention and oedema", "moderate"),
         ("ACE inhibitors", "Possible additive angioedema risk", "moderate"),
         ("Antihistamines and antipsychotics", "Additive sedation", "moderate")],
  food="Can be taken with or without food. Avoid alcohol.",
  preg="Limited data and some signal for congenital malformations in registry studies; avoid unless "
       "clearly necessary, and discuss contraception with women of childbearing potential.",
  lact="Passes into milk; generally avoided.",
  organ="Substantial dose reduction in renal impairment: roughly halve the dose at creatinine "
        "clearance 30 to 60 mL/min, quarter it at 15 to 30, and give 25 to 75 mg once daily below "
        "15, with a supplementary dose after haemodialysis. No hepatic adjustment needed.",
  store="Below 25 to 30 degrees Celsius in a dry place.",
  od="Overdose causes somnolence, confusion, agitation, restlessness and, with co-ingestants, coma "
     "and respiratory depression. Treatment is supportive; pregabalin is removed by haemodialysis.",
  monitor="Pain, anxiety or seizure control; sedation and dizziness; weight and peripheral oedema; "
          "renal function for dosing; mood and suicidal ideation; signs of misuse or escalating "
          "use; and a defined decision point on whether to continue.",
  counsel=["Dizziness is common in the first week and usually settles; the dose is increased gradually for that reason",
           "Do not drive until you know how it affects you, and avoid alcohol",
           "Tell your doctor about kidney problems, as the dose must be considerably lower",
           "Be very careful if you also take strong painkillers; the combination can slow your breathing",
           "Weight gain and swollen ankles are common; report significant swelling",
           "Do not increase the dose yourself, and do not stop suddenly; it must be reduced gradually",
           "If it is not clearly helping after a proper trial, tell your doctor so it can be stopped"],
  price="Around Rs 70 to 250 for a strip of 10 (75 mg).",
  pregnancy_category="US FDA former category C")

D("levetiracetam", "Levetiracetam",
  cls="Antiepileptic (SV2A ligand)", atc="N03AX14", rx=True, sched="Schedule H",
  alias=["levera", "keppra", "levroxa", "torleva"],
  brands_in=["Levera", "Torleva", "Levroxa", "Keppra", "Epilife"], brands_gl=["Keppra", "Spritam"],
  treats=["Focal epilepsy", "Generalised tonic-clonic seizures", "Myoclonic seizures",
          "Juvenile myoclonic epilepsy", "Status epilepticus", "Seizure prophylaxis after "
          "neurosurgery or traumatic brain injury"],
  uses="Levetiracetam is one of the most used antiepileptic drugs because it is broad spectrum, "
       "needs no blood level monitoring, has very few drug interactions and can be given "
       "intravenously at the same dose as orally. It is used for focal and generalised seizures "
       "including myoclonic epilepsy, in status epilepticus, and for seizure prophylaxis after "
       "brain injury or neurosurgery. It is a preferred option in pregnancy and in patients on "
       "multiple other medicines.",
  moa="Binds synaptic vesicle protein 2A, a membrane glycoprotein involved in vesicle exocytosis "
      "and neurotransmitter release. Binding modulates vesicle fusion and reduces "
      "neurotransmitter release during high-frequency firing, which selectively dampens "
      "hypersynchronous epileptic activity. It does not act on conventional sodium or calcium "
      "channels or GABA receptors, which explains both its distinct spectrum and its lack of "
      "hepatic enzyme interactions, since it is largely excreted unchanged by the kidney with some "
      "hydrolysis in blood.",
  adult="Start 250 to 500 mg twice daily, increasing by 500 mg per day every 2 weeks to a usual "
        "maintenance of 1000 to 3000 mg daily in two divided doses. Intravenous dosing is identical "
        "to oral. Status epilepticus: 60 mg/kg up to 4500 mg as a loading infusion.",
  ped="Children over 6 years or 20 kg: 10 mg/kg twice daily, increasing to 30 mg/kg twice daily. "
      "Infants and younger children have their own weight-based schedules under specialist care.",
  maxd="3000 mg per day for routine use; up to 4000 mg in some protocols.",
  forms=["Tablet 250 mg / 500 mg / 750 mg / 1000 mg", "Extended-release tablet",
         "Oral solution 100 mg/mL", "Infusion 500 mg/5 mL"],
  se_common=["Drowsiness and fatigue", "Dizziness", "Headache",
             "Irritability and mood change, which is the most characteristic adverse effect",
             "Behavioural problems in children", "Nasopharyngitis", "Reduced appetite"],
  se_serious=["Behavioural and psychiatric adverse effects: aggression, agitation, depression, "
              "psychosis and suicidal ideation, occurring in perhaps 10 to 15 percent and the "
              "commonest reason for discontinuation",
              "Severe hypersensitivity including DRESS, Stevens-Johnson syndrome and toxic "
              "epidermal necrolysis",
              "Thrombocytopenia, neutropenia and pancytopenia",
              "Acute kidney injury (rare)", "Pancreatitis (rare)",
              "Withdrawal seizures on abrupt cessation"],
  contra=["Levetiracetam or pyrrolidone derivative hypersensitivity"],
  warn="The defining adverse effect is behavioural: irritability, anger, mood swings, aggression "
       "and in some cases depression or psychosis, which can be severe enough to disrupt family "
       "and school life and is frequently not connected with the drug by patients or families. It "
       "should be asked about directly at every review, is dose-related, often improves with dose "
       "reduction, and sometimes responds to pyridoxine supplementation. Anyone with a history of "
       "depression or behavioural difficulty needs careful counselling before starting. Otherwise "
       "levetiracetam is remarkably clean: no hepatic interactions, no blood level monitoring, and "
       "a dose that needs reducing only according to renal function. It must never be stopped "
       "abruptly, since withdrawal can precipitate seizures or status epilepticus. In women of "
       "childbearing age with epilepsy it is one of the preferred drugs, with a lower malformation "
       "risk than valproate, carbamazepine or phenytoin, and folic acid supplementation should be "
       "given.",
  inter=[("Few clinically significant interactions, which is a major advantage", "Levetiracetam is not metabolised by cytochrome P450 and neither induces nor inhibits it", "minor"),
         ("Carbamazepine", "Possible increased neurotoxicity in combination without level changes", "moderate"),
         ("Methotrexate", "Mutual reduction in clearance reported", "moderate"),
         ("Alcohol and other sedatives", "Additive sedation", "moderate"),
         ("Oral contraceptives", "No significant interaction, unlike enzyme-inducing antiepileptics", "minor")],
  food="Can be taken with or without food. Avoid alcohol, which lowers the seizure threshold and "
       "adds sedation. Regular sleep and avoiding missed doses matter as much as the drug for "
       "seizure control.",
  preg="One of the preferred antiepileptics in pregnancy, with lower malformation rates than "
       "valproate, carbamazepine, phenytoin or topiramate. Levels fall during pregnancy and may "
       "need dose increases, with a return to the pre-pregnancy dose afterwards. Folic acid 5 mg "
       "daily is recommended before conception and through the first trimester.",
  lact="Passes into milk but infant plasma levels are low; generally considered compatible with "
       "breastfeeding, with observation for sedation.",
  organ="Dose reduction according to creatinine clearance: roughly halve at 50 to 80 mL/min, "
        "reduce further at 30 to 50 and 15 to 30, and give a supplementary dose after haemodialysis. "
        "Reduce the dose in severe hepatic impairment.",
  store="Below 25 to 30 degrees Celsius in a dry place. Keep the oral solution capped and measure "
        "with the supplied syringe.",
  od="Overdose causes drowsiness, agitation, aggression, respiratory depression and coma. There is "
     "no specific antidote; treatment is supportive and haemodialysis removes the drug effectively.",
  monitor="Seizure frequency in a seizure diary; behaviour and mood at every review with direct "
          "questions to family; renal function for dosing; full blood count if infection or "
          "bruising occurs; and adherence, which is the commonest reason for breakthrough seizures.",
  counsel=["Tell your doctor, and ask your family to tell your doctor, about irritability, anger, "
           "low mood or behaviour change; this is the commonest side effect and the dose can be adjusted",
           "Never stop it suddenly; stopping abruptly can cause seizures or prolonged fits",
           "Take it at the same times every day and do not miss doses",
           "No routine blood tests are needed for the drug level, which is one of its advantages",
           "Avoid alcohol and keep a regular sleep pattern",
           "If you may become pregnant, take folic acid 5 mg daily and discuss your medicines with your neurologist in advance",
           "Keep a record of any seizures to bring to your appointments"],
  price="Around Rs 100 to 350 for a strip of 10 (500 mg).",
  pregnancy_category="US FDA former category C")

D("levothyroxine", "Levothyroxine sodium",
  cls="Thyroid hormone replacement", atc="H03AA01", rx=True, sched="Schedule H",
  alias=["eltroxin", "thyronorm", "synthroid", "thyrox", "t4"],
  brands_in=["Thyronorm", "Eltroxin", "Thyrox", "Lethyrox"], brands_gl=["Synthroid", "Levoxyl", "Euthyrox"],
  treats=["Hypothyroidism", "Congenital hypothyroidism", "Subclinical hypothyroidism",
          "Hashimoto thyroiditis", "Post-thyroidectomy hormone replacement",
          "TSH suppression in thyroid cancer", "Hypothyroidism in pregnancy", "Goitre"],
  uses="Levothyroxine replaces deficient thyroid hormone and is one of the most prescribed "
       "medicines in India, where iodine deficiency and autoimmune thyroiditis make hypothyroidism "
       "common, particularly in women. It is also used to suppress TSH after treatment for thyroid "
       "cancer. When taken correctly and monitored, it restores normal metabolism completely, and "
       "it is a lifelong treatment in most cases.",
  moa="Levothyroxine is synthetic thyroxine (T4), a prohormone that is converted peripherally by "
      "deiodinase enzymes to the active triiodothyronine (T3). T3 enters cells and binds nuclear "
      "thyroid hormone receptors, which act as transcription factors regulating genes that govern "
      "basal metabolic rate, protein synthesis, mitochondrial activity, cardiac contractility and "
      "heart rate, lipid metabolism, gut motility and, critically in infancy, brain and skeletal "
      "development. Using T4 rather than T3 allows the body to regulate its own conversion, giving "
      "stable levels with once-daily dosing because of T4's 7-day half-life.",
  adult="Full replacement: 1.6 micrograms/kg/day, typically 75 to 150 micrograms once daily. In "
        "older patients or those with ischaemic heart disease, start at 12.5 to 25 micrograms daily "
        "and increase every 4 to 6 weeks to avoid precipitating angina or arrhythmia. Take on an "
        "empty stomach with water, 30 to 60 minutes before breakfast, or at bedtime at least 3 "
        "hours after the last food. Recheck TSH after 6 to 8 weeks following any dose change.",
  ped="Congenital hypothyroidism: 10 to 15 micrograms/kg/day started as soon as possible after "
      "diagnosis, because delay causes irreversible intellectual disability; this is why newborn "
      "screening matters. Older children: 4 to 6 micrograms/kg/day, reducing with age.",
  maxd="Determined by TSH response rather than a fixed ceiling; requirements above about 200 "
       "micrograms daily should prompt a search for malabsorption or poor adherence.",
  forms=["Tablet 12.5 / 25 / 50 / 62.5 / 75 / 88 / 100 / 112 / 125 / 150 micrograms",
         "Oral solution", "Injection"],
  se_common=["Symptoms occur almost entirely from over-replacement: palpitations, tremor, anxiety, "
             "heat intolerance, sweating, weight loss, insomnia, diarrhoea and menstrual "
             "irregularity", "Transient hair loss in the first months of treatment"],
  se_serious=["Atrial fibrillation and other arrhythmias from over-replacement, especially in the "
              "elderly",
              "Precipitation or worsening of angina and myocardial infarction if replacement is too "
              "rapid in ischaemic heart disease",
              "Accelerated bone loss and osteoporosis from long-term over-replacement",
              "Thyroid storm from massive overdose",
              "Adrenal crisis if given before replacing cortisol in untreated adrenal insufficiency",
              "Growth plate and skeletal effects in children if over-treated",
              "Benign intracranial hypertension in children"],
  contra=["Untreated thyrotoxicosis", "Untreated adrenal insufficiency, in which cortisol must be "
          "replaced first to avoid precipitating adrenal crisis",
          "Acute myocardial infarction (relative; start low and slow once stable)",
          "Levothyroxine hypersensitivity"],
  warn="How the tablet is taken determines whether it works, and this is where most treatment "
       "failures arise. Levothyroxine must be taken on an empty stomach with water, and separated "
       "by at least four hours from calcium, iron, antacids, proton pump inhibitors, multivitamins "
       "and soy products, all of which markedly reduce its absorption; taking it with morning tea "
       "or with a calcium tablet is a very common reason for a persistently raised TSH despite an "
       "adequate dose. Brands are not always perfectly interchangeable, so switching brand should "
       "prompt a TSH check in 6 to 8 weeks. In the elderly and in ischaemic heart disease, "
       "replacement must start low and increase slowly to avoid precipitating angina or atrial "
       "fibrillation. Pregnancy increases requirements by 25 to 50 percent, often from the first "
       "trimester, and inadequate replacement harms fetal neurodevelopment, so women planning "
       "pregnancy need pre-conception optimisation and early TSH testing with prompt dose "
       "increases. Over-replacement is not benign: it causes atrial fibrillation and bone loss, so "
       "the aim is a normal TSH rather than a suppressed one, except in thyroid cancer.",
  inter=[("Calcium carbonate, iron salts, antacids, sucralfate, cholestyramine, multivitamins, soy", "Markedly reduce absorption; separate by at least 4 hours", "major"),
         ("Proton pump inhibitors", "Reduce absorption by raising gastric pH; may require a dose increase", "moderate"),
         ("Rifampicin, carbamazepine, phenytoin, phenobarbital", "Enzyme induction increases levothyroxine requirement", "moderate"),
         ("Oestrogens and oral contraceptives", "Increase thyroxine-binding globulin and raise the dose requirement", "moderate"),
         ("Warfarin", "Levothyroxine enhances the anticoagulant effect; INR rises as thyroid status normalises", "major"),
         ("Insulin and oral hypoglycaemics", "Requirements may increase as metabolism normalises", "moderate"),
         ("Amiodarone", "Complex effects; can cause either hypothyroidism or thyrotoxicosis", "major"),
         ("Digoxin", "Levothyroxine reduces digoxin effect", "moderate"),
         ("Sertraline and tyrosine kinase inhibitors", "May increase requirements", "moderate")],
  food="Take on an empty stomach with water, 30 to 60 minutes before breakfast, or at bedtime at "
       "least 3 hours after eating. Keep it four hours apart from calcium, iron, antacids and "
       "multivitamins. Large amounts of soy, high-fibre supplements and coffee taken immediately "
       "with the tablet reduce absorption. Consistency of timing matters more than any particular "
       "time.",
  preg="Essential to continue and usually to increase in pregnancy. Requirements rise by 25 to 50 "
       "percent, often from early in the first trimester, and untreated or under-treated maternal "
       "hypothyroidism impairs fetal brain development and increases miscarriage and pre-eclampsia. "
       "TSH should be checked as soon as pregnancy is confirmed and every 4 to 6 weeks, with the "
       "dose returned to pre-pregnancy levels after delivery.",
  lact="Compatible with and necessary during breastfeeding; physiological amounts pass into milk.",
  organ="No specific adjustment for renal or hepatic impairment, but monitor TSH as binding "
        "proteins can change.",
  store="Below 25 degrees Celsius in a dry place, protected from light and moisture, in the "
        "original container. Levothyroxine degrades with heat and humidity, which matters in the "
        "Indian climate, so avoid storing it in a bathroom or near a stove.",
  od="Acute overdose causes thyrotoxic features with tachycardia, arrhythmia, agitation, tremor, "
     "fever, diarrhoea and, in severe cases, thyroid storm, often delayed by days because of "
     "peripheral conversion. Treatment includes beta blockade, cooling, fluids, and in severe cases "
     "cholestyramine, corticosteroids and propylthiouracil. Seek emergency assessment for a large "
     "ingestion, particularly in a child.",
  monitor="TSH, with free T4 where needed, 6 to 8 weeks after starting or any dose change, then "
          "every 6 to 12 months once stable; more frequently in pregnancy, after a brand change, or "
          "when an interacting drug is started. Pulse and symptoms of over-replacement, and bone "
          "density in long-term suppressive therapy.",
  counsel=["Take it first thing in the morning on an empty stomach with water, and wait 30 to 60 minutes before eating or drinking tea or coffee",
           "Keep calcium, iron, antacids and multivitamins at least four hours away from this tablet",
           "It is usually a lifelong medicine; do not stop it when you feel better, because you feel better because of it",
           "Have your TSH checked six to eight weeks after any dose change, then yearly",
           "Tell your doctor immediately if you become pregnant; your dose will almost certainly need increasing",
           "Report palpitations, tremor, weight loss or difficulty sleeping, which may mean the dose is too high",
           "If your pharmacy changes the brand, ask for a TSH check in a couple of months",
           "Store it away from heat and humidity, not in the bathroom"],
  price="Around Rs 80 to 200 for a bottle of 100 tablets (50 or 100 micrograms), making it very "
        "inexpensive.",
  pregnancy_category="US FDA former category A")
