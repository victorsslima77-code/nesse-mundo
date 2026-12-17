import sys,wave,json,numpy as np
from faster_whisper import WhisperModel
w=wave.open(sys.argv[1]);sr=w.getframerate();a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
import subprocess
r=subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout
x=np.frombuffer(r,np.float32)
m=WhisperModel('small',device='cpu',compute_type='int8')
s,i=m.transcribe(x,language='pt',word_timestamps=True,beam_size=5)
W=[dict(w=q.word.strip(),i=round(float(q.start),3),f=round(float(q.end),3)) for g in s for q in g.words]
json.dump(W,open(sys.argv[2],'w'),ensure_ascii=False)
print(len(x)/16000);print(' '.join(f"{q['w']}[{q['i']:.2f}]" for q in W))
