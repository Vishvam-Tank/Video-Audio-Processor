# import os
# import sys
# import shutil
# import subprocess
# import json
# import random
# from datetime import datetime

# # Try to import advanced audio packages
# try:
#     import librosa
#     import soundfile as sf
#     import noisereduce as nr
#     ADVANCED_AUDIO_AVAILABLE = True
# except ImportError:
#     ADVANCED_AUDIO_AVAILABLE = False

# # Try to import AI vision packages
# try:
#     import cv2
#     from transformers import BlipProcessor, BlipForConditionalGeneration
#     from PIL import Image
#     import torch
#     AI_VISION_AVAILABLE = True
# except ImportError:
#     AI_VISION_AVAILABLE = False

# class AdvancedVideoProcessor:
#     def __init__(self):
#         self.setup_directories()
#         self.ffmpeg_available = self.check_ffmpeg()
#         self.ai_models_loaded = False
#         self.processor = None
#         self.model = None
        
#     def setup_directories(self):
#         """Create necessary directories"""
#         for directory in ['downloads', 'processed', 'exports', 'frames']:
#             os.makedirs(directory, exist_ok=True)
    
#     def check_ffmpeg(self):
#         """Check if FFmpeg is available"""
#         return shutil.which("ffmpeg") is not None
    
#     def load_ai_models(self):
#         """Load AI models for caption generation"""
#         if not AI_VISION_AVAILABLE:
#             return False
            
#         if self.ai_models_loaded:
#             return True
            
#         try:
#             print("🔄 Loading AI models... (This may take a few minutes)")
#             print("📥 Downloading BLIP model (~1.4GB)...")
            
#             self.processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
#             self.model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")
            
#             self.ai_models_loaded = True
#             print("✅ AI models loaded successfully!")
#             return True
            
#         except Exception as e:
#             print(f"❌ Failed to load AI models: {e}")
#             return False
    
#     def clear_screen(self):
#         os.system('cls' if os.name == 'nt' else 'clear')
    
#     def print_banner(self):
#         banner = """
#     ╔═══════════════════════════════════════════════╗
#     ║           🎬 ADVANCED VIDEO PROCESSOR         ║
#     ║               Complete AI Edition            ║
#     ╚═══════════════════════════════════════════════╝
#         """
#         print(banner)
#         print(f"    Status: {'✅ FFmpeg' if self.ffmpeg_available else '❌ FFmpeg'}")
#         print(f"    AI Audio: {'✅ Available' if ADVANCED_AUDIO_AVAILABLE else '❌ Not Available'}")
#         print(f"    AI Vision: {'✅ Available' if AI_VISION_AVAILABLE else '❌ Not Available'}")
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

#     def remove_noise_ai(self):
#         """Remove noise using AI"""
#         if not ADVANCED_AUDIO_AVAILABLE:
#             print("❌ AI audio processing not available")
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
#             audio_data, sample_rate = librosa.load(audio_path, sr=None)
            
#             print(f"🤖 Applying AI noise reduction (strength: {strength})...")
#             cleaned_audio = nr.reduce_noise(
#                 y=audio_data,
#                 sr=sample_rate,
#                 prop_decrease=strength,
#                 stationary=True,
#                 n_fft=1024,
#                 hop_length=256
#             )
            
#             print("💾 Saving cleaned audio...")
#             sf.write(output_file, cleaned_audio, sample_rate)
            
#             size = self.get_file_size(output_file)
#             print(f"✅ AI Noise Removal Complete!")
#             print(f"📁 File: {os.path.basename(output_file)}")
#             print(f"📊 Size: {size}")
            
#             return output_file
            
#         except Exception as e:
#             print(f"❌ AI processing failed: {e}")
#             return None

#     def extract_video_frames(self, video_path, num_frames=8):
#         """Extract key frames from video for analysis"""
#         if not self.ffmpeg_available:
#             print("❌ FFmpeg not available for frame extraction")
#             return []
            
#         frames_dir = "frames"
#         os.makedirs(frames_dir, exist_ok=True)

#         # Get video duration to calculate frame intervals
#         cmd = [
#             'ffprobe', '-v', 'error', '-show_entries', 'format=duration',
#             '-of', 'default=noprint_wrappers=1:nokey=1', video_path
#         ]

#         try:
#             result = subprocess.run(cmd, capture_output=True, text=True, check=True)
#             duration = float(result.stdout)
#         except:
#             duration = 30  # Default duration if cannot determine
        
