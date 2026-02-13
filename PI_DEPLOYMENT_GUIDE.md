PI_DEPLOYMENT_GUIDE.md - Complete Step-by-Step Raspberry Pi Setup

================================================================================
OVERVIEW
================================================================================
This guide prepares your Raspberry Pi 4/5 to run the offline Hindi Voice Assistant.
No internet required after initial setup.

Prerequisites:
- Raspberry Pi 4B or 5 (2GB+ RAM recommended)
- 16GB+ microSD card
- USB microphone or Pi audio HAT
- Speaker/headphones or 3.5mm jack
- Ethernet OR Wi-Fi connection (for setup only)
- Computer with Raspberry Pi Imager (for flashing SD card)

Estimated time: 30 minutes (hardware ready) → 1 hour (including VOSK model download)

================================================================================
PHASE 1: Prepare SD Card & Boot Pi (5 minutes)
================================================================================

1. Download Raspberry Pi Imager:
   - Windows: https://www.raspberrypi.com/software/
   - Mac: https://www.raspberrypi.com/software/
   - Linux: sudo apt install rpi-imager

2. Insert microSD card into your computer.

3. Open Raspberry Pi Imager:
   - Click "Choose OS" → select "Raspberry Pi OS (Lite) 32-bit"
   - Click "Choose Storage" → select your microSD card
   - Click the GEAR ICON (bottom right) for advanced options:
     * Set hostname: hindi-assistant
     * Enable SSH (username: pi, password: raspberry or use key auth)
     * Configure Wi-Fi (SSID + password) if needed
   - Click "Next" → "Yes" to write

4. Wait for write to complete. Insert SD into Pi.

5. Power on Pi and wait 1-2 minutes for first boot.

6. SSH into Pi (from your laptop):
   ```bash
   ssh pi@hindi-assistant.local
   # OR if that doesn't work:
   ssh pi@<your-pi-ip-address>
   # password: raspberry (or your custom password)
   ```

================================================================================
PHASE 2: System Setup (10 minutes)
================================================================================

Option A: Automated setup (recommended for beginners)
------
Run the included setup script:
```bash
cd ~
git clone <your-repo-url> hindi_assistant  # OR scp the folder manually
cd hindi_assistant
bash pi_setup.sh
```
This installs all dependencies, creates venv, and prepares directories.
Skip to PHASE 3 if this succeeds.

Option B: Manual setup (step-by-step control)
------
SSH to Pi and follow these commands:

1. Update system:
```bash
sudo apt update
sudo apt upgrade -y
```

2. Install audio libraries:
```bash
sudo apt install -y portaudio19-dev libasound2-dev ffmpeg espeak-ng espeak alsa-utils unzip wget
```

3. Install Python development tools:
```bash
sudo apt install -y python3-venv python3-pip git
```

4. Create project folder:
```bash
mkdir -p ~/hindi_assistant
cd ~/hindi_assistant
```

5. Copy your project files to the Pi (from your laptop terminal):
```bash
# Option 1: Using git (if you have a remote repo)
git clone <your-repo-url> ~/hindi_assistant

# Option 2: Using scp (copy local files)
scp -r d:\vc\ assistant\hindi_assistant/* pi@hindi-assistant.local:~/hindi_assistant/
```

