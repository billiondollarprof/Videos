# in the finished time (1.1): where he looks away. Prints stretches and the words in them
import json,sys,numpy as np
d=sys.argv[1];E=json.load(open(d+'/edl.json'));P=E['P'];G=np.array([[np.nan if v is None else v for v in r] for r in json.load(open('gaze.json'))])
aw=np.isnan(G[:,1])|(G[:,1]>25)|(G[:,2]>14)
N=int(E['D']/1.1*30);A=np.zeros(N,bool);Y=np.zeros(N)
def raw(n):
    t=n/30*1.1;p=[p for p in P if p['t']<=t+1e-6][-1];return p['s']+min(t-p['t'],p['d']-.17 if 0 else p['d']),p
for n in range(N):r=raw(n)[0];i=min(int(round(r*10)),len(G)-1);A[n]=aw[max(i-1,0):i+2].any()
r=[];s=None
for i in range(N+1):
    v=i<N and A[i]
    if v and s is None:s=i
    if not v and s is not None:
        if r and s-r[-1][1]<20:r[-1][1]=i
        else:r.append([s,i])
        s=None
C=json.load(open(d+'/ctc.json')) if len(sys.argv)>2 else []
for a,b in r:print('%.2f-%.2f (%.2f) %s raw %.1f'%(a/30,b/30,(b-a)/30,raw(a)[1]['n'],raw(a)[0]))
print('sum',sum(b-a for a,b in r)/30);json.dump(r,open(d+'/away.json','w'))
