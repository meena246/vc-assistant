# utils.py - placeholders for STT/TTS and small helpers
# These functions are placeholders so the project remains offline-friendly
# and safe to run on a laptop without microphone/speaker.


def transcribe_audio(audio_path=None):
    """Placeholder for speech-to-text (STT).

    - In future: integrate Whisper, VOSK, or another offline STT engine.
    - For now: raising NotImplementedError makes it clear this is not used.
    """
    raise NotImplementedError("transcribe_audio is a placeholder. Replace with STT implementation when ready.")


def speak_text(text):
    """Placeholder for text-to-speech (TTS).

    - In future: integrate espeak, pyttsx3, or other offline TTS.
    - For now: print a clear placeholder message so the program remains functional.
    """
    # Print the outgoing text with a label so developers see the intended TTS output
    print("[TTS placeholder]", str(text))
