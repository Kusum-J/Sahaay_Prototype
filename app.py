#!/usr/bin/env python3
"""
SAHAAY - Offline AI Assistant for Rural Communities
Entry point for the application
"""

from main_menu import show_menu

def main():
    """Main entry point for SAHAAY application"""
    print("\n" + "="*50)
    print("🌟 SAHAAY – Offline AI Assistant")
    print("   सहाय - Your Digital Companion")
    print("="*50)
    print("\nWelcome! SAHAAY helps you with:")
    print("  📚 Education & Scholarships")
    print("  💰 Banking & Finance")
    print("  🚨 Disaster Safety")
    print("  📄 Form Simplification")
    print("\nSupports: English & ಕನ್ನಡ (Kannada)")
    print("="*50 + "\n")
    
    try:
        show_menu()
    except KeyboardInterrupt:
        print("\n\n👋 Thank you for using SAHAAY. Goodbye!")
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")
        print("Please restart the application.")

if __name__ == "__main__":
    main()