# language_manager.py
"""
Multi-language support manager
"""

import os
import json

class LanguageManager:
    """Manage application language and translations"""
    
    def __init__(self):
        self.current_language = "en"
        self.translations = {}
        self.load_language(self.current_language)
    
    def load_language(self, language_code):
        """Load translations for a language"""
        try:
            lang_file = os.path.join("languages", f"{language_code}.json")
            if os.path.exists(lang_file):
                with open(lang_file, 'r', encoding='utf-8') as f:
                    self.translations = json.load(f)
                    self.current_language = language_code
                return True
            else:
                # Fallback to English
                return self.load_language("en")
        except Exception as e:
            print(f"Error loading language {language_code}: {e}")
            return False
    
    def set_language(self, language_code):
        """Set the current language"""
        return self.load_language(language_code)
    
    def get_text(self, key):
        """Get translated text for a key"""
        return self.translations.get(key, key)
    
    def get_current_language(self):
        """Get current language code"""
        return self.current_language
    
    def get_supported_languages(self):
        """Get list of supported languages"""
        return {
            "en": "English",
            "ur": "اردو (Urdu)",
            "ar": "العربية (Arabic)"
        }