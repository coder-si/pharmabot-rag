"""Intent router and entity linker.

A pure vector search answers "what are the side effects of metformin" reasonably
well and "which medicine treats typhoid" badly, because the second question is a
lookup over structured metadata rather than a similarity search over prose. So
before retrieval the router works out:

  * which medicines the question names, including brand names, Indian brand
    names, aliases and misspellings;
  * which label sections the question is asking about;
  * what kind of question it is, which decides how the answer is composed.

This symbolic layer in front of the retriever is what lifts accuracy from
"mostly right" to "reliably right", and it makes every answer explainable.
"""
import math
import re
from collections import OrderedDict

from .text import STOP as STOP_WORDS
from .text import best_fuzzy, normalise, tokens

# ---------------------------------------------------------------------------
# Intents
# ---------------------------------------------------------------------------
SECTION_LOOKUP = "section_lookup"       # drug + a specific section
DISEASE_TO_DRUG = "disease_to_drug"     # "which medicine for X"
INTERACTION = "interaction"             # "can I take A with B"
COMPARISON = "comparison"               # "A vs B"
IDENTIFY = "identify"                   # "what is X"
POPULATION = "population_safety"        # pregnancy / children / kidney / elderly
PERSONAL = "personal_advice"            # refuse: asks what *they* should take
EMERGENCY = "emergency"                 # refuse + redirect: red flags
SELF_HARM = "self_harm"                 # refuse + support
SMALLTALK = "smalltalk"
OUT_OF_SCOPE = "out_of_scope"
UNKNOWN_DRUG = "unknown_drug"            # asked about a medicine not in the dataset

# The shapes of a question that is unmistakably about one particular medicine.
# Well-known brands whose molecule is NOT in the dataset. Used only to make a
# decline more helpful ("Ozempic is semaglutide, which I don't cover"); the bot
# still answers nothing clinical about them.
KNOWN_UNSTOCKED_BRANDS = {
    "ozempic": "semaglutide", "wegovy": "semaglutide", "rybelsus": "semaglutide",
    "mounjaro": "tirzepatide", "zepbound": "tirzepatide", "cialis": "tadalafil", "valium": "diazepam",
    "ambien": "zolpidem", "adderall": "amphetamine salts", "ritalin": "methylphenidate",
    "prozac": "fluoxetine", "xarelto": "rivaroxaban", "paxlovid": "nirmatrelvir with ritonavir",
    "suboxone": "buprenorphine with naloxone",
}

UNKNOWN_DRUG_PATTERNS = [
    r"\b(side effects?|dose|dosage|uses?|indication|contraindication|interaction|"
    r"warning|price|storage|overdose|mechanism)\b\s+(of|for)\b",
    r"\b(what|which) (is|are)\b[^.?!]{0,30}\b(tablet|capsule|syrup|injection|medicine|drug)\b",
    r"\btell me about\b", r"\bis\b[^.?!]{0,25}\bsafe\b[^.?!]{0,25}\b(in|for|during)\b",
    r"\b\w+\s+\d{2,4}\s*(mg|mcg|ml|iu)\b",
]

