#!/usr/bin/env python3
"""
Voice Comparison Tool
Compare original voice with converted feminine Alexa voice.
"""

import os
import sys
from pathlib import Path
import subprocess

def play_audio(file_path):
    """Try to play audio file using system default player."""
    try:
        if os.name == 'nt':  # Windows
            os.startfile(file_path)
        elif os.name == 'posix':  # macOS/Linux
            subprocess.run(['open' if sys.platform == 'darwin' else 'xdg-open', file_path])
        print(f"Playing: {os.path.basename(file_path)}")
        return True
    except Exception as e:
        print(f"Could not play {file_path}: {e}")
        return False

def compare_voices():
    """Compare original and converted voices."""
    print("🎭 Voice Comparison Tool")
    print("=" * 50)
    
    # Look for original and converted files
    original_file = "C:/Users/gupta/Downloads/WhatsApp Audio 2025-10-25 at 13.52.55.mpeg"
    converted_file = "test_feminine_alexa.wav"
    
    if not os.path.exists(original_file):
        print(f"❌ Original file not found: {original_file}")
        return
    
    if not os.path.exists(converted_file):
        print(f"❌ Converted file not found: {converted_file}")
        print("Run the converter first to create the feminine Alexa voice.")
        return
    
    print("Found files for comparison:")
    print(f"📁 Original: {os.path.basename(original_file)}")
    print(f"📁 Converted: {os.path.basename(converted_file)}")
    print()
    
    while True:
        print("Choose an option:")
        print("1. Play original voice")
        print("2. Play converted feminine Alexa voice")
        print("3. Show file information")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == '1':
            print("\n🔊 Playing original voice...")
            play_audio(original_file)
        elif choice == '2':
            print("\n🔊 Playing converted feminine Alexa voice...")
            play_audio(converted_file)
        elif choice == '3':
            print("\n📊 File Information:")
            print(f"Original file size: {os.path.getsize(original_file) / 1024 / 1024:.1f} MB")
            print(f"Converted file size: {os.path.getsize(converted_file) / 1024 / 1024:.1f} MB")
            print(f"Original format: {Path(original_file).suffix}")
            print(f"Converted format: {Path(converted_file).suffix}")
        elif choice == '4':
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please try again.")
        
        print()

if __name__ == "__main__":
    compare_voices()