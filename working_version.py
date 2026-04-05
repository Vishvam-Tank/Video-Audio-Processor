# import os
# import sys
# import shutil
# import subprocess
# from urllib.request import urlretrieve
# import json

# def setup_environment():
#     """Set up environment"""
#     ffmpeg_path = shutil.which("ffmpeg")
#     if ffmpeg_path:
#         ffmpeg_dir = os.path.dirname(ffmpeg_path)
#         os.environ['PATH'] = ffmpeg_dir + os.pathsep + os.environ['PATH']
#         print(f"✅ FFmpeg configured: {ffmpeg_path}")
#         return True
#     else:
#         print("❌ FFmpeg not found in PATH")
#         return False

# def clear_screen():
#     os.system('cls' if os.name == 'nt' else 'clear')

# def print_banner():
#     banner = """
#     ╔═══════════════════════════════════════════════╗
#     ║            VIDEO PROCESSING TOOLKIT           ║
#     ║              Working Version 1.0              ║
#     ╚═══════════════════════════════════════════════╝
#     """
#     print(banner)

# def extract_audio():
#     """Audio extraction from URLs"""
#     try:
#         import yt_dlp
        
#         print("\n" + "="*50)
#         print("🎵 AUDIO EXTRACTION FROM URL")
#         print("="*50)
        
#         url = input("Enter video URL (YouTube/Instagram/TikTok): ").strip()
        
#         ydl_opts = {
#             'format': 'bestaudio/best',
#             'outtmpl': 'downloads/%(title)s.%(ext)s',
#             'postprocessors': [{
#                 'key': 'FFmpegExtractAudio',
#                 'preferredcodec': 'mp3',
#                 'preferredquality': '192',
#             }],
#         }
        
#         os.makedirs('downloads', exist_ok=True)
        
#         print("🔗 Downloading and extracting audio...")
#         with yt_dlp.YoutubeDL(ydl_opts) as ydl:
#             info = ydl.extract_info(url, download=True)
#             filename = ydl.prepare_filename(info)
#             mp3_filename = os.path.splitext(filename)[0] + '.mp3'
            
#         print(f"✅ Audio extracted: {mp3_filename}")
        
#         # Show file location
#         full_path = os.path.abspath(mp3_filename)
#         print(f"📁 Location: {full_path}")
        
#         return mp3_filename
        
#     except Exception as e:
#         print(f"❌ Error: {str(e)}")
#         return None

# def extract_audio_from_file():
#     """Audio extraction from local video files"""
#     try:
#         from pydub import AudioSegment
        
#         print("\n" + "="*50)
#         print("🎵 AUDIO EXTRACTION FROM FILE")
#         print("="*50)
        
#         video_path = input("Enter video file path: ").strip()
        
#         if not os.path.exists(video_path):
#             print("❌ File not found!")
#             return None
        
#         print("🔧 Extracting audio...")
#         audio = AudioSegment.from_file(video_path)
#         output_path = video_path.rsplit('.', 1)[0] + '_audio.mp3'
        
#         audio.export(output_path, format="mp3")
#         print(f"✅ Audio extracted: {output_path}")
#         print(f"📁 Location: {os.path.abspath(output_path)}")
        
#         return output_path
        
#     except Exception as e:
#         print(f"❌ Error: {str(e)}")
#         return None

# def basic_noise_removal():
#     """Simple noise removal using FFmpeg"""
#     print("\n" + "="*50)
#     print("🔊 BASIC NOISE REDUCTION")
#     print("="*50)
    
#     audio_path = input("Enter audio file path: ").strip()
    
#     if not os.path.exists(audio_path):
#         print("❌ File not found!")
#         return None
    
#     output_path = audio_path.rsplit('.', 1)[0] + '_cleaned.mp3'
    
#     # Use FFmpeg for simple noise reduction
#     try:
#         cmd = [
#             'ffmpeg', '-i', audio_path,
#             '-af', 'afftdn=nf=-20',  # Basic noise reduction
#             '-y', output_path
#         ]
        
#         print("🔧 Reducing noise with FFmpeg...")
#         result = subprocess.run(cmd, capture_output=True, text=True)
        
#         if result.returncode == 0:
#             print(f"✅ Noise reduction completed: {output_path}")
#             print(f"📁 Location: {os.path.abspath(output_path)}")
#             return output_path
#         else:
#             print("❌ FFmpeg processing failed")
#             return None
            
#     except Exception as e:
#         print(f"❌ Error: {str(e)}")
#         return None

# def generate_smart_captions():
#     """Generate captions using file analysis"""
#     print("\n" + "="*50)
#     print("📝 SMART CAPTION GENERATOR")
#     print("="*50)
    
#     video_path = input("Enter video file path: ").strip()
    
#     if not os.path.exists(video_path):
#         print("❌ File not found!")
#         return
    
#     filename = os.path.basename(video_path)
#     file_size = os.path.getsize(video_path) / (1024 * 1024)  # MB
    
#     # Analyze filename for content clues
#     filename_lower = filename.lower()
    
#     # Content detection from filename
#     content_keywords = {
#         'nature': ['nature', 'landscape', 'mountain', 'beach', 'sunset', 'forest'],
#         'tech': ['tech', 'computer', 'code', 'programming', 'gadget'],
#         'music': ['music', 'song', 'concert', 'instrument', 'beat'],
#         'food': ['food', 'cooking', 'recipe', 'meal', 'delicious'],
#         'travel': ['travel', 'adventure', 'explore', 'journey', 'vacation'],
#         'sports': ['sports', 'fitness', 'workout', 'game', 'athlete']
#     }
    