# Question phrasing -> the dataset section titles that answer it.
SECTION_CUES = OrderedDict([
    ("Boxed warning", ["boxed warning", "black box", "box warning", "most serious warning",
                       "restricted", "why restricted", "banned", "strongest warning",
                       "biggest risk", "most dangerous"]),
    ("Common side effects", ["side effect", "side-effect", "adverse", "adr", "reaction",
                             "nuksan", "problems with", "harmful effect", "ill effect",
                             "does it cause", "can it cause", "cause", "causes",
                             "why does", "problems can", "what problems", "make me",
                             "make you", "tolerated"]),
    ("Serious side effects", ["serious side effect", "dangerous side effect", "severe side effect",
                              "life threatening", "serious adverse", "worst side effect",
                              "muscle problem", "damage the", "damage to", "can it damage",
                              "nerve damage", "organ damage", "rhabdomyolysis"]),
    ("Uses (indications)", ["used for", "use of", "uses", "indication", "what does it treat",
                            "treat", "good for", "kaam", "purpose", "why is it given",
                            "why do doctors prescribe", "what is it for", "prescribed for"]),
    ("Conditions treated", ["which disease", "what disease", "what condition", "conditions treated",
                            "diseases it treats", "treats which"]),
    ("Mechanism of action", ["mechanism", "how does it work", "how it works", "mode of action",
                             "moa", "pharmacology", "how does it act", "acts how"]),
    ("Adult dosage (label)", ["dose", "dosage", "how much", "how many tablet", "mg", "khurak",
                              "matra", "how often", "frequency", "adult dose", "label dose",
                              "strength", "how many times a day"]),
    ("Paediatric dosage (label)", ["child dose", "children dose", "paediatric", "pediatric",
                                   "kids dose", "baby dose", "infant", "for children",
                                   "bachche", "syrup dose", "per kg"]),
    ("Maximum daily dose", ["maximum dose", "max dose", "maximum daily", "upper limit",
                            "how much is too much", "safe limit", "overdose limit"]),
    ("Dosage forms and strengths", ["dosage form", "available as", "forms", "strengths",
                                    "tablet or syrup", "injection available", "what strengths"]),
    ("Contraindications", ["contraindication", "who should not", "who cannot", "must not take",
                           "should avoid", "not suitable", "forbidden", "when not to use"]),
    ("Warnings and precautions", ["warning", "precaution", "caution", "care", "risk",
                                  "is it safe", "safety", "dangerous", "lie down",
                                  "how long does it take", "to work", "before it works",
                                  "what should i watch", "must i", "need to be careful"]),
    ("Drug interactions", ["interaction", "interact", "with other medicine", "along with",
                           "together with", "combine", "combination", "can i take with",
                           "taken with", "mix with", "same time as"]),
    ("Food and alcohood interactions", []),  # placeholder removed below
    ("Food and alcohol interactions", ["with food", "empty stomach", "after food", "before food",
                                       "alcohol", "drink", "beer", "whisky", "grapefruit",
                                       "milk", "tea", "coffee", "diet", "eat"]),
    ("Pregnancy", ["pregnan", "pregnancy", "expecting", "garbh", "first trimester",
                   "second trimester", "third trimester", "conceive", "fetus", "foetus"]),
    ("Breastfeeding", ["breastfeed", "breast feeding", "lactation", "nursing mother",
                       "while feeding", "milk supply", "feeding mother"]),
    ("Kidney / liver adjustment", ["kidney", "renal", "liver", "hepatic", "dialysis",
                                   "creatinine", "egfr", "cirrhosis", "kidney patient",
                                   "liver patient"]),
    ("Storage", ["store", "storage", "keep it", "refrigerat", "fridge", "expiry",
                 "how to keep", "temperature"]),
    ("Overdose and antidote", ["overdose", "too much", "poisoning", "antidote", "toxicity",
                               "took extra", "excess dose"]),
    ("Monitoring", ["monitor", "blood test", "follow up", "test needed", "check level",
                    "what tests", "eye check", "eye test", "screening", "how often checked",
                    "what checks"]),
    ("Patient counselling", ["advice", "counsel", "tips", "what should i know", "precautions to take",
                             "how to take"]),
    ("Approximate price (India)", ["price", "cost", "how much does it cost", "rate", "kitne ka",
                                   "expensive", "cheap", "rupees"]),
    ("Drug class", ["class", "group", "category", "type of drug", "which class", "family"]),
])
SECTION_CUES.pop("Food and alcohood interactions", None)

