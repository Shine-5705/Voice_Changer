#!/usr/bin/env python3
"""
Alexa Voice Converter
Converts any input audio (MP3, MPEG, WAV) to Alexa-like voice characteristics.
"""

import os
import sys
import librosa
import numpy as np
import soundfile as sf
from pydub import AudioSegment
import parselmouth
from parselmouth import praat
from scipy import signal
from scipy.interpolate import interp1d
import argparse

class AlexaVoiceConverter:
    def __init__(self):
        """Initialize the Alexa voice converter with target voice characteristics."""
        # Enhanced Alexa female voice characteristics
        self.target_f0_mean = 200.0  # Hz - Higher pitch for more feminine sound
        self.target_f0_std = 30.0    # Hz - Natural pitch variation
        self.target_formants = {
            'F1': 850,   # First formant - higher for feminine vowels
            'F2': 1400,  # Second formant - higher for feminine quality
            'F3': 2800   # Third formant - brighter sound
        }
        self.formant_shift_ratio = 1.2  # Shift formants higher for feminine voice
        self.speech_rate_factor = 0.95  # Slightly slower speech
        self.gender_factor = 0.7        # Strong feminization factor
        
    def load_audio(self, file_path):
        """Load audio file and convert to standard format."""
        try:
            # Handle different audio formats
            if file_path.lower().endswith(('.mp3', '.mpeg')):
                audio = AudioSegment.from_file(file_path)
                # Convert to WAV format in memory
                audio = audio.set_frame_rate(22050).set_channels(1)
                samples = np.array(audio.get_array_of_samples(), dtype=np.float32)
                samples = samples / np.max(np.abs(samples))  # Normalize
                sr = audio.frame_rate
            else:
                samples, sr = librosa.load(file_path, sr=22050, mono=True)
            
            print(f"Loaded audio: {len(samples)} samples at {sr} Hz")
            return samples, sr
            
        except Exception as e:
            print(f"Error loading audio file: {e}")
            return None, None
    
    def extract_pitch(self, audio, sr):
        """Extract pitch (F0) from audio using PRAAT."""
        try:
            # Create Praat Sound object
            sound = parselmouth.Sound(audio, sampling_frequency=sr)
            
            # Extract pitch
            pitch = sound.to_pitch(time_step=0.01, pitch_floor=75, pitch_ceiling=600)
            pitch_values = pitch.selected_array['frequency']
            pitch_times = pitch.xs()
            
            # Remove unvoiced segments (0 Hz)
            voiced_mask = pitch_values > 0
            if np.sum(voiced_mask) == 0:
                print("Warning: No voiced segments found")
                return None, None
                
            return pitch_values, pitch_times
            
        except Exception as e:
            print(f"Error extracting pitch: {e}")
            return None, None
    
    def modify_pitch(self, audio, sr, target_f0_mean=None, target_f0_std=None):
        """Modify pitch to create a feminine Alexa-like voice."""
        if target_f0_mean is None:
            target_f0_mean = self.target_f0_mean
        if target_f0_std is None:
            target_f0_std = self.target_f0_std
            
        try:
            # Create Praat Sound object
            sound = parselmouth.Sound(audio, sampling_frequency=sr)
            
            # Extract original pitch
            pitch = sound.to_pitch(time_step=0.01, pitch_floor=75, pitch_ceiling=600)
            
            # Calculate pitch modification factor
            original_pitch_values = pitch.selected_array['frequency']
            voiced_mask = original_pitch_values > 0
            
            if np.sum(voiced_mask) == 0:
                print("Warning: No voiced segments found for pitch modification")
                return audio
            
            original_f0_mean = np.mean(original_pitch_values[voiced_mask])
            
            # More aggressive pitch shift for feminine voice
            if original_f0_mean < 150:  # Male voice - significant increase needed
                pitch_factor = target_f0_mean / original_f0_mean * 1.3  # Extra boost
            else:  # Already higher voice - moderate adjustment
                pitch_factor = target_f0_mean / original_f0_mean * 1.1
            
            # Ensure we don't go too high
            pitch_factor = min(pitch_factor, 2.5)
            
            print(f"Original F0 mean: {original_f0_mean:.1f} Hz")
            print(f"Target F0 mean: {target_f0_mean:.1f} Hz")
            print(f"Pitch factor: {pitch_factor:.2f}")
            
            # Use Praat's pitch manipulation with enhanced settings
            manipulation = parselmouth.praat.call(sound, "To Manipulation", 0.01, 75, 600)
            pitch_tier = parselmouth.praat.call(manipulation, "Extract pitch tier")
            
            # Multiply pitch by factor
            parselmouth.praat.call(pitch_tier, "Multiply frequencies", sound.xmin, sound.xmax, pitch_factor)
            parselmouth.praat.call([pitch_tier, manipulation], "Replace pitch tier")
            
            # Synthesize modified audio with better quality
            modified_sound = parselmouth.praat.call(manipulation, "Get resynthesis (overlap-add)")
            modified_audio = modified_sound.values[0]
            
            return modified_audio
            
        except Exception as e:
            print(f"Error modifying pitch: {e}")
            # Fallback: Use librosa for pitch shifting
            try:
                import librosa
                # Estimate pitch shift in semitones
                semitones = 12 * np.log2(target_f0_mean / 150.0)  # Assuming 150Hz baseline
                semitones = min(semitones, 12)  # Cap at one octave
                modified_audio = librosa.effects.pitch_shift(audio, sr=sr, n_steps=semitones)
                print(f"Fallback pitch shift: {semitones:.1f} semitones")
                return modified_audio
            except:
                return audio
    
    def modify_formants(self, audio, sr):
        """Modify formant frequencies to create feminine voice quality."""
        try:
            # Create Praat Sound object
            sound = parselmouth.Sound(audio, sampling_frequency=sr)
            
            # Apply more aggressive gender change for feminine voice
            # This shifts formants significantly higher
            modified_sound = parselmouth.praat.call(sound, "Change gender", 
                                                   75,                    # Pitch floor
                                                   600,                   # Pitch ceiling  
                                                   self.formant_shift_ratio,  # Formant shift ratio (higher = more feminine)
                                                   0.0,                   # New pitch median (0 = no change here)
                                                   1.2,                   # Pitch range factor (more expressive)
                                                   1.0)                   # Duration factor
            
            modified_audio = modified_sound.values[0]
            print(f"Applied feminine formant modifications (shift ratio: {self.formant_shift_ratio})")
            return modified_audio
            
        except Exception as e:
            print(f"Error modifying formants: {e}")
            # Fallback: try simpler formant modification
            try:
                sound = parselmouth.Sound(audio, sampling_frequency=sr)
                # Simple gender change with strong feminization
                modified_sound = parselmouth.praat.call(sound, "Change gender", 
                                                       75, 600, 1.3, 0.0, 1.0, 1.0)
                return modified_sound.values[0]
            except:
                return audio
    
    def modify_speech_rate(self, audio, sr, rate_factor=None):
        """Modify speech rate to match Alexa's speaking speed."""
        if rate_factor is None:
            rate_factor = self.speech_rate_factor
            
        try:
            # Create Praat Sound object
            sound = parselmouth.Sound(audio, sampling_frequency=sr)
            
            # Lengthen or shorten duration
            duration_factor = 1.0 / rate_factor
            modified_sound = sound.lengthen(factor=duration_factor)
            
            modified_audio = modified_sound.values[0]
            print(f"Modified speech rate by factor: {rate_factor:.2f}")
            
            return modified_audio
            
        except Exception as e:
            print(f"Error modifying speech rate: {e}")
            return audio
    
    def enhance_feminine_characteristics(self, audio, sr):
        """Apply additional processing to enhance feminine voice characteristics."""
        try:
            from scipy import signal
            
            # Emphasize frequencies around 1-3 kHz (feminine voice range)
            # This makes the voice brighter and more feminine
            sos = signal.butter(2, [800, 3500], btype='band', fs=sr, output='sos')
            emphasis = signal.sosfilt(sos, audio) * 0.25
            
            # Apply gentle high-frequency boost
            sos_high = signal.butter(1, 2000, btype='high', fs=sr, output='sos')
            high_boost = signal.sosfilt(sos_high, audio) * 0.15
            
            # Combine original with enhancements
            enhanced_audio = audio + emphasis + high_boost
            
            print("Applied feminine voice enhancement (frequency shaping)")
            return enhanced_audio
            
        except Exception as e:
            print(f"Error enhancing feminine characteristics: {e}")
            return audio
    
    def apply_alexa_filter(self, audio, sr):
        """Apply digital processing to simulate Alexa's electronic characteristics."""
        try:
            # Apply a slight high-pass filter (removes very low frequencies)
            sos = signal.butter(4, 100, btype='high', fs=sr, output='sos')
            filtered_audio = signal.sosfilt(sos, audio)
            
            # Apply a gentle low-pass filter (slight digital sound)
            sos = signal.butter(6, 8000, btype='low', fs=sr, output='sos')
            filtered_audio = signal.sosfilt(sos, filtered_audio)
            
            # Add very subtle digital artifacts (optional)
            # This simulates the slight compression/processing of digital assistants
            compressed = np.tanh(filtered_audio * 1.2) * 0.9
            
            return compressed
            
        except Exception as e:
            print(f"Error applying Alexa filter: {e}")
            return audio
        """Apply digital processing to simulate Alexa's electronic characteristics."""
        try:
            # Apply a slight high-pass filter (removes very low frequencies)
            sos = signal.butter(4, 100, btype='high', fs=sr, output='sos')
            filtered_audio = signal.sosfilt(sos, audio)
            
            # Apply a gentle low-pass filter (slight digital sound)
            sos = signal.butter(6, 8000, btype='low', fs=sr, output='sos')
            filtered_audio = signal.sosfilt(sos, filtered_audio)
            
            # Add very subtle digital artifacts (optional)
            # This simulates the slight compression/processing of digital assistants
            compressed = np.tanh(filtered_audio * 1.2) * 0.9
            
            return compressed
            
        except Exception as e:
            print(f"Error applying Alexa filter: {e}")
            return audio
    
    def normalize_audio(self, audio):
        """Normalize audio to prevent clipping."""
        max_val = np.max(np.abs(audio))
        if max_val > 0:
            audio = audio / max_val * 0.95  # Leave some headroom
        return audio
    
    def convert_to_alexa_voice(self, input_file, output_file=None):
        """Main function to convert input audio to Alexa-like voice."""
        if output_file is None:
            name, ext = os.path.splitext(input_file)
            output_file = f"{name}_alexa_voice.wav"
        
        print(f"Converting {input_file} to Alexa voice...")
        print("=" * 50)
        
        # Step 1: Load audio
        audio, sr = self.load_audio(input_file)
        if audio is None:
            return False
        
        # Step 2: Modify pitch to Alexa's range
        print("Step 1: Modifying pitch...")
        audio = self.modify_pitch(audio, sr)
        
        # Step 2: Modify formants for voice quality
        print("Step 2: Modifying formants for feminine voice...")
        audio = self.modify_formants(audio, sr)
        
        # Step 3: Enhance feminine characteristics
        print("Step 3: Enhancing feminine voice characteristics...")
        audio = self.enhance_feminine_characteristics(audio, sr)
        
        # Step 4: Adjust speech rate
        print("Step 4: Adjusting speech rate...")
        audio = self.modify_speech_rate(audio, sr)
        
        # Step 5: Apply digital processing filter
        print("Step 5: Applying Alexa-like digital processing...")
        audio = self.apply_alexa_filter(audio, sr)
        
        # Step 6: Normalize
        print("Step 6: Normalizing audio...")
        audio = self.normalize_audio(audio)
        
        # Step 7: Save output
        print(f"Step 7: Saving to {output_file}...")
        try:
            sf.write(output_file, audio, sr)
            print(f"✓ Successfully converted to feminine Alexa voice!")
            print(f"✓ Output saved as: {output_file}")
            return True
        except Exception as e:
            print(f"Error saving output: {e}")
            return False

