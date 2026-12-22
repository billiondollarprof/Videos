# splits each voice into islands of sound (quiet of 70 ms or more between them)
import numpy as np, json, scipy.io.wavfile as wf
def env(x,L=480):
    n=len(x)//L;return 20*np.log10(np.sqrt((x[:n*L].reshape(n,L)**2).mean(1))+1e-9)
def islands(v,gap=6):
    sr,x=wf.read(v+'_48.wav');d=env(x)
    # high band too: soft f/s/h/th only show there
    from scipy.signal import butter,sosfilt
    h=env(sosfilt(butter(4,3000,'hp',fs=sr,output='sos'),x).astype(np.float32))
    nf,nh=np.percentile(d,5),np.percentile(h,5)
    on=(d>-40)|(h>-48)
    out=[];i=0
    while i<len(on):
        if on[i]:
            j=i;q=0;k=i
            while k<len(on) and q<gap:
                if on[k]:j=k;q=0
                else:q+=1
                k+=1
            out.append((i/100,(j+1)/100));i=j+1
        else:i+=1
    return out,nf,nh,np.percentile(d,80)
TH=12
if __name__=="__main__":
    for v in('v1','v2'):
        I,a,b,c=islands(v);print(v,len(I),'floor %.0f high %.0f speech %.0f'%(a,b,c),'voiced %.0f'%sum(q-p for p,q in I))
        json.dump(I,open(v+'_isl.json','w'))
        W=json.load(open(v+'_words.json'))
        for n,(p,q) in enumerate(I):
            ws=[f"{w['w']}" for w in W if p<=(w['s']+w['e'])/2<q or (w['s']<=p and w['e']>=q)]
            print(f"{v}#{n} {p:.2f}-{q:.2f} {' '.join(ws)}")