#         # Calculate frame extraction times
#         interval = duration / (num_frames + 1)
#         frame_times = [interval * (i + 1) for i in range(num_frames)]
        
#         frames = []
#         for i, time in enumerate(frame_times):
#             frame_filename = os.path.join(frames_dir, f"frame_{i:03d}.jpg")
#             cmd = [
#                 'ffmpeg', '-ss', str(time), '-i', video_path,
#                 '-frames:v', '1', '-q:v', '2',
#                 '-y', frame_filename
#             ]
#             try:
#                 subprocess.run(cmd, check=True, capture_output=True)
#                 frames.append(frame_filename)
#                 print(f"📸 Extracted frame {i+1}/{num_frames}")
#             except subprocess.CalledProcessError:
#                 print(f"❌ Failed to extract frame at {time}s")
#                 continue
        
#         return frames

#     def analyze_frame_with_ai(self, image_path):
#         """Analyze a single frame with AI"""
#         if not self.ai_models_loaded:
#             if not self.load_ai_models():
#                 return "Unable to analyze frame"
        
#         try:
#             image = Image.open(image_path)
#             inputs = self.processor(image, return_tensors="pt")
#             out = self.model.generate(**inputs, max_length=50, num_beams=5)
#             caption = self.processor.decode(out[0], skip_special_tokens=True)
#             return caption
#         except Exception as e:
#             return f"Analysis failed: {str(e)}"

#     def generate_ai_captions(self):
#         """Generate captions using AI video analysis"""
#         if not AI_VISION_AVAILABLE:
#             print("❌ AI vision not available")
#             return None, None
            
#         print("\n" + "="*50)
#         print("🤖 GENERATE AI CAPTIONS FROM VIDEO")
#         print("="*50)
        
#         video_path = input("Enter video file path: ").strip().strip('"')
        
#         if not os.path.exists(video_path):
#             print("❌ File not found!")
#             return None, None
        
#         # Load AI models
#         if not self.load_ai_models():
#             print("❌ Failed to load AI models")
#             return None, None
        
#         print("🎞️ Extracting key frames from video...")
#         frames = self.extract_video_frames(video_path)
        
#         if not frames:
#             print("❌ Could not extract frames from video")
#             return None, None
        
#         print("🤖 Analyzing frames with AI...")
#         frame_analyses = []
        
#         for i, frame_path in enumerate(frames):
#             print(f"   Analyzing frame {i+1}/{len(frames)}...")
#             analysis = self.analyze_frame_with_ai(frame_path)
#             frame_analyses.append(analysis)
#             print(f"      {analysis}")
        
#         # Combine analyses into overall description
#         unique_analyses = list(set(frame_analyses))
#         video_description = " ".join(unique_analyses[:3])  # Use top 3 unique analyses
        
#         print(f"\n📊 AI Video Analysis: {video_description}")
        
#         # Generate AI-powered caption
#         ai_caption = f"{video_description} 🎬 Captured this amazing moment! What do you think? ✨"
        
#         # Generate smart hashtags based on analysis
#         content_words = video_description.lower().split()
#         meaningful_words = [word for word in content_words if len(word) > 4 and word.isalpha()]
        
#         ai_hashtags = ['#' + word.capitalize() for word in meaningful_words[:6]]
#         ai_hashtags.extend(['#AI', '#SmartContent', '#Video', '#Content', '#Creative'])
        
#         final_hashtags = ai_hashtags[:12]
        
#         print("\n🎉 AI-GENERATED CONTENT")
#         print("="*50)
#         print(f"📝 CAPTION:\n{ai_caption}\n")
#         print(f"🏷️ AI HASHTAGS ({len(final_hashtags)}):")
#         print(' '.join(final_hashtags))
#         print("="*50)
        
#         # Save detailed analysis
#         output_file = f"exports/{os.path.basename(video_path)}_ai_analysis.txt"
#         with open(output_file, 'w', encoding='utf-8') as f:
#             f.write("AI VIDEO ANALYSIS REPORT\n")
#             f.write("=" * 40 + "\n\n")
#             f.write("OVERALL ANALYSIS:\n")
#             f.write(video_description + "\n\n")
#             f.write("FRAME-BY-FRAME ANALYSIS:\n")
#             for i, analysis in enumerate(frame_analyses):
#                 f.write(f"Frame {i+1}: {analysis}\n")
#             f.write("\nAI-GENERATED CAPTION:\n")
#             f.write("-" * 20 + "\n")
#             f.write(ai_caption + "\n\n")
#             f.write("AI-SUGGESTED HASHTAGS:\n")
#             f.write("-" * 20 + "\n")
#             f.write(' '.join(final_hashtags) + "\n")
        
