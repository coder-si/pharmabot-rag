"""Section-intent classifier: which of the 23 sections is a question asking for?

The keyword cues in router.py catch "side effects of X" or "dose of X", but not
"why do people on amlodipine get swollen ankles" or "where should insulin be
kept". The failure analysis showed those paraphrases were the main remaining
error, so this module adds a nearest-prototype classifier:

  * every section has a handful of natural phrasings ("where should it be kept",
    "how does it act in the body"), written as generic templates with no
    medicine name in them;
  * the question, with the medicine's name removed, is compared to every
    prototype by character n-gram tf-idf cosine (robust to typos and word
    forms: "kept" ~ "keep", "swallows" ~ "swallow");
  * a section is proposed when its best prototype clears MIN_SIM, and the
    runner-up is proposed too when it is close behind.

Prototypes are deliberately not copies of the evaluation questions; a separate
held-out set (eval/test_set_heldout.json) written after this module measures
whether it generalises rather than memorises.
"""
from functools import lru_cache

MIN_SIM = 0.30
RUNNER_UP_GAP = 0.04

PROTOTYPES = {
    "Uses (indications)": [
        "what is it used for", "why is it prescribed", "what conditions does it treat",
        "what is it given for", "what illnesses is it for", "what is it good for",
        "indications", "kis kaam aati hai", "what does it treat"],
    "Mechanism of action": [
        "how does it work", "how does it act in the body", "mode of action",
        "what does it do in the body", "how does it lower", "how does it reduce",
        "how does it block", "mechanism"],
    "Drug class": [
        "what kind of medicine is it", "what type of drug is it", "which group does it belong to",
        "what class of drug", "is it an antibiotic", "is it a steroid"],
    "Common side effects": [
        "side effects", "what problems can it cause", "why do people get",
        "unwanted effects", "does it cause swelling", "does it cause weight gain",
        "does it make you sleepy", "does it cause cough", "adverse effects"],
    "Serious side effects": [
        "dangerous side effects", "can it damage", "can it harm", "serious reactions",
        "life threatening effects", "can it affect mood", "can it cause bleeding",
        "can it hurt the liver"],
    "Overdose and antidote": [
        "what happens if someone takes too much", "took too many tablets", "overdose",
        "poisoning", "accidentally took extra", "antidote", "swallowed a whole strip"],
    "Storage": [
        "how should it be stored", "where should it be kept", "keep in the fridge",
        "what temperature", "can it be left out", "how long does it last once opened"],
    "Contraindications": [
        "who should not take it", "who must avoid it", "when should it never be used",
        "should not be given to", "who cannot use it", "contraindications"],
    "Patient counselling": [
        "what should a patient be told", "counselling points", "advice for a patient starting it",
        "how to take it properly", "what to tell someone starting", "patient education"],
    "Maximum daily dose": [
        "maximum dose", "highest amount per day", "upper limit", "most allowed in a day",
        "maximum per day", "never exceed"],
    "Monitoring": [
        "what tests are needed", "blood tests while taking it", "what should be monitored",
        "check levels", "lab tests", "follow up tests"],
    "Food and alcohol interactions": [
        "can you drink alcohol with it", "with food or without", "drink beer or wine with it",
        "grapefruit", "take with milk", "alcohol"],
    "Pregnancy": [
        "is it safe in pregnancy", "can a pregnant woman take it", "during pregnancy",
        "pregnant", "expecting a baby"],
    "Breastfeeding": [
        "is it safe while breastfeeding", "can a nursing mother use it", "passes into breast milk",
        "lactating mother", "feeding a baby"],
    "Kidney / liver adjustment": [
        "dose in kidney disease", "lower dose when kidneys are weak", "liver disease dose",
        "renal impairment", "dialysis patients", "hepatic impairment"],
    "Approximate price (India)": [
        "how much does it cost", "price in india", "cost of a strip", "is it expensive",
        "rate of the tablet"],
    "Dosage forms and strengths": [
        "what strengths does it come in", "available forms", "tablet or syrup",
        "what mg is available", "injection or tablet", "formulations"],
    "Warnings and precautions": [
        "precautions", "warnings", "is it dangerous to stop suddenly", "what to be careful about",
        "can i stop it suddenly", "risks to be aware of"],
    "Drug interactions": [
        "what does it interact with", "medicines to avoid with it", "drug interactions",
        "can it be combined with other drugs"],
    "Adult dosage (label)": [
        "usual adult dose", "how much is the usual dose", "dosage for adults", "how often is it taken",
        "dose on the label"],
    "Paediatric dosage (label)": [
        "dose for children", "paediatric dose", "can kids take it", "dose for a child by weight"],
    "Boxed warning": ["boxed warning", "black box warning", "biggest warning on the label"],
}


@lru_cache(maxsize=1)
def _model():
    from sklearn.feature_extraction.text import TfidfVectorizer
    labels, texts = [], []
    for sec, protos in PROTOTYPES.items():
        for p in protos:
            labels.append(sec)
            texts.append(p)
    vec = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), sublinear_tf=True)
    mat = vec.fit_transform(texts)
    return vec, mat, labels


def classify(question, drug_names=()):
    """Return up to two (section, similarity) pairs, best first."""
    try:
        vec, mat, labels = _model()
    except Exception:
        return []
    q = question.lower()
    for n in drug_names:
        for part in n.lower().replace("(", " ").replace(")", " ").split("~"):
            q = q.replace(part.strip(), " ")
    sims = (mat @ vec.transform([q]).T).toarray().ravel()
    best = {}
    for lab, sim in zip(labels, sims):
        best[lab] = max(best.get(lab, 0.0), float(sim))
    ranked = sorted(best.items(), key=lambda kv: -kv[1])
    out = [ranked[0]] if ranked and ranked[0][1] >= MIN_SIM else []
    if out and len(ranked) > 1 and ranked[1][1] >= max(MIN_SIM, ranked[0][1] - RUNNER_UP_GAP):
        out.append(ranked[1])
    return [(s, round(v, 3)) for s, v in out]
