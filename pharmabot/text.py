"""Text normalisation, tokenisation, light stemming, Hinglish mapping and spell repair.

Pure standard library: the bot must run on any laptop with nothing installed.
"""
import re
import unicodedata
from difflib import SequenceMatcher

_WORD = re.compile(r"[a-z0-9]+")

STOP = set("""a an and are as at be been but by can could do does for from had has have how i if in
into is it its may me my not of on or our should so such than that the their them then there these
this to up was we were what when where which who why will with would you your about above after
all also am any because been before being below between both did doing down during each few further
here him his more most no nor now off once only other out over own same some same too under until
very via while whom whose get got give tell know need want please kindly ok okay hi hello hey""".split())

# Indian / British / colloquial names -> the generic used in the dataset.
ALIAS_TEXT = {
    "paracetamol": "paracetamol", "acetaminophen": "paracetamol", "pcm": "paracetamol",
    "crocin": "paracetamol", "dolo": "paracetamol", "calpol": "paracetamol",
    "salbutamol": "salbutamol", "albuterol": "salbutamol",
    "adrenaline": "adrenaline", "epinephrine": "adrenaline",
    "frusemide": "furosemide", "lasix": "furosemide",
    "glibenclamide": "glyburide", "lignocaine": "lidocaine",
    "noradrenaline": "norepinephrine", "rifampin": "rifampicin",
    "cotrimoxazole": "cotrimoxazole", "septran": "cotrimoxazole", "bactrim": "cotrimoxazole",
    "vitamin d": "cholecalciferol", "vit d": "cholecalciferol", "vitamin d3": "cholecalciferol",
    "iron tablet": "ferrous sulfate", "iron tablets": "ferrous sulfate",
    "ors": "ors", "orc": "ors",
}

# Hinglish / Hindi words people actually type, mapped to English search terms.
HINGLISH = {
    "bukhar": "fever", "jwar": "fever", "tap": "fever",
    "dard": "pain", "sirdard": "headache", "sardard": "headache", "pet": "stomach",
    "petdard": "abdominal pain", "khansi": "cough", "sardi": "cold", "zukam": "cold",
    "jukam": "cold", "ulti": "vomiting", "ultee": "vomiting", "matli": "nausea",
    "dast": "diarrhoea", "loosemotion": "diarrhoea", "kabz": "constipation",
    "khujli": "itching", "sujan": "swelling", "sugar": "diabetes", "shugar": "diabetes",
    "bp": "blood pressure", "dawa": "medicine", "dava": "medicine", "goli": "tablet",
    "tablet": "tablet", "kaam": "use", "kam": "use", "kyu": "why", "kitni": "how much",
    "kitna": "how much", "kaise": "how", "kya": "what", "asar": "effect",
    "nuksan": "side effect", "faida": "benefit", "khurak": "dose", "matra": "dose",
    "saans": "breathing", "dum": "breathlessness", "chakkar": "dizziness",
    "kamzori": "weakness", "thakan": "fatigue", "neend": "sleep", "chinta": "anxiety",
    "pregnancy": "pregnancy", "garbhavastha": "pregnancy", "bachche": "children",
    "bachcha": "child", "safe": "safe",
}

