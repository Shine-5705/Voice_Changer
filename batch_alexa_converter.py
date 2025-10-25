#!/usr/bin/env python3
"""
Batch Alexa Voice Converter
Converts multiple audio files to the same consistent Alexa female voice.
"""

import os
import sys
import glob
import argparse
from pathlib import Path
import time
from alexa_voice_converter import AlexaVoiceConverter

class BatchAlexaConverter:
    def __init__(self):
        """Initialize the batch converter with consistent Alexa settings."""
        self.converter = AlexaVoiceConverter()
        
        # Fixed Alexa female voice settings for consistency
        self.converter.target_f0_mean = 200.0    # Higher female pitch
        self.converter.target_f0_std = 30.0      # Natural variation
        self.converter.speech_rate_factor = 0.95 # Slightly slower
        self.converter.formant_shift_ratio = 1.2 # Feminine formants
        self.converter.gender_factor = 0.7       # Strong feminization
        
        self.supported_formats = ['.mp3', '.mpeg', '.wav', '.m4a', '.flac', '.ogg', '.aac']
        self.processed_files = []
        self.failed_files = []
        
    def find_audio_files(self, input_path):
        """Find all audio files in the given path."""
        audio_files = []
        
        if os.path.isfile(input_path):
            # Single file
            if any(input_path.lower().endswith(ext) for ext in self.supported_formats):
                audio_files.append(input_path)
        elif os.path.isdir(input_path):
            # Directory - find all audio files
            for ext in self.supported_formats:
                pattern = os.path.join(input_path, f"**/*{ext}")
                audio_files.extend(glob.glob(pattern, recursive=True))
                pattern = os.path.join(input_path, f"**/*{ext.upper()}")
                audio_files.extend(glob.glob(pattern, recursive=True))
        else:
            # Pattern matching
            audio_files = glob.glob(input_path)
            
        # Remove duplicates and sort
        audio_files = sorted(list(set(audio_files)))
        
        print(f"Found {len(audio_files)} audio files to process:")
        for i, file in enumerate(audio_files, 1):
            print(f"  {i}. {os.path.basename(file)}")
        
        return audio_files
    
    def create_output_filename(self, input_file, output_dir=None, add_timestamp=False):
        """Create output filename for converted audio."""
        input_path = Path(input_file)
        
        if output_dir:
            output_path = Path(output_dir)
            output_path.mkdir(parents=True, exist_ok=True)
        else:
            output_path = input_path.parent
            
        # Create filename
        base_name = input_path.stem
        
        if add_timestamp:
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            output_name = f"{base_name}_alexa_voice_{timestamp}.wav"
        else:
            output_name = f"{base_name}_alexa_voice.wav"
            
        return str(output_path / output_name)
    
    def convert_single_file(self, input_file, output_file=None, show_progress=True):
        """Convert a single audio file to Alexa voice."""
        if output_file is None:
            output_file = self.create_output_filename(input_file)
            
        if show_progress:
            print(f"\n🎭 Converting: {os.path.basename(input_file)}")
            print(f"   Output: {os.path.basename(output_file)}")
            print("   " + "="*50)
        
        try:
            success = self.converter.convert_to_alexa_voice(input_file, output_file)
            
            if success:
                self.processed_files.append((input_file, output_file))
                if show_progress:
                    print(f"   ✅ Success! Saved as: {os.path.basename(output_file)}")
                return True
            else:
                self.failed_files.append((input_file, "Conversion failed"))
                if show_progress:
                    print(f"   ❌ Failed to convert {os.path.basename(input_file)}")
                return False
                
        except Exception as e:
            self.failed_files.append((input_file, str(e)))
            if show_progress:
                print(f"   ❌ Error converting {os.path.basename(input_file)}: {e}")
            return False
    
    def convert_batch(self, input_path, output_dir=None, add_timestamp=False):
        """Convert multiple audio files to Alexa voice."""
        print("🎭 Batch Alexa Voice Converter")
        print("="*60)
        print("Converting all voices to consistent Alexa female voice...")
        print()
        
        # Find all audio files
        audio_files = self.find_audio_files(input_path)
        
        if not audio_files:
            print("❌ No audio files found!")
            return False
            
        print(f"\n🚀 Starting batch conversion of {len(audio_files)} files...")
        start_time = time.time()
        
        # Process each file
        for i, input_file in enumerate(audio_files, 1):
            print(f"\n[{i}/{len(audio_files)}]", end=" ")
            
            output_file = self.create_output_filename(
                input_file, 
                output_dir, 
                add_timestamp
            )
            
            self.convert_single_file(input_file, output_file)
        
        # Summary
        end_time = time.time()
        duration = end_time - start_time
        
        print("\n" + "="*60)
        print("📊 BATCH CONVERSION SUMMARY")
        print("="*60)
        print(f"✅ Successfully converted: {len(self.processed_files)} files")
        print(f"❌ Failed conversions: {len(self.failed_files)} files")
        print(f"⏱️  Total time: {duration:.1f} seconds")
        print(f"📂 All outputs use consistent Alexa female voice")
        
        if self.processed_files:
            print("\n📁 Successfully converted files:")
            for input_file, output_file in self.processed_files:
                print(f"   {os.path.basename(input_file)} → {os.path.basename(output_file)}")
        
        if self.failed_files:
            print("\n❌ Failed files:")
            for input_file, error in self.failed_files:
                print(f"   {os.path.basename(input_file)}: {error}")
        
        return len(self.processed_files) > 0

def main():
    """Command line interface for batch conversion."""
    parser = argparse.ArgumentParser(description='Batch convert multiple audio files to Alexa voice')
    parser.add_argument('input', help='Input file, directory, or pattern (e.g., "*.mp3")')
    parser.add_argument('-o', '--output-dir', help='Output directory (default: same as input)')
    parser.add_argument('-t', '--timestamp', action='store_true', 
                       help='Add timestamp to output filenames')
    parser.add_argument('--pitch', type=float, default=180.0, 
                       help='Target pitch in Hz (default: 180)')
    parser.add_argument('--rate', type=float, default=0.95, 
                       help='Speech rate factor (default: 0.95)')
    
    args = parser.parse_args()
    
    # Create batch converter
    batch_converter = BatchAlexaConverter()
    
    # Override default settings if specified
    if args.pitch != 180.0:
        batch_converter.converter.target_f0_mean = args.pitch
    if args.rate != 0.95:
        batch_converter.converter.speech_rate_factor = args.rate
    
    # Run batch conversion
    success = batch_converter.convert_batch(
        args.input, 
        args.output_dir, 
        args.timestamp
    )
    
    if success:
        print("\n🎉 Batch conversion completed!")
        print("All audio files now have the same consistent Alexa female voice!")
    else:
        print("\n❌ Batch conversion failed!")
        sys.exit(1)

if __name__ == "__main__":
    main()