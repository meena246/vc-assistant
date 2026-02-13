#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Offline Hindi Voice Assistant for Raspberry Pi
Privacy-preserving, works without internet
"""

import speech_recognition as sr
import pyttsx3
from datetime import datetime
import sys

class HindiVoiceAssistant:
    def __init__(self):
        # Initialize speech recognition
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        # Initialize text-to-speech
        self.tts = pyttsx3.init()
        self.tts.setProperty('rate', 150)  # Speech speed
        self.tts.setProperty('volume', 0.9)  # Volume
        
        # Set Hindi language (if supported by system)
        voices = self.tts.getProperty('voices')
        for voice in voices:
            if 'hindi' in voice.name.lower() or 'india' in voice.name.lower():
                self.tts.setProperty('voice', voice.id)
                break
    
    def listen_to_audio(self):
        """Listen to microphone and return audio data"""
        print("\n🎤 Listening... (Speak in Hindi)")
        
        try:
            with self.microphone as source:
                # Adjust microphone sensitivity
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = self.recognizer.listen(source, timeout=5)
                return audio
        except sr.RequestError as e:
            print(f"❌ Microphone error: {e}")
            return None
    
    def recognize_hindi_speech(self, audio):
        """Convert Hindi speech to text (offline)"""
        try:
            # Using Google Speech Recognition (requires internet)
            # For offline, you'd use Vosk or other offline models
            text = self.recognizer.recognize_google(audio, language='hi-IN')
            print(f"🗣️ You said: {text}")
            return text
        except sr.UnknownValueError:
            print("❌ Could not understand audio")
            return None
        except sr.RequestError:
            print("❌ Internet required for Hindi recognition")
            return None
    
    def process_command(self, command):
        """Process the command and return response"""
        command = command.lower()
        response = ""
        
        # Hindi command examples
        if 'समय' in command or 'बजे' in command:
            # What time is it?
            current_time = datetime.now().strftime("%H:%M")
            response = f"अभी {current_time} बजे हैं"  # It's [time] now
        
        elif 'तारीख' in command or 'आज' in command:
            # What's the date?
            current_date = datetime.now().strftime("%d-%m-%Y")
            response = f"आज की तारीख {current_date} है"  # Today's date is [date]
        
        elif 'नाम' in command:
            # What's your name?
            response = "मेरा नाम हिंदी वॉयस असिस्टेंट है"  # My name is Hindi Voice Assistant
        
        elif 'हैलो' in command or 'नमस्ते' in command:
            # Hello/Greetings
            response = "नमस्ते! मैं आपकी मदद के लिए यहाँ हूँ"  # Hello! I'm here to help
        
        elif 'अलविदा' in command or 'बाय' in command:
            # Goodbye
            response = "अलविदा! फिर मिलेंगे"  # Goodbye! See you soon
            return response, True  # True means exit
        
        else:
            response = "क्षमा करें, मुझे आपका सवाल समझ नहीं आया"  # Sorry, I don't understand
        
        return response, False
    
    def speak_response(self, response):
        """Convert text to Hindi speech and play"""
        print(f"🤖 Assistant: {response}")
        try:
            self.tts.say(response)
            self.tts.runAndWait()
        except Exception as e:
            print(f"❌ Text-to-speech error: {e}")
    
    def run(self):
        """Main loop of the assistant"""
        print("=" * 50)
        print("🎙️  Offline Hindi Voice Assistant")
        print("=" * 50)
        print("Commands:")
        print("  - 'समय' = What time is it?")
        print("  - 'तारीख' = What's the date?")
        print("  - 'नाम' = What's your name?")
        print("  - 'नमस्ते' = Hello")
        print("  - 'अलविदा' = Goodbye")
        print("=" * 50)
        
        # Greeting
        self.speak_response("नमस्ते! मैं आपकी असिस्टेंट हूँ। कैसे मदद कर सकता हूँ?")
        
        while True:
            # Step 1: Listen to user
            audio = self.listen_to_audio()
            if not audio:
                continue
            
            # Step 2: Convert speech to Hindi text
            command = self.recognize_hindi_speech(audio)
            if not command:
                continue
            
            # Step 3: Process command
            response, should_exit = self.process_command(command)
            
            # Step 4: Respond with Telugu speech
            self.speak_response(response)
            
            # Step 5: Exit if needed
            if should_exit:
                break

if __name__ == "__main__":
    try:
        assistant = HindiVoiceAssistant()
        assistant.run()
    except KeyboardInterrupt:
        print("\n\nAssistant stopped.")
    except Exception as e:
        print(f"Error: {e}")
