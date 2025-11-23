#!/usr/bin/env python3
"""
SAHAAY Setup Verification Script
Checks if all dependencies and modules are properly installed
"""

import sys
import os

def check_python_version():
    """Verify Python version"""
    print("\n🔍 Checking Python version...")
    version = sys.version_info
    print(f"   Python {version.major}.{version.minor}.{version.micro}")
    
    if version.major == 3 and version.minor >= 8:
        print("   ✅ Python version OK")
        return True
    else:
        print("   ❌ Python 3.8+ required")
        return False

def check_dependencies():
    """Check if all required packages are installed"""
    print("\n🔍 Checking dependencies...")
    
    required = [
        "sounddevice",
        "soundfile", 
        "numpy",
        "onnxruntime",
        "pyttsx3"
    ]
    
    missing = []
    
    for package in required:
        try:
            __import__(package)
            print(f"   ✅ {package}")
        except ImportError:
            print(f"   ❌ {package} - NOT FOUND")
            missing.append(package)
    
    if missing:
        print(f"\n⚠️  Missing packages: {', '.join(missing)}")
        print("   Run: pip install -r requirements.txt")
        return False
    
    print("\n✅ All dependencies installed")
    return True

def check_project_structure():
    """Verify project folder structure"""
    print("\n🔍 Checking project structure...")
    
    required_dirs = [
        "knowledge_base",
        "offline_nlp",
        "offline_models",
        "utils"
    ]
    
    required_files = [
        "app.py",
        "main_menu.py",
        "requirements.txt",
        "utils/loader.py",
        "utils/translator.py",
        "utils/audio_out.py",
        "utils/nlp_utils.py",
        "offline_nlp/intent_detector.py",
        "offline_nlp/literacy_adapter.py"
    ]
    
    all_ok = True
    
    for dir_name in required_dirs:
        if os.path.isdir(dir_name):
            print(f"   ✅ {dir_name}/")
        else:
            print(f"   ❌ {dir_name}/ - NOT FOUND")
            all_ok = False
    
    for file_name in required_files:
        if os.path.isfile(file_name):
            print(f"   ✅ {file_name}")
        else:
            print(f"   ❌ {file_name} - NOT FOUND")
            all_ok = False
    
    return all_ok

def check_knowledge_base():
    """Verify knowledge base files"""
    print("\n🔍 Checking knowledge base...")
    
    kb_files = [
        "knowledge_base/safety_en.json",
        "knowledge_base/safety_kn.json",
        "knowledge_base/finance_en.json",
        "knowledge_base/finance_kn.json",
        "knowledge_base/education_en.json",
        "knowledge_base/education_kn.json"
    ]
    
    all_ok = True
    for kb_file in kb_files:
        if os.path.isfile(kb_file):
            print(f"   ✅ {os.path.basename(kb_file)}")
        else:
            print(f"   ❌ {os.path.basename(kb_file)} - NOT FOUND")
            all_ok = False
    
    return all_ok

def test_imports():
    """Test if all modules can be imported"""
    print("\n🔍 Testing module imports...")
    
    modules = [
        ("main_menu", "show_menu"),
        ("utils.loader", "load_knowledge"),
        ("utils.translator", "detect_language"),
        ("utils.nlp_utils", "process_query"),
        ("offline_nlp.intent_detector", "detect_intent"),
        ("offline_nlp.literacy_adapter", "adapt_steps")
    ]
    
    all_ok = True
    
    for module_name, function_name in modules:
        try:
            module = __import__(module_name, fromlist=[function_name])
            getattr(module, function_name)
            print(f"   ✅ {module_name}.{function_name}")
        except ImportError as e:
            print(f"   ❌ {module_name} - {e}")
            all_ok = False
        except AttributeError as e:
            print(f"   ❌ {module_name}.{function_name} - {e}")
            all_ok = False
    
    return all_ok

def main():
    """Run all verification checks"""
    print("="*60)
    print("🌟 SAHAAY Setup Verification")
    print("="*60)
    
    checks = [
        ("Python Version", check_python_version),
        ("Dependencies", check_dependencies),
        ("Project Structure", check_project_structure),
        ("Knowledge Base", check_knowledge_base),
        ("Module Imports", test_imports)
    ]
    
    results = []
    
    for check_name, check_func in checks:
        try:
            result = check_func()
            results.append((check_name, result))
        except Exception as e:
            print(f"\n❌ Error in {check_name}: {e}")
            results.append((check_name, False))
    
    # Summary
    print("\n" + "="*60)
    print("📊 VERIFICATION SUMMARY")
    print("="*60)
    
    for check_name, passed in results:
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{status} - {check_name}")
    
    all_passed = all(result for _, result in results)
    
    print("="*60)
    
    if all_passed:
        print("\n🎉 All checks passed! You're ready to run SAHAAY.")
        print("   Run: python app.py")
    else:
        print("\n⚠️  Some checks failed. Please fix the issues above.")
        print("   Need help? Check the documentation or error messages.")
    
    print()

if __name__ == "__main__":
    main()