# offline_nlp/form_simplifier.py

import re
from .text_simplifier import rewrite_to_steps
from utils.translator import translate_text

def simplify_form_text(text, target_lang="kn", literacy="basic"):
    """
    Takes a pasted form paragraph and simplifies it into steps.
    Also translates to Kannada if needed.
    """

    # Normalize newlines → one block
    text = text.replace("\n", " ").strip()

    # Split into sentences using '.', '?', '!', or Kannada danda '।'
    sentences = re.split(r'(?<=[\.\?\!।])', text)

    steps = []
    for s in sentences:
        s = s.strip()
        if not s:
            continue

        # Convert each sentence into smaller readable steps
        small_steps = rewrite_to_steps(s, literacy)
        steps.extend(small_steps)

    # Translate to Kannada if requested
    if target_lang == "kn":
        translated = []
        for s in steps:
            out = translate_text(s, src="en", dest="kn")
            translated.append(out)
        return translated[:12]   # limit to avoid flooding the user

    # English output → no translation needed
    return steps[:12]
