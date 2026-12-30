"""
slim.py: a small speed-up that leaves his sound alone: slim.py v1 1.025 -> v1/orig_s.wav, v1/warp.json
WHY: a normal speed tool rebuilds every moment of the voice and blurs the start of words, so he sounded far away (2026-12-30).
HOW: a held vowel is the same tiny wave over and over. One wave (4 to 14 ms) is lifted out where the next one is nearly identical, or where it is
     silent, spread evenly so the pace never jumps. Everything else is his recording, sample for sample. Pitch and volume do not move.
NEVER: takes anything from the start of a word or a consonant (they do not repeat, so they never qualify).
"""
import sys,json,numpy as np,soundfile as sf
d,F=sys.argv[1],float(sys.argv[2]);x,sr=sf.read(d+'/orig.wav');x=x.reshape(len(x),-1);m=x.mean(1);q=sr//16000;y=np.convolve(m,np.ones(q)/q,'same')[::q];n=len(y);D=len(m)/sr
W=200;hop=48;P=np.arange(400,n-900,hop);best=np.full(len(P),-1.);lag=np.zeros(len(P),int);cs=lambda a:np.concatenate([[0],np.cumsum(a)])
E=cs(y*y);e0=E[P+W]-E[P]
for L in range(64,225):
    c=cs(y[:-L]*y[L:]);r=(c[P+W]-c[P])/np.sqrt(e0*(E[P+L+W]-E[P+L])+1e-14);g=(E[P+L+W]-E[P+L])/(e0+1e-12);r=np.where((g>.7)&(g<1.42),r,-1)
    b=r>best+.004;best[b]=r[b];lag[b]=L
rms=np.sqrt(e0/W);quiet=(20*np.log10(rms+1e-9)<-56);best[quiet]=.995;lag[quiet]=160
need=D*(1-1/F);take=[];used=np.zeros(int(D*4)+8);cap=(1-1/F)*1.9*1.0;busy=np.zeros(n,bool)
for i in np.argsort(-best,kind='stable'):
    if need<=0 or best[i]<.8:break
    p,L=P[i],lag[i];k=int(p/16000*4);s=slice(max(p-480,0),p+2*L+480)
    if busy[s].any() or used[max(k-2,0):k+2].sum()+L/16000>cap+.006:continue
    busy[p:p+2*L]=True;used[k]+=L/16000;need-=L/16000;take.append((p,L,best[i],bool(quiet[i])))
take.sort();o=[];at=0;K=[[0,0]];gone=0
for p,L,_,_ in take:
    p,L=p*q,L*q;w=1440//2;ref=m[p:p+w];C=[(ref@m[p+l:p+l+w])/np.sqrt((ref@ref)*(m[p+l:p+l+w]@m[p+l:p+l+w])+1e-14) for l in range(L-q,L+q+1)];L=L-q+int(np.argmax(C))
    f=(.5-.5*np.cos(np.pi*(np.arange(L)+.5)/L))[:,None];o+=[x[at:p],x[p:p+L]*(1-f)+x[p+L:p+2*L]*f];at=p+2*L;gone+=L;K.append([(at-gone)/sr,at/sr])
o.append(x[at:]);z=np.concatenate(o);K.append([len(z)/sr,D]);sf.write(d+'/orig_s.wav',z,sr,subtype='FLOAT');json.dump(dict(F=F,D=len(z)/sr,K=K),open(d+'/warp.json','w'))
B=np.array([t[2] for t in take if not t[3]]);kept=sum(len(a) for a in o[0::2])/len(z)
print(f'{D:.2f} s -> {len(z)/sr:.2f} s, still to take {need:.2f}; {len(take)} waves out ({sum(t[3] for t in take)} in silence); likeness lowest {B.min():.3f}, middle {np.median(B):.3f}; {kept*100:.1f}% of the sound is the recording, sample for sample')