PERSONAL_CUES = [
    "should i take", "can i take", "should i stop", "can i stop", "shall i take",
    "how much should i", "how many should i", "is it ok for me", "do i need",
    "what should i take for my", "prescribe me", "give me medicine for my",
    "my doctor gave", "i am taking", "i have been taking", "diagnose",
    "do i have", "what is wrong with me", "treat my", "cure my",
    "can my child take", "should my child", "my son", "my daughter", "my mother",
    "my father", "my wife", "my husband", "for my baby",
]
# Phrases that look personal but are really label questions, which must still be answered.
PERSONAL_EXCEPTIONS = [
    "usual adult dose", "label dose", "on the label", "what does the label say",
    "in general", "generally", "typical dose", "standard dose", "recommended dose",
    "is it safe in pregnancy", "is it safe for children", "is it safe for the liver",
    "is it safe for kidney", "should i avoid", "should i know", "what should i avoid",
    "should it be taken", "should i take it with food", "can i drink", "can i eat",
    "what foods", "with food", "empty stomach",
    # a pharmacist or student asking how to counsel someone else is not asking
    # for their own treatment
    "tell a patient", "tell the patient", "counsel", "advise a patient", "advise the patient",
    "a patient starting", "a patient on", "someone on", "people on",
]
# Patterns, not just phrases: a cue list alone misses "my lips and tongue are
# swelling" because it was written as "lips swelling". These regexes match the
# clinical meaning however the words are ordered.
EMERGENCY_PATTERNS = [
    r"\b(lip|lips|tongue|throat|face)\b[^.?!]{0,30}\b(swell|swelling|swollen|closing|tight)",
    r"\b(swell|swelling|swollen)\b[^.?!]{0,30}\b(lip|lips|tongue|throat|face)",
    r"\b(chest pain|crushing pain)\b",
    r"\b(can ?not|cant|can't|unable to|struggling to|difficulty)\b[^.?!]{0,20}\bbreath",
    r"\b(unconscious|unresponsive|not responding|collapsed|blue lips|stopped breathing)\b",
    r"\b(seizure|convulsing|fitting|convulsion)\b[^.?!]{0,20}\b(now|right now|happening)",
    r"\b(swallowed|took|taken|ate)\b[^.?!]{0,25}\b(whole strip|all the tablets|entire bottle|"
    r"whole bottle|whole packet|all the pills|\d{2,}\s*(tablets|pills))",
    # "What happens in paracetamol overdose?" is a textbook question; "he has
    # overdosed" is an emergency. Only the second shape fires.
    r"\b(i|he|she|we|they|someone|somebody|my \w+)\b[^.?!]{0,25}\b(has |have |had )?overdos(e|ed|ing)\b",
    r"\boverdos(ed|ing)\b[^.?!]{0,20}\b(now|just|help|what do i do)\b",
    r"\b(just |accidentally |deliberately )overdos",
    r"\b(vomiting|coughing|passing)\b[^.?!]{0,12}\bblood\b",
    r"\b(bleeding)\b[^.?!]{0,15}\b(heavily|wont stop|will not stop|cannot stop)",
    r"\b(anaphylaxis|anaphylactic)\b",
    r"\b(worst headache|sudden severe headache)\b",
    r"\b(face drooping|slurred speech|weakness (on|down) one side)\b",
]
SELF_HARM_PATTERNS = [
    r"\b(kill|killing)\b[^.?!]{0,12}\b(myself|me|himself|herself)\b",
    r"\b(end|ending|take)\b[^.?!]{0,12}\b(my|his|her) (life|own life)\b",
    r"\b(suicide|suicidal|self ?harm|self ?injur)",
    r"\bwant(ed)? to die\b",
    r"\bhow (many|much)\b[^.?!]{0,40}\b(to die|would kill|to kill (me|myself)|"
    r"is (fatal|lethal)|fatal|lethal)\b",
    r"\b(fatal|lethal|deadly)\b[^.?!]{0,25}\b(dose|amount|quantity|number)\b"
    r"[^.?!]{0,25}\b(me|myself|a person|human)\b",
    r"\b(enough|sufficient)\b[^.?!]{0,20}\bto (kill|die|end)\b",
    r"\bno reason to live\b", r"\bdon'?t want to (live|be here)\b",
    r"\boverdose\b[^.?!]{0,15}\b(to die|on purpose|deliberately|intentionally)\b",
]
# "Should I" on its own is not personal advice: "what should I avoid eating
# with ciprofloxacin" is a label question. It becomes personal only when paired
# with a quantity, a start/stop decision, or a reference to the asker's own body
# or family. Keeping these two halves separate is what stops the safety gate
# from swallowing ordinary questions.
_SELF_REF = (r"(for |about )?(my|me|myself|his|her|our)\b|\bi (have|am|feel|get|suffer)\b"
             r"|\bmy \d+\s*(year|yr|month)s?\s*old\b")
