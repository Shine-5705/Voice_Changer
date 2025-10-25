#!/usr/bin/env python3
"""
Example script showing how to convert multiple audio files to Alexa voice
"""

import os
from batch_alexa_converter import BatchAlexaConverter

def example_batch_conversion():
    """Example of how to use the batch converter."""
    
    print("🎭 Example: Batch Alexa Voice Conversion")
    print("="*50)
    
    # Create batch converter
    converter = BatchAlexaConverter()
    
    # Example 1: Convert all MP3 files in Downloads folder
    downloads_path = "C:/Users/gupta/Downloads"
    if os.path.exists(downloads_path):
        print("\nExample 1: Converting all audio files in Downloads folder...")
        converter.convert_batch(downloads_path + "/*.mp3")
    
    # Example 2: Convert specific files
    print("\nExample 2: Converting specific files...")
    
    # List of files to convert (add your actual file paths here)
    example_files = [
        "C:/Users/gupta/Downloads/WhatsApp Audio 2025-10-25 at 13.52.55.mpeg",
        # Add more files here as needed
        # "path/to/your/audio1.mp3",
        # "path/to/your/audio2.wav",
    ]
    
    # Check which files exist and convert them
    existing_files = [f for f in example_files if os.path.exists(f)]
    
    if existing_files:
        print(f"Found {len(existing_files)} files to convert:")
        for file in existing_files:
            print(f"  - {os.path.basename(file)}")
        
        # Convert each file
        for file_path in existing_files:
            print(f"\nConverting: {os.path.basename(file_path)}")
            success = converter.convert_single_file(file_path)
            if success:
                print(f"✅ Successfully converted!")
            else:
                print(f"❌ Failed to convert")
    else:
        print("No example files found. Please update the example_files list with your actual file paths.")
    
    print("\n🎉 Example completed!")
    print("\nAll converted files will have the same consistent Alexa female voice!")

if __name__ == "__main__":
    example_batch_conversion()