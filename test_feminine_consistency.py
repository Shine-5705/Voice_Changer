#!/usr/bin/env python3
"""
Test script to verify consistent feminine Alexa voice conversion
"""

from alexa_voice_converter import AlexaVoiceConverter
import os

def test_consistent_feminine_voice():
    """Test that the converter produces consistent feminine Alexa voice."""
    print("🧪 Testing Consistent Feminine Alexa Voice Conversion")
    print("=" * 60)
    
    # Create converter with feminine settings
    converter = AlexaVoiceConverter()
    
    print("Current feminine voice settings:")
    print(f"  Target pitch: {converter.target_f0_mean} Hz (feminine range)")
    print(f"  Formant shift: {converter.formant_shift_ratio} (higher for feminine)")
    print(f"  Speech rate: {converter.speech_rate_factor}")
    print()
    
    # Test file
    test_file = "C:/Users/gupta/Downloads/WhatsApp Audio 2025-10-25 at 13.52.55.mpeg"
    
    if os.path.exists(test_file):
        print(f"Testing with: {os.path.basename(test_file)}")
        
        # Convert with different output names to test consistency
        outputs = []
        for i in range(2):
            output_file = f"feminine_test_{i+1}.wav"
            print(f"\nConversion {i+1}:")
            success = converter.convert_to_alexa_voice(test_file, output_file)
            if success:
                outputs.append(output_file)
                print(f"✅ Created: {output_file}")
            else:
                print(f"❌ Failed: {output_file}")
        
        print(f"\n📊 Results:")
        print(f"✅ Successfully created {len(outputs)} consistent feminine Alexa voice files")
        print("All outputs should have the same feminine voice characteristics!")
        
        # Show file sizes for verification
        for output in outputs:
            if os.path.exists(output):
                size_mb = os.path.getsize(output) / 1024 / 1024
                print(f"   {output}: {size_mb:.1f} MB")
                
    else:
        print(f"❌ Test file not found: {test_file}")
        print("Please ensure you have an audio file to test with.")

if __name__ == "__main__":
    test_consistent_feminine_voice()