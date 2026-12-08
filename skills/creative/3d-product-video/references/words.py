"""Word-level timings per VO line via faster-whisper.
Run: uv run --with faster-whisper --with scipy --with numpy python tools/words.py
In:  src/vo.json  {lines:[{id,text,start,end}]}  and assets/audio/vo/<id>.wav per line
Out: src/words.json {line_id: [{w,s,e}]} in absolute video seconds.
Pass raw numpy audio (16 kHz float32), NOT a file path: faster-whisper's PyAV path raised
`open() got an unexpected keyword argument 'metadata_errors'` here.
Synthetic TTS often mis-hears brand names (Nalja -> Nulljaw); keep display words from the script
and use only the timings. If word counts differ, merge by hand or fall back to proportional-by-characters.
"""
import json, os
import numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
vo = json.load(open(os.path.join(ROOT, 'src/vo.json')))
m = WhisperModel('small.en', device='cpu', compute_type='int8')
out = {}
for L in vo['lines']:
    sr, a = wavfile.read(os.path.join(ROOT, f"assets/audio/vo/{L['id']}.wav")); a = a.astype(np.float32)
    if a.ndim > 1: a = a.mean(1)
    if abs(a).max() > 1.5: a = a / 32768.0
    a = resample_poly(a, 16000, sr).astype(np.float32)
    segs, _ = m.transcribe(a, word_timestamps=True, language='en', beam_size=5, vad_filter=False, condition_on_previous_text=False)
    ws = []
    for s in segs:
        for w in s.words: ws.append({'w': w.word.strip(), 's': round(L['start'] + w.start, 3), 'e': round(L['start'] + w.end, 3)})
    out[L['id']] = ws
    print(L['id'], ' '.join(f"{w['w']}@{w['s']-L['start']:.2f}" for w in ws))
json.dump(out, open(os.path.join(ROOT, 'src/words.json'), 'w'), indent=1)
