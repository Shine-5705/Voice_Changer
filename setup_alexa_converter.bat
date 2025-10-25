@echo off
echo ========================================
echo    Alexa Voice Converter Setup
echo ========================================
echo.
echo Installing required packages...
echo This may take a few minutes...
echo.

pip install -r requirements.txt

echo.
echo ========================================
echo Installation complete!
echo.
echo To use the voice converter:
echo 1. Command line: python alexa_voice_converter.py "your_audio_file.mp3"
echo 2. GUI version:  python alexa_voice_gui.py
echo.
pause