#     detected_categories = []
#     for category, keywords in content_keywords.items():
#         if any(keyword in filename_lower for keyword in keywords):
#             detected_categories.append(category)
    
#     if not detected_categories:
#         detected_categories = ['video', 'content', 'creative']
    
#     # Caption templates
#     caption_templates = [
#         f"Amazing {detected_categories[0]} content! 🎬 {filename}",
#         f"Check out this incredible {detected_categories[0]} video! ✨",
#         f"Just captured this stunning {detected_categories[0]} moment! 📹",
#         f"You have to see this {detected_categories[0]} footage! 🌟",
#         f"This {detected_categories[0]} video will blow your mind! 💥"
#     ]
    
#     # Hashtags based on categories
#     hashtag_categories = {
#         'nature': ['#nature', '#beautiful', '#landscape', '#sunset', '#outdoors'],
#         'tech': ['#technology', '#innovation', '#tech', '#future', '#digital'],
#         'music': ['#music', '#song', '#artist', '#melody', '#beats'],
#         'food': ['#food', '#delicious', '#cooking', '#recipe', '#yummy'],
#         'travel': ['#travel', '#adventure', '#wanderlust', '#explore', '#journey'],
#         'sports': ['#sports', '#fitness', '#workout', '#athlete', '#game'],
#         'video': ['#video', '#content', '#creator', '#viral', '#trending']
#     }
    
#     # Select hashtags
#     selected_hashtags = []
#     for category in detected_categories[:2]:  # Use top 2 categories
#         selected_hashtags.extend(hashtag_categories.get(category, hashtag_categories['video'])[:3])
    
#     # Add general hashtags
#     general_hashtags = ['#fyp', '#foryou', '#mustwatch', '#awesome', '#explorepage']
#     selected_hashtags.extend(general_hashtags)
    
#     # Remove duplicates and limit
#     final_hashtags = list(dict.fromkeys(selected_hashtags))[:15]
    
#     import random
#     caption = random.choice(caption_templates)
    
#     print("\n🎉 GENERATED CONTENT:")
#     print("="*50)
#     print(f"📝 CAPTION:\n{caption}\n")
#     print(f"🏷️ HASHTAGS ({len(final_hashtags)}):")
#     print(' '.join(final_hashtags))
#     print("="*50)
    
#     # Save to file
#     output_file = video_path.rsplit('.', 1)[0] + '_content.txt'
#     with open(output_file, 'w', encoding='utf-8') as f:
#         f.write("VIDEO ANALYSIS:\n")
#         f.write(f"Filename: {filename}\n")
#         f.write(f"Size: {file_size:.1f} MB\n")
#         f.write(f"Detected categories: {', '.join(detected_categories)}\n\n")
#         f.write("CAPTION:\n")
#         f.write(caption + "\n\n")
#         f.write("HASHTAGS:\n")
#         f.write(' '.join(final_hashtags) + "\n")
    
#     print(f"💾 Full analysis saved to: {output_file}")
    
#     return caption, final_hashtags

# def show_file_info():
#     """Show information about processed files"""
#     print("\n" + "="*50)
#     print("📁 FILE INFORMATION")
#     print("="*50)
    
#     if os.path.exists('downloads'):
#         print("Downloaded files:")
#         for file in os.listdir('downloads'):
#             file_path = os.path.join('downloads', file)
#             size = os.path.getsize(file_path) / (1024 * 1024)
#             print(f"  📄 {file} ({size:.1f} MB)")
    
#     # Show recent processed files in current directory
#     print("\nRecent processed files:")
#     for file in os.listdir('.'):
#         if any(ext in file for ext in ['_audio.mp3', '_cleaned.mp3', '_content.txt']):
#             full_path = os.path.abspath(file)
#             print(f"  📄 {file}")
#             print(f"     Location: {full_path}")

# def main():
#     """Main application"""
#     setup_environment()
    
#     clear_screen()
#     print_banner()
    
#     while True:
#         print("\n🔧 MAIN MENU - Choose an option:")
#         print("1. 🎵 Extract Audio from Video URL")
#         print("2. 🎵 Extract Audio from Local Video File")
#         print("3. 🔊 Remove Background Noise (Basic)")
#         print("4. 📝 Generate Smart Captions & Hashtags")
#         print("5. 📁 Show File Information")
#         print("6. 🚪 Exit")
        
#         choice = input("\nEnter your choice (1-6): ").strip()
        
#         if choice == "1":
#             extract_audio()
#         elif choice == "2":
#             extract_audio_from_file()
#         elif choice == "3":
#             basic_noise_removal()
#         elif choice == "4":
#             generate_smart_captions()
#         elif choice == "5":
#             show_file_info()
#         elif choice == "6":
#             print("\n👋 Thank you for using Video Processing Toolkit!")
#             break
#         else:
#             print("❌ Invalid choice!")
        
#         if choice != "6":
#             input("\nPress Enter to continue...")
#             clear_screen()
#             print_banner()

# if __name__ == "__main__":
#     try:
#         main()
#     except KeyboardInterrupt:
#         print("\n\n👋 Program interrupted by user. Goodbye!")
#     except Exception as e:
#         print(f"\n❌ Unexpected error: {str(e)}")