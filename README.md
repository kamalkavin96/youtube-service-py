# youtube-service-py

FastAPI server for YouTube video download and caption extraction using `yt-dlp`.

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

`yt-dlp` can download many formats by itself, but merging separate video/audio streams and extracting audio needs `ffmpeg` installed and available on `PATH`.

## Run

```powershell
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Open API docs:

```text
http://localhost:8000/docs
```

## Endpoints

- `GET /health` - service status and ffmpeg availability.
- `POST /metadata` - read video metadata and available caption languages.
- `POST /download/video` - download video or audio.
- `POST /captions/extract` - extract captions/subtitles.
- `GET /files/{file_path}` - serve files under the local `output` folder.

## Examples

Get metadata:

```powershell
Invoke-RestMethod -Method Post http://localhost:8000/metadata `
  -ContentType "application/json" `
  -Body '{"url":"https://www.youtube.com/watch?v=VIDEO_ID"}'
```

Download video:

```powershell
Invoke-RestMethod -Method Post http://localhost:8000/download/video `
  -ContentType "application/json" `
  -Body '{"url":"https://www.youtube.com/watch?v=VIDEO_ID","format":"bestvideo+bestaudio/best","merge_output_format":"mp4"}'
```

Extract captions:

```powershell
Invoke-RestMethod -Method Post http://localhost:8000/captions/extract `
  -ContentType "application/json" `
  -Body '{"url":"https://www.youtube.com/watch?v=VIDEO_ID","language":"en","auto_generated":true,"format":"srt"}'
```

Download audio only:

```powershell
Invoke-RestMethod -Method Post http://localhost:8000/download/video `
  -ContentType "application/json" `
  -Body '{"url":"https://www.youtube.com/watch?v=VIDEO_ID","audio_only":true,"audio_format":"mp3"}'
```

Downloaded files are written to `output/videos`, and captions are written to `output/captions`.
Download and caption responses include `file_url`, which can be called against the same server to fetch the generated file.
