from datetime import datetime

import json
import yt_dlp
import os

DOWNLOAD_PATH = "data/raw/videos"
DEBUG_PATH = "data/debug"


def save_debug_info(info: dict):
    os.makedirs(DEBUG_PATH, exist_ok=True)

    filename = f"{info.get('id', 'unknown')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    filepath = os.path.join(DEBUG_PATH, filename)

    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(info, f, indent=2, ensure_ascii=False, default=str)

    return filepath


class VideoService:

    def extract_info(self, url: str):
        ydl_opts = {
            'quiet': True,
            'skip_download': True
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)

        debug_file = save_debug_info(info)
        print(f"Debug saved at: {debug_file}")

        formats = []

        for f in info.get("formats", []):

            if f.get("video_ext") == "none":
                continue

            formats.append({
                "format_id": f.get("format_id"),
                "ext": f.get("ext"),
                "resolution": f.get("resolution"),
                "filesize": f.get("filesize"),
                "fps": f.get("fps"),
                "vcodec": f.get("vcodec"),
                "acodec": f.get("acodec"),
                "format_note": f.get("format_note")
            })

        return {
            "video_id": info.get("id"),
            "title": info.get("title"),
            "duration": info.get("duration"),
            "thumbnail": info.get("thumbnail"),
            "formats": formats
        }

    def download_video(self, url: str, format_id: str, filename: str = None):
        os.makedirs(DOWNLOAD_PATH, exist_ok=True)

        output_template = os.path.join(
            DOWNLOAD_PATH,
            filename if filename else "%(title)s.%(ext)s"
        )

        ydl_opts = {
            'format': format_id,
            'outtmpl': output_template,
            'merge_output_format': 'mp4'
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            result = ydl.extract_info(url, download=True)

        return output_template.replace("%(title)s", result.get("title"))
