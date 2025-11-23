# utils/loader.py
import json
import os

KB_DIR = os.path.join(os.path.dirname(__file__), "..", "knowledge_base")

def load_json(filename):
    path = os.path.join(KB_DIR, filename)
    if not os.path.exists(path):
        return {}
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def load_knowledge():
    return {
        "disaster_safety": load_json("safety_kn.json"),
        "finance_help": load_json("finance_kn.json"),
        "education_help": load_json("education_kn.json"),

        "disaster_safety_en": load_json("safety_en.json"),
        "finance_help_en": load_json("finance_en.json"),
        "education_help_en": load_json("education_en.json"),
    }
