# import os
# import sys
# import shutil
# import subprocess
# import json
# import random
# from datetime import datetime

# # Try to import advanced packages
# try:
#     import librosa
#     import soundfile as sf
#     import noisereduce as nr
#     ADVANCED_AUDIO_AVAILABLE = True
# except ImportError:
#     ADVANCED_AUDIO_AVAILABLE = False

# class AdvancedAudioProcessor:
#     def __init__(self):
#         self.setup_directories()
#         self.ffmpeg_available = self.check_ffmpeg()
        
#     def setup_directories(self):
#         """Create necessary directories"""
#         for directory in ['downloads', 'processed', 'exports']:
#             os.makedirs(directory, exist_ok=True)
    
#     def check_ffmpeg(self):
#         """Check if FFmpeg is available"""
#         return shutil.which("ffmpeg") is not None
    
#     def clear_screen(self):
#         os.system('cls' if os.name == 'nt' else 'clear')
    
#     def print_banner(self):
#         banner = """
#     ╔═══════════════════════════════════════════════╗
#     ║           🎬 ADVANCED AUDIO PROCESSOR         ║
#     ║               AI-Powered Edition              ║
#     ╚═══════════════════════════════════════════════╝
#         """
#         print(banner)
#         print(f"    Status: {'✅ FFmpeg' if self.ffmpeg_available else '❌ FFmpeg'}")
#         print(f"    AI Audio: {'✅ Available' if ADVANCED_AUDIO_AVAILABLE else '❌ Not Available'}")
#         print()

#     def get_file_size(self, file_path):
#         """Get readable file size"""
#         size = os.path.getsize(file_path)
#         for unit in ['B', 'KB', 'MB', 'GB']:
#             if size < 1024.0:
#                 return f"{size:.1f} {unit}"
#             size /= 1024.0
#         return f"{size:.1f} TB"

#     def extract_audio_url(self):
#         """Extract audio from URL using yt-dlp"""
#         try:
#             import yt_dlp
            
#             print("\n" + "="*50)
#             print("🎵 EXTRACT AUDIO FROM URL")
#             print("="*50)
            
#             url = input("Enter video URL: ").strip()
            
#             ydl_opts = {
#                 'format': 'bestaudio/best',
#                 'outtmpl': 'downloads/%(title)s.%(ext)s',
#                 'postprocessors': [{
#                     'key': 'FFmpegExtractAudio',
#                     'preferredcodec': 'mp3',
#                     'preferredquality': '192',
#                 }],
#             }
            
#             print("📥 Downloading...")
#             with yt_dlp.YoutubeDL(ydl_opts) as ydl:
#                 info = ydl.extract_info(url, download=True)
#                 filename = ydl.prepare_filename(info)
#                 mp3_file = os.path.splitext(filename)[0] + '.mp3'
            
#             size = self.get_file_size(mp3_file)
#             print(f"✅ Success: {os.path.basename(mp3_file)} ({size})")
#             return mp3_file
            
#         except Exception as e:
#             print(f"❌ Error: {e}")
#             return None

#     def remove_noise_basic(self):
#         """Remove noise using FFmpeg"""
#         print("\n" + "="*50)
#         print("🔊 REMOVE NOISE (BASIC - FFmpeg)")
#         print("="*50)
        
#         audio_path = input("Enter audio file path: ").strip().strip('"')
        
#         if not os.path.exists(audio_path):
#             print("❌ File not found!")
#             return None
            
#         if not self.ffmpeg_available:
#             print("❌ FFmpeg not available")
#             return None
            
#         output_file = f"processed/{os.path.basename(audio_path)}_cleaned_basic.mp3"
        
#         # FFmpeg noise reduction
#         cmd = [
#             'ffmpeg', '-i', audio_path,
#             '-af', 'afftdn=nf=-20',
#             '-y', output_file
#         ]
        
