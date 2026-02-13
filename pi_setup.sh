#!/bin/bash
# pi_setup.sh - Complete Raspberry Pi setup script for Hindi Voice Assistant
# This script automates all system-level setup. Run with: bash pi_setup.sh

set -e  # Exit on error

echo "=========================================="
echo "Hindi Voice Assistant - Pi Setup Script"
echo "=========================================="

# Step 1: Update system
echo ""
echo "[1/5] Updating system packages..."
sudo apt update
sudo apt upgrade -y

# Step 2: Install system dependencies
echo ""
echo "[2/5] Installing audio and development dependencies..."
sudo apt install -y \
    python3-venv \
    python3-pip \
    git \
    portaudio19-dev \
    libasound2-dev \
    ffmpeg \
    espeak-ng \
    espeak \
    alsa-utils \
    unzip \
    wget

# Step 3: Create project directory
echo ""
echo "[3/5] Creating project directory..."
mkdir -p ~/hindi_assistant
cd ~/hindi_assistant

# Step 4: Clone project (if using git) or copy manually
echo ""
echo "[4/5] Setting up project..."
if git rev-parse --git-dir > /dev/null 2>&1; then
    echo "Git repo detected. Pulling latest..."
    git pull
else
    echo "No git repo. Place your project files here manually."
fi

# Step 5: Create virtual environment
echo ""
echo "[5/5] Creating Python virtual environment..."
python3 -m venv venv
source venv/bin/activate

# Upgrade pip and install packages
pip install --upgrade pip
pip install -r requirements.txt

echo ""
echo "=========================================="
echo "✓ Setup complete!"
echo "=========================================="
echo ""
echo "Next steps:"
echo "1. Download a Hindi VOSK model:"
echo "   mkdir -p models"
echo "   cd models"
echo "   wget https://alphacephei.com/vosk/models/vosk-model-hi-0.22.zip"
echo "   unzip vosk-model-hi-0.22.zip"
echo "   mv vosk-model-hi-0.22 hi_model"
echo ""
echo "2. Test audio device:"
echo "   arecord -l"
echo "   arecord -D plughw:0,0 -f S16_LE -r 16000 -c1 test.wav -d 3"
echo "   aplay test.wav"
echo ""
echo "3. Run the assistant:"
echo "   source venv/bin/activate"
echo "   python3 assistant.py"
echo ""
