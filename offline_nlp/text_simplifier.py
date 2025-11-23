# offline_nlp/text_simplifier.py

def rewrite_to_steps(sentence, literacy="basic"):
    """
    Breaks a long sentence into short, easy-to-read steps.
    Used mainly for low-literacy users and form simplification.
    """

    sentence = sentence.strip()
    if not sentence:
        return []

    # Basic literacy → short, simple fragments
    if literacy == "basic":
        # Break on commas or semicolons
        if "," in sentence or ";" in sentence:
            parts = sentence.replace(";", ",").split(",")
            clean_parts = [p.strip() for p in parts if p.strip()]
            shortened = [
                p if len(p) <= 140 else p[:137] + "..."
                for p in clean_parts
            ]
            return shortened

        # If no commas, break large sentences into ~12 words each
        words = sentence.split()
        if len(words) <= 12:
            return [sentence]

        # break into chunks of 12 words
        chunks = []
        for i in range(0, len(words), 12):
            chunk_words = words[i:i+12]
            chunk = " ".join(chunk_words)
            if len(chunk_words) == 12:
                chunk += "..."
            chunks.append(chunk)

        return chunks

    # Intermediate or advanced → keep the original sentence as one step
    else:
        return [sentence]
