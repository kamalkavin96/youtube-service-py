import yt_dlp
import os

# YouTube video URL
url = "https://www.youtube.com/watch?v=4IeCUl64Ar0"

# Folder to save captions
output_dir = "captions"
os.makedirs(output_dir, exist_ok=True)

ydl_opts = {
    "skip_download": True,           # Don't download video
    "writesubtitles": True,          # Download subtitles
    "writeautomaticsub": True,       # Download auto-generated captions
    "subtitleslangs": ["en"],        # Language
    "subtitlesformat": "vtt",        # Format: vtt/srt
    "outtmpl": os.path.join(output_dir, "%(title)s.%(ext)s"),
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    info = ydl.extract_info(url, download=True)

print("Caption download completed!")