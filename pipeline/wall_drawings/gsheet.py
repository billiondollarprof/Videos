# every moment the final gap mask changed most, and an even spread: blue = what will be taken out
import numpy as np,cv2,base as B,sys
O=np.load('gaps.npz')['O'];g=np.array([np.unpackbits(a).sum() for a in O]).astype(int);d=np.abs(np.diff(g,prepend=g[0]))
pk=[];
for n in np.argsort(-d):
    if all(abs(n-m)>8 for m in pk):pk.append(int(n))
    if len(pk)==40:break
ns=sorted(pk) if len(sys.argv)<2 else [int(round(float(t)*30)) for t in sys.argv[1:]];R=[]
for n in ns:
    _,v,x=B.where(n/30);e=B.SRC.get(v,int(round(x*30)))[1300:1920,0:620].copy();m=np.unpackbits(O[n])[:420*380].reshape(420,380);e[200:,120:500][m>0]=(255,0,0);e=cv2.resize(e,(240,240));cv2.putText(e,f'{n/30:.2f}',(4,20),0,.6,(0,255,255),2);R.append(e)
cv2.imwrite('gs.jpg',np.vstack([np.hstack(R[i:i+10]) for i in range(0,40,10)]))
