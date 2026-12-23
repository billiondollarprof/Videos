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
        if s[i,1]+s[i,3]<k.shape[0]-3:                     # not open at the bottom: only believed when dark shirt or arm is round it, never a bright hand
            u=k.astype(np.uint8);r=(cv2.dilate(u,np.ones((41,41)))>0)&(cv2.dilate(u,np.ones((17,17)))==0)
            if np.percentile(e[Y0:,X0:X1][r].max(1),70)>105:continue
        if out is None:out=np.zeros(e.shape[:2],np.uint8)
        out[Y0:,X0:X1][k]=1
    return out
def both(e):
    a,b=gap(e),gap2(e);return a if b is None else b if a is None else a|b
_b=both
def both(e):                                            # then spread to the edges of the same gap; a spread that runs on (a palm) is thrown away
    s=_b(e)
    if s is None:return None
    p,ok=_P;Y0,X0,X1=1500,120,500;q=cv2.GaussianBlur(e[Y0:,X0:X1],(0,0),1.2);z=slice(100,500);gn=np.clip(np.median(e[z,60:1000:7].reshape(-1,3),0)/np.median(p[z,60:1000:7].reshape(-1,3),0),.8,1.25)
    d=q-p[Y0:,X0:X1]*gn;m=((np.abs(d).max(2)<42)&(d.max(2)-d.min(2)<26)&(ok[Y0:,X0:X1]>0)&(q.max(2)>88)).astype(np.uint8);a=s[Y0:,X0:X1].copy();b=a.copy();A=int(a.sum())
    for i in range(16):
        c=cv2.dilate(b,np.ones((5,5),np.uint8))&(m|b)
        if c.sum()==b.sum():break
        b=c
    else:return s
    if b.sum()-A>max(.6*A,1500):return s
    s=s.copy();s[Y0:,X0:X1]=b;return s
