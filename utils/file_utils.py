import os
import re
import shutil

def validate_file_path(file_path):
    """Validate if file exists and has correct extension"""
    if not os.path.exists(file_path):
        return False, "File does not exist!"
    
    valid_video_extensions = ['.mp4', '.avi', '.mov', '.mkv', '.webm', '.flv']
    valid_audio_extensions = ['.mp3', '.wav', '.m4a', '.flac', '.aac']
    
    file_ext = os.path.splitext(file_path)[1].lower()
    
    if file_ext in valid_video_extensions + valid_audio_extensions:
        return True, "Valid file"
    else:
        return False, f"Invalid file format. Supported: {', '.join(valid_video_extensions + valid_audio_extensions)}"

def sanitize_filename(filename):
    """Remove special characters from filename"""
    return re.sub(r'[^\w\s-]', '', filename)

def create_output_path(input_path, suffix="_processed"):
    """Create output path with suffix"""
    directory = os.path.dirname(input_path)
    filename = os.path.basename(input_path)
    name, ext = os.path.splitext(filename)
    
    new_filename = f"{name}{suffix}{ext}"
    return os.path.join(directory, new_filename)

def get_file_size(file_path):
    """Get file size in readable format"""
    size_bytes = os.path.getsize(file_path)
    
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024.0
    
    return f"{size_bytes:.2f} TB"

def ensure_directory(directory):
    """Ensure directory exists"""
    os.makedirs(directory, exist_ok=True)
    return directory