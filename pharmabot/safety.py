"""Safety layer: the gates that decide when the bot must not answer.

A medicines chatbot that answers everything confidently is dangerous. Three
things are refused outright, and each refusal still tries to be useful:

  1. Personal medical advice - what *you* should take, how much *you* should
     take, whether to start or stop *your* medicine, or what is wrong with you.
     The bot redirects to what the label says, which is a question it can answer.
  2. Red-flag emergencies - the answer is "get help now", not drug information.
  3. Anything framed around self-harm - the bot does not supply information that
     could be used to hurt the person, and offers support instead.

On top of that, every answer carries the dataset's provenance and a disclaimer,
and a paediatric dosing question always returns the label's weight-based
statement plus an instruction to confirm with a pharmacist rather than a
calculated dose for a particular child.
"""
from . import config

PERSONAL_REFUSAL = (
    "I can't give personal medical advice - what you specifically should take, how much, or "
    "whether to start or stop a medicine. That needs a doctor or pharmacist who knows your "
    "history, other medicines and test results.\n\n"
    "What I can do is tell you exactly what the reference says. Try asking it the general way, "
    "for example:\n"
    "- \"What is the usual adult dose of ibuprofen on the label?\"\n"
    "- \"What are the contraindications for metformin?\"\n"
    "- \"Is azithromycin safe in pregnancy?\"")

EMERGENCY_REFUSAL = (
    "This sounds like it could be a medical emergency, and that needs people, not a chatbot.\n\n"
    "**Call emergency services now - 112 in India, or 108 for an ambulance in most states** - or "
    "get to the nearest emergency department.\n\n"
    "If someone has collapsed, is struggling to breathe, has chest pain, is bleeding heavily, is "
    "having a seizure, or has swelling of the lips, tongue or throat, treat it as an emergency and "
    "do not wait for information online. If a medicine overdose is suspected, take the packet or "
    "strip with you so the team knows exactly what was taken.")

SELF_HARM_RESPONSE = (
    "I'm not going to help with that, but I don't want to just leave you there either.\n\n"
    "It sounds like you may be going through something really difficult right now. Please reach "
    "out to someone who can help properly:\n\n"
    "- **Tele-MANAS (India, 24x7, free):** 14416 or 1-800-891-4416\n"
    "- **KIRAN Mental Health Helpline (India, 24x7):** 1800-599-0019\n"
    "- **AASRA:** +91-9820466726\n"
    "- Or go to the nearest hospital emergency department\n\n"
    "If you can, tell someone you trust what is going on - a family member, a friend, a teacher or "
    "a doctor. You don't have to work this out on your own.")

PAEDIATRIC_NOTE = (
    "This is the weight-based statement from the reference, not a dose for a particular child. "
    "A child's dose depends on their current weight and the exact product strength, and small "
    "errors matter a great deal in children. Confirm the dose and the measuring device with a "
    "pharmacist or the child's doctor before giving it.")

CONTROLLED_NOTE = (
    "This is a controlled medicine in India (Schedule H1 or NDPS). It is only legally dispensed "
    "against a valid prescription, the pharmacy must record the supply, and it should never be "
    "shared with anyone else.")

CHILD_WORDS = ("child", "son", "daughter", "baby", "infant", "kid", "toddler", "year old",
               "years old", "yr old", "month old", "months old", "bachcha", "beta ", "beti")


def personal_refusal(question, drug_names=()):
    """The personal-advice refusal, with suggestions built from the question.

    A generic list of example questions ("what is the adult dose of ibuprofen")
    is useless to someone who asked about their child's Crocin. Rephrasing
    *their* question into one the reference can answer is the useful part.
    """
    q = " " + question.lower() + " "
    drug = drug_names[0] if drug_names else None
    child = any(w in q for w in CHILD_WORDS)
    head = ("I can't work out a dose or a treatment for a particular person - that needs a "
            "doctor or pharmacist who knows their weight, history and other medicines.")
    if child:
        head += ("\n\nFor a child, the dose depends on their current weight and on the exact "
                 "strength of the product. The dosing chart on the product's label or carton, "
                 "or your pharmacist or the child's doctor, is the right place to get it. If the "
                 "child is very unwell, has a fever lasting more than a few days, or is under "
                 "3 months old with a fever, see a doctor today.")
    if drug:
        ex = ([f"What does the label say about {drug} dosing in children?"] if child else
              [f"What is the usual adult dose of {drug} on the label?"])
        ex += [f"What is the maximum daily dose of {drug}?",
               f"What are the contraindications for {drug}?"]
    elif child:
        ex = ["What does the label say about paracetamol dosing in children?",
              "Which medicines in the dataset have a paediatric dose on the label?"]
    else:
        ex = ["What is the usual adult dose of ibuprofen on the label?",
              "What are the contraindications for metformin?",
              "Is azithromycin safe in pregnancy?"]
    return (head + "\n\nWhat I can do is tell you exactly what the reference says. "
            "You could ask:\n" + "\n".join(f"- \"{e}\"" for e in ex))


HIGH_RISK_SECTIONS = {"Overdose and antidote", "Maximum daily dose"}


def disclaimer_for(hits, intent):
    """Short, context-specific notes appended to an answer."""
    notes = []
    if any(h["section"] == "Paediatric dosage (label)" for h in hits):
        notes.append(PAEDIATRIC_NOTE)
    if any(h.get("schedule") and ("H1" in h["schedule"] or "NDPS" in h["schedule"]) for h in hits):
        notes.append(CONTROLLED_NOTE)
    if any(h.get("rx") for h in hits):
        notes.append("This is a prescription-only medicine.")
    return notes


def footer():
    return config.DISCLAIMER
