# ClipCaption

ClipCaption is a web starter app for short-video speech transcription and subtitle editing. Upload a video up to 60 seconds, transcribe speech with open-source Whisper, edit text and timing, then export an `.srt` subtitle file.

## Features
- Upload video with a 60-second duration limit
- Whisper speech-to-text transcription
- Editable caption text and start/end timestamps
- Download captions as SRT
- Flask backend and responsive browser UI
- Temporary upload cleanup

## Run locally
Prerequisites: Python 3.10+, FFmpeg (including `ffprobe`), and enough free disk/RAM for Whisper and PyTorch.

```bash
pip install -r requirements.txt
python app.py
```
Open `http://127.0.0.1:5000`.

The first transcription downloads a Whisper model and can take time. Set `WHISPER_MODEL=tiny` for a lighter model; default is `base`.

## Docker
Build the included Dockerfile. It installs FFmpeg and defaults to the smaller `tiny` model on port 7860.

## Deployment and privacy notes
This is a starter, not production-hardened for public multi-user use. It has no account system or persistent job storage. Uploads are deleted after processing; results remain in the browser. Do not upload confidential videos. Free hosts may sleep, throttle CPU, or limit disk/memory. Whisper/PyTorch are heavy and may be slow or fail on constrained free tiers. Vercel static hosting alone cannot run this Python inference backend.
