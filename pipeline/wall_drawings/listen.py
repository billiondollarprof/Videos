# reads the cut voice back with Whisper, 4 pieces at once
import json,sys,numpy as np,wave
from multiprocessing import Pool
model=sys.argv[1]
def init():
    global M
    from faster_whisper import WhisperModel
    M=WhisperModel(model,device="cpu",compute_type="int8",cpu_threads=2 if model=="large-v3" else 1)
def job(j):
    a,b=j;w=wave.open('cut16.wav');x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
    s,_=M.transcribe(x[int(a*16000):int(b*16000)],language="en",word_timestamps=True,condition_on_previous_text=False,suppress_tokens=[],initial_prompt="Umm, uh, eh. Claude, Gemini, Amara, StellaXafe, GitHub, Cloudflare, Supabase, Neon.")
    return [dict(w=w.word.strip(),s=round(w.start+a,3),e=round(w.end+a,3),p=round(w.probability,2)) for q in s for w in q.words]
if __name__=="__main__":
    E=json.load(open('edl.json'));st=[json.loads(open('starts.json').read())[k] for k in json.loads(open('starts.json').read())]
    B=[0]
    for t in st:
        if t-B[-1]>26:B.append(t)
    B.append(E['dur']);J=list(zip(B,B[1:]))
    with Pool(int(sys.argv[2]) if len(sys.argv)>2 else 4,init) as p:R=[w for r in p.map(job,J,chunksize=1) for w in r]
    json.dump(R,open(f'cut_words_{model}.json','w'))
    from keep import K
    for i,k in enumerate(K):
        a=st[i];b=st[i+1] if i+1<len(st) else 1e9
        print(i,k[0],k[1],f"{k[2]}-{k[3]} @{a:.1f}",' '.join(w['w'] for w in R if a-.05<=(w['s']+w['e'])/2<b-.05))
