# ClipCaption

Static browser-first subtitle creator for Vercel. Select a browser-decodable video up to 60 seconds, transcribe speech locally with Whisper Tiny via Transformers.js/ONNX, edit caption text and timestamps, and export SRT.

## Deployment
Import this repository into Vercel. No Python runtime, build command, or server-side dependencies are needed. Vercel serves the static files.

## Processing and privacy
The browser decodes video audio with Web Audio, resamples it to 16 kHz mono, and runs the Whisper Tiny ONNX model locally. Model files download from Hugging Face on first use and may be cached by the browser. Video/audio are not uploaded to a ClipCaption server.

## Limitations
Browser codec support and available memory/CPU vary by device. First-time model download and transcription may take several minutes. Some mobile or low-memory devices may not have enough resources. No accounts or server-side media storage are included.