#         try:
#             print("🔧 Processing with FFmpeg...")
#             subprocess.run(cmd, check=True, capture_output=True)
#             size = self.get_file_size(output_file)
#             print(f"✅ Success: {os.path.basename(output_file)} ({size})")
#             return output_file
#         except subprocess.CalledProcessError:
#             print("❌ FFmpeg processing failed")
#             return None

#     def remove_noise_ai(self):
#         """Remove noise using AI"""
#         if not ADVANCED_AUDIO_AVAILABLE:
#             print("❌ AI audio processing not available")
#             print("Install: pip install librosa soundfile noisereduce")
#             return None
            
#         print("\n" + "="*50)
#         print("🔊 REMOVE NOISE (AI POWERED)")
#         print("="*50)
        
#         audio_path = input("Enter audio file path: ").strip().strip('"')
        
#         if not os.path.exists(audio_path):
#             print("❌ File not found!")
#             return None
            
#         print("Choose AI noise reduction strength:")
#         print("1. Light (preserves voice quality)")
#         print("2. Medium (balanced)")
#         print("3. Strong (maximum noise removal)")
        
#         choice = input("Enter choice (1-3): ").strip()
#         strength_map = {'1': 0.3, '2': 0.6, '3': 0.9}
#         strength = strength_map.get(choice, 0.6)
        
#         output_file = f"processed/{os.path.basename(audio_path)}_cleaned_ai.mp3"
        
#         try:
#             print("🔊 Loading audio file...")
#             # Load audio with original sample rate
#             audio_data, sample_rate = librosa.load(audio_path, sr=None)
            
#             print(f"🤖 Applying AI noise reduction (strength: {strength})...")
#             # Apply AI-powered noise reduction
#             cleaned_audio = nr.reduce_noise(
#                 y=audio_data,
#                 sr=sample_rate,
#                 prop_decrease=strength,
#                 stationary=True,
#                 n_fft=1024,
#                 hop_length=256
#             )
            
#             print("💾 Saving cleaned audio...")
#             # Save the result
#             sf.write(output_file, cleaned_audio, sample_rate)
            
#             size = self.get_file_size(output_file)
#             print(f"✅ AI Noise Removal Complete!")
#             print(f"📁 File: {os.path.basename(output_file)}")
#             print(f"📊 Size: {size}")
#             print(f"🎯 Strength: {strength}")
            
#             return output_file
            
#         except Exception as e:
#             print(f"❌ AI processing failed: {e}")
#             return None

#     def compare_noise_methods(self):
#         """Compare basic vs AI noise removal"""
#         print("\n" + "="*50)
#         print("🔊 COMPARE NOISE REMOVAL METHODS")
#         print("="*50)
        
#         audio_path = input("Enter audio file path: ").strip().strip('"')
        
#         if not os.path.exists(audio_path):
#             print("❌ File not found!")
#             return
            
#         print("🔄 Processing with both methods...")
        
#         # Process with basic method
#         basic_result = self.remove_noise_basic()

#         # Process with AI method
#         ai_result = self.remove_noise_ai()
        
#         if basic_result and ai_result:
#             print("\n🎉 COMPARISON COMPLETE:")
#             print("="*30)
#             print("🔧 Basic (FFmpeg):")
#             print(f"   File: {os.path.basename(basic_result)}")
#             print(f"   Size: {self.get_file_size(basic_result)}")
#             print("🤖 AI (Advanced):")
#             print(f"   File: {os.path.basename(ai_result)}")
#             print(f"   Size: {self.get_file_size(ai_result)}")
#             print("\n💡 Recommendation: Try both and see which sounds better!")
            
#         elif basic_result:
#             print("\n✅ Basic method completed successfully")
#         elif ai_result:
#             print("\n✅ AI method completed successfully")
#         else:
#             print("\n❌ Both methods failed")

#     def show_files(self):
#         """Show all processed files"""
#         print("\n" + "="*50)
#         print("📁 YOUR FILES")
#         print("="*50)
        
