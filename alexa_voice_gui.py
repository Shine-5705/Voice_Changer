#!/usr/bin/env python3
"""
Alexa Voice Converter GUI
Easy-to-use interface for converting any voice to Alexa-like voice.
"""

import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import threading
import os
from alexa_voice_converter import AlexaVoiceConverter

class AlexaVoiceGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Alexa Voice Converter")
        self.root.geometry("600x400")
        self.root.configure(bg='#f0f0f0')
        
        # Initialize converter
        self.converter = AlexaVoiceConverter()
        self.input_file = None
        self.output_file = None
        
        self.setup_ui()
    
    def setup_ui(self):
        """Set up the user interface."""
        # Title
        title_label = tk.Label(self.root, text="🗣️ Alexa Voice Converter", 
                              font=("Arial", 20, "bold"), 
                              bg='#f0f0f0', fg='#2c3e50')
        title_label.pack(pady=20)
        
        # Subtitle
        subtitle_label = tk.Label(self.root, text="Transform any voice into Alexa's voice!", 
                                 font=("Arial", 12), 
                                 bg='#f0f0f0', fg='#7f8c8d')
        subtitle_label.pack(pady=(0, 30))
        
        # Main frame
        main_frame = tk.Frame(self.root, bg='#f0f0f0')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=40, pady=20)
        
        # Input file selection
        input_frame = tk.Frame(main_frame, bg='#f0f0f0')
        input_frame.pack(fill=tk.X, pady=(0, 20))
        
        tk.Label(input_frame, text="Select Input Audio File:", 
                font=("Arial", 12, "bold"), bg='#f0f0f0').pack(anchor='w')
        
        input_button_frame = tk.Frame(input_frame, bg='#f0f0f0')
        input_button_frame.pack(fill=tk.X, pady=(5, 0))
        
        self.input_label = tk.Label(input_button_frame, text="No file selected", 
                                   font=("Arial", 10), bg='#ecf0f1', 
                                   relief=tk.SUNKEN, anchor='w', padx=10, pady=5)
        self.input_label.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        
        input_button = tk.Button(input_button_frame, text="Browse", 
                                command=self.select_input_file,
                                bg='#3498db', fg='white', font=("Arial", 10, "bold"),
                                padx=20, pady=5)
        input_button.pack(side=tk.RIGHT)
        
        # Settings frame
        settings_frame = tk.LabelFrame(main_frame, text="Voice Settings", 
                                      font=("Arial", 12, "bold"), 
                                      bg='#f0f0f0', padx=10, pady=10)
        settings_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Pitch setting
        pitch_frame = tk.Frame(settings_frame, bg='#f0f0f0')
        pitch_frame.pack(fill=tk.X, pady=5)
        
        tk.Label(pitch_frame, text="Pitch (Hz):", font=("Arial", 10), 
                bg='#f0f0f0').pack(side=tk.LEFT)
        
        self.pitch_var = tk.DoubleVar(value=200.0)
        pitch_spinbox = tk.Spinbox(pitch_frame, from_=160, to=250, increment=5,
                                  textvariable=self.pitch_var, width=10)
        pitch_spinbox.pack(side=tk.LEFT, padx=(10, 0))
        
        tk.Label(pitch_frame, text="(Higher = more feminine, Lower = deeper)", 
                font=("Arial", 9), fg='#7f8c8d', bg='#f0f0f0').pack(side=tk.LEFT, padx=(10, 0))
        
        # Speech rate setting
        rate_frame = tk.Frame(settings_frame, bg='#f0f0f0')
        rate_frame.pack(fill=tk.X, pady=5)
        
        tk.Label(rate_frame, text="Speech Rate:", font=("Arial", 10), 
                bg='#f0f0f0').pack(side=tk.LEFT)
        
        self.rate_var = tk.DoubleVar(value=0.95)
        rate_spinbox = tk.Spinbox(rate_frame, from_=0.7, to=1.3, increment=0.05,
                                 textvariable=self.rate_var, width=10, format="%.2f")
        rate_spinbox.pack(side=tk.LEFT, padx=(10, 0))
        
        tk.Label(rate_frame, text="(Lower = slower, Higher = faster)", 
                font=("Arial", 9), fg='#7f8c8d', bg='#f0f0f0').pack(side=tk.LEFT, padx=(10, 0))
        
        # Convert button
        convert_frame = tk.Frame(main_frame, bg='#f0f0f0')
        convert_frame.pack(fill=tk.X, pady=20)
        
        self.convert_button = tk.Button(convert_frame, text="🎭 Convert to Alexa Voice", 
                                       command=self.start_conversion,
                                       bg='#e74c3c', fg='white', 
                                       font=("Arial", 14, "bold"),
                                       padx=30, pady=10, state=tk.DISABLED)
        self.convert_button.pack()
        
        # Progress bar
        self.progress = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress.pack(fill=tk.X, pady=(20, 0))
        self.progress.pack_forget()  # Hide initially
        
        # Status label
        self.status_label = tk.Label(main_frame, text="Select an audio file to get started", 
                                    font=("Arial", 10), bg='#f0f0f0', fg='#7f8c8d')
        self.status_label.pack(pady=(10, 0))
    
    def select_input_file(self):
        """Open file dialog to select input audio file."""
        file_types = [
            ("Audio files", "*.mp3 *.mpeg *.wav *.m4a *.flac"),
            ("MP3 files", "*.mp3"),
            ("MPEG files", "*.mpeg"),
            ("WAV files", "*.wav"),
            ("All files", "*.*")
        ]
        
        filename = filedialog.askopenfilename(
            title="Select Audio File",
            filetypes=file_types
        )
        
        if filename:
            self.input_file = filename
            # Show just the filename, not the full path
            display_name = os.path.basename(filename)
            self.input_label.config(text=display_name)
            self.convert_button.config(state=tk.NORMAL)
            self.status_label.config(text="File selected! Ready to convert.")
            
            # Generate output filename
            name, ext = os.path.splitext(filename)
            self.output_file = f"{name}_alexa_voice.wav"
    
    def start_conversion(self):
        """Start the voice conversion in a separate thread."""
        if not self.input_file:
            messagebox.showerror("Error", "Please select an input file first!")
            return
        
        # Disable convert button and show progress
        self.convert_button.config(state=tk.DISABLED)
        self.progress.pack(fill=tk.X, pady=(20, 0))
        self.progress.start()
        self.status_label.config(text="Converting voice... This may take a few minutes.")
        
        # Update converter settings
        self.converter.target_f0_mean = self.pitch_var.get()
        self.converter.speech_rate_factor = self.rate_var.get()
        
        # Start conversion in separate thread
        thread = threading.Thread(target=self.perform_conversion)
        thread.daemon = True
        thread.start()
    
    def perform_conversion(self):
        """Perform the actual voice conversion."""
        try:
            success = self.converter.convert_to_alexa_voice(self.input_file, self.output_file)
            
            # Update UI in main thread
            self.root.after(0, self.conversion_complete, success)
            
        except Exception as e:
            self.root.after(0, self.conversion_error, str(e))
    
    def conversion_complete(self, success):
        """Handle conversion completion."""
        self.progress.stop()
        self.progress.pack_forget()
        self.convert_button.config(state=tk.NORMAL)
        
        if success:
            self.status_label.config(text=f"✅ Conversion successful! Saved as: {os.path.basename(self.output_file)}")
            
            # Ask if user wants to play the result
            result = messagebox.askyesno("Success!", 
                                       f"Voice conversion completed!\n\n"
                                       f"Output saved as:\n{self.output_file}\n\n"
                                       f"Would you like to open the output folder?")
            if result:
                # Open the folder containing the output file
                folder_path = os.path.dirname(self.output_file)
                os.startfile(folder_path)
        else:
            self.status_label.config(text="❌ Conversion failed. Please check your input file.")
            messagebox.showerror("Error", "Voice conversion failed. Please check your input file and try again.")
    
    def conversion_error(self, error_msg):
        """Handle conversion error."""
        self.progress.stop()
        self.progress.pack_forget()
        self.convert_button.config(state=tk.NORMAL)
        self.status_label.config(text="❌ Conversion failed due to an error.")
        messagebox.showerror("Error", f"An error occurred during conversion:\n\n{error_msg}")

def main():
    """Run the GUI application."""
    root = tk.Tk()
    app = AlexaVoiceGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()