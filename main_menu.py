# main_menu.py

from utils.speech_to_text import transcribe_audio
from offline_nlp.intent_detector import detect_intent
from offline_nlp.form_simplifier import simplify_form_text
from utils.translator import translate_text
from utils.audio_out import speak_text  # ⭐ FIXED - was text_to_speech
from offline_nlp.literacy_adapter import adapt_steps
from utils.loader import load_knowledge

# Load all knowledge base domains at import time
KB = load_knowledge()


def show_menu():
    """Display main menu and handle user choices"""
    while True:
        print("\n" + "="*50)
        print("📋 MAIN MENU")
        print("="*50)
        print("1) 💬 Everyday Guidance (voice/text)")
        print("2) 📄 Form Explainer (paste text)")
        print("3) 🚪 Exit")
        print("="*50)
        
        choice = input("\n👉 Enter your choice (1-3): ").strip()

        if choice == "1":
            guidance_mode()
        elif choice == "2":
            form_mode()
        elif choice == "3":
            print("\n👋 Thank you for using SAHAAY. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please enter 1, 2, or 3.")


def guidance_mode():
    """Handle everyday guidance queries with voice/text input"""
    print("\n" + "─"*50)
    print("💬 EVERYDAY GUIDANCE MODE")
    print("─"*50)
    
    # Get language preference
    print("\nSelect language:")
    print("1) English")
    print("2) ಕನ್ನಡ (Kannada)")
    lang_choice = input("Enter choice (1/2): ").strip()
    lang = "kn" if lang_choice == "2" else "en"
    
    # Get literacy level
    print("\nSelect your comfort level:")
    print("1) Basic (simple steps)")
    print("2) Intermediate (moderate detail)")
    print("3) Advanced (detailed information)")
    literacy_choice = input("Enter choice (1-3): ").strip()
    
    literacy_map = {"1": "basic", "2": "intermediate", "3": "advanced"}
    literacy = literacy_map.get(literacy_choice, "basic")
    
    # Get input method
    use_voice = input("\nUse voice input? (y/n): ").strip().lower() == "y"

    # Get user query
    if use_voice:
        try:
            print("\n🎤 Listening... Please speak now!")
            text = transcribe_audio()
            print(f"📝 You said: {text}")
        except Exception as e:
            print(f"❌ Voice input failed: {e}")
            print("Falling back to text input...")
            text = input("Type your question: ")
    else:
        text = input("\n💭 Type your question: ")

    if not text.strip():
        print("❌ No input provided.")
        return

    # Process the query
    intent = detect_intent(text, lang=lang)
    print(f"\n🎯 Detected topic: {intent}")

    # Choose correct KB section based on language
    key = intent if lang == "kn" else intent + "_en"
    domain_kb = KB.get(key, {})

    # Steps depend on literacy level
    steps = domain_kb.get(f"steps_{literacy}") or domain_kb.get("steps_basic")
    
    if not steps:
        no_info = "ಮಾಹಿತಿ ಲಭ್ಯವಿಲ್ಲ." if lang == "kn" else "Information not available."
        print(f"❌ {no_info}")
        return

    output_steps = adapt_steps(steps, literacy)

    # Display results
    print("\n" + "="*50)
    print("📋 INSTRUCTIONS" if lang == "en" else "📋 ಸೂಚನೆಗಳು")
    print("="*50)
    for i, s in enumerate(output_steps, 1):
        print(f"{i}. {s}")
    print("="*50)

    # Offer audio output
    speak_flag = input("\n🔊 Would you like to hear the steps? (y/n): ").strip().lower() == "y"
    if speak_flag:
        print("🔊 Playing audio...")
        for s in output_steps:
            speak_text(s, lang=lang)
        print("✅ Audio playback complete.")


def form_mode():
    """Handle form text simplification"""
    print("\n" + "─"*50)
    print("📄 FORM EXPLAINER MODE")
    print("─"*50)
    
    # Get language preference
    print("\nSelect output language:")
    print("1) English")
    print("2) ಕನ್ನಡ (Kannada)")
    lang_choice = input("Enter choice (1/2): ").strip()
    lang = "kn" if lang_choice == "2" else "en"
    
    # Get literacy level
    print("\nSelect simplification level:")
    print("1) Basic (very simple)")
    print("2) Intermediate (moderate)")
    print("3) Advanced (detailed)")
    literacy_choice = input("Enter choice (1-3): ").strip()
    
    literacy_map = {"1": "basic", "2": "intermediate", "3": "advanced"}
    literacy = literacy_map.get(literacy_choice, "basic")

    # Get form text
    print("\n📝 Paste the form text below.")
    print("(Press Enter twice when done)")
    print("─"*50)
    
    lines = []
    empty_count = 0
    
    while empty_count < 2:
        try:
            line = input()
            if line.strip() == "":
                empty_count += 1
            else:
                empty_count = 0
                lines.append(line)
        except EOFError:
            break

    text = "\n".join(lines).strip()
    
    if not text:
        print("❌ No text provided.")
        return

    # Simplify the form text
    print("\n⏳ Processing form text...")
    try:
        simplified = simplify_form_text(text, target_lang=lang, literacy=literacy)
    except Exception as e:
        print(f"❌ Error processing form: {e}")
        return

    # Display results
    print("\n" + "="*50)
    print("✅ SIMPLIFIED STEPS" if lang == "en" else "✅ ಸರಳೀಕೃತ ಹಂತಗಳು")
    print("="*50)
    for i, s in enumerate(simplified, 1):
        print(f"{i}. {s}")
    print("="*50)

    # Offer audio output
    speak_flag = input("\n🔊 Would you like to hear the steps? (y/n): ").strip().lower() == "y"
    if speak_flag:
        print("🔊 Playing audio...")
        for s in simplified:
            speak_text(s, lang=lang)
        print("✅ Audio playback complete.")


# ⭐ THIS FUNCTION IS REQUIRED FOR app.py TO WORK
def main_menu():
    """Wrapper function that calls show_menu() - required for app.py import"""
    show_menu()


# Allow running this file directly
if __name__ == "__main__":
    main_menu()