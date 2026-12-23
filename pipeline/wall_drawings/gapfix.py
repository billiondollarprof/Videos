# finds the bit of old wall seen between his arm and his body. Must touch the bottom of the frame and have the wall's own colour. Never a hand.
import cv2,numpy as np
REF=np.float32([104,123,161])
def gap(e):                                             # e: flipped frame, float. returns 1920x1080 mask or None
    q=e[1600:,170:480];b,g,r=q[...,0],q[...,1],q[...,2];Y=np.maximum(g,12)
    w=((g-b)/Y>.10)&((r-g)/Y>.2)&((r-g)/Y<.42)&(r>108);w=cv2.morphologyEx(w.astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9)))
    n,l,s,_=cv2.connectedComponentsWithStats(w);out=None
    for i in range(1,n):
        if s[i,4]<120 or s[i,1]+s[i,3]<316:continue
        k=l==i;p=q[k]
        if np.abs(np.median(p,0)-REF).max()>30 or p.mean(1).std()>11:continue
        if out is None:out=np.zeros(e.shape[:2],np.uint8)
        out[1600:,170:480][k]=1
    return out
_P=None
def gap2(e):                                            # the same, measured against the real empty room: also works when his arm closes the gap below
    global _P
    if _P is None:
        p=cv2.imread('plate_raw.png')[:,::-1].astype(np.float32);ok=(p.max(2)>0).astype(np.uint8);ok=cv2.erode(ok,np.ones((5,5)));_P=(cv2.GaussianBlur(p,(0,0),3),ok)
    p,ok=_P;Y0,X0,X1=1500,120,500;z=slice(100,500);gn=np.clip(np.median(e[z,60:1000:7].reshape(-1,3),0)/np.median(p[z,60:1000:7].reshape(-1,3),0),.8,1.25)
    q=cv2.GaussianBlur(e[Y0:,X0:X1],(0,0),1.5)-p[Y0:,X0:X1]*gn;w=((np.abs(q-np.median(q,axis=(0,1))*0).max(2)<24)&(ok[Y0:,X0:X1]>0)&(e[Y0:,X0:X1].max(2)>78)).astype(np.uint8)
    w=cv2.morphologyEx(w,cv2.MORPH_OPEN,np.ones((7,7)));n,l,s,_=cv2.connectedComponentsWithStats(w);out=None
    for i in range(1,n):
        if s[i,4]<900:continue
        k=l==i
        if q[k].mean(1).std()>6.5 or q[k].std(0).max()>8:continue
        if out is None:out=np.zeros(e.shape[:2],np.uint8)
        out[Y0:,X0:X1][k]=1
    return out
def both(e):
    a,b=gap(e),gap2(e);return a if b is None else b if a is None else a|b
