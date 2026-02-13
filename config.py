# config.py - Optional configuration for the Hindi Voice Assistant
# Edit this file to customize behavior without changing core code

# ============================================================================
# VOICE SETTINGS (for Raspberry Pi)
# ============================================================================

# VOSK model path (relative to project root)
VOSK_MODEL_PATH = "models/hi_model"

# Audio device (run `arecord -l` on Pi to find your device)
# Example: "plughw:0,0" for USB microphone on card 0, device 0
AUDIO_DEVICE = "plughw:0,0"

# Audio recording settings
AUDIO_SAMPLE_RATE = 16000  # Hz (VOSK requires 16000)
AUDIO_CHANNELS = 1  # mono
AUDIO_DURATION = 5  # seconds to listen before timeout

# ============================================================================
# TEXT-TO-SPEECH SETTINGS
# ============================================================================

# Choose TTS engine: "espeak", "espeak-ng", or "pyttsx3"
TTS_ENGINE = "espeak-ng"

# espeak voice (for Hindi)
# Options: "hi", "hi+m1" to "hi+m7" (male voices), "hi+f1" to "hi+f7" (female voices)
ESPEAK_VOICE = "hi+m3"

# Speech rate (words per minute)
ESPEAK_RATE = 120

# ============================================================================
# INTENT & COMMAND SETTINGS
# ============================================================================

# Confidence threshold for intent matching (0.0 to 1.0)
# Lower = more lenient, higher = stricter
INTENT_CONFIDENCE = 0.5

# Fallback response (when no intent matches)
FALLBACK_RESPONSE = "माफ़ कीजिए, मैं यह समझ नहीं पाया। (I didn't understand.)"

# Help text
HELP_TEXT = "आप मुझसे सामान्य प्रश्न पूछ सकते हैं, जैसे समय पूछना या नमस्ते बोलना।"

# ============================================================================
# UI/OUTPUT SETTINGS
# ============================================================================

# Show [TTS placeholder] when TTS is disabled
SHOW_TTS_DEBUG = False

# Log recognized speech to file (for debugging)
LOG_SPEECH = False
LOG_FILE = "logs/speech.log"

# ============================================================================
# EXAMPLE: HOW TO USE
# ============================================================================
# In your Python code:
#
#   from config import VOSK_MODEL_PATH, ESPEAK_VOICE
#   model = vosk.Model(VOSK_MODEL_PATH)
#   # ... use ESPEAK_VOICE when calling espeak command
#
# Or import all settings:
#   from config import *
#   print(AUDIO_SAMPLE_RATE)  # 16000
