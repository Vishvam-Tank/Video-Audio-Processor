import os
import sys
import shutil
import subprocess
import json
import random
import time
from datetime import datetime
from urllib.request import urlretrieve

# =============================================================================
# DEPENDENCY CHECK AND AUTO-INSTALLATION...
# =============================================================================

def check_and_install_dependencies():
    """Check and install missing dependencies automatically"""
    required_packages = {
        'yt-dlp': 'yt_dlp',
        'pydub': 'pydub',
        'requests': 'requests',
        'Pillow': 'PIL',
        'opencv-python': 'cv2',
        'numpy': 'numpy',
        'librosa': 'librosa',
        'soundfile': 'soundfile',
        'noisereduce': 'noisereduce',
        'transformers': 'transformers',
        'torch': 'torch',
        'torchvision': 'torchvision'
    }
    
    missing_packages = []
    
    print("🔍 Checking dependencies...")
    for pip_name, import_name in required_packages.items():
        try:
            if import_name == 'PIL':
                from PIL import Image
            elif import_name == 'yt_dlp':
                import yt_dlp
            else:
                __import__(import_name)
            print(f"   ✅ {pip_name}")
        except ImportError:
            print(f"   ❌ {pip_name} (missing)")
            missing_packages.append(pip_name)
    
    if missing_packages:
        print(f"\n📦 Installing {len(missing_packages)} missing packages...")
        try:
            import pip
            for package in missing_packages:
                print(f"   Installing {package}...")
                pip.main(['install', package])
            print("✅ All dependencies installed!")
            input("Press Enter to restart the application...")
            os.execv(sys.executable, [sys.executable] + sys.argv)
        except:
            print("❌ Automatic installation failed.")
            print("Please run: pip install " + " ".join(missing_packages))
            input("Press Enter to exit...")
            sys.exit(1)
    
    return True

# Run dependency check
check_and_install_dependencies()

# =============================================================================
# NOW IMPORT ALL PACKAGES (They should be available)
# =============================================================================

try:
    import yt_dlp
    YT_DLP_AVAILABLE = True
except ImportError:
    YT_DLP_AVAILABLE = False

try:
    from pydub import AudioSegment
    PYDUB_AVAILABLE = True
except ImportError:
    PYDUB_AVAILABLE = False

try:
    import requests
    REQUESTS_AVAILABLE = True
except ImportError:
    REQUESTS_AVAILABLE = False

try:
    from PIL import Image
    PILLOW_AVAILABLE = True
except ImportError:
    PILLOW_AVAILABLE = False

try:
    import cv2
    OPENCV_AVAILABLE = True
except ImportError:
    OPENCV_AVAILABLE = False

try:
    import numpy as np
    NUMPY_AVAILABLE = True
except ImportError:
    NUMPY_AVAILABLE = False

try:
    import librosa
    import soundfile as sf
    import noisereduce as nr
    AUDIO_AI_AVAILABLE = True
except ImportError:
    AUDIO_AI_AVAILABLE = False

try:
    from transformers import BlipProcessor, BlipForConditionalGeneration
    import torch
    VISION_AI_AVAILABLE = True
except ImportError:
    VISION_AI_AVAILABLE = False

# =============================================================================
# MAIN APPLICATION CLASS
# =============================================================================

