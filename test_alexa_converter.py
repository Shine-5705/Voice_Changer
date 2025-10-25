#!/usr/bin/env python3
"""
Quick test script for Alexa Voice Converter
"""

import sys
import os
from alexa_voice_converter import AlexaVoiceConverter

def test_converter():
    """Test the Alexa voice converter with a sample file."""
    # Look for example.mpeg in the current directory
    test_file = "example.mpeg"
    
    if not os.path.exists(test_file):
        print("❌ Test file 'example.mpeg' not found!")
        print("Please make sure you have an audio file to test with.")
        return False
    
    print("🧪 Testing Alexa Voice Converter...")
    print("=" * 50)
    
    # Create converter
    converter = AlexaVoiceConverter()
    
    # Convert the test file
    output_file = "example_alexa_voice.wav"
    success = converter.convert_to_alexa_voice(test_file, output_file)
    
    if success:
        print("\n✅ Test completed successfully!")
        print(f"✅ Output saved as: {output_file}")
        print("\nYou can now compare the original and converted audio files.")
        return True
    else:
        print("\n❌ Test failed!")
        return False

if __name__ == "__main__":
    test_converter()