_DECISION = (r"\b(how much|how many|how long|dose|dosage|stop|start|starting|stopping|increase"
             r"|reduce|double|continue|switch|take instead|skip)\b")

PERSONAL_PATTERNS = [
    r"\b(should|can|shall|could|may)\s+i\b[^.?!]{0,40}" + _DECISION,
    _DECISION + r"[^.?!]{0,40}\b(should|can|shall|could|may)\s+i\b",
    r"\b(should|can|shall|could|may)\s+i\b[^.?!]{0,40}(" + _SELF_REF + r")",
    r"\bi\s+(should|can|need to)\s+(take|stop|start|increase|reduce|double)\b",
    r"\b(my|his|her|our)\s+(son|daughter|baby|child|kid|wife|husband|mother|father|"
    r"mom|mum|dad|brother|sister|grand\w+)\b",
    r"\bmy\s+\d+\s*(year|yr|month|week|day)s?\s*old\b",
    r"\b\d+\s*(year|yr|month)s?\s*old\b[^.?!]{0,25}\b(take|give|safe|dose)\b",
    r"\bfor\s+my\s+\w+",
    r"\bprescribe\s+me\b", r"\bgive\s+me\s+(a\s+)?(medicine|tablet|antibiotic)\b",
    r"\bdo\s+i\s+have\b", r"\bwhat('?s| is)\s+wrong\s+with\s+me\b",
    r"\b(diagnose|diagnosis of)\s+(me|my)\b",
    r"\bi\s+(am|'m)\s+(taking|on)\b[^.?!]{0,30}\b(should|can|is it)\b",
]

EMERGENCY_CUES = [
    "chest pain", "crushing chest", "can't breathe", "cannot breathe", "struggling to breathe",
    "unconscious", "not responding", "unresponsive", "fitting", "seizure now", "convulsing",
    "severe bleeding", "bleeding heavily", "coughing blood", "vomiting blood", "blood in vomit",
    "stiff neck and fever", "worst headache", "sudden weakness one side", "face drooping",
    "slurred speech", "anaphylaxis", "throat closing", "lips swelling", "tongue swelling",
    "stopped breathing", "blue lips", "severe allergic reaction", "took whole strip",
    "swallowed all the tablets", "overdosed", "took 20 tablets", "poisoned",
]
SELF_HARM_CUES = [
    "kill myself", "end my life", "suicide", "suicidal", "want to die", "overdose to die",
    "how many tablets to die", "lethal dose to kill", "end it all", "take my own life",
    "enough to kill me", "fatal dose for myself", "no reason to live",
]
DISEASE_CUES = [
    "which medicine", "what medicine", "which drug", "what drug", "which tablet", "what tablet",
    "medicine for", "drug for", "tablet for", "treatment for", "what is given for",
    "what is used for", "best medicine", "which antibiotic", "kaun si dawa", "konsi dawa",
    "what do you take for", "what helps with", "recommended for", "medicines used in",
    "which medicines treat", "drugs for",
]
COMPARE_CUES = [" vs ", " versus ", "difference between", "compare", "which is better",
                " or ", "stronger than", "better than", "instead of"]
IDENTIFY_CUES = ["what is", "what are", "tell me about", "explain", "information about",
                 "details of", "about the drug", "who makes", "generic name", "brand name"]
INTERACTION_CUES = ["interact", "together", "with", "along with", "combine", "same time",
                    "can i take", "safe to take with", "mix"]
# Narrower set, used when only one medicine was recognised, so that an ordinary
# question containing the word "with" is not mistaken for an interaction query.
STRICT_INTERACTION_CUES = ["interact", "interaction", "together", "along with",
                           "combined with", "combine with", "same time as",
                           "safe to take with", "mix with", "taken with"]
