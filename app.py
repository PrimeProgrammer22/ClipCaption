import os, tempfile, subprocess
from pathlib import Path
from flask import Flask, render_template, request, jsonify, send_file
import whisper

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024
UPLOAD_DIR = Path(tempfile.gettempdir()) / 'clipcaption_uploads'
UPLOAD_DIR.mkdir(exist_ok=True)
MODEL_NAME = os.getenv('WHISPER_MODEL', 'base')
model = None

def get_duration(path):
    out = subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','default=noprint_wrappers=1:nokey=1',str(path)], text=True)
    return float(out.strip())

@app.get('/')
def index(): return render_template('index.html')

@app.post('/api/transcribe')
def transcribe():
    global model
    f = request.files.get('video')
    if not f or not f.filename: return jsonify(error='Choose a video file first.'),400
    suffix = Path(f.filename).suffix.lower()
    if suffix not in {'.mp4','.mov','.mkv','.webm','.avi','.m4v'}: return jsonify(error='Unsupported video format.'),400
    path = UPLOAD_DIR / (next(tempfile._get_candidate_names()) + suffix)
    try:
        f.save(path)
        duration = get_duration(path)
        if duration > 60: return jsonify(error='Video must be 60 seconds or shorter.'),400
        if model is None: model = whisper.load_model(MODEL_NAME)
        result = model.transcribe(str(path))
        segments = [{'start':round(s['start'],2),'end':round(s['end'],2),'text':s['text'].strip()} for s in result.get('segments',[])]
        return jsonify(language=result.get('language',''),segments=segments)
    except Exception as e:
        app.logger.exception('Transcription failed')
        return jsonify(error='Could not process video. Check FFmpeg and Whisper setup, then try again.'),500
    finally:
        path.unlink(missing_ok=True)

@app.post('/api/srt')
def srt():
    data=request.get_json(silent=True) or {}
    segments=data.get('segments',[])
    def stamp(t):
        ms=int(round(float(t)*1000)); h=ms//3600000; ms%=3600000; m=ms//60000; ms%=60000; s=ms//1000; ms%=1000
        return f'{h:02}:{m:02}:{s:02},{ms:03}'
    content='\n\n'.join(f'{i+1}\n{stamp(x.get("start",0))} --> {stamp(x.get("end",0))}\n{x.get("text","")}' for i,x in enumerate(segments))+'\n'
    from io import BytesIO
    return send_file(BytesIO(content.encode('utf-8')),mimetype='text/plain',as_attachment=True,download_name='captions.srt')

if __name__=='__main__': app.run(host='0.0.0.0',port=int(os.getenv('PORT',5000)),debug=False)
