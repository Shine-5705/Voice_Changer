@echo off
echo ========================================
echo    Quick Batch Alexa Voice Converter
echo ========================================
echo.
echo Choose an option:
echo 1. Convert all audio files in Downloads folder
echo 2. Open GUI to select files manually
echo 3. Convert files from a custom folder
echo.

set /p choice="Enter your choice (1-3): "

set "python_exe=C:/Users/gupta/OneDrive/Desktop/DhruvVoice Changer/venv/Scripts/python.exe"

if "%choice%"=="1" (
    echo.
    echo Converting all audio files in Downloads folder...
    "%python_exe%" batch_alexa_converter.py "C:/Users/gupta/Downloads/"
) else if "%choice%"=="2" (
    echo.
    echo Opening GUI interface...
    "%python_exe%" batch_alexa_gui.py
) else if "%choice%"=="3" (
    set /p folder="Enter folder path: "
    echo.
    echo Converting files in: %folder%
    "%python_exe%" batch_alexa_converter.py "%folder%"
) else (
    echo Invalid choice!
)

echo.
echo Conversion complete! All files now have the same feminine Alexa voice.
pause