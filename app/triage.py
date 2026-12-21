"""Educational multilingual triage prototype. Not for clinical use."""
from __future__ import annotations
import re
from typing import Any

# Demo terminology mappings. Validate codes and licensing against the SNOMED CT
# release available to your institution before any real-world use.
TERMS = {
    "chest_pain": {"label": "Chest pain", "snomed_demo_id": "29857009", "terms": {
        "en": ["chest pain", "pain in my chest", "chest hurts"],
        "ru": ["боль в груди", "болит грудь", "грудная боль"],
        "hy": ["կրծքավանդակի ցավ", "կրծքիս ցավ", "կրծքավանդակում ցավ", "կրծքավանդակում ուժեղ ցավ"]}},
    "difficulty_breathing": {"label": "Difficulty breathing", "snomed_demo_id": "267036007", "terms": {
        "en": ["difficulty breathing", "shortness of breath", "can't breathe", "cannot breathe"],
        "ru": ["трудно дышать", "затрудненное дыхание","затруднённое дыхание","не хватает воздуха", "одышка"],
        "hy": [
    "դժվարությամբ եմ շնչում",
    "դժվար է շնչել",
    "դժվարանում եմ շնչել",
    "դժվարանում եմ շնչելու",
    "շնչելս դժվար է",
    "շունչս չի հերիքում",
    "օդ չի հերիքում",
    "շնչահեղձ"
]}},
    "stroke_signs": {"label": "Possible stroke signs", "snomed_demo_id": "230706003", "terms": {
        "en": ["face drooping", "one-sided weakness", "slurred speech", "sudden weakness"],
        "ru": ["перекосило лицо", "слабость одной стороны", "нарушение речи", "внезапная слабость"],
        "hy": ["դեմքի ծռվածություն", "միակողմանի թուլություն", "խոսքի խանգարում"]}},
    "headache": {"label": "Headache", "snomed_demo_id": "25064002", "terms": {
        "en": ["headache", "head hurts"], "ru": ["головная боль", "болит голова"],
        "hy": ["գլխացավ", "գլուխս ցավում է"]}},
    "fever": {"label": "Fever", "snomed_demo_id": "386661006", "terms": {
        "en": ["fever", "high temperature", "temperature"], "ru": ["температура", "жар", "высокая температура"],
        "hy": ["ջերմություն", "բարձր ջերմություն"]}},
    "sore_throat": {"label": "Sore throat", "snomed_demo_id": "162397003", "terms": {
        "en": ["sore throat", "throat hurts"], "ru": ["боль в горле", "болит горло"],
        "hy": ["կոկորդի ցավ", "կոկորդս ցավում է"]}},
}

LANGUAGE_MARKERS = {
    "hy": re.compile(r"[Ա-Ֆա-ֆև]"),
    "ru": re.compile(r"[А-Яа-яЁё]"),
}
NEGATIONS = {
    "en": ["no ", "not ", "without ", "don't have", "do not have", "never "],
    "ru": ["нет ", "не ", "без ", "отсутствует"],
    "hy": ["չունեմ", "չկա", "ոչ ", "առանց"]
}


def detect_language(text: str) -> str:
    if LANGUAGE_MARKERS["hy"].search(text): return "hy"
    if LANGUAGE_MARKERS["ru"].search(text): return "ru"
    return "en"


def _is_negated(text: str, phrase: str, lang: str) -> bool:
    start = text.find(phrase)

    if start < 0:
        return False

    end = start + len(phrase)

    before = text[max(0, start - 40):start]
    after = text[end:min(len(text), end + 30)]

    if lang == "en":
        return any(n in before for n in NEGATIONS["en"])

    if lang == "ru":
        # Negation applies only if it is close to the symptom
        # and there is no contrast word between them.
        contrast_words = ["но", "однако", "зато"]
        if any(word in before for word in contrast_words):
            return False

        return any(n in before for n in NEGATIONS["ru"])

    if lang == "hy":
    # Armenian contrast words: "but", "however"
        contrast_words = ["բայց", "սակայն"]

    # A contrast word separates two symptom clauses.
        has_contrast = any(word in before for word in contrast_words)

    # Negation before the symptom.
        before_negation = (
            not has_contrast
            and any(n in before for n in NEGATIONS["hy"])
        )

    # Negation immediately after the symptom.
        after_negation = any(
            n in after for n in ["չունեմ", "չկա"]
        )

        return before_negation or after_negation

    return False


def analyze(text: str, age: int | None = None) -> dict[str, Any]:
    clean = re.sub(r"\s+", " ", text.strip().lower())
    if not clean:
        return {"error": "Please enter a symptom description."}
    lang = detect_language(clean)
    found = []
    for key, item in TERMS.items():
        matched = None
        for phrase in item["terms"][lang]:
            if phrase in clean and not _is_negated(clean, phrase, lang):
                matched = phrase
                break
        if matched:
            found.append({"key": key, "name": item["label"], "matched_text": matched,
                          "snomed_ct_demo_id": item["snomed_demo_id"]})

    keys = {x["key"] for x in found}
    emergency = bool(keys & {"chest_pain", "difficulty_breathing", "stroke_signs"})
    if emergency:
        priority, label, booking, alert = "P1", "Emergency assessment", False, True
        message = "Potential emergency warning sign detected. Seek emergency medical help now; do not wait for routine booking."
    elif "fever" in keys and ("headache" in keys or (age is not None and age < 3)):
        priority, label, booking, alert = "P2", "Urgent clinical review", False, True
        message = "Prompt clinical assessment is recommended. If symptoms are severe or worsening, seek emergency help."
    elif found:
        priority, label, booking, alert = "P3", "Routine clinical review", True, False
        message = "No emergency trigger was recognized by this demo. Arrange an appropriate clinical consultation if needed."
    else:
        priority, label, booking, alert = "UNASSESSED", "Needs human review", False, True
        message = "The prototype could not confidently identify symptoms. Please contact a healthcare professional; do not interpret this as low risk."

    return {"detected_language": lang, "recognized_symptoms": found,
            "priority": priority, "priority_label": label,
            "booking_allowed": booking, "staff_alert": alert,
            "staff_alert_status": "QUEUED_DEMO" if alert else "NOT_REQUIRED",
            "message": message,
            "disclaimer": "Educational prototype only. Not a medical device, diagnosis, or validated triage protocol.",
            "age_used": age}
