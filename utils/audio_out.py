# utils/audio_out.py

import pyttsx3

_engine = None

def get_engine():
    """
    Initialize the TTS engine once and reuse it.
    """
    global _engine
    if _engine is None:
        _engine = pyttsx3.init()
        _engine.setProperty("rate", 140)
    return _engine


def speak_text(text, lang="en"):
    """
    Attempts to speak in English or Kannada.
    Kannada output depends on available system voices.
    If a Kannada voice is not found, falls back to default.
    """

    engine = get_engine()

    try:
        voices = engine.getProperty("voices")

        chosen_voice = None

        # Try to select Kannada voice
        if lang == "kn":
            for v in voices:
                name = (v.name or "").lower()
                lang_code = (v.languages[0].decode("utf-8").lower()
                             if hasattr(v, "languages") and v.languages
                             else "")

                # Match Kannada-related indicators
                if "kannada" in name or "kn" in name or "kan" in lang_code:
                    chosen_voice = v.id
                    break

        # Apply selected Kannada voice if found
        if chosen_voice:
            engine.setProperty("voice", chosen_voice)
        else:
            # Else fallback to English/default voice
            pass

    except Exception:
        pass  # silent fallback

    # Speak the text
    try:
        engine.say(text)
        engine.runAndWait()
    except Exception:
        print(f"[TTS unavailable] {text}")