#         for folder in ['downloads', 'processed', 'exports']:
#             if os.path.exists(folder) and os.listdir(folder):
#                 print(f"\n📂 {folder.upper()}:")
#                 for file in os.listdir(folder):
#                     path = os.path.join(folder, file)
#                     size = self.get_file_size(path)
#                     print(f"  📄 {file} ({size})")

#     def audio_analysis(self):
#         """Analyze audio file properties"""
#         if not ADVANCED_AUDIO_AVAILABLE:
#             print("❌ AI audio analysis not available")
#             return
            
#         print("\n" + "="*50)
#         print("📊 AUDIO FILE ANALYSIS")
#         print("="*50)
        
#         audio_path = input("Enter audio file path: ").strip().strip('"')
        
#         if not os.path.exists(audio_path):
#             print("❌ File not found!")
#             return
            
#         try:
#             print("🔍 Analyzing audio file...")
#             audio_data, sample_rate = librosa.load(audio_path, sr=None)
            
#             duration = len(audio_data) / sample_rate
#             file_size = self.get_file_size(audio_path)
            
#             # Basic analysis
#             print(f"\n📊 AUDIO ANALYSIS REPORT:")
#             print("="*30)
#             print(f"📁 File: {os.path.basename(audio_path)}")
#             print(f"📦 Size: {file_size}")
#             print(f"⏱️ Duration: {duration:.2f} seconds")
#             print(f"🎵 Sample Rate: {sample_rate} Hz")
#             print(f"🔊 Channels: Mono")
#             print(f"📈 Samples: {len(audio_data):,}")
            
#         except Exception as e:
#             print(f"❌ Analysis failed: {e}")

#     def main_menu(self):
#         """Main menu"""
#         self.clear_screen()
#         self.print_banner()
        
#         while True:
#             print("Choose an option:")
#             print("1. 🎵 Extract Audio from URL")
#             print("2. 🔊 Remove Noise (Basic - FFmpeg)")
#             if ADVANCED_AUDIO_AVAILABLE:
#                 print("3. 🔊 Remove Noise (AI Powered)")
#                 print("4. 🔄 Compare Noise Removal Methods")
#                 print("5. 📊 Analyze Audio File")
#                 print("6. 📁 Show My Files")
#                 print("7. 🚪 Exit")
#             else:
#                 print("3. 🔊 Remove Noise (AI) [UNAVAILABLE]")
#                 print("4. Advanced Features [UNAVAILABLE]")
#                 print("5. 📁 Show My Files")
#                 print("6. 🚪 Exit")
#             print()
            
#             choice = input("Enter choice: ").strip()
            
#             if choice == "1":
#                 self.extract_audio_url()
#             elif choice == "2":
#                 self.remove_noise_basic()
#             elif choice == "3" and ADVANCED_AUDIO_AVAILABLE:
#                 self.remove_noise_ai()
#             elif choice == "4" and ADVANCED_AUDIO_AVAILABLE:
#                 self.compare_noise_methods()
#             elif choice == "5" and ADVANCED_AUDIO_AVAILABLE:
#                 self.audio_analysis()
#             elif (choice == "5" and not ADVANCED_AUDIO_AVAILABLE) or (choice == "6" and ADVANCED_AUDIO_AVAILABLE):
#                 self.show_files()
#             elif (choice == "6" and not ADVANCED_AUDIO_AVAILABLE) or (choice == "7" and ADVANCED_AUDIO_AVAILABLE):
#                 print("\n🎉 Thanks for using Advanced Audio Processor!")
#                 break
#             else:
#                 print("❌ Invalid choice!")
            
#             input("\nPress Enter to continue...")
#             self.clear_screen()
#             self.print_banner()

# def main():
#     """Main function"""
#     try:
#         processor = AdvancedAudioProcessor()
#         processor.main_menu()
#     except KeyboardInterrupt:
#         print("\n\n👋 Goodbye!")
#     except Exception as e:
#         print(f"\n❌ Error: {e}")

# if __name__ == "__main__":
#     main()