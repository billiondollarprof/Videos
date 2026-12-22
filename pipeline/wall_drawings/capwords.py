# final caption words: his spelling (TXT, one line per kept part) with Whisper's times moved onto the final cut and to 1.1x
import json,re,difflib
from keep import SPEED
TXT=open('kept_lines.txt').read().strip().split('\n')   # his words, one line per kept part; stays in projects/
O=json.load(open('edl_words.json'))['P'];N=json.load(open('edl.json'));NP=N['P'];R=json.load(open('words_raw.json'))
def tosrc(t):
    m=[q for q in O if q['t']<=t+1e-6][-1];return m['n'],m['s']+min(t-m['t'],m['e']-m['s'])
def tocut(n,x):
    c=[q for q in NP if q['n']==n];m=[q for q in c if q['s']<=x+1e-6]
    if not m:return c[0]['t']
    m=m[-1];return m['t']+min(x-m['s'],m['e']-m['s'])
norm=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
S={}
for w in R:
    mid=(w['s']+w['e'])/2;n,_=tosrc(mid);S.setdefault(n,[]).append((w['w'],*( tosrc(max(w['s'],[q['t'] for q in O if q['n']==n][0]))[1],tosrc(w['e'])[1])))
out=[]
for n,line in enumerate(TXT):
    A=line.split();H=S.get(n,[]);c=[q for q in NP if q['n']==n];t0=c[0]['t'];t1=c[-1]['t']+c[-1]['e']-c[-1]['s']
    T=[None]*len(A);sm=difflib.SequenceMatcher(None,[norm(a) for a in A],[norm(h[0]) for h in H],autojunk=False)
    for op,a0,a1,b0,b1 in sm.get_opcodes():
        if op=='equal':
            for i in range(a1-a0):T[a0+i]=(tocut(n,H[b0+i][1]),tocut(n,H[b0+i][2]))
        elif op=='replace':
            s,e=tocut(n,H[b0][1]),tocut(n,H[b1-1][2]);L=[len(A[i])+1 for i in range(a0,a1)];u=s
            for i in range(a0,a1):v=u+(e-s)*L[i-a0]/sum(L);T[i]=(u,v);u=v
        elif op=='insert':print('no time for',n,A[a0:a1])
        else:print('dropped by text',n,[h[0] for h in H[b0:b1]])
    for i in range(len(A)):
        if T[i] is None:
            s=T[i-1][1] if i else t0;nx=next((T[j][0] for j in range(i+1,len(A)) if T[j]),t1);T[i]=(s,max(nx,s+.05))
    for i,a in enumerate(A):out.append(dict(w=a,n=n,s=round(max(T[i][0],t0)/SPEED,3),e=round(min(max(T[i][1],T[i][0]+.04),t1)/SPEED,3)))
for a,b in zip(out,out[1:]):
    if b['s']<a['s']:b['s']=a['s']+.03
    a['e']=min(max(a['e'],a['s']+.05),b['s']) if b['s']>a['s'] else a['e']
json.dump(out,open('cap.json','w'));print(len(out),'words, end',out[-1]['e'],'of',N['dur']/SPEED)