6. Create Python virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
```

7. Install Python packages:
```bash
pip install -r requirements.txt
```

Expected output: "Successfully installed vosk sounddevice (or whatever is in requirements.txt)"

================================================================================
PHASE 3: Download Hindi VOSK Model (10 minutes)
================================================================================

A Hindi speech recognition model is needed for offline ASR. VOSK provides free,
lightweight models that work on Raspberry Pi.

1. Create models directory:
```bash
mkdir -p ~/hindi_assistant/models
cd ~/hindi_assistant/models
```

2. Download the Hindi model. Choose ONE:

   Option A: Small Hindi model (faster, ~50MB):
   ```bash
   wget https://alphacephei.com/vosk/models/vosk-model-hi-0.22.zip
   unzip vosk-model-hi-0.22.zip
   mv vosk-model-hi-0.22 hi_model
   ```

   Option B: Larger Hindi model (more accurate, ~150MB):
   ```bash
   wget https://alphacephei.com/vosk/models/vosk-model-small-hi-0.22.zip
   unzip vosk-model-small-hi-0.22.zip
   mv vosk-model-small-hi-0.22 hi_model
   ```

3. Verify model is in place:
```bash
ls ~/hindi_assistant/models/hi_model/
# Should show: am, conf, graph, etc.
```

If the model folder is empty, the download failed. Retry the wget command or
download on your laptop and copy via scp.

================================================================================
PHASE 4: Test Audio (5 minutes)
================================================================================

Before running the assistant, verify your microphone/speaker work.

1. List audio devices:
```bash
arecord -l
# Look for your USB microphone or audio card in the output
```

2. Test microphone (record 3 seconds):
```bash
# Replace plughw:0,0 with your device from arecord -l
arecord -D plughw:0,0 -f S16_LE -r 16000 -c1 test.wav -d 3
```
Speak loudly into the microphone for 3 seconds.

3. Test speaker/headphones:
```bash
aplay test.wav
```
You should hear your voice played back.

If audio fails:
- Check USB microphone is plugged in
- Run `lsusb` to see if it's detected
- Try default device: `arecord test.wav -d 3` (no -D flag)
- Check ALSA config: `cat /proc/asound/cards`

================================================================================
PHASE 5: Run the Assistant (5 minutes)
================================================================================

1. Navigate to project directory:
```bash
cd ~/hindi_assistant
source venv/bin/activate
```

2. Run text-only version (no voice):
```bash
python3 assistant.py
```

Expected output:
```
Welcome to the Offline Hindi Assistant (text mode).
Type 'exit' or 'quit' to stop.
You: hello
Assistant: नमस्ते! मैं आपकी कैसे मदद कर सकता हूँ?
```

Type `exit` to quit.

3. (Optional) Run with voice if you have assistant_with_voice.py:
```bash
python3 assistant_with_voice.py --model models/hi_model
```

This will:
- Listen for Hindi speech input (via microphone)
- Convert to text (VOSK)
- Process intent (local rules)
- Speak response (espeak-ng)

================================================================================
PHASE 6: Optional Customizations
================================================================================

A. Create a startup script (run assistant on boot):
Create ~/hindi_assistant/start_assistant.sh:
```bash
#!/bin/bash
cd ~/hindi_assistant
source venv/bin/activate
python3 assistant_with_voice.py --model models/hi_model
```

Add to crontab:
```bash
crontab -e
# Add at end: @reboot /home/pi/hindi_assistant/start_assistant.sh
```

B. Add GPIO button (external hardware later):
If adding a push button to wake the assistant, install RPi.GPIO:
```bash
pip install RPi.GPIO
```

C. Monitor system resources:
```bash
free -h      # Check RAM
df -h        # Check disk space
top          # CPU usage
```

================================================================================
TROUBLESHOOTING
================================================================================

Problem: "No module named vosk"
Solution: Ensure pip installed packages in venv:
```bash
source venv/bin/activate
pip install vosk sounddevice
```

Problem: Model file not found
Solution: Check path and permissions:
```bash
ls -la ~/hindi_assistant/models/hi_model/
chmod -R 755 ~/hindi_assistant/models/
```

Problem: Microphone not working
Solution:
```bash
arecord -l
# Find your device, e.g., card 2 device 0 = plughw:2,0
arecord -D plughw:2,0 -r 16000 test.wav -d 3
aplay test.wav
```

Problem: VOSK model too large, Pi running out of RAM
Solution: Use smaller model (vosk-model-small-hi instead of full)
Or disable other services:
```bash
sudo systemctl stop bluetooth
sudo systemctl stop cups
```

Problem: espeak not producing sound
Solution:
```bash
# Test direct playback
speaker-test -t wav -c 2
# Check volume
alsamixer  # press F5 to show all devices, adjust PCM/Speaker
```

================================================================================
NEXT STEPS (AFTER SUCCESSFUL SETUP)
================================================================================

1. Customize commands in commands.py (add your own Hindi phrases)
2. Test VOSK accuracy with your microphone
3. Integrate with GPIO for hardware buttons
4. Package as systemd service for production use
5. Explore offline NLP for better intent recognition

Good luck! 🎙️
