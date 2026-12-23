# Reads the final voice (voice11.wav) back with NO hint of the script, a few parts at a time, and prints it to be read against capwords.py.
# Why: a check that knows the script fills in a missing word by itself, and that is how "their" and "to" were lost once (2026-12-23).
# Never: given a prompt. G is the parts to join per window (first, after last): edit it for each video.
import json,numpy as np,subprocess
from multiprocessing import Pool
def init():
    global M
    from faster_whisper import WhisperModel
    M=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=1)
def job(j):
    n,x=j;return n,' '.join(s.text for s in M.transcribe(np.pad(x,6000),language='en',temperature=0,condition_on_previous_text=False)[0])
x=np.frombuffer(subprocess.run('ffmpeg -v error -i voice11.wav -ac 1 -ar 16000 -f f32le -',shell=True,capture_output=True).stdout,np.float32)
if __name__=='__main__':
    P=json.load(open('edl.json'))['P'];G=[(0,3),(3,4),(4,7),(7,9),(9,10),(10,11),(11,13),(13,14),(14,16),(16,20),(20,21),(21,22),(22,24),(24,25),(25,27),(27,29)]
    S=lambda n:next((p['t'] for p in P if p['n']>=n),1e9)/1.1
    with Pool(4,init) as p:
        for n,t in p.imap(job,[(a,x[int(S(a)*16000):int(min(S(b),len(x)/16000)*16000)]) for a,b in G]):print(n,t,flush=True)