#         print(f"💾 AI analysis saved to: {output_file}")
        
#         return ai_caption, final_hashtags

#     def generate_smart_captions(self):
#         """Generate smart captions using filename analysis"""
#         print("\n" + "="*50)
#         print("📝 GENERATE SMART CAPTIONS")
#         print("="*50)

#         video_path = input("Enter video file path: ").strip().strip('"')
        
#         if not os.path.exists(video_path):
#             print("❌ File not found!")
#             return None, None
        
#         filename = os.path.basename(video_path)
        
#         # Enhanced content analysis
#         content_keywords = {
#             'nature': ['nature', 'landscape', 'mountain', 'beach', 'sunset', 'forest', 'waterfall', 'sky', 'ocean'],
#             'tech': ['tech', 'computer', 'code', 'programming', 'gadget', 'ai', 'technology', 'digital', 'software'],
#             'music': ['music', 'song', 'concert', 'instrument', 'beat', 'melody', 'audio', 'sound', 'band'],
#             'food': ['food', 'cooking', 'recipe', 'meal', 'delicious', 'restaurant', 'chef', 'eating', 'cuisine'],
#             'travel': ['travel', 'adventure', 'explore', 'journey', 'vacation', 'trip', 'destination', 'world'],
#             'sports': ['sports', 'fitness', 'workout', 'game', 'athlete', 'exercise', 'training', 'competition'],
#             'art': ['art', 'creative', 'design', 'painting', 'drawing', 'artist', 'creative', 'masterpiece'],
#             'funny': ['funny', 'comedy', 'humor', 'laugh', 'meme', 'joke', 'hilarious', 'entertainment'],
#             'education': ['learn', 'tutorial', 'education', 'knowledge', 'study', 'howto', 'lesson', 'teaching'],
#             'gaming': ['game', 'gaming', 'player', 'stream', 'esports', 'videogame', 'console', 'pc']
#         }
        
#         filename_lower = filename.lower()
#         detected_categories = []
        
#         for category, keywords in content_keywords.items():
#             if any(keyword in filename_lower for keyword in keywords):
#                 detected_categories.append(category)
        
#         if not detected_categories:
#             detected_categories = ['content', 'video', 'creative']
        
#         # Enhanced caption templates
#         caption_templates = [
#             f"Check out this amazing {detected_categories[0]} content! 🎬 What do you think?",
#             f"Just created this stunning {detected_categories[0]} video! ✨ So proud of how it turned out!",
#             f"Watch this incredible {detected_categories[0]} moment I captured! 📹 Absolutely breathtaking!",
#             f"You won't believe this {detected_categories[0]} footage! 🌟 Wait for the ending!",
#             f"This {detected_categories[0]} video will blow your mind! 💥 Share if you agree!",
#             f"Spent hours creating this {detected_categories[0]} masterpiece! 🎨 Hope you love it!",
#             f"This {detected_categories[0]} content is absolutely incredible! 🚀 Don't miss it!"
#         ]
        
#         # Enhanced hashtag system
#         hashtag_categories = {
#             'nature': ['#Nature', '#Beautiful', '#Landscape', '#Sunset', '#Outdoors', '#Scenic', '#Earth', '#Wildlife'],
#             'tech': ['#Technology', '#Innovation', '#Tech', '#Future', '#Digital', '#AI', '#Gadgets', '#Software'],
#             'music': ['#Music', '#Song', '#Artist', '#Melody', '#Beats', '#Sounds', '#Audio', '#Concert'],
#             'food': ['#Food', '#Delicious', '#Cooking', '#Recipe', '#Yummy', '#Foodie', '#Eat', '#Cuisine'],
#             'travel': ['#Travel', '#Adventure', '#Wanderlust', '#Explore', '#Journey', '#Vacation', '#World'],
#             'sports': ['#Sports', '#Fitness', '#Workout', '#Athlete', '#Game', '#Training', '#Exercise', '#Competition'],
#             'art': ['#Art', '#Creative', '#Design', '#Artist', '#Painting', '#Draw', '#Create', '#Masterpiece'],
#             'funny': ['#Funny', '#Comedy', '#Humor', '#Laugh', '#Meme', '#Joke', '#Hilarious', '#Entertainment'],
#             'education': ['#Learn', '#Education', '#Knowledge', '#Tutorial', '#HowTo', '#Study', '#Lesson', '#Teaching'],
#             'gaming': ['#Gaming', '#Game', '#Player', '#Stream', '#Esports', '#VideoGame', '#Console', '#PC'],
#             'general': ['#Video', '#Content', '#Creator', '#Viral', '#Trending', '#Explore', '#MustWatch', '#Awesome']
#         }
        
