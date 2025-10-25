@echo off
echo ========================================
echo    Batch Alexa Voice Converter
echo ========================================
echo.
echo This will convert all audio files to the same Alexa voice
echo.

set "python_exe=C:/Users/gupta/OneDrive/Desktop/DhruvVoice Changer/venv/Scripts/python.exe"

if "%~1"=="" (
    echo Usage: Drag and drop audio files or folders onto this batch file
    echo Or run: batch_convert_alexa.bat "path/to/audio/files"
    echo.
    echo Starting GUI interface...
    "%python_exe%" batch_alexa_gui.py
) else (
    echo Converting files: %*
    echo.
    "%python_exe%" batch_alexa_converter.py "%~1"
)

echo.
pause