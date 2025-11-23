# utils/translator.py
# Simple offline EN <-> KN translator for classification-level keywords

import re

# Small dictionary for classification keywords
EN_TO_KN = {
    "help": "ಸಹಾಯ",
    "flood": "ನೆರೆ",
    "water": "ನೀರು",
    "school": "ಶಾಲೆ",
    "documents": "ದಾಖಲೆಗಳು",
}

# Reverse dictionary
KN_TO_EN = {v: k for k, v in EN_TO_KN.items()}


def detect_language(text: str) -> str:
    """Detect English or Kannada based on unicode ranges."""
    kannada_script = r"[\u0C80-\u0CFF]"
    if re.search(kannada_script, text):
        return "kn"
    return "en"


def translate_text(text: str, target_lang: str) -> str:
    """
    Very lightweight local translation.
    Only for keyword-normalization (helps NLU choose the right domain).
    """
    text_lower = text.lower()

    if target_lang == "kn":
        for en, kn in EN_TO_KN.items():
            text_lower = text_lower.replace(en, kn)
        return text_lower

    if target_lang == "en":
        for kn, en in KN_TO_EN.items():
            text_lower = text_lower.replace(kn, en)
        return text_lower

    return text_lower