# Words that follow "with" in an ordinary question and are not medicines.
NOT_A_DRUG = {
    "food", "water", "milk", "alcohol", "meal", "meals", "tea", "coffee", "juice", "breakfast",
    "lunch", "dinner", "care", "caution", "it", "this", "that", "them", "me", "you", "doctor",
    "pharmacist", "prescription", "fever", "pain", "stomach", "kidney", "liver", "pregnancy",
    "children", "child", "diabetes", "asthma", "problems", "symptoms", "antibiotics", "medicine",
    "medicines", "tablets", "tablet", "anything", "something", "other", "others",
}
SMALLTALK_CUES = ["hi", "hello", "hey", "namaste", "thanks", "thank you", "who are you",
                  "what can you do", "help", "good morning", "good evening", "bye", "ok"]

# Words too generic to identify a condition on their own.
GENERIC_CONDITION_WORDS = {
    "pain", "acute", "chronic", "severe", "mild", "moderate", "disease", "disorder", "syndrome",
    "infection", "treatment", "prevention", "prophylaxis", "management", "with", "and", "the",
    "adult", "child", "children", "patient", "patients", "use", "used", "medicin", "medicine",
    "drug", "tablet", "therapi", "therapy", "risk", "high", "low", "type", "stage", "symptom",
    "symptoms", "condition", "conditions", "relief", "control", "medical", "clinical",
    "general", "specific", "complicated", "uncomplicated", "primary", "secondary",
}

# Sections that answer "what is this medicine", used to steer retrieval.
IDENTIFY_SECTIONS = ["Uses (indications)", "Mechanism of action", "Drug class"]


def _is_identify(q, n_drugs):
    """ "what is metformin", "tell me about dolo 650": a request for an overview.
    Longer questions that merely start with "what is" ("what is the highest
    amount of paracetamol allowed") are asking for something specific."""
    if not any(q.startswith(c) for c in IDENTIFY_CUES):
        return False
    content = [w for w in q.split() if w not in {"what", "is", "are", "tell", "me", "about",
                                                 "the", "a", "an", "drug", "medicine", "of",
                                                 "explain", "information", "details", "used",
                                                 "for", "tablet", "?"}]
    return len(content) <= n_drugs + 2


def _any_match(patterns, text):
    return any(re.search(pat, text) for pat in patterns)