#         # Select relevant hashtags
#         selected_hashtags = []
#         for category in detected_categories[:2]:
#             selected_hashtags.extend(hashtag_categories.get(category, hashtag_categories['general'])[:4])
        
#         # Add platform-specific and trending hashtags
#         platform_hashtags = ['#FYP', '#ForYou', '#MustWatch', '#Awesome', '#ExplorePage', '#Share', '#Viral', '#Trending']
#         selected_hashtags.extend(platform_hashtags)
        
#         # Remove duplicates and limit
#         final_hashtags = list(dict.fromkeys(selected_hashtags))[:20]
        
#         import random
#         caption = random.choice(caption_templates)
        
#         print("\n🎉 GENERATED CONTENT")
#         print("="*50)
#         print(f"📊 File: {filename}")
#         print(f"🔍 Detected: {', '.join(detected_categories)}")
#         print(f"\n📝 CAPTION:\n{caption}\n")
#         print(f"🏷️ HASHTAGS ({len(final_hashtags)}):")
#         print(' '.join(final_hashtags))
#         print("="*50)
        
#         # Save detailed analysis
#         output_file = f"exports/{filename}_content_analysis.txt"
#         with open(output_file, 'w', encoding='utf-8') as f:
#             f.write("CONTENT ANALYSIS REPORT\n")
#             f.write("=" * 40 + "\n\n")
#             f.write(f"Filename: {filename}\n")
#             f.write(f"Detected categories: {', '.join(detected_categories)}\n\n")
#             f.write("RECOMMENDED CAPTION:\n")
#             f.write("-" * 20 + "\n")
#             f.write(caption + "\n\n")
#             f.write("RECOMMENDED HASHTAGS:\n")
#             f.write("-" * 20 + "\n")
#             f.write(' '.join(final_hashtags) + "\n\n")
#             f.write("POSTING TIPS:\n")
#             f.write("- Post during peak hours (9AM-12PM, 7PM-9PM)\n")
#             f.write("- Engage with comments in first hour\n")
#             f.write("- Use relevant trending sounds/music\n")
#             f.write("- Share across multiple platforms\n")
        
#         print(f"💾 Full analysis saved to: {output_file}")
        
#         return caption, final_hashtags

#     def video_analysis_report(self):
#         """Generate comprehensive video analysis report"""
#         if not AI_VISION_AVAILABLE:
#             print("❌ AI vision not available for detailed analysis")
#             return
            
#         print("\n" + "="*50)
#         print("📊 COMPREHENSIVE VIDEO ANALYSIS")
#         print("="*50)
        
#         video_path = input("Enter video file path: ").strip().strip('"')
        
#         if not os.path.exists(video_path):
#             print("❌ File not found!")
#             return
        
#         # Load AI models
#         if not self.load_ai_models():
#             print("❌ Failed to load AI models")
#             return
        
#         print("🎞️ Extracting frames for detailed analysis...")
#         frames = self.extract_video_frames(video_path, num_frames=12)
        
#         if not frames:
#             print("❌ Could not extract frames")
#             return
        
#         print("🤖 Performing comprehensive AI analysis...")
#         frame_analyses = []
        
#         for i, frame_path in enumerate(frames):
#             print(f"   Analyzing frame {i+1}/{len(frames)}...")
#             analysis = self.analyze_frame_with_ai(frame_path)
#             frame_analyses.append(analysis)
        
#         # Generate comprehensive report
#         print("\n📈 GENERATING ANALYSIS REPORT...")
        
#         # Count occurrences of common themes
#         all_words = ' '.join(frame_analyses).lower().split()
#         from collections import Counter
#         word_freq = Counter([word for word in all_words if len(word) > 4])
#         common_themes = word_freq.most_common(5)
        
