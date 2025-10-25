#!/usr/bin/env python3
"""
Batch Alexa Voice Converter GUI
Easy interface for converting multiple audio files to consistent Alexa voice.
"""

import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import threading
import os
from pathlib import Path
import time
from batch_alexa_converter import BatchAlexaConverter

class BatchAlexaGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Batch Alexa Voice Converter")
        self.root.geometry("700x600")
        self.root.configure(bg='#f0f0f0')
        
        # Initialize converter
        self.batch_converter = BatchAlexaConverter()
        self.input_files = []
        self.output_dir = None
        
        self.setup_ui()
    
    def setup_ui(self):
        """Set up the user interface."""
        # Title
        title_label = tk.Label(self.root, text="🎭 Batch Alexa Voice Converter", 
                              font=("Arial", 20, "bold"), 
                              bg='#f0f0f0', fg='#2c3e50')
        title_label.pack(pady=20)
        
        # Subtitle
        subtitle_label = tk.Label(self.root, text="Convert multiple voices to the same consistent Alexa female voice!", 
                                 font=("Arial", 12), 
                                 bg='#f0f0f0', fg='#7f8c8d')
        subtitle_label.pack(pady=(0, 20))
        
        # Main frame
        main_frame = tk.Frame(self.root, bg='#f0f0f0')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=20)
        
        # Input files selection
        input_frame = tk.LabelFrame(main_frame, text="Select Audio Files", 
                                   font=("Arial", 12, "bold"), 
                                   bg='#f0f0f0', padx=10, pady=10)
        input_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 15))
        
        # Buttons frame
        buttons_frame = tk.Frame(input_frame, bg='#f0f0f0')
        buttons_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Add files button
        add_files_btn = tk.Button(buttons_frame, text="📁 Add Files", 
                                 command=self.add_files,
                                 bg='#3498db', fg='white', font=("Arial", 10, "bold"),
                                 padx=15, pady=5)
        add_files_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        # Add folder button
        add_folder_btn = tk.Button(buttons_frame, text="📂 Add Folder", 
                                  command=self.add_folder,
                                  bg='#2980b9', fg='white', font=("Arial", 10, "bold"),
                                  padx=15, pady=5)
        add_folder_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        # Clear button
        clear_btn = tk.Button(buttons_frame, text="🗑️ Clear All", 
                             command=self.clear_files,
                             bg='#e74c3c', fg='white', font=("Arial", 10, "bold"),
                             padx=15, pady=5)
        clear_btn.pack(side=tk.RIGHT)
        
        # Files listbox with scrollbar
        list_frame = tk.Frame(input_frame, bg='#f0f0f0')
        list_frame.pack(fill=tk.BOTH, expand=True)
        
        self.files_listbox = tk.Listbox(list_frame, font=("Arial", 9), 
                                       selectmode=tk.EXTENDED)
        scrollbar = tk.Scrollbar(list_frame, orient=tk.VERTICAL)
        self.files_listbox.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.files_listbox.yview)
        
        self.files_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Output directory selection
        output_frame = tk.LabelFrame(main_frame, text="Output Settings", 
                                    font=("Arial", 12, "bold"), 
                                    bg='#f0f0f0', padx=10, pady=10)
        output_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Output directory
        output_dir_frame = tk.Frame(output_frame, bg='#f0f0f0')
        output_dir_frame.pack(fill=tk.X, pady=5)
        
        tk.Label(output_dir_frame, text="Output Directory:", 
                font=("Arial", 10, "bold"), bg='#f0f0f0').pack(anchor='w')
        
        output_selection_frame = tk.Frame(output_dir_frame, bg='#f0f0f0')
        output_selection_frame.pack(fill=tk.X, pady=(5, 0))
        
        self.output_label = tk.Label(output_selection_frame, text="Same as input files", 
                                    font=("Arial", 10), bg='#ecf0f1', 
                                    relief=tk.SUNKEN, anchor='w', padx=10, pady=5)
        self.output_label.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        
        output_btn = tk.Button(output_selection_frame, text="Browse", 
                              command=self.select_output_dir,
                              bg='#95a5a6', fg='white', font=("Arial", 10, "bold"),
                              padx=15, pady=5)
        output_btn.pack(side=tk.RIGHT)
        
        # Settings frame
        settings_frame = tk.LabelFrame(main_frame, text="Alexa Voice Settings", 
                                      font=("Arial", 12, "bold"), 
                                      bg='#f0f0f0', padx=10, pady=10)
        settings_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Settings info
        info_label = tk.Label(settings_frame, 
                             text="These settings ensure all outputs have the same consistent Alexa female voice", 
                             font=("Arial", 9), fg='#7f8c8d', bg='#f0f0f0')
        info_label.pack(anchor='w', pady=(0, 10))
        
        # Settings grid
        settings_grid = tk.Frame(settings_frame, bg='#f0f0f0')
        settings_grid.pack(fill=tk.X)
        
        # Pitch setting
        tk.Label(settings_grid, text="Pitch (Hz):", font=("Arial", 10), 
                bg='#f0f0f0').grid(row=0, column=0, sticky='w', padx=(0, 10))
        
        self.pitch_var = tk.DoubleVar(value=200.0)
        pitch_spinbox = tk.Spinbox(settings_grid, from_=180, to=220, increment=5,
                                  textvariable=self.pitch_var, width=8)
        pitch_spinbox.grid(row=0, column=1, sticky='w', padx=(0, 20))
        
        tk.Label(settings_grid, text="(Optimized for feminine Alexa voice)", 
                font=("Arial", 9), fg='#7f8c8d', bg='#f0f0f0').grid(row=0, column=2, sticky='w')
        
        # Speech rate setting
        tk.Label(settings_grid, text="Speech Rate:", font=("Arial", 10), 
                bg='#f0f0f0').grid(row=1, column=0, sticky='w', padx=(0, 10), pady=(5, 0))
        
        self.rate_var = tk.DoubleVar(value=0.95)
        rate_spinbox = tk.Spinbox(settings_grid, from_=0.8, to=1.1, increment=0.05,
                                 textvariable=self.rate_var, width=8, format="%.2f")
        rate_spinbox.grid(row=1, column=1, sticky='w', padx=(0, 20), pady=(5, 0))
        
        tk.Label(settings_grid, text="(Consistent speech timing)", 
                font=("Arial", 9), fg='#7f8c8d', bg='#f0f0f0').grid(row=1, column=2, sticky='w', pady=(5, 0))
        
        # Convert button and progress
        convert_frame = tk.Frame(main_frame, bg='#f0f0f0')
        convert_frame.pack(fill=tk.X, pady=15)
        
        self.convert_button = tk.Button(convert_frame, text="🎭 Convert All to Alexa Voice", 
                                       command=self.start_batch_conversion,
                                       bg='#e74c3c', fg='white', 
                                       font=("Arial", 14, "bold"),
                                       padx=30, pady=10, state=tk.DISABLED)
        self.convert_button.pack()
        
        # Progress frame
        progress_frame = tk.Frame(main_frame, bg='#f0f0f0')
        progress_frame.pack(fill=tk.X, pady=(10, 0))
        
        self.progress = ttk.Progressbar(progress_frame, mode='determinate')
        self.progress.pack(fill=tk.X, pady=(0, 5))
        self.progress.pack_forget()  # Hide initially
        
        self.progress_label = tk.Label(progress_frame, text="", 
                                      font=("Arial", 10), bg='#f0f0f0', fg='#7f8c8d')
        self.progress_label.pack()
        self.progress_label.pack_forget()  # Hide initially
        
        # Status label
        self.status_label = tk.Label(main_frame, text="Add audio files to get started", 
                                    font=("Arial", 10), bg='#f0f0f0', fg='#7f8c8d')
        self.status_label.pack(pady=(10, 0))
    
    def add_files(self):
        """Add individual audio files."""
        file_types = [
            ("Audio files", "*.mp3 *.mpeg *.wav *.m4a *.flac *.ogg *.aac"),
            ("MP3 files", "*.mp3"),
            ("MPEG files", "*.mpeg"),
            ("WAV files", "*.wav"),
            ("All files", "*.*")
        ]
        
        filenames = filedialog.askopenfilenames(
            title="Select Audio Files",
            filetypes=file_types
        )
        
        for filename in filenames:
            if filename not in self.input_files:
                self.input_files.append(filename)
                self.files_listbox.insert(tk.END, os.path.basename(filename))
        
        self.update_ui_state()
    
    def add_folder(self):
        """Add all audio files from a folder."""
        folder = filedialog.askdirectory(title="Select Folder with Audio Files")
        
        if folder:
            # Find all audio files in folder
            audio_extensions = ['.mp3', '.mpeg', '.wav', '.m4a', '.flac', '.ogg', '.aac']
            audio_files = []
            
            for ext in audio_extensions:
                for file_path in Path(folder).rglob(f"*{ext}"):
                    audio_files.append(str(file_path))
                for file_path in Path(folder).rglob(f"*{ext.upper()}"):
                    audio_files.append(str(file_path))
            
            # Add unique files
            new_files = 0
            for file_path in sorted(set(audio_files)):
                if file_path not in self.input_files:
                    self.input_files.append(file_path)
                    self.files_listbox.insert(tk.END, os.path.basename(file_path))
                    new_files += 1
            
            if new_files > 0:
                self.status_label.config(text=f"Added {new_files} audio files from folder")
            else:
                self.status_label.config(text="No new audio files found in folder")
        
        self.update_ui_state()
    
    def clear_files(self):
        """Clear all selected files."""
        self.input_files.clear()
        self.files_listbox.delete(0, tk.END)
        self.update_ui_state()
    
    def select_output_dir(self):
        """Select output directory."""
        folder = filedialog.askdirectory(title="Select Output Directory")
        
        if folder:
            self.output_dir = folder
            self.output_label.config(text=folder)
        else:
            self.output_dir = None
            self.output_label.config(text="Same as input files")
    
    def update_ui_state(self):
        """Update UI based on current state."""
        if self.input_files:
            self.convert_button.config(state=tk.NORMAL)
            self.status_label.config(text=f"Ready to convert {len(self.input_files)} files to Alexa voice")
        else:
            self.convert_button.config(state=tk.DISABLED)
            self.status_label.config(text="Add audio files to get started")
    
    def start_batch_conversion(self):
        """Start batch conversion in separate thread."""
        if not self.input_files:
            messagebox.showerror("Error", "Please add audio files first!")
            return
        
        # Update converter settings
        self.batch_converter.converter.target_f0_mean = self.pitch_var.get()
        self.batch_converter.converter.speech_rate_factor = self.rate_var.get()
        
        # Disable UI during conversion
        self.convert_button.config(state=tk.DISABLED)
        self.progress.pack(fill=tk.X, pady=(0, 5))
        self.progress_label.pack()
        self.progress.config(maximum=len(self.input_files), value=0)
        self.progress_label.config(text="Starting conversion...")
        
        # Start conversion thread
        thread = threading.Thread(target=self.perform_batch_conversion)
        thread.daemon = True
        thread.start()
    
    def perform_batch_conversion(self):
        """Perform batch conversion."""
        try:
            total_files = len(self.input_files)
            successful = 0
            failed = 0
            
            for i, input_file in enumerate(self.input_files):
                # Update progress
                self.root.after(0, self.update_progress, i, 
                              f"Converting {os.path.basename(input_file)}...")
                
                # Create output filename
                if self.output_dir:
                    output_file = self.batch_converter.create_output_filename(
                        input_file, self.output_dir)
                else:
                    output_file = self.batch_converter.create_output_filename(input_file)
                
                # Convert file
                success = self.batch_converter.convert_single_file(
                    input_file, output_file, show_progress=False)
                
                if success:
                    successful += 1
                else:
                    failed += 1
            
            # Conversion complete
            self.root.after(0, self.batch_conversion_complete, successful, failed)
            
        except Exception as e:
            self.root.after(0, self.batch_conversion_error, str(e))
    
    def update_progress(self, current, status):
        """Update progress bar and status."""
        self.progress.config(value=current)
        self.progress_label.config(text=status)
    
    def batch_conversion_complete(self, successful, failed):
        """Handle batch conversion completion."""
        total = successful + failed
        
        # Hide progress
        self.progress.pack_forget()
        self.progress_label.pack_forget()
        
        # Enable convert button
        self.convert_button.config(state=tk.NORMAL)
        
        # Show results
        if successful == total:
            self.status_label.config(text=f"✅ All {total} files converted successfully!")
            messagebox.showinfo("Success!", 
                               f"🎉 Batch conversion completed!\n\n"
                               f"✅ Successfully converted: {successful} files\n"
                               f"All files now have the same consistent Alexa female voice!")
        else:
            self.status_label.config(text=f"⚠️ Converted {successful}/{total} files")
            messagebox.showwarning("Partial Success", 
                                 f"Batch conversion completed with some issues:\n\n"
                                 f"✅ Successfully converted: {successful} files\n"
                                 f"❌ Failed: {failed} files\n\n"
                                 f"Successfully converted files have consistent Alexa voice.")
    
    def batch_conversion_error(self, error_msg):
        """Handle batch conversion error."""
        self.progress.pack_forget()
        self.progress_label.pack_forget()
        self.convert_button.config(state=tk.NORMAL)
        self.status_label.config(text="❌ Batch conversion failed")
        messagebox.showerror("Error", f"Batch conversion failed:\n\n{error_msg}")

def main():
    """Run the batch GUI application."""
    root = tk.Tk()
    app = BatchAlexaGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()