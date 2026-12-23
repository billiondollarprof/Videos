# HIS REAL WALL, as filmed in every frame, with blue light turning purple on it (the "Just start" look). Nothing is painted on, nothing replaced.
# The table is wiped clean the same way as there: only its grey pixels are repainted, the room's own light and his arm's shadow stay.
# Never: a drawn texture (his note 2026-12-23: krokro "looks fake"), or light on his skin (he is cut out first and laid back on top).
import cv2,numpy as np
H,W=1920,1080
def poly(p,b=1.1):
    m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.int32(np.float32(p)*16)],255,cv2.LINE_AA,4);return cv2.GaussianBlur(m,(0,0),b)/255.
IPAD=[(-5,1322),(146,1301),(158,1304),(163,1312),(185,1555),(182,1567),(172,1575),(-5,1613)]
TOP=[(-5,1600),(182,1558),(180,1500),(345,1460),(345,1540),(-5,1660)];EDGE=[(-5,1660),(345,1540),(345,1605),(-5,1752)];LEG=[(76,1722),(135,1700),(138,1925),(79,1925)]
Y0,X1=1450,345;SH={'v1':4,'v2':0,'v3':-5}
MI,MT,ME,ML=poly(IPAD),poly(TOP),poly(EDGE),poly(LEG)
_y,_x=np.mgrid[0:H,0:W].astype(np.float32);_k=np.clip(_x/W*.75+(_y/1300)*.35-.12,0,1)[...,None]
RAMP=(np.float32([1.36,.95,.72])*(1-_k)+np.float32([1.42,.76,.98])*_k)*.92          # the same light as "Just start"
PLATE=cv2.imread('plate_raw.png')[:,::-1].astype(np.float32);OK=(PLATE.max(2)>0).astype(np.float32)
_ok=cv2.erode(OK,np.ones((9,9)));_lo=cv2.GaussianBlur(PLATE*_ok[...,None],(0,0),12)/(cv2.GaussianBlur(_ok,(0,0),12)[...,None]+1e-3)
GRAIN=np.clip((PLATE/np.maximum(_lo,8)-1)*cv2.GaussianBlur(cv2.erode(_ok,np.ones((15,15))),(0,0),4)[...,None],-.4,.25)   # the wall's own marks
DIM=.80
OFF=cv2.imread('ipad.png')[:,::-1].astype(np.float32)
def _shift(a,d):return a if d==0 else cv2.warpAffine(a,np.float32([[1,0,0],[0,1,d]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
_C={}
def shift(a,d):                                         # the still masks, moved once per take and kept
    k=(id(a),d)
    if k not in _C:_C[k]=(a,_shift(a,d))
    return _C[k][1]
UNDER=cv2.GaussianBlur(poly([(-5,1745),(345,1600),(345,1650),(-5,1840)],14),(0,0),2)
def behind(im,a,v):                                     # im: his frame (float), a: how much each pixel is him. returns the room behind him
    d=SH[v];bg=im.copy();n=cv2.resize(cv2.dilate((cv2.resize(a,(270,480),interpolation=cv2.INTER_AREA)>.02).astype(np.uint8),np.ones((5,5))).astype(np.float32),(W,H))
    n=np.clip(n*1.2,0,1);w=1-n                           # right at his edge and under him: the wall just beside him is carried in, so no rim
    sm=cv2.resize(bg*w[...,None],(270,480),interpolation=cv2.INTER_AREA);sw=cv2.resize(w,(270,480),interpolation=cv2.INTER_AREA);acc=0;tot=1e-6
    for s,g in((3,1.),(9,.05),(30,.002),(90,1e-4)):
        z=1 if s<9 else 2 if s<30 else 8;q=(270//z,480//z);b=lambda u:cv2.resize(cv2.GaussianBlur(cv2.resize(u,q,interpolation=cv2.INTER_AREA) if z>1 else u,(0,0),s/z),(270,480))
        acc=acc+b(sm)*g;tot=tot+b(sw)[...,None]*g
    fill=cv2.resize(acc/tot,(W,H));fill=fill*(1+shift(GRAIN,d+5))
    bg=bg*w[...,None]+fill*n[...,None]
    L=(bg@np.float32([.114,.587,.299]))[...,None]
    out=(bg+(L*RAMP-bg)*.86)*DIM                                           # the light lands on the wall
    # table: clean white, with the light that is really there
    t=np.zeros((H,W),np.float32);col=np.zeros((H,W,3),np.float32)
    q=bg[Y0:,:X1];l=L[Y0:,:X1,0];mx=q.max(2);sat=(mx-q.min(2))/np.maximum(mx,1)
    for M,g,base in((ML,.80,150),(ME,.86,150),(MT,1.,150)):
        m=shift(M,d)[Y0:,:X1];key=(m>.6)&(sat<.30)&(l>70);kk=key.astype(np.float32)
        lo=(cv2.GaussianBlur(l*kk,(0,0),20)+base*.02)/(cv2.GaussianBlur(kk,(0,0),20)+.02);dt=(l-cv2.GaussianBlur(l,(0,0),2))*.4*kk
        c=np.float32([204,201,195])*(np.clip(lo/165,.35,1.15)*g)[...,None]+dt[...,None];z=m[...,None];col[Y0:,:X1]=col[Y0:,:X1]*(1-z)+c*z;t[Y0:,:X1]=np.maximum(t[Y0:,:X1],m)
    under=shift(UNDER,d)[...,None];out=out*(1-under*.35)
    out=out*(1-t[...,None])+col*t[...,None]
    i=shift(MI,d)[...,None];pad=im if v!='v1' else shift(OFF,d);pad=pad*w[...,None]+shift(OFF,d)*n[...,None];return np.clip(out*(1-i)+pad*i,0,255)