class UltimateVideoProcessor:
    def __init__(self):
        self.setup_environment()
        self.ffmpeg_available = self.check_ffmpeg()
        self.ai_models_loaded = False
        self.processor = None
        self.model = None
        
    def setup_environment(self):
        """Setup directories and environment"""
        print("🔧 Initializing Ultimate Video Processor...")
        
        # Create directories
        directories = ['downloads', 'processed', 'exports', 'frames', 'temp']
        for directory in directories:
            os.makedirs(directory, exist_ok=True)
            
        print("✅ Directories created")
        
    def check_ffmpeg(self):
        """Check if FFmpeg is available"""
        ffmpeg_available = shutil.which("ffmpeg") is not None
        if ffmpeg_available:
            ffmpeg_path = shutil.which("ffmpeg")
            os.environ['FFMPEG_BINARY'] = ffmpeg_path
            print("✅ FFmpeg configured")
        else:
            print("❌ FFmpeg not found - some features limited")
        return ffmpeg_available
    
    def load_ai_models(self):
        """Load AI models for advanced features"""
        if not VISION_AI_AVAILABLE:
            return False
            
        if self.ai_models_loaded:
            return True
            
        try:
            print("🔄 Loading AI models... (First time: ~1.4GB download)")
            print("   This may take several minutes...")
            
            self.processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
            self.model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")
            
            self.ai_models_loaded = True
            print("✅ AI models loaded successfully!")
            return True
            
        except Exception as e:
            print(f"❌ Failed to load AI models: {e}")
            return False
    
    def clear_screen(self):
        """Clear terminal screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_banner(self):
        """Print application banner"""
        banner = """
    ╔═══════════════════════════════════════════════╗
    ║           ULTIMATE VIDEO PROCESSOR            ║
    ║              All-in-One Edition               ║
    ╚═══════════════════════════════════════════════╝
        """
        print(banner)
        
        # Feature status
        features = []
        features.append("FFmpeg" if self.ffmpeg_available else "NoFFmpeg")
        features.append("AudioAI" if AUDIO_AI_AVAILABLE else "NoAudioAI")
        features.append("VisionAI" if VISION_AI_AVAILABLE else "NoVisionAI")
        
        print("    Features: " + " | ".join(features))
        print()

    def get_file_size(self, file_path):
        """Get readable file size"""
        try:
            size = os.path.getsize(file_path)
            for unit in ['B', 'KB', 'MB', 'GB']:
                if size < 1024.0:
                    return f"{size:.1f} {unit}"
                size /= 1024.0
            return f"{size:.1f} TB"
        except:
            return "Unknown size"

    def validate_file(self, file_path):
        """Validate file exists and has supported extension"""
        if not os.path.exists(file_path):
            return False, "File does not exist"
        
        valid_extensions = ['.mp4', '.avi', '.mov', '.mkv', '.webm', 
                           '.mp3', '.wav', '.m4a', '.flac', '.aac']
        file_ext = os.path.splitext(file_path)[1].lower()
        
        if file_ext in valid_extensions:
            return True, "Valid file"
        else:
            return False, f"Unsupported file type: {file_ext}"

    # =========================================================================
    # AUDIO PROCESSING FUNCTIONS
    # =========================================================================

    def extract_audio_from_url(self):
        """Extract audio from video URL"""
        if not YT_DLP_AVAILABLE:
            print("❌ yt-dlp not available")
            return None
            
        print("\n" + "="*60)
        print("🎵 EXTRACT AUDIO FROM VIDEO URL")
        print("="*60)
        
        print("Supported: YouTube, Instagram, TikTok, Twitter, Facebook, etc.")
        url = input("\nEnter video URL: ").strip()
        
        if not url.startswith(('http://', 'https://')):
            print("❌ Invalid URL format")
            return None
        
        ydl_opts = {
            'format': 'bestaudio/best',
            'outtmpl': 'downloads/%(title)s.%(ext)s',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
            'quiet': True,
        }
        
        try:
            print("\n📥 Downloading and extracting audio...")
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                filename = ydl.prepare_filename(info)
                mp3_file = os.path.splitext(filename)[0] + '.mp3'
            
            if os.path.exists(mp3_file):
                size = self.get_file_size(mp3_file)
                print(f"✅ Success: {os.path.basename(mp3_file)}")
                print(f"📊 Size: {size}")
                print(f"📍 Location: {os.path.abspath(mp3_file)}")
                return mp3_file
            else:
                print("❌ File not found after download")
                return None
                
        except Exception as e:
            print(f"❌ Error: {str(e)}")
            return None

    def extract_audio_from_file(self):
        """Extract audio from local video file"""
        if not PYDUB_AVAILABLE:
            print("❌ pydub not available")
            return None
            
        print("\n" + "="*60)
        print("🎵 EXTRACT AUDIO FROM LOCAL FILE")
        print("="*60)
        
        file_path = input("Enter video file path: ").strip().strip('"')
        
        is_valid, message = self.validate_file(file_path)
        if not is_valid:
            print(f"❌ {message}")
            return None
        
        try:
            print("🔧 Extracting audio...")
            audio = AudioSegment.from_file(file_path)
            output_file = f"processed/{os.path.basename(file_path)}_audio.mp3"
            
            audio.export(output_file, format="mp3", bitrate="192k")
            
            size = self.get_file_size(output_file)
            print(f"✅ Success: {os.path.basename(output_file)}")
            print(f"📊 Size: {size}")
            return output_file
            
        except Exception as e:
            print(f"❌ Error: {str(e)}")
            return None

    def remove_noise_basic(self):
        """Basic noise removal using FFmpeg"""
        if not self.ffmpeg_available:
            print("❌ FFmpeg not available")
            return None
            
        print("\n" + "="*60)
        print("🔊 BASIC NOISE REMOVAL (FFmpeg)")
        print("="*60)
        
        audio_path = input("Enter audio file path: ").strip().strip('"')
        
        is_valid, message = self.validate_file(audio_path)
        if not is_valid:
            print(f"❌ {message}")
            return None
            
        output_file = f"processed/{os.path.basename(audio_path)}_cleaned_basic.mp3"
        
        cmd = [
            'ffmpeg', '-i', audio_path,
            '-af', 'afftdn=nf=-25',
            '-y', output_file
        ]
        
        try:
            print("🔧 Processing with FFmpeg...")
            subprocess.run(cmd, check=True, capture_output=True)
            
            size = self.get_file_size(output_file)
            print(f"✅ Success: {os.path.basename(output_file)}")
            print(f"📊 Size: {size}")
            return output_file
            
        except subprocess.CalledProcessError:
            print("❌ FFmpeg processing failed")
            return None

    def remove_noise_ai(self):
        """AI-powered noise removal"""
        if not AUDIO_AI_AVAILABLE:
            print("❌ AI audio processing not available")
            return None
            
        print("\n" + "="*60)
        print("🔊 AI NOISE REMOVAL (Advanced)")
        print("="*60)
        
        audio_path = input("Enter audio file path: ").strip().strip('"')
        
        is_valid, message = self.validate_file(audio_path)
        if not is_valid:
            print(f"❌ {message}")
            return None
            
        print("\nChoose noise reduction strength:")
        print("1. Light (preserves voice quality)")
        print("2. Medium (balanced)")
        print("3. Strong (maximum noise removal)")
        
        choice = input("Enter choice (1-3): ").strip()
        strength_map = {'1': 0.4, '2': 0.7, '3': 0.9}
        strength = strength_map.get(choice, 0.7)
        
        output_file = f"processed/{os.path.basename(audio_path)}_cleaned_ai.mp3"
        
        try:
            print("🔊 Loading audio...")
            audio_data, sample_rate = librosa.load(audio_path, sr=None)
            
            print(f"🤖 Applying AI noise reduction...")
            cleaned_audio = nr.reduce_noise(
                y=audio_data,
                sr=sample_rate,
                prop_decrease=strength,
                stationary=True
            )
            
            print("💾 Saving cleaned audio...")
            sf.write(output_file, cleaned_audio, sample_rate)
            
            size = self.get_file_size(output_file)
            print(f"✅ AI Noise Removal Complete!")
            print(f"📁 File: {os.path.basename(output_file)}")
            print(f"📊 Size: {size}")
            print(f"🎯 Strength: {strength}")
            
            return output_file
            
        except Exception as e:
            print(f"❌ AI processing failed: {e}")
            return None

    # =========================================================================
    # CAPTION GENERATION FUNCTIONS
    # =========================================================================

    def generate_smart_captions(self):
        """Generate captions using smart filename analysis"""
        print("\n" + "="*60)
        print("📝 SMART CAPTION GENERATOR")
        print("="*60)
        
        video_path = input("Enter video file path: ").strip().strip('"')
        
        is_valid, message = self.validate_file(video_path)
        if not is_valid:
            print(f"❌ {message}")
            return None, None
        
        filename = os.path.basename(video_path)
        
        # Content analysis from filename
        content_categories = {
            'nature': ['nature', 'landscape', 'mountain', 'beach', 'sunset', 'forest', 'waterfall', 'sky'],
            'tech': ['tech', 'computer', 'code', 'programming', 'gadget', 'ai', 'technology', 'digital'],
            'music': ['music', 'song', 'concert', 'instrument', 'beat', 'melody', 'audio', 'sound'],
            'food': ['food', 'cooking', 'recipe', 'meal', 'delicious', 'restaurant', 'chef', 'eating'],
            'travel': ['travel', 'adventure', 'explore', 'journey', 'vacation', 'trip', 'destination'],
            'sports': ['sports', 'fitness', 'workout', 'game', 'athlete', 'exercise', 'training'],
            'art': ['art', 'creative', 'design', 'painting', 'drawing', 'artist', 'creative'],
            'funny': ['funny', 'comedy', 'humor', 'laugh', 'meme', 'joke', 'hilarious'],
            'education': ['learn', 'tutorial', 'education', 'knowledge', 'study', 'howto'],
            'gaming': ['game', 'gaming', 'player', 'stream', 'esports', 'videogame']
        }
        
        filename_lower = filename.lower()
        detected_categories = []
        
        for category, keywords in content_categories.items():
            if any(keyword in filename_lower for keyword in keywords):
                detected_categories.append(category)
        
        if not detected_categories:
            detected_categories = ['content', 'video', 'creative']
        
        # Enhanced caption templates
        caption_templates = [
            f"Check out this amazing {detected_categories[0]} content! 🎬 What do you think?",
            f"Just created this stunning {detected_categories[0]} video! ✨ So proud of how it turned out!",
            f"Watch this incredible {detected_categories[0]} moment I captured! 📹 Absolutely breathtaking!",
            f"You won't believe this {detected_categories[0]} footage! 🌟 Wait for the ending!",
            f"This {detected_categories[0]} video will blow your mind! 💥 Share if you agree!",
            f"Spent hours creating this {detected_categories[0]} masterpiece! 🎨 Hope you love it!",
        ]
        
        # Smart hashtag system
        hashtag_categories = {
            'nature': ['#Nature', '#Beautiful', '#Landscape', '#Sunset', '#Outdoors', '#Scenic'],
            'tech': ['#Technology', '#Innovation', '#Tech', '#Future', '#Digital', '#AI'],
            'music': ['#Music', '#Song', '#Artist', '#Melody', '#Beats', '#Sounds'],
            'food': ['#Food', '#Delicious', '#Cooking', '#Recipe', '#Yummy', '#Foodie'],
            'travel': ['#Travel', '#Adventure', '#Wanderlust', '#Explore', '#Journey', '#Vacation'],
            'sports': ['#Sports', '#Fitness', '#Workout', '#Athlete', '#Game', '#Training'],
            'art': ['#Art', '#Creative', '#Design', '#Artist', '#Painting', '#Create'],
            'funny': ['#Funny', '#Comedy', '#Humor', '#Laugh', '#Meme', '#Joke'],
            'education': ['#Learn', '#Education', '#Knowledge', '#Tutorial', '#HowTo', '#Study'],
            'gaming': ['#Gaming', '#Game', '#Player', '#Stream', '#Esports', '#VideoGame'],
            'general': ['#Video', '#Content', '#Creator', '#Viral', '#Trending', '#Explore']
        }
        
        # Select relevant hashtags
        selected_hashtags = []
        for category in detected_categories[:2]:
            selected_hashtags.extend(hashtag_categories.get(category, hashtag_categories['general'])[:4])
        
        # Add platform-specific hashtags
        platform_hashtags = ['#FYP', '#ForYou', '#MustWatch', '#Awesome', '#ExplorePage', '#Share']
        selected_hashtags.extend(platform_hashtags)
        
        # Remove duplicates and limit
        final_hashtags = list(dict.fromkeys(selected_hashtags))[:18]
        
        import random
        caption = random.choice(caption_templates)
        
        print("\n🎉 GENERATED CONTENT")
        print("="*60)
        print(f"📊 File: {filename}")
        print(f"🔍 Detected Categories: {', '.join(detected_categories)}")
        print(f"\n📝 CAPTION:\n{caption}\n")
        print(f"🏷️ HASHTAGS ({len(final_hashtags)}):")
        print(' '.join(final_hashtags))
        print("="*60)
        
        # Save to file
        output_file = f"exports/{filename}_content.txt"
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write("SMART CONTENT ANALYSIS\n")
            f.write("=" * 30 + "\n\n")
            f.write(f"Filename: {filename}\n")
            f.write(f"Detected: {', '.join(detected_categories)}\n\n")
            f.write("CAPTION:\n")
            f.write(caption + "\n\n")
            f.write("HASHTAGS:\n")
            f.write(' '.join(final_hashtags) + "\n")
        
        print(f"💾 Saved to: {output_file}")
        
        return caption, final_hashtags

    def generate_ai_captions(self):
        """Generate captions using AI video analysis"""
        if not VISION_AI_AVAILABLE:
            print("❌ AI vision not available")
            return None, None
            
        print("\n" + "="*60)
        print("🤖 AI CAPTION GENERATOR")
        print("="*60)
        
        video_path = input("Enter video file path: ").strip().strip('"')
        
        is_valid, message = self.validate_file(video_path)
        if not is_valid:
            print(f"❌ {message}")
            return None, None
        
        # Load AI models
        if not self.load_ai_models():
            print("❌ Failed to load AI models")
            return None, None
        
        if not self.ffmpeg_available:
            print("❌ FFmpeg not available for frame extraction")
            return None, None
        
        print("🎞️ Extracting frames from video...")
        
        # Extract frames using FFmpeg
        frames_dir = "temp_frames"
        os.makedirs(frames_dir, exist_ok=True)
        
        # Extract 6 frames from the video
        cmd = [
            'ffmpeg', '-i', video_path,
            '-vf', 'fps=1/10',  # 1 frame every 10 seconds
            os.path.join(frames_dir, 'frame_%03d.jpg'),
            '-y'
        ]
        
        try:
            subprocess.run(cmd, check=True, capture_output=True)
            frames = [os.path.join(frames_dir, f) for f in os.listdir(frames_dir) if f.endswith('.jpg')]
            frames = frames[:6]  # Use first 6 frames
        except:
            print("❌ Failed to extract frames")
            return None, None
        
        if not frames:
            print("❌ No frames extracted")
            return None, None
        
        print(f"📸 Analyzing {len(frames)} frames with AI...")
        
        frame_descriptions = []
        for i, frame_path in enumerate(frames):
            try:
                image = Image.open(frame_path)
                inputs = self.processor(image, return_tensors="pt")
                out = self.model.generate(**inputs, max_length=50, num_beams=5)
                caption = self.processor.decode(out[0], skip_special_tokens=True)
                frame_descriptions.append(caption)
                print(f"   Frame {i+1}: {caption}")
            except Exception as e:
                print(f"   Frame {i+1}: Analysis failed")
                continue
        
        # Clean up frames
        for frame in frames:
            try:
                os.remove(frame)
            except:
                pass
        try:
            os.rmdir(frames_dir)
        except:
            pass
        
        if not frame_descriptions:
            print("❌ No frames analyzed successfully")
            return None, None
        
        # Combine analyses
        unique_descriptions = list(set(frame_descriptions))
        video_description = " ".join(unique_descriptions[:3])
        
        # Generate AI-powered content
        ai_caption = f"{video_description} 🎬 Captured this incredible moment! What do you think? ✨"
        
        # Generate smart hashtags
        content_words = video_description.lower().split()
        meaningful_words = [word for word in content_words if len(word) > 3 and word.isalpha()]
        ai_hashtags = ['#' + word.capitalize() for word in meaningful_words[:8]]
        ai_hashtags.extend(['#AI', '#SmartContent', '#Video', '#Creative', '#Amazing'])
        
        final_hashtags = ai_hashtags[:15]
        
        print("\n🎉 AI-GENERATED CONTENT")
        print("="*60)
        print(f"📝 CAPTION:\n{ai_caption}\n")
        print(f"🏷️ HASHTAGS ({len(final_hashtags)}):")
        print(' '.join(final_hashtags))
        print("="*60)
        
        # Save AI analysis
        output_file = f"exports/{os.path.basename(video_path)}_ai_analysis.txt"
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write("AI VIDEO ANALYSIS REPORT\n")
            f.write("=" * 35 + "\n\n")
            f.write("VIDEO ANALYSIS:\n")
            f.write(video_description + "\n\n")
            f.write("AI-GENERATED CAPTION:\n")
            f.write(ai_caption + "\n\n")
            f.write("AI-SUGGESTED HASHTAGS:\n")
            f.write(' '.join(final_hashtags) + "\n")
        
        print(f"💾 AI analysis saved to: {output_file}")
        
        return ai_caption, final_hashtags

    # =========================================================================
    # UTILITY FUNCTIONS
    # =========================================================================

    def show_file_manager(self):
        """Show file manager with all processed files"""
        print("\n" + "="*60)
        print("📁 FILE MANAGER")
        print("="*60)
        
        directories = {
            '📥 Downloads': 'downloads',
            '🔧 Processed': 'processed', 
            '📤 Exports': 'exports',
            '🖼️ Frames': 'frames'
        }
        
        total_files = 0
        for section, directory in directories.items():
            if os.path.exists(directory):
                files = os.listdir(directory)
                if files:
                    print(f"\n{section}:")
                    for file in files:
                        file_path = os.path.join(directory, file)
                        size = self.get_file_size(file_path)
                        print(f"   📄 {file} ({size})")
                        total_files += 1
                else:
                    print(f"\n{section}: (empty)")
            else:
                print(f"\n{section}: (not created)")
        
        print(f"\n📊 Total files: {total_files}")

    def show_system_info(self):
        """Show system information"""
        print("\n" + "="*60)
        print("⚙️ SYSTEM INFORMATION")
        print("="*60)
        
        print(f"🎯 FFmpeg: {'✅ Available' if self.ffmpeg_available else '❌ Not Found'}")
        print(f"🤖 Audio AI: {'✅ Available' if AUDIO_AI_AVAILABLE else '❌ Not Available'}")
        print(f"👁️ Vision AI: {'✅ Available' if VISION_AI_AVAILABLE else '❌ Not Available'}")
        print(f"🐍 Python: {sys.version.split()[0]}")
        
        # Show disk space
        try:
            total, used, free = shutil.disk_usage(".")
            print(f"💾 Disk Space: {free // (2**30)} GB free")
        except:
            print("💾 Disk Space: Unknown")
        
        print(f"\n📁 Working Directory: {os.getcwd()}")

    def cleanup_temp_files(self):
        """Clean up temporary files"""
        print("\n🧹 Cleaning up temporary files...")
        
        temp_dirs = ['frames', 'temp']
        files_removed = 0
        
        for temp_dir in temp_dirs:
            if os.path.exists(temp_dir):
                for file in os.listdir(temp_dir):
                    try:
                        os.remove(os.path.join(temp_dir, file))
                        files_removed += 1
                    except:
                        pass
                try:
                    os.rmdir(temp_dir)
                except:
                    pass
        
        print(f"✅ Removed {files_removed} temporary files")

    # =========================================================================
    # MAIN MENU SYSTEM
    # =========================================================================

    def main_menu(self):
        """Main application menu"""
        self.clear_screen()
        self.print_banner()
        
        while True:
            print("🔧 MAIN MENU - Choose an option:")
            print()
            print("🎵 AUDIO PROCESSING:")
            print("  1. Extract Audio from Video URL")
            print("  2. Extract Audio from Local File")
            print("  3. Remove Noise (Basic - FFmpeg)")
            if AUDIO_AI_AVAILABLE:
                print("  4. Remove Noise (AI Powered)")
            else:
                print("  4. Remove Noise (AI) [UNAVAILABLE]")
            print()
            print("📝 CONTENT CREATION:")
            print("  5. Generate Smart Captions")
            if VISION_AI_AVAILABLE:
                print("  6. Generate AI Captions (Video Analysis)")
            else:
                print("  6. AI Captions [UNAVAILABLE]")
            print()
            print("🛠️ UTILITIES:")
            print("  7. File Manager")
            print("  8. System Information")
            print("  9. Cleanup Temporary Files")
            print("  0. Exit")
            print()
            
            choice = input("Enter your choice (0-9): ").strip()
            
            if choice == "1":
                self.extract_audio_from_url()
            elif choice == "2":
                self.extract_audio_from_file()
            elif choice == "3":
                self.remove_noise_basic()
            elif choice == "4" and AUDIO_AI_AVAILABLE:
                self.remove_noise_ai()
            elif choice == "5":
                self.generate_smart_captions()
            elif choice == "6" and VISION_AI_AVAILABLE:
                self.generate_ai_captions()
            elif choice == "7":
                self.show_file_manager()
            elif choice == "8":
                self.show_system_info()
            elif choice == "9":
                self.cleanup_temp_files()
            elif choice == "0":
                print("\n🎉 Thank you for using Ultimate Video Processor!")
                print("👋 Have a great day!")
                break
            else:
                print("❌ Invalid choice! Please enter 0-9.")
            
            if choice != "0":
                input("\nPress Enter to continue...")
                self.clear_screen()
                self.print_banner()

# =============================================================================
# APPLICATION ENTRY POINT
# =============================================================================

def main():
    """Main application entry point"""
    try:
        print("🚀 Starting Ultimate Video Processor...")
        processor = UltimateVideoProcessor()
        processor.main_menu()
    except KeyboardInterrupt:
        print("\n\n👋 Program interrupted by user. Goodbye!")
    except Exception as e:
        print(f"\n❌ Unexpected error: {str(e)}")
        print("Please make sure all dependencies are installed.")
        input("Press Enter to exit...")

if __name__ == "__main__":
    main()