#         # Generate insights
#         unique_scenes = len(set(frame_analyses))
#         video_complexity = "High" if unique_scenes > 6 else "Medium" if unique_scenes > 3 else "Low"
        
#         print("\n🎯 VIDEO ANALYSIS INSIGHTS:")
#         print("="*40)
#         print(f"📊 Total Frames Analyzed: {len(frames)}")
#         print(f"🎭 Unique Scenes Detected: {unique_scenes}")
#         print(f"🌟 Video Complexity: {video_complexity}")
#         print(f"🔍 Common Themes: {', '.join([theme[0] for theme in common_themes])}")
        
#         # Save comprehensive report
#         output_file = f"exports/{os.path.basename(video_path)}_detailed_analysis.txt"
#         with open(output_file, 'w', encoding='utf-8') as f:
#             f.write("COMPREHENSIVE VIDEO ANALYSIS REPORT\n")
#             f.write("=" * 50 + "\n\n")
#             f.write(f"Video: {os.path.basename(video_path)}\n")
#             f.write(f"Analysis Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n")
            
#             f.write("📊 ANALYSIS SUMMARY:\n")
#             f.write("-" * 20 + "\n")
#             f.write(f"Frames Analyzed: {len(frames)}\n")
#             f.write(f"Unique Scenes: {unique_scenes}\n")
#             f.write(f"Complexity: {video_complexity}\n\n")
            
#             f.write("🎯 COMMON THEMES:\n")
#             f.write("-" * 15 + "\n")
#             for theme, count in common_themes:
#                 f.write(f"{theme}: {count} occurrences\n")
#             f.write("\n")
            
#             f.write("📝 FRAME-BY-FRAME ANALYSIS:\n")
#             f.write("-" * 25 + "\n")
#             for i, analysis in enumerate(frame_analyses):
#                 f.write(f"Frame {i+1}: {analysis}\n")
#             f.write("\n")
            
#             f.write("💡 CONTENT STRATEGY RECOMMENDATIONS:\n")
#             f.write("-" * 35 + "\n")
#             f.write("1. Focus on the most frequent themes in your caption\n")
#             f.write("2. Use hashtags related to detected content\n")
#             f.write("3. Consider creating a series if multiple themes are strong\n")
#             f.write("4. Highlight the most unique/scenic moments in thumbnail\n")
        
#         print(f"💾 Detailed analysis saved to: {output_file}")

#     def show_files(self):
#         """Show all processed files"""
#         print("\n" + "="*50)
#         print("📁 YOUR FILES")
#         print("="*50)
        
#         for folder in ['downloads', 'processed', 'exports', 'frames']:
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
#             print("2. 🔊 Remove Noise (AI Powered)")
#             print("3. 📝 Generate Smart Captions")
#             if AI_VISION_AVAILABLE:
#                 print("4. 🤖 Generate AI Captions (Video Analysis)")
#                 print("5. 📊 Comprehensive Video Analysis")
#                 print("6. 📁 Show My Files")
#                 print("7. 🚪 Exit")
#             else:
#                 print("4. AI Captions [UNAVAILABLE]")
#                 print("5. Video Analysis [UNAVAILABLE]")
#                 print("6. 📁 Show My Files")
#                 print("7. 🚪 Exit")
#             print()
            
#             choice = input("Enter choice: ").strip()
            
#             if choice == "1":
#                 self.extract_audio_url()
#             elif choice == "2":
#                 self.remove_noise_ai()
#             elif choice == "3":
#                 self.generate_smart_captions()
#             elif choice == "4" and AI_VISION_AVAILABLE:
#                 self.generate_ai_captions()
#             elif choice == "5" and AI_VISION_AVAILABLE:
#                 self.video_analysis_report()
#             elif choice == "6":
#                 self.show_files()
#             elif choice == "7":
#                 print("\n🎉 Thanks for using Advanced Video Processor!")
#                 break
#             else:
#                 print("❌ Invalid choice!")
            
#             input("\nPress Enter to continue...")
#             self.clear_screen()
#             self.print_banner()

# def main():
#     """Main function"""
#     try:
#         processor = AdvancedVideoProcessor()
#         processor.main_menu()
#     except KeyboardInterrupt:
#         print("\n\n👋 Goodbye!")
#     except Exception as e:
#         print(f"\n❌ Error: {e}")

# if __name__ == "__main__":
#     main()