# Everyday and Indian lay terms for conditions, mapped to the wording the
# dataset uses. Without this, "which medicine for high blood pressure" finds
# nothing, because the dataset says "Hypertension", and "loose motion" matches
# "motion sickness". These are the phrases people actually type at a pharmacy
# counter, so the mapping matters more than any model tweak.
CONDITION_SYNONYMS = {
    "high blood pressure": "hypertension", "high bp": "hypertension", "raised bp": "hypertension",
    "blood pressure problem": "hypertension", "bp problem": "hypertension",
    "low blood pressure": "hypotension",
    "sugar problem": "type 2 diabetes mellitus", "high sugar": "type 2 diabetes mellitus",
    "sugar disease": "type 2 diabetes mellitus", "diabetes problem": "type 2 diabetes mellitus",
    "loose motion": "acute diarrhoea in children and adults",
    "loose motions": "acute diarrhoea in children and adults",
    "lose motion": "acute diarrhoea in children and adults",
    "loose motion problem": "acute diarrhoea in children and adults",
    "stomach upset": "acute diarrhoea", "running stomach": "acute diarrhoea",
    "acidity": "gastro-oesophageal reflux disease", "acid reflux": "gastro-oesophageal reflux disease",
    "gas problem": "functional dyspepsia", "gastric problem": "functional dyspepsia",
    "gastritis": "peptic ulcer disease", "burning in chest": "gastro-oesophageal reflux disease",
    "heart burn": "gastro-oesophageal reflux disease",
    "body pain": "body ache", "body ache": "body ache", "joint pain": "osteoarthritis",
    "knee pain": "osteoarthritis", "back pain": "low back pain",
    "period pain": "period pain (dysmenorrhoea)", "menstrual pain": "period pain (dysmenorrhoea)",
    "piles": "constipation", "worms": "soil-transmitted helminths: roundworm, hookworm, whipworm",
    "stomach worms": "soil-transmitted helminths: roundworm, hookworm, whipworm",
    "ringworm": "tinea corporis, cruris and pedis (ringworm)",
    "fungal infection": "tinea corporis, cruris and pedis (ringworm)",
    "skin allergy": "urticaria and allergic itching", "itching": "pruritus",
    "cold and cough": "common cold symptoms", "common cold": "common cold symptoms",
    "running nose": "allergic rhinitis", "blocked nose": "allergic rhinitis",
    "sneezing": "allergic rhinitis", "dust allergy": "allergic rhinitis",
    "throat infection": "throat infection (streptococcal pharyngitis)",
    "sore throat": "pharyngitis and tonsillitis", "tonsils": "pharyngitis and tonsillitis",
    "urine infection": "urinary tract infection", "burning urination": "urinary tract infection",
    "uti": "urinary tract infection", "water infection": "urinary tract infection",
    "chest infection": "pneumonia (community-acquired)",
    "breathing problem": "asthma", "wheezing": "asthma", "asthma attack": "acute asthma attack",
    "tb": "pulmonary tuberculosis", "tuberculosis": "pulmonary tuberculosis",
    "thyroid problem": "hypothyroidism", "thyroid": "hypothyroidism",
    "cholesterol": "hypercholesterolaemia", "high cholesterol": "hypercholesterolaemia",
    "heart attack": "after myocardial infarction", "stroke": "ischaemic stroke and tia",
    "blood thinner": "deep vein thrombosis and pulmonary embolism",
    "depression": "major depressive disorder", "tension": "generalised anxiety disorder",
    "anxiety": "generalised anxiety disorder", "sleep problem": "insomnia",
    "cannot sleep": "insomnia", "fits": "focal epilepsy", "epilepsy": "focal epilepsy",
    "migraine": "migraine prophylaxis", "nerve pain": "peripheral neuropathic pain",
    "gout": "chronic gout and prevention of gout flares",
    "uric acid": "chronic gout and prevention of gout flares",
    "malaria": "uncomplicated plasmodium falciparum malaria",
    "typhoid": "typhoid fever", "dengue": "fever",
    "anaemia": "iron deficiency anaemia", "anemia": "iron deficiency anaemia",
    "weakness": "iron deficiency anaemia", "vitamin d deficiency": "vitamin d deficiency and insufficiency",
    "calcium deficiency": "osteoporosis prevention and treatment (with calcium)",
    "prostate": "benign prostatic hyperplasia with lower urinary tract symptoms",
    "hair fall": "androgenetic alopecia (male pattern hair loss)",
    "hair loss": "androgenetic alopecia (male pattern hair loss)",
    "erectile problem": "erectile dysfunction", "ed problem": "erectile dysfunction",
    "scabies": "scabies", "lice": "head lice", "heavy periods": "heavy menstrual bleeding (menorrhagia)",
    "heavy bleeding": "heavy menstrual bleeding (menorrhagia)",
    "vomiting": "nausea and vomiting", "nausea": "nausea and vomiting",
    "dehydration": "dehydration from vomiting", "arthritis": "rheumatoid arthritis",
    "eczema": "eczema and atopic dermatitis", "psoriasis": "psoriasis",
    "mouth ulcer": "oral candidiasis", "white patch in mouth": "oral and oesophageal candidiasis",
    "vaginal infection": "vaginal candidiasis (thrush)", "white discharge": "vaginal candidiasis (thrush)",
}

# Very light suffix stripper. A real stemmer is overkill and risks collapsing
# distinct drug names together.
_SUFFIX = ("ations", "ation", "ingly", "ings", "ing", "edly", "ies", "ied", "es", "ed", "s")


def strip_accents(s):
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c))


def normalise(s):
    """Lower-case, de-accent, collapse whitespace, expand Hinglish and British spellings."""
    s = strip_accents(str(s or "")).lower()
    s = s.replace("’", "'").replace("&", " and ")
    s = re.sub(r"[^a-z0-9%./+\- ]+", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    words = s.split()
    out = []
    for w in words:
        out.append(HINGLISH.get(w, w))
    s = " ".join(out)
    # Lay phrases -> dataset wording, matched on whole words only. Plain
    # substring replacement is a trap here: "tension" -> "generalised anxiety
    # disorder" would otherwise fire inside "hypertension". Longest phrases are
    # tried first so "high blood pressure" wins over "blood pressure".
    s = _SYNONYM_RE.sub(lambda m: CONDITION_SYNONYMS[m.group(0)], s)
    # British / US and common variant spellings, so one spelling finds the other.
    for a, b in (("diarrhoea", "diarrhea"), ("oedema", "edema"), ("anaemia", "anemia"),
                 ("haemo", "hemo"), ("paediatric", "pediatric"), ("foetal", "fetal"),
                 ("oesophag", "esophag"), ("leucocyte", "leukocyte")):
        s = s.replace(a, b)
    return s


def stem(w):
    if len(w) <= 4:
        return w
    for suf in _SUFFIX:
        if w.endswith(suf) and len(w) - len(suf) >= 3:
            return w[: -len(suf)]
    return w


def tokens(s, keep_stop=False):
    """Normalised, stemmed content tokens."""
    out = []
    for w in _WORD.findall(normalise(s)):
        if not keep_stop and (w in STOP or len(w) < 2):
            continue
        out.append(stem(w))
    return out


def char_ngrams(s, n=3):
    """Character n-grams, which make retrieval robust to typos and partial drug names."""
    s = " " + re.sub(r"\s+", " ", normalise(s)) + " "
    return [s[i:i + n] for i in range(max(0, len(s) - n + 1))]


def similar(a, b):
    return SequenceMatcher(None, normalise(a), normalise(b)).ratio()


def best_fuzzy(word, vocabulary, cutoff=0.82):
    """Closest vocabulary entry to a possibly misspelled word, or None."""
    word = normalise(word)
    best, score = None, cutoff
    for v in vocabulary:
        r = SequenceMatcher(None, word, v).ratio()
        if r > score:
            best, score = v, r
    return best


_SYNONYM_ORDER = sorted(CONDITION_SYNONYMS, key=len, reverse=True)
_SYNONYM_RE = re.compile(
    r"(?<![a-z])(" + "|".join(re.escape(k) for k in _SYNONYM_ORDER) + r")(?![a-z])")
