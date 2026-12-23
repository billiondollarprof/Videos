# WHAT: a second listener writes down what it hears, so no word is lost. RUN: listen.py file.wav [p for the pitch of each line]
from faster_whisper import WhisperModel;import json,librosa,numpy as np,sys
a,sr=librosa.load(sys.argv[1],sr=16000);m=WhisperModel('medium.en',device='cpu',compute_type='int8',cpu_threads=4);S,_=m.transcribe(a,language='en',beam_size=1)
for s in S:print(f'{s.start:.1f}',s.text)
if len(sys.argv)>2:
    d=json.load(open('tim.json'));o=[]
    for i,(x,y) in enumerate(d['seg']):f=librosa.yin(a[int(x*sr):int(y*sr)],fmin=65,fmax=350,sr=sr);o.append((i,int(np.median(f)),round(sum(w['i']==i for w in d['words'])/(y-x),1)))
    print(o)
