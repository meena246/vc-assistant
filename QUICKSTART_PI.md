QUICKSTART_PI.md - Copy-Paste Commands for Raspberry Pi Setup

This file has all commands you need to set up the assistant on Raspberry Pi.
Just copy and paste into your Pi terminal. No configuration needed.

================================================================================
STEP 1: FLASH RASPBERRY PI OS (on your laptop, not on Pi)
================================================================================

** Use Raspberry Pi Imager **
1. Download: https://www.raspberrypi.com/software/
2. Choose OS: Raspberry Pi OS (Lite) 32-bit
3. Choose Storage: Your microSD card
4. GEAR ICON (advanced options):
   - Set hostname: hindi-assistant
   - Enable SSH
   - Set Wi-Fi password if needed
5. Write to card, insert into Pi, power on.

Wait 1-2 minutes. Then SSH:
```bash
ssh pi@hindi-assistant.local
# password: raspberry (or your custom password)
```

================================================================================
STEP 2: UPDATE SYSTEM (on Pi)
================================================================================

Copy-paste all lines at once:
```bash
sudo apt update
sudo apt upgrade -y
```

================================================================================
STEP 3: INSTALL DEPENDENCIES (on Pi)
================================================================================

Copy-paste all lines at once:
```bash
sudo apt install -y python3-venv python3-pip git portaudio19-dev libasound2-dev ffmpeg espeak-ng espeak alsa-utils unzip wget
```

Wait for it to complete (~5 minutes on Pi 4).

================================================================================
STEP 4: CLONE/COPY PROJECT (on Pi)
================================================================================

Option A: Clone from Git (if you have a remote repo):
```bash
cd ~ && git clone <YOUR-REPO-URL> hindi_assistant && cd hindi_assistant
```

Option B: Copy from your laptop (run this on laptop, not Pi):
```bash
scp -r "d:\vc assistant\hindi_assistant" pi@hindi-assistant.local:~/
```
(Requires password or SSH key auth)

================================================================================
STEP 5: CREATE VIRTUAL ENVIRONMENT (on Pi)
================================================================================

Copy-paste all lines at once:
```bash
cd ~/hindi_assistant
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

Wait for `vosk` and `sounddevice` to install (~3 minutes).

================================================================================
STEP 6: DOWNLOAD HINDI VOSK MODEL (on Pi)
================================================================================

Copy-paste all lines at once:
```bash
mkdir -p ~/hindi_assistant/models
cd ~/hindi_assistant/models
wget https://alphacephei.com/vosk/models/vosk-model-hi-0.22.zip
unzip vosk-model-hi-0.22.zip
mv vosk-model-hi-0.22 hi_model
cd ..
```

This downloads ~50MB model file. Wait 5-10 minutes depending on internet speed.

Verify model is in place:
```bash
ls ~/hindi_assistant/models/hi_model/
```
Should show: `am conf graph ivector model.txt mfcc.conf nnet.raw phones.txt`

================================================================================
STEP 7: TEST MICROPHONE (on Pi)
================================================================================

Find your audio device:
```bash
arecord -l
```

Record 3 seconds of audio (replace plughw:0,0 if needed):
```bash
arecord -D plughw:0,0 -f S16_LE -r 16000 -c1 test.wav -d 3
```

Play it back:
```bash
aplay test.wav
```

If you don't hear your voice, check:
- Microphone is plugged in (`lsusb` to see it)
- Speaker/headphones are plugged in
- Volume is not muted (`alsamixer` → press F5, check levels)

================================================================================
STEP 8: RUN TEXT-ONLY ASSISTANT (on Pi)
================================================================================

This works immediately and doesn't require microphone:
```bash
cd ~/hindi_assistant
source venv/bin/activate
python3 assistant.py
```

You should see:
```
Welcome to the Offline Hindi Assistant (text mode).
Type your name: exit or quit to stop.
You: hello
Assistant: नमस्ते! मैं आपकी कैसे मदद कर सकता हूँ?
```

Type `exit` to quit.

================================================================================
STEP 9: RUN VOICE ASSISTANT (on Pi)
================================================================================

Once microphone is tested, try voice mode:
```bash
cd ~/hindi_assistant
source venv/bin/activate
python3 assistant_with_voice.py --model models/hi_model
```

You should see:
```
Offline Hindi Voice Assistant
Mode: VOICE INPUT + TEXT OUTPUT
🎙️ Listening... (speak now)
```

Speak in Hindi or English. The assistant will transcribe and respond.

To exit: say "exit" or press Ctrl+C.

================================================================================
STEP 10: OPTIONAL - RUN ON BOOT
================================================================================

Create startup script:
```bash
cat > ~/hindi_assistant/start.sh << 'EOF'
#!/bin/bash
cd ~/hindi_assistant
source venv/bin/activate
python3 assistant_with_voice.py --model models/hi_model
EOF
chmod +x ~/hindi_assistant/start.sh
```

Add to crontab (runs on Pi boot):
```bash
crontab -e
# Add this line at the end:
@reboot /home/pi/hindi_assistant/start.sh
```

================================================================================
TROUBLESHOOTING - QUICK FIXES
================================================================================

"ModuleNotFoundError: No module named vosk"
→ Did you activate venv? Run: source venv/bin/activate

"Model not found"
→ Check: ls ~/hindi_assistant/models/hi_model/
→ If empty, wget failed. Retry the download.

"Microphone not working"
→ Run: arecord -l
→ If nothing, check: lsusb (microphone plugged in?)
→ Try: arecord -f S16_LE -r 16000 test.wav -d 3 (no -D flag)

"VOSK not recognizing speech"
→ Record test.wav and check quality
→ Try speaking more clearly
→ Increase microphone volume: alsamixer (F5, adjust)

"espeak not making sound"
→ Check speakers connected and volume not muted
→ Test: speaker-test -t wav -c 2
→ Adjust volume: alsamixer

"Pi runs out of memory"
→ Stop unnecessary services:
   sudo systemctl stop bluetooth
   sudo systemctl stop cups
→ Check RAM: free -h

For more details, see PI_DEPLOYMENT_GUIDE.md on your Pi.

================================================================================
NEXT STEPS
================================================================================

1. Test with different Hindi phrases
2. Add your own intents to commands.py
3. Customize espeak voice: --voice=hi+m5 (male) or hi+f3 (female)
4. Adjust VOSK model for better accuracy
5. Add GPIO button to start listening on button press

Good luck! 🎉
