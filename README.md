# ClipCaption

A starter web app for uploading videos up to 60 seconds, generating editable speech captions with open-source Whisper, and exporting subtitles as SRT.

## Features
- 60-second upload duration validation
- Whisper speech transcription
- Editable transcript and timestamps
- SRT subtitle export
- Flask backend and browser UI
- Temporary upload handling

## Local setup
1. Install Python 3.10+ and FFmpeg.
2. Install dependencies: `pip install -r requirements.txt`
3. Run: `python app.py`
4. Open the local address printed by Flask.

## Hosting note
Whisper and PyTorch require substantial CPU, memory, and disk. A free host may sleep or throttle, and Vercel static hosting alone cannot reliably run this backend. This starter is not hardened for public multi-user production. Avoid uploading sensitive videos.
