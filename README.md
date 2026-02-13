Offline Hindi Voice Assistant

Overview
- Simple, offline-friendly, modular Hindi assistant in Python.
- Runs on laptop (text-only) or Raspberry Pi (with voice I/O).
- No internet required after setup; privacy-preserving.

Quick Start (Laptop)
```bash
cd hindi_assistant
python assistant.py
```

Type: `hello`, `time`, `help`, etc. Exit: `exit`

Project Structure
- `assistant.py` — Text-only entrypoint (use on laptop)
- `assistant_with_voice.py` — Voice-enabled version (use on Pi)
- `logic.py` — Core processing (reusable)
- `commands.py` — Intent mapping (easy to extend)
- `utils.py` — STT/TTS placeholders
- `test_assistant.py` — Unit tests
- `requirements.txt` — Python dependencies
- `PI_DEPLOYMENT_GUIDE.md` — Complete Pi setup instructions
- `pi_setup.sh` — Automated Pi setup script

Development (Laptop)

1. Run text-only assistant:
```bash
python assistant.py
```

2. Run unit tests:
```bash
python test_assistant.py
```

3. Add custom commands:
Edit `commands.py` and add keyword checks in `handle_command()`.

4. Extend with features:
- Replace `utils.transcribe_audio()` with real STT (Whisper, VOSK, etc.)
- Replace `utils.speak_text()` with real TTS (pyttsx3, espeak, etc.)

Deployment on Raspberry Pi

For complete Pi setup, see **PI_DEPLOYMENT_GUIDE.md** for step-by-step instructions.

Quick summary:
1. Flash Raspberry Pi OS (Lite) on 16GB+ microSD using Pi Imager.
2. SSH into Pi and run:
```bash
git clone <your-repo> ~/hindi_assistant
cd ~/hindi_assistant
bash pi_setup.sh  # Automated setup
```

3. Download Hindi VOSK model:
```bash
mkdir -p models
cd models
wget https://alphacephei.com/vosk/models/vosk-model-hi-0.22.zip
unzip vosk-model-hi-0.22.zip
mv vosk-model-hi-0.22 hi_model
```

4. Test microphone:
```bash
arecord -l
arecord -f S16_LE -r 16000 test.wav -d 3
aplay test.wav
```

5. Run voice assistant:
```bash
source venv/bin/activate
python3 assistant_with_voice.py --model models/hi_model
```

Features

Current:
- ✓ Keyword-based intent recognition (English + Hindi)
- ✓ Greeting responses
- ✓ Time query answering
- ✓ Help command
- ✓ Text-to-text fallback responses

In assistant_with_voice.py:
- ✓ VOSK integration (offline speech-to-text)
- ✓ Espeak-ng integration (offline text-to-speech)
- ✓ Microphone input capture
- ✓ Error handling for missing dependencies

Future enhancements:
- [ ] Wake-word detection (hey assistant)
- [ ] GPIO button input (start listening on button press)
- [ ] Better NLP (spaCy, RASA, etc.)
- [ ] Conversation memory
- [ ] Custom intent scripting
- [ ] Multi-language support

Troubleshooting

Issue: ModuleNotFoundError (vosk, sounddevice)
Fix: Only needed on Pi. Skip if running text-only on laptop.
```bash
pip install vosk sounddevice
```

Issue: VOSK model not loading
Fix: Check path and folder structure:
```bash
ls models/hi_model/  # Should show: am, conf, graph, etc.
```

Issue: Microphone not detected on Pi
Fix: List and test audio devices:
```bash
arecord -l
arecord -D plughw:0,0 -r 16000 test.wav -d 3
```

For more troubleshooting, see PI_DEPLOYMENT_GUIDE.md.

Architecture (Software)

User Input (text/voice)
        ↓
[assistant.py or assistant_with_voice.py]  (entrypoint, I/O)
        ↓
[logic.py process_text()]  (normalization, fallback routing)
        ↓
[commands.py handle_command()]  (keyword intent matching)
        ↓
Response (text, spoken via TTS if on Pi)

All modules are independent and testable. Easy to replace `commands.py`
with a real NLU engine or add new features without breaking others.

Hardware (not provided, for reference)
When ready:
- Raspberry Pi 4B/5 (2GB+ RAM)
- USB microphone or Pi audio HAT
- 3.5mm speaker or headphones
- 5V power supply (USB-C for Pi 5)

License
Open source. Free to modify and use.

Author
Built as a hackathon prototype for an offline Hindi voice assistant.
