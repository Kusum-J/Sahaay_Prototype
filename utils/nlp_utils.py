"""
NLP utility functions for SAHAAY
Handles query processing and response generation
"""

from offline_nlp.intent_detector import detect_intent
from offline_nlp.literacy_adapter import adapt_steps
from utils.loader import load_knowledge
from utils.translator import detect_language, translate_text

# Load knowledge base once at module import
KB = load_knowledge()


def process_query(query_text, lang="en", literacy="basic"):
    """
    Process user query and return appropriate response
    
    Args:
        query_text (str): User's question or query
        lang (str): Language code ('en' or 'kn')
        literacy (str): User's literacy level ('basic', 'intermediate', 'advanced')
    
    Returns:
        str: Formatted response with steps
    """
    
    if not query_text or not query_text.strip():
        return "No query provided." if lang == "en" else "ಪ್ರಶ್ನೆ ಇಲ್ಲ."
    
    # Detect intent from the query
    intent = detect_intent(query_text, lang=lang)
    
    # Choose correct knowledge base section based on language
    kb_key = intent if lang == "kn" else intent + "_en"
    domain_kb = KB.get(kb_key, {})
    
    # Get steps based on literacy level
    steps = domain_kb.get(f"steps_{literacy}")
    
    # Fallback to basic if specific literacy level not found
    if not steps:
        steps = domain_kb.get("steps_basic", [])
    
    # If no steps found, return error message
    if not steps:
        return ("Information not available for this topic." if lang == "en" 
                else "ಈ ವಿಷಯಕ್ಕೆ ಮಾಹಿತಿ ಲಭ್ಯವಿಲ್ಲ.")
    
    # Adapt steps to literacy level
    adapted_steps = adapt_steps(steps, literacy)
    
    # Format the response
    response = format_response(adapted_steps, intent, lang)
    
    return response


def format_response(steps, intent, lang="en"):
    """
    Format the steps into a readable response
    
    Args:
        steps (list): List of instruction steps
        intent (str): Detected intent/topic
        lang (str): Language code
    
    Returns:
        str: Formatted response string
    """
    
    # Get topic title
    topic_titles = {
        "disaster_safety": "🚨 Disaster Safety" if lang == "en" else "🚨 ವಿಪತ್ತು ಸುರಕ್ಷತೆ",
        "finance_help": "💰 Financial Help" if lang == "en" else "💰 ಹಣಕಾಸು ಸಹಾಯ",
        "education_help": "📚 Education Help" if lang == "en" else "📚 ಶಿಕ್ಷಣ ಸಹಾಯ",
        "form_help": "📄 Form Help" if lang == "en" else "📄 ಫಾರ್ಮ್ ಸಹಾಯ"
    }
    
    title = topic_titles.get(intent, "ℹ️ Information" if lang == "en" else "ℹ️ ಮಾಹಿತಿ")
    
    # Build response
    response_lines = [
        f"\n{title}",
        "─" * 50,
        ""
    ]
    
    # Add numbered steps
    for i, step in enumerate(steps, 1):
        response_lines.append(f"{i}. {step}")
    
    response_lines.append("")
    
    return "\n".join(response_lines)


def get_topic_summary(intent, lang="en"):
    """
    Get a brief summary of the topic
    
    Args:
        intent (str): Topic intent
        lang (str): Language code
    
    Returns:
        str: Topic summary
    """
    
    summaries = {
        "disaster_safety": {
            "en": "Emergency procedures and safety measures during disasters",
            "kn": "ವಿಪತ್ತಿನ ಸಮಯದಲ್ಲಿ ತುರ್ತು ಕ್ರಮಗಳು ಮತ್ತು ಸುರಕ್ಷತಾ ಕ್ರಮಗಳು"
        },
        "finance_help": {
            "en": "Banking, loans, and financial services information",
            "kn": "ಬ್ಯಾಂಕಿಂಗ್, ಸಾಲಗಳು ಮತ್ತು ಹಣಕಾಸು ಸೇವೆಗಳ ಮಾಹಿತಿ"
        },
        "education_help": {
            "en": "Scholarship applications and education support",
            "kn": "ಶಿಷ್ಯವೃತ್ತಿ ಅರ್ಜಿಗಳು ಮತ್ತು ಶಿಕ್ಷಣ ಬೆಂಬಲ"
        }
    }
    
    return summaries.get(intent, {}).get(lang, "Information")


def validate_query(query_text, lang="en"):
    """
    Validate if the query is appropriate and processable
    
    Args:
        query_text (str): User's query
        lang (str): Language code
    
    Returns:
        tuple: (is_valid, error_message)
    """
    
    if not query_text or len(query_text.strip()) < 3:
        error = "Query too short. Please ask a complete question." if lang == "en" else "ಪ್ರಶ್ನೆ ತುಂಬಾ ಚಿಕ್ಕದಾಗಿದೆ."
        return False, error
    
    if len(query_text) > 500:
        error = "Query too long. Please keep it under 500 characters." if lang == "en" else "ಪ್ರಶ್ನೆ ತುಂಬಾ ಉದ್ದವಾಗಿದೆ."
        return False, error
    
    return True, None