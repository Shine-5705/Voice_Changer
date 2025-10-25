# 🗣️ Alexa Voice Converter

Transform any voice input into Alexa's distinctive voice tone! This tool converts MP3, MPEG, WAV, and other audio formats to sound like Amazon's Alexa.

## ✨ Features

- **Universal Input Support**: Works with MP3, MPEG, WAV, M4A, FLAC files
- **Alexa Voice Simulation**: Converts any voice to sound like Alexa
- **Consistent Output**: Same Alexa-like voice tone for different inputs
- **Easy to Use**: Both command-line and GUI interfaces
- **Professional Quality**: Uses advanced voice processing techniques

## 🚀 Quick Start

### 1. Installation

Run the setup script to install all required packages:

```bash
setup_alexa_converter.bat
```

Or install manually:

```bash
pip install -r requirements.txt
```

### 2. Usage Options

#### Option A: Batch Processing (RECOMMENDED for multiple files)

**GUI Interface:**
```bash
python batch_alexa_gui.py
```
- Easy drag-and-drop interface for multiple files
- Add individual files or entire folders
- All outputs have consistent Alexa voice
- Progress tracking and batch management

**Command Line Batch:**
```bash
python batch_alexa_converter.py "path/to/audio/files/*"
python batch_alexa_converter.py "folder/with/audio"
python batch_alexa_converter.py "file1.mp3 file2.wav file3.mpeg"
```

**Drag and Drop (Windows):**
- Double-click `batch_convert_alexa.bat`
- Or drag audio files/folders onto the batch file

#### Option B: Single File Conversion

**GUI Interface:**
```bash
python alexa_voice_gui.py
```

**Command Line:**
```bash
python alexa_voice_converter.py "path/to/your/audio.mp3"
```

#### Option C: Advanced Command Line

**Batch with custom settings:**
```bash
python batch_alexa_converter.py "*.mp3" -o "output_folder" --pitch 175 --rate 0.9
```

**Single file with custom settings:**
```bash
python alexa_voice_converter.py "input.mp3" -o "output.wav" --pitch 175 --rate 0.9
```

### 3. Test the Converter

```bash
python test_alexa_converter.py
```

## 📁 File Structure

```
DhruvVoice Changer/
├── alexa_voice_converter.py    # Single file conversion engine
├── alexa_voice_gui.py          # Single file GUI interface
├── batch_alexa_converter.py    # Batch processing engine
├── batch_alexa_gui.py          # Batch processing GUI
├── batch_convert_alexa.bat     # Windows drag-and-drop batch file
├── example_batch_conversion.py # Example usage script
├── test_alexa_converter.py     # Test script
├── setup_alexa_converter.bat   # Installation script
├── requirements.txt            # Required packages
└── README.md                   # This file
```

## 🎛️ How It Works

The Alexa Voice Converter applies multiple voice processing techniques:

1. **Pitch Modification**: Adjusts fundamental frequency to ~180 Hz (Alexa's range)
2. **Formant Shifting**: Modifies vowel characteristics for feminine voice quality
3. **Speech Rate Control**: Slightly slower, more measured speech pattern
4. **Digital Processing**: Applies filters to simulate electronic voice characteristics
5. **Normalization**: Ensures consistent output volume levels

## ⚙️ Technical Parameters

### Default Alexa Voice Characteristics:
- **Target Pitch**: 180 Hz (adjustable 120-250 Hz)
- **Speech Rate**: 0.95x normal speed (adjustable 0.7-1.3x)
- **Formant Profile**: Optimized for feminine voice quality
- **Output Format**: 22.05 kHz WAV files

### Supported Input Formats:
- MP3, MPEG
- WAV, FLAC
- M4A, OGG
- Most common audio formats

## 🎯 Examples

### Convert multiple files with different voices to same Alexa voice:
```bash
python batch_alexa_converter.py "C:/Users/username/Downloads/*.mp3"
# Output: All files converted with identical Alexa voice characteristics
```

### Convert entire folder:
```bash
python batch_alexa_converter.py "C:/Users/username/Audio Files/"
# Processes all audio files in folder and subfolders
```

### Convert specific files:
```bash
python batch_alexa_converter.py "voice1.mp3 voice2.wav voice3.mpeg"
# All output files will have the same Alexa voice
```

### Using the Batch GUI:
1. Run `python batch_alexa_gui.py`
2. Click "Add Files" or "Add Folder" to select multiple audio files
3. All files will be converted to the same consistent Alexa voice
4. Track progress in real-time

### Single file conversion:
```bash
python alexa_voice_converter.py "my_recording.mp3"
# Output: my_recording_alexa_voice.wav
```

## 🔧 Troubleshooting

### Common Issues:

**1. "Module not found" errors:**
```bash
pip install -r requirements.txt
```

**2. Audio file not supported:**
- Convert to MP3 or WAV first
- Ensure file is not corrupted

**3. Poor conversion quality:**
- Try adjusting pitch settings (160-200 Hz works best)
- Ensure input audio has clear speech
- Check that input file isn't too noisy

**4. Long processing time:**
- Normal for longer audio files
- Processing time ≈ 2-5x audio duration

### Dependencies:
- Python 3.7+
- librosa (audio processing)
- parselmouth (PRAAT integration)
- pydub (audio format handling)
- soundfile (audio I/O)
- tkinter (GUI - usually included with Python)

## 🎨 Customization

You can modify voice characteristics by editing these parameters in `alexa_voice_converter.py`:

```python
# Alexa voice characteristics
self.target_f0_mean = 180.0      # Average pitch (Hz)
self.target_f0_std = 25.0        # Pitch variation
self.speech_rate_factor = 0.95   # Speech speed
```

## 📊 Performance

- **Processing Speed**: 2-5x real-time
- **Memory Usage**: ~200-500 MB for typical files
- **Output Quality**: 22.05 kHz, 16-bit WAV
- **File Size**: Similar to input (uncompressed WAV)

## 🤝 Contributing

Feel free to improve the voice conversion algorithms or add new features!

## 📄 License

This project is for educational and personal use. Please respect voice rights and privacy when using this tool.

## 🆘 Support

If you encounter issues:

1. Check that all dependencies are installed
2. Verify your input file format is supported
3. Try the test script: `python test_alexa_converter.py`
4. Check the console output for detailed error messages

---

**Happy Voice Converting!** 🎭✨