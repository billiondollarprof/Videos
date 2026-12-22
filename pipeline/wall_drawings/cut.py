# builds the edit list (pieces of source time) and the cut voice. Never cuts at a loud point: every edge is snapped to a dip.
import json,numpy as np,scipy.io.wavfile as wf,subprocess
from islands import islands,env
from keep import *
SR=48000;X={v:wf.read(v+'_48.wav')[1].astype(np.float32) for v in('v1','v2')}
F={v:env(X[v],240) for v in X}                       # level every 5 ms
F={v:np.convolve(F[v],np.ones(3)/3,'same') for v in F}
I={v:islands(v)[0] for v in X}
def snap(v,t,r=.05):
    a=max(int((t-r)*200),0);b=int((t+r)*200)+1
    k=np.arange(a,b);c=np.maximum(F[v][a:b],-60)+np.abs(k/200-t)*30
    i=int(np.argmin(c));return k[i]/200+.0025,F[v][k[i]]
P=[];rep=[]
for n,(part,v,a,b) in enumerate(K):
    a2,la=snap(v,a);b2,lb=snap(v,b)
    for t,l in((a2,la),(b2,lb)):
        if l>-38:rep.append(f"{part} {v} {t:.2f} edge at {l:.0f} dB")
    isl=[(max(p,a2),min(q,b2)) for p,q in I[v] if q>a2+.01 and p<b2-.01]
    isl=[(p,q) for p,q in isl if not any(x<=p and q<=y for x,y in D[v])]
    run=[]
    for p,q in isl:
        # blank little sounds standing alone (a breath, a click): quiet and far from both neighbours -> out
        if run and p-run[-1][1]<=GAP+.03:run[-1][1]=q
        else:run.append([p,q])
    run=[r for r in run if not(r[1]-r[0]<.16 and F[v][int(r[0]*200):int(r[1]*200)+1].max()<-30)]
    h=GAP/2
    for j,(p,q) in enumerate(run):
        lo=a2 if j==0 else run[j-1][1]; hi=b2 if j==len(run)-1 else run[j+1][0]
        s=max(p-h,lo if j==0 else (lo+p)/2) ; e=min(q+h,hi if j==len(run)-1 else (hi+q)/2)
        P.append([part,v,round(s,4),round(e,4),n])
rms=lambda v:np.sqrt(np.mean(np.concatenate([X[v][int(p[2]*SR):int(p[3]*SR)] for p in P if p[1]==v])**2))
g={'v1':1.0,'v2':float(rms('v1')/rms('v2'))}
x=int(.006*SR);w=np.sin(np.linspace(0,np.pi/2,x))**2
out=np.zeros(0,np.float32);M=[]
for i,(part,v,s,e,n) in enumerate(P):
    y=X[v][int(s*SR):int(e*SR)]*g[v];y=y.copy();y[:x]*=w;y[-x:]*=w[::-1]
    if len(out):                                   # overlap by the short fade
        o=len(out)-x;out=np.concatenate([out[:o],out[o:]+y[:x],y[x:]])
    else:out=y;o=0
    M.append(dict(part=part,v=v,s=s,e=e,n=n,t=o/SR))
json.dump(dict(P=M,dur=len(out)/SR,gain=g),open('edl.json','w'))
wf.write('voice_cut.wav',SR,out.astype(np.float32))
subprocess.run('ffmpeg -v error -y -i voice_cut.wav -ac 1 -ar 16000 -af volume=-9dB -c:a pcm_s16le cut16.wav',shell=True,check=True)
print(len(P),'pieces, cut %.1f s, at %.1fx %.1f s'%(len(out)/SR,SPEED,len(out)/SR/SPEED),'gain',g);print('\n'.join(rep))
t0={}
for m in M:t0.setdefault(m['n'],m['t'])
open('starts.json','w').write(json.dumps(t0))