def main():
    """Command line interface for the Alexa voice converter."""
    parser = argparse.ArgumentParser(description='Convert any voice to Alexa-like voice')
    parser.add_argument('input_file', help='Input audio file (MP3, MPEG, WAV)')
    parser.add_argument('-o', '--output', help='Output file name (default: input_alexa_voice.wav)')
    parser.add_argument('--pitch', type=float, default=200.0, help='Target pitch in Hz (default: 200 for feminine voice)')
    parser.add_argument('--rate', type=float, default=0.95, help='Speech rate factor (default: 0.95)')
    
    args = parser.parse_args()
    
    # Check if input file exists
    if not os.path.exists(args.input_file):
        print(f"Error: Input file '{args.input_file}' not found!")
        return
    
    # Create converter instance
    converter = AlexaVoiceConverter()
    
    # Override default settings if specified
    if args.pitch != 200.0:
        converter.target_f0_mean = args.pitch
    if args.rate != 0.95:
        converter.speech_rate_factor = args.rate
    
    # Convert the voice
    success = converter.convert_to_alexa_voice(args.input_file, args.output)
    
    if success:
        print("\n🎉 Voice conversion completed successfully!")
        print("Your audio now sounds like Alexa!")
    else:
        print("\n❌ Voice conversion failed. Please check the error messages above.")

if __name__ == "__main__":
    main()