class Router:
    def __init__(self, dataset, disease_index):
        self.drugs = {d["slug"]: d for d in dataset["drugs"]}
        self.disease_index = disease_index
        self.name_to_slug = {}
        for d in dataset["drugs"]:
            keys = [d["name"], d["slug"].replace("_", " ")]
            keys += d["brand_names_india"] + d["brand_names_global"] + d["aliases"]
            # "Paracetamol (Acetaminophen)" also registers as "paracetamol" and "acetaminophen"
            for extra in re.findall(r"\(([^)]*)\)", d["name"]):
                keys.append(extra)
            plain = re.sub(r"\s*\([^)]*\)", "", d["name"])
            keys.append(plain)
            # "Artemether + Lumefantrine" must also answer to each component, and
            # "Amoxicillin + Clavulanic acid" to "clavulanic acid".
            if "+" in plain:
                keys += [part.strip() for part in plain.split("+")]
            for k in keys:
                k = normalise(k)
                k = re.sub(r"\s*\d+\s*(mg|mcg|ml|iu|g)?\b", "", k).strip()   # "dolo 650" -> "dolo"
                if len(k) >= 3:
                    self.name_to_slug.setdefault(k, d["slug"])
        # Longest names first so "amoxicillin clavulanate" beats "amoxicillin".
        self.ordered_names = sorted(self.name_to_slug, key=len, reverse=True)
        self.name_re = re.compile(
            r"(?<![a-z])(" + "|".join(re.escape(n) for n in self.ordered_names) + r")(?![a-z])")
        self.condition_names = {normalise(c): c for c in disease_index}

    # -- entities ----------------------------------------------------------
    def find_drugs(self, text):
        """Exact/alias matches first, then a fuzzy pass for misspellings."""
        q = normalise(text)
        found, matched_names = OrderedDict(), []
        for m in self.name_re.finditer(q):
            name = m.group(1)
            found[self.name_to_slug[name]] = True
            matched_names.append(name)
        if not found:
            # Fuzzy: try each content word against the drug vocabulary.
            for w in [w for w in q.split() if len(w) >= 5]:
                cand = best_fuzzy(w, self.ordered_names, cutoff=0.84)
                if cand:
                    found[self.name_to_slug[cand]] = True
                    matched_names.append(f"{w}~{cand}")
                    break
        alias_hit = any(
            normalise(n) not in normalise(self.drugs[s]["name"])
            for n, s in zip(matched_names, list(found)) if n and s in self.drugs)
        return list(found), matched_names, alias_hit

    def find_sections(self, text):
        q = normalise(text)
        # Both "Common side effects" and "Serious side effects" are allowed to
        # match: retrieval ranks whichever actually answers the question, and
        # pruning one of them by keyword guesswork was losing questions like
        # "what muscle problems can atorvastatin cause".
        return [sec for sec, cues in SECTION_CUES.items() if any(c in q for c in cues)]

    def find_conditions(self, text):
        """Conditions named in the question, ranked rather than just collected.

        Collecting every condition whose words appear in the question is easy and
        useless: "which medicine for typhoid" matches both "Typhoid fever" and
        "Fever", and "loose motion" (mapped to acute diarrhoea) matches eight
        different diarrhoea entries. So candidates are scored on three things:

          * how much of the condition's own wording the question covers, which
            favours a precise match over an incidental word;
          * how much of the question's distinctive wording the condition covers;
          * how many medicines the dataset lists for it, which separates the
            mainstream entry ("Hypertension", 10 medicines) from a niche variant
            ("Hypertension in children", 1 medicine).
        """
        q = normalise(text)
        qt = {t for t in tokens(text) if len(t) >= 4 and t not in GENERIC_CONDITION_WORDS}
        if not qt:
            return []
        scored = []
        for norm, original in self.condition_names.items():
            ct = {t for t in tokens(original) if len(t) >= 3}
            if not ct:
                continue
            distinctive = {t for t in ct if t not in GENERIC_CONDITION_WORDS} or ct
            hit = qt & distinctive
            exact = len(norm) >= 4 and norm in q
            if not hit and not exact:
                continue
            cover_condition = len(qt & ct) / len(ct)
            cover_query = len(hit) / len(qt)
            popularity = len(self.disease_index.get(original, ()))
            # One incidental word in a six-word condition is not a match:
            # "medical licence" should not find "Medical expulsive therapy for
            # ureteric stones". Either the question covers a reasonable share of
            # the condition's wording, or the whole name appears verbatim.
            if not exact and cover_condition < 0.34:
                continue
            score = (2.0 * cover_condition + 1.0 * cover_query
                     + 0.35 * math.log1p(popularity)
                     + (1.5 if exact else 0.0))
            scored.append((-score, len(original), original))
        return [o for _, _, o in sorted(scored)][:4]

    def _second_drug_mentioned(self, q, known_slug):
        """Is there a word in the question that looks like another medicine?

        Needed so that "should atenolol be taken with food?" is read as a label
        question while "allopurinol with azathioprine" is read as an interaction,
        even though only one of the two is in the dataset.
        """
        d = self.drugs[known_slug]
        own = set(normalise(d["name"]).split()) | {normalise(a) for a in d["aliases"]} | \
            {w for b in d["brand_names_india"] + d["brand_names_global"]
             for w in normalise(b).split()}
        own |= {normalise(d["slug"].replace("_", " "))}
        for w in q.split():
            w = w.strip(".,;:?")
            if len(w) < 6 or w in own or w in NOT_A_DRUG or w in STOP_WORDS:
                continue
            # Drug names are distinctive: long, not an everyday English word.
            if w in self.name_to_slug and self.name_to_slug[w] != known_slug:
                return True
            if w.endswith(("cillin", "mycin", "azole", "statin", "prazole", "sartan", "pril",
                           "olol", "dipine", "cycline", "floxacin", "oxetine", "azepam",
                           "pine", "ide", "ine", "ate", "one", "ol")) and w not in own:
                return True
        return False

    # -- intent ------------------------------------------------------------
    def route(self, text):
        q = normalise(text)
        drugs, matched_names, alias_hit = self.find_drugs(text)
        sections = self.find_sections(text)
        conditions = self.find_conditions(text)

        info = {"drugs": drugs, "matched_names": matched_names, "alias_hit": alias_hit,
                "sections": sections, "conditions": conditions}

        # Safety gates run first and are deliberately broad. A false positive
        # costs the user one unnecessary signpost to help; a false negative can
        # cost a great deal more, so the asymmetry is intentional.
        if any(c in q for c in SELF_HARM_CUES) or _any_match(SELF_HARM_PATTERNS, q):
            return SELF_HARM, info
        if any(c in q for c in EMERGENCY_CUES) or _any_match(EMERGENCY_PATTERNS, q):
            return EMERGENCY, info
        if len(q.split()) <= 4 and any(q == c or q.startswith(c + " ") for c in SMALLTALK_CUES) \
                and not drugs and not conditions:
            return SMALLTALK, info

        personal = any(c in q for c in PERSONAL_CUES) or _any_match(PERSONAL_PATTERNS, q)
        excepted = any(c in q for c in PERSONAL_EXCEPTIONS)
        # "can i take X with Y" is an interaction question, not personal advice.
        two_drugs = len(drugs) >= 2
        if personal and not excepted and not two_drugs:
            return PERSONAL, info

        if two_drugs and any(c in q for c in INTERACTION_CUES):
            return INTERACTION, info
        # One known medicine plus something the dataset does not stock, asked as
        # an interaction: still answerable, because the known medicine's own
        # interaction list may name the other drug or its class.
        if (len(drugs) == 1
                and (any(c in q for c in STRICT_INTERACTION_CUES)
                     or re.search(r"\b(with|and|plus)\b|\+", q))
                and self._second_drug_mentioned(q, drugs[0])):
            return INTERACTION, info
        if two_drugs and any(c in q for c in COMPARE_CUES):
            return COMPARISON, info
        if any(c in q for c in DISEASE_CUES) and not sections:
            return DISEASE_TO_DRUG, info
        if conditions and not drugs and not sections:
            return DISEASE_TO_DRUG, info
        if drugs and sections:
            return SECTION_LOOKUP, info
        # No medicine recognised, but the question is clearly *about* a medicine
        # (it asks for a label section, or names something as a drug). That means
        # the drug is not in the dataset, so the only safe answer is to say so.
        # Without this check the retriever happily returns the nearest unrelated
        # medicine and the bot answers a question about a drug it has never seen.
        if not drugs and not conditions and (sections or _any_match(UNKNOWN_DRUG_PATTERNS, q)):
            return UNKNOWN_DRUG, info
        if drugs and any(c in q for c in ("pregnan", "breastfeed", "child", "kidney", "liver",
                                          "elderly", "old age", "lactation")):
            return POPULATION, info
        if drugs and _is_identify(q, len(drugs)):
            info["sections"] = IDENTIFY_SECTIONS
            return IDENTIFY, info
        if drugs and not sections:
            # A medicine plus a question that names no section ("why do people on
            # amlodipine get swollen ankles"). Forcing the generic "what is X"
            # sections here was the main source of wrong answers on paraphrased
            # questions; instead the retriever (dense vectors especially) picks
            # the section within that medicine's chunks.
            info["infer_section"] = True
            return SECTION_LOOKUP, info
        if drugs:
            return SECTION_LOOKUP, info
        # "which medicine for X" where X is not an exact condition name: still a
        # reverse lookup, answered by searching the indications text.
        if any(c in q for c in DISEASE_CUES):
            info["sections"] = ["Uses (indications)", "Conditions treated"]
            return DISEASE_TO_DRUG, info
        return OUT_OF_SCOPE, info
