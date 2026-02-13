# assistant_with_voice.py - Enhanced assistant with real voice I/O
# This version integrates VOSK (offline STT) and espeak (offline TTS).
# Run with: python3 assistant_with_voice.py --model models/hi_model
# Or text-only: python3 assistant_with_voice.py --text-only

import argparse  # parse command-line arguments
import sys  # for system operations
from logic import process_text  # reuse the processing logic


def transcribe_with_vosk(model_path):
    """Transcribe speech from microphone using VOSK (offline).

    Args:
        model_path: path to VOSK model directory (e.g., 'models/hi_model')

    Returns:
        str: recognized text, or empty string if recognition failed
    """
    try:
        import vosk  # VOSK library for speech recognition
        import sounddevice as sd  # access to microphone
        import json  # parse VOSK JSON responses
    except ImportError as e:
        print(f"Error: Missing required package: {e}")
        print("Install with: pip install vosk sounddevice")
        return ""

    try:
        # Load the VOSK model from disk
        model = vosk.Model(model_path)
    except Exception as e:
        print(f"Error: Could not load model from {model_path}")
        print(f"Details: {e}")
        return ""

    print("🎙️ Listening... (speak now)", flush=True)

    try:
        # Create a speech recognizer with the model
        recognizer = vosk.KaldiRecognizer(model, 16000)
        recognizer.SetWords(["नमस्ते", "समय", "सहायता", "मजाक", "exit"])

        # Record audio from microphone at 16kHz
        audio = sd.rec(int(16000 * 5), samplerate=16000, channels=1, dtype="float32")
        sd.wait()

        # Convert float audio to int16 format for VOSK
        import numpy as np
        audio_int16 = np.int16(audio * 32767)

        # Feed audio to the recognizer
        results = []
        for i in range(0, len(audio_int16), 4000):
            chunk = audio_int16[i:i+4000]
            if recognizer.AcceptWaveform(bytes(chunk)):
                result = json.loads(recognizer.Result())
                if "result" in result:
                    results.extend([w["result"] for w in result["result"]])

        # Get partial result (best attempt)
        final = json.loads(recognizer.FinalResult())
        if "result" in final and final["result"]:
            text = " ".join([w["result"] for w in final["result"]])
            return text

        return ""

    except Exception as e:
        print(f"Error during recording: {e}")
        return ""


def speak_with_espeak(text):
    """Speak text using espeak (offline TTS).

    Args:
        text: text to speak
    """
    import subprocess  # run system commands
    import os  # check platform

    if not text:
        return

    try:
        # Espeak command for Hindi speech synthesis
        # Adjust voice/rate as needed: -v=hi+m5 (male), -v=hi+f3 (female)
        cmd = ["espeak-ng", "-v=hi", "-s=120", text]

        # Try espeak-ng first, fallback to espeak
        try:
            subprocess.run(cmd, check=True, capture_output=True)
        except FileNotFoundError:
            cmd[0] = "espeak"
            subprocess.run(cmd, check=True, capture_output=True)

    except Exception as e:
        print(f"Error: TTS failed: {e}")
        print("Install with: sudo apt install espeak-ng")


def main():
    """Main entry point with optional voice or text-only mode."""
    parser = argparse.ArgumentParser(description="Hindi Voice Assistant (text or voice mode)")
    parser.add_argument("--model", type=str, default="models/hi_model",
                        help="Path to VOSK Hindi model (default: models/hi_model)")
    parser.add_argument("--text-only", action="store_true",
                        help="Run in text-only mode (no microphone required)")
    parser.add_argument("--no-tts", action="store_true",
                        help="Disable text-to-speech (no espeak required)")

    args = parser.parse_args()

    print("=" * 50)
    print("Offline Hindi Voice Assistant")
    print("=" * 50)

    # Determine input mode
    if args.text_only:
        print("Mode: TEXT ONLY (no microphone)")
        print("Type your input and press Enter")
    else:
        print("Mode: VOICE INPUT + TEXT OUTPUT")
        print("Make sure VOSK model is at:", args.model)

    print("Type 'exit' to quit")
    print("=" * 50)
    print("")

    # Main conversation loop
    while True:
        try:
            if args.text_only:
                # Text-only mode: read from keyboard
                user_input = input("You: ").strip()
            else:
                # Voice mode: capture speech and transcribe
                user_input = transcribe_with_vosk(args.model).strip()

                if not user_input:
                    print("Assistant: माफ़ कीजिए, मैं समझ नहीं पाया। (I didn't understand)")
                    continue

                # Echo what was recognized
                print(f"You (recognized): {user_input}")

        except EOFError:
            # Handle Ctrl-D (end of input)
            print("\nAssistant: अलविदा (Goodbye).")
            break
        except KeyboardInterrupt:
            # Handle Ctrl-C
            print("\nAssistant: अलविदा (Goodbye).")
            break

        # Exit on user request
        if user_input.lower() in ("exit", "quit"):
            print("Assistant: अलविदा (Goodbye).")
            break

        # Process the text using the existing logic
        response = process_text(user_input)

        # Output the response
        print(f"Assistant: {response}")

        # Optionally speak the response
        if not args.no_tts:
            speak_with_espeak(response)

        print("")


if __name__ == "__main__":
    main()
