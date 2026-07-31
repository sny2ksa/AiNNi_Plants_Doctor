# voice_guide.py
"""
Voice guidance system
"""

import pyttsx3
import threading
import time

class VoiceGuide:
    """Text-to-speech voice guidance"""
    
    def __init__(self):
        self.enabled = True
        self.language = "en"
        self.engine = None
        self.voices = {}
        self.initialized = False
        self.init_engine()
    
    def init_engine(self):
        """Initialize the text-to-speech engine"""
        try:
            self.engine = pyttsx3.init()
            self.initialized = True
            
            # Get available voices
            voices = self.engine.getProperty('voices')
            for voice in voices:
                self.voices[voice.id] = voice
                if 'english' in voice.name.lower():
                    self.engine.setProperty('voice', voice.id)
            
            # Set speech rate
            self.engine.setProperty('rate', 150)
            
        except Exception as e:
            print(f"Voice engine initialization error: {e}")
            self.initialized = False
    
    def set_language(self, language_code):
        """Set the language for voice guidance"""
        self.language = language_code
        if not self.initialized:
            return
        
        try:
            # Try to find appropriate voice for language
            voices = self.engine.getProperty('voices')
            for voice in voices:
                if language_code == 'ur' and 'urdu' in voice.name.lower():
                    self.engine.setProperty('voice', voice.id)
                    break
                elif language_code == 'ar' and ('arabic' in voice.name.lower() or 'arab' in voice.name.lower()):
                    self.engine.setProperty('voice', voice.id)
                    break
                elif language_code == 'en' and 'english' in voice.name.lower():
                    self.engine.setProperty('voice', voice.id)
                    break
        except:
            pass
    
    def enable(self):
        """Enable voice guidance"""
        self.enabled = True
    
    def disable(self):
        """Disable voice guidance"""
        self.enabled = False
    
    def speak(self, text):
        """Speak text if enabled"""
        if not self.enabled or not self.initialized or not text:
            return
        
        def speak_thread():
            try:
                self.engine.say(text)
                self.engine.runAndWait()
            except Exception as e:
                print(f"Speech error: {e}")
        
        # Run in separate thread to not block UI
        thread = threading.Thread(target=speak_thread, daemon=True)
        thread.start()
    
    def speak_async(self, text, callback=None):
        """Speak text asynchronously with callback"""
        if not self.enabled or not self.initialized or not text:
            if callback:
                callback()
            return
        
        def speak_thread():
            try:
                self.engine.say(text)
                self.engine.runAndWait()
                if callback:
                    callback()
            except Exception as e:
                print(f"Speech error: {e}")
                if callback:
                    callback()
        
        thread = threading.Thread(target=speak_thread, daemon=True)
        thread.start()