# NEW CUT, his sound exactly as recorded: cut2.py v1. Speed 1.0, no volume change, no cleaning, nothing added. Only silence is made shorter, using his own real pause sound.
# Never: cut closer than KA after a word dies away or KB before the next one starts.
import sys,json,numpy as np,soundfile as sf
d=sys.argv[1];x,r=sf.read('raw_st.wav',dtype='float32');E=json.load(open(d+'/edl.json'))['P'];m=x[:,0].astype(np.float64)*1.413;c=np.r_[0,np.cumsum(m*m)]
END=[(float(sys.argv[2]),float(sys.argv[3]))] if len(sys.argv)>3 else []
TH=-54;KA,KB=.065,.045
def lev(t,w=.004):a=max(int((t-w)*r),0);b=min(int((t+w)*r),len(m));return 10*np.log10((c[b]-c[a])/(b-a)+1e-14)
# 1. the stretches kept last time, joined back where the only thing removed between them was silence
for i,p in enumerate(E[:-1]):
    if E[i+1]['n']!=p['n']:p['d']-=.16      # last time a made silence was counted in here
K=[]
for p in E+[dict(n='end',s=a,d=b-a) for a,b in END]:
    s,e=p['s'],p['s']+p['d']
    if K and K[-1][0]==p['n'] and 0<=s-K[-1][2]<2.5 and max(lev(v) for v in np.arange(K[-1][2],s+.005,.005))<-45:K[-1][2]=e
    else:K.append([p['n'],s,e])
# 2. make each silence shorter
Q=[];rep=[];br=[];WD=[(w[1],w[2]) for w in json.load(open('ctc_raw.json'))]
for i,(n,s,e) in enumerate(K):
    u=np.arange(s,e+.001,.0025);q=np.array([lev(v)<TH for v in u]);on=np.where(~q)[0];runs=np.split(on,np.where(np.diff(on)>1)[0]+1)
    # breaths. A word is a loud core plus everything joined to it, until 25 ms of real silence. A short soft sound close by (the t of "it", the h of "human") also stays.
    #          What stands alone and is soft all through is a breath, and goes.
    M=[]
    for R in runs:
        if M and u[R[0]]-u[M[-1][-1]]<.025:M[-1]=np.r_[M[-1],R]
        else:M.append(R)
    lv=[max(lev(v) for v in u[R]) for R in M];core=[l>-38 for l in lv];keepr=[]
    for k,R in enumerate(M):
        p,w=u[R[0]],u[R[-1]];near=(k and core[k-1] and p-u[M[k-1][-1]]<.13 and w-p<.11) or (k+1<len(M) and core[k+1] and u[M[k+1][0]]-w<.07 and w-p<.13)
        if core[k] or near:keepr.append(R)
        else:br.append((n,round(p,2),round(w-p,2),round(lv[k])))
    runs=keepr
    on=np.concatenate(runs);a=u[on[0]]-KB
    if a<s:
        bad=[v for v in np.arange(a,s,.0025) if lev(v)>-50];a=min(s,bad[-1]+.006) if bad else a
    z=u[on[-1]]+KA;cur=a
    for A,B in zip(runs,runs[1:]):
        g=u[B[0]]-u[A[-1]];keep=max(KA+KB,min(.075+.10*g,.17)) 
        if g>keep+.03:Q.append([n,cur,u[A[-1]]+KA+(keep-KA-KB)*.6]);cur=u[B[0]]-KB-(keep-KA-KB)*.4;rep.append(g-keep)
    ex=.10 if i+1<len(K) and K[i+1][0]!=n else 0
    z=min(z+ex,s+99);
    k=np.arange(e,z,.0025);bad=[v for v in k if lev(v)>-50]
    if bad:z=max(e,bad[0]-.006)      # the longer rest between two thoughts is his own room, never the start of another word
    Q.append([n,cur,z])
# 3. join. 4 ms fades, in silence only
y=[];P=[];T=0;f=int(.004*r);fr=np.linspace(0,1,f,dtype='float32')[:,None]
for n,a,b in Q:
    i,j=int(round(a*r)),int(round(b*r));s=x[i:j].copy();s[:f]*=fr;s[-f:]*=fr[::-1];P.append(dict(n=n,s=i/r,t=T/r,d=(j-i)/r));y.append(s);T+=j-i
y=np.concatenate(y);sf.write(d+'/orig.wav',y,r,'FLOAT');json.dump(dict(P=P,D=T/r),open(d+'/new.json','w'))
print(d,len(K),'stretches',len(P),'pieces %.1f s; silence taken out %.1f s in %d places'%(T/r,sum(rep),len(rep)));print('loud edges',[(n,round(v,2),round(lev(v))) for n,a,b in Q for v in(a,b) if lev(v)>-48])
print('breaths out',len(br),'%.1f s'%sum(b[2] for b in br),br)
