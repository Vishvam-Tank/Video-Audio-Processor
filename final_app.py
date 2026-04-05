# import os
# import sys
# import shutil
# import subprocess
# import json
# import random
# from datetime import datetime

# class SimpleVideoProcessor:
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
#     ║           🎬 VIDEO PROCESSING SUITE           ║
#     ║               Guaranteed Working              ║
#     ╚═══════════════════════════════════════════════╝
#         """
#         print(banner)
#         print(f"    Status: {'✅ FFmpeg' if self.ffmpeg_available else '❌ FFmpeg'}")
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

#     def extract_audio_file(self):
#         """Extract audio from local file using FFmpeg"""
#         print("\n" + "="*50)
#         print("🎵 EXTRACT AUDIO FROM FILE")
#         print("="*50)
        
#         video_path = input("Enter video file path: ").strip().strip('"')
        
#         if not os.path.exists(video_path):
#             print("❌ File not found!")
#             return None
            
#         output_file = f"processed/{os.path.basename(video_path)}_audio.mp3"
        
#         if self.ffmpeg_available:
#             # Use FFmpeg
#             cmd = ['ffmpeg', '-i', video_path, '-q:a', '0', '-map', 'a', output_file, '-y']
#             try:
#                 subprocess.run(cmd, check=True, capture_output=True)
#                 size = self.get_file_size(output_file)
#                 print(f"✅ Success: {os.path.basename(output_file)} ({size})")
#                 return output_file
#             except subprocess.CalledProcessError:
#                 print("❌ FFmpeg failed")
#                 return None
#         else:
#             print("❌ FFmpeg not available")
#             return None

#     def remove_noise(self):
#         """Remove noise using FFmpeg"""
#         print("\n" + "="*50)
#         print("🔊 REMOVE BACKGROUND NOISE")
#         print("="*50)
        
#         audio_path = input("Enter audio file path: ").strip().strip('"')
        
#         if not os.path.exists(audio_path):
#             print("❌ File not found!")
#             return None
            
#         if not self.ffmpeg_available:
#             print("❌ FFmpeg not available")
#             return None
            
#         output_file = f"processed/{os.path.basename(audio_path)}_cleaned.mp3"
        
#         # FFmpeg noise reduction
#         cmd = [
#             'ffmpeg', '-i', audio_path,
#             '-af', 'afftdn=nf=-20',
#             '-y', output_file
#         ]
        
#         try:
#             print("🔧 Processing...")
#             subprocess.run(cmd, check=True, capture_output=True)
#             size = self.get_file_size(output_file)
#             print(f"✅ Success: {os.path.basename(output_file)} ({size})")
#             return output_file
#         except subprocess.CalledProcessError:
#             print("❌ Processing failed")
#             return None

#     def generate_content(self):
#         """Generate captions and hashtags"""
#         print("\n" + "="*50)
#         print("📝 GENERATE CAPTIONS & HASHTAGS")
#         print("="*50)
        
#         video_path = input("Enter video file path: ").strip().strip('"')
        
#         if not os.path.exists(video_path):
#             print("❌ File not found!")
#             return
            
#         filename = os.path.basename(video_path)
        
#         # Content analysis from filename
#         categories = {
#             'nature': ['nature', 'landscape', 'mountain', 'beach', 'sunset'],
#             'tech': ['tech', 'computer', 'code', 'programming', 'gadget'],
#             'music': ['music', 'song', 'concert', 'instrument', 'beat'],
#             'food': ['food', 'cooking', 'recipe', 'meal', 'delicious'],
#             'travel': ['travel', 'adventure', 'explore', 'journey'],
#             'sports': ['sports', 'fitness', 'workout', 'game', 'athlete']
#         }
        
#         filename_lower = filename.lower()
#         detected = []
        
#         for category, keywords in categories.items():
#             if any(keyword in filename_lower for keyword in keywords):
#                 detected.append(category)
                
#         if not detected:
#             detected = ['video', 'content']
        
#         # Captions
#         captions = [
#             f"Check out this amazing {detected[0]} content! 🎬",
#             f"Just created this stunning {detected[0]} video! ✨", 
#             f"Watch this incredible {detected[0]} moment! 📹",
#             f"This {detected[0]} video is absolutely mind-blowing! 💥",
#             f"Captured something special in this {detected[0]} footage! 🎥"
#         ]
        
#         # Hashtags
#         hashtags = {
#             'nature': ['#Nature', '#Beautiful', '#Landscape', '#Outdoors'],
#             'tech': ['#Technology', '#Tech', '#Innovation', '#Future'],
#             'music': ['#Music', '#Song', '#Artist', '#Melody'],
#             'food': ['#Food', '#Delicious', '#Cooking', '#Foodie'],
#             'travel': ['#Travel', '#Adventure', '#Explore', '#Wanderlust'],
#             'sports': ['#Sports', '#Fitness', '#Workout', '#Game'],
#             'video': ['#Video', '#Content', '#Creator', '#Viral']
#         }
        
#         selected_hashtags = []
#         for category in detected[:2]:
#             selected_hashtags.extend(hashtags.get(category, hashtags['video']))
        
#         selected_hashtags.extend(['#FYP', '#ForYou', '#Trending', '#Explore'])
#         final_hashtags = list(dict.fromkeys(selected_hashtags))[:15]
        
#         caption = random.choice(captions)
        
#         print("\n🎉 GENERATED CONTENT:")
#         print("="*40)
#         print(f"📝 CAPTION:\n{caption}\n")
#         print(f"🏷️ HASHTAGS:\n{' '.join(final_hashtags)}")
#         print("="*40)
        
#         # Save to file
#         output_file = f"exports/{filename}_content.txt"
#         with open(output_file, 'w', encoding='utf-8') as f:
#             f.write(f"Caption: {caption}\n\n")
#             f.write(f"Hashtags: {' '.join(final_hashtags)}\n")
#             f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n")
        
#         print(f"💾 Saved to: {output_file}")
#         return caption, final_hashtags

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

#     def main_menu(self):
#         """Main menu"""
#         self.clear_screen()
#         self.print_banner()
        
#         while True:
#             print("Choose an option:")
#             print("1. 🎵 Extract Audio from URL")
#             print("2. 🎵 Extract Audio from File") 
#             print("3. 🔊 Remove Background Noise")
#             print("4. 📝 Generate Captions & Hashtags")
#             print("5. 📁 Show My Files")
#             print("6. 🚪 Exit")
#             print()
            
#             choice = input("Enter choice (1-6): ").strip()
            
#             if choice == "1":
#                 self.extract_audio_url()
#             elif choice == "2":
#                 self.extract_audio_file()
#             elif choice == "3":
#                 self.remove_noise()
#             elif choice == "4":
#                 self.generate_content()
#             elif choice == "5":
#                 self.show_files()
#             elif choice == "6":
#                 print("\n🎉 Thanks for using Video Processor!")
#                 break
#             else:
#                 print("❌ Invalid choice!")
            
#             if choice != "6":
#                 input("\nPress Enter to continue...")
#                 self.clear_screen()
#                 self.print_banner()

# def main():
#     """Main function"""
#     try:
#         processor = SimpleVideoProcessor()
#         processor.main_menu()
#     except KeyboardInterrupt:
#         print("\n\n👋 Goodbye!")
#     except Exception as e:
#         print(f"\n❌ Error: {e}")

# if __name__ == "__main__":
#     main()
