# Which words are really there: the recording or the cut, whole file, in about a minute. Never use it for spelling, it writes what it hears.
# ctcall.py FILE OUT.json : the whole file, 4 at a time, split at quiet places
import sys,json,numpy as np
from multiprocessing import get_context
def job(q):
    import torch,sounds as ctc;torch.set_num_threads(1);x=ctc.load(sys.argv[1]);return [w for a,b in q for w in ctc.words(x[int(a*16000):int(b*16000)],a)]
if __name__=='__main__':
    import subprocess
    x=np.frombuffer(subprocess.run(f'ffmpeg -v error -i {sys.argv[1]} -ac 1 -ar 16000 -f f32le -',shell=True,capture_output=True).stdout,np.float32)
    T=len(x)/16000;E=np.array([np.sqrt((x[i:i+800]**2).mean()) for i in range(0,len(x),800)]);B=[0.]
    while T-B[-1]>14:
        k=np.arange(int((B[-1]+7)*20),int((B[-1]+13)*20));c=[E[i-1:i+3].max() for i in k];B.append(k[int(np.argmin(c))]/20+.05)
    B.append(T);S=list(zip(B,B[1:]))
    with get_context('spawn').Pool(4) as p:R=sorted([w for r in p.map(job,[S[i::4] for i in range(4)]) for w in r],key=lambda w:w[1])
    json.dump(R,open(sys.argv[2],'w'))
