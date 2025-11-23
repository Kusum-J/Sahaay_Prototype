# offline_nlp/intent_detector.py
# Simple rule-based intent detector supporting English + Kannada keywords.

kannada_keywords = {
    "ಮಳೆ": "disaster_safety",
    "ನೆರೆ": "disaster_safety",
    "ಮಳೆ ಬಂದಾಗ": "disaster_safety",

    "ಬ್ಯಾಂಕ್": "finance_help",
    "ಖಾತೆ": "finance_help",
    "ಋಣ": "finance_help",

    "ಶಿಷ್ಯವೃತ್ತಿ": "education_help",
    "ಶಿಕ್ಷಣ": "education_help",

    "ಫಾರ್ಮ್": "form_help",
    "ಅರ್ಜಿ": "form_help"
}

english_keywords = {
    "flood": "disaster_safety",
    "rain": "disaster_safety",
    "emergency": "disaster_safety",

    "bank": "finance_help",
    "account": "finance_help",
    "loan": "finance_help",

    "scholarship": "education_help",
    "education": "education_help",

    "form": "form_help",
    "application": "form_help"
}

def detect_intent(text, lang="en"):
    if not text:
        return "disaster_safety"   # fallback default

    t = text.lower()

    # Kannada detection
    if lang == "kn":
        for word, intent in kannada_keywords.items():
            if word in t:
                return intent

    # English detection
    else:
        for word, intent in english_keywords.items():
            if word in t:
                return intent

    # fallback heuristics
    if "form" in t or "application" in t or "ಅರ್ಜಿ" in t:
        return "form_help"

    if "bank" in t or "ಖಾತೆ" in t:
        return "finance_help"

    return "disaster_safety"
