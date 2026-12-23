# THE LOOK: a clean table, a colour grade, and a light touch-up of his face, all automatic.
# Why  : his notes on "Just start" (2026-12-23): the table looks dirty, no colour grade, lips too dark, nothing by hand.
# How  : table  = a fixed shape (the camera never moves). Only grey pixels inside it are repainted, so his red shirt and skin
#                 are left alone. The room's own light and his arm's shadow stay on the new surface.
#        grade  = one colour table made once from a formula: skin colours are protected, the wall and shadows carry the look.
#        face   = MediaPipe Face Landmarker (free, Google) finds the lips on every frame. The colour there is warmed a little.
# FAULT KNOWN (2026-12-23): light() finds the wall by colour, and his open palm is pale enough to be taken for wall, so it goes blue.
#        Before using it again: take a person cut-out (body, arms, hands) out of the mask, then look at every raised hand.
# Never: never changes the shape of his face, never lightens his skin tone, never repaints the wall.
import cv2,numpy as np
# --- 1. table (flipped take 1, 1080 x 1920)
TOP=np.array([[-5,1596],[60,1597],[196,1614],[236,1622],[236,1668],[-5,1806]]);EDGE=np.array([[-5,1806],[236,1666],[236,1722],[-5,1904]])
LEG=np.array([[118,1812],[196,1752],[236,1724],[236,1925],[122,1925]])
Y0,X1=1560,300
def poly(p,s=1.2):
    m=np.zeros((1920-Y0,X1),np.uint8);cv2.fillPoly(m,[p-[0,Y0]],255);return cv2.GaussianBlur(m,(0,0),s)/255.
MT,ME,ML=poly(TOP),poly(EDGE),poly(LEG)
def wood():
    r=np.random.default_rng(4);h,w=600,900;y,x=np.mgrid[0:h,0:w].astype(np.float32)
    n=cv2.resize(r.random((9,5)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC);g=.5+.5*np.sin((y/15+n*9))
    f=cv2.GaussianBlur(r.random((h,w)).astype(np.float32),(0,0),sigmaX=26,sigmaY=.8);f=(f-f.mean())/f.std()
    k=1+.10*(g-.5)+.05*f;img=np.array([62,104,158],np.float32)*k[...,None]
    P=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32([[-260,1590-Y0],[236,1620-Y0],[236,1720-Y0],[-260,2060-Y0]]))
    return cv2.warpPerspective(img,P,(X1,1920-Y0),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT)
WOOD=wood()
def table(im,kind):
    q=im[Y0:,:X1].astype(np.float32);L=q@np.float32([.114,.587,.299]);mx=q.max(2);sat=(mx-q.min(2))/np.maximum(mx,1)
    red=q[...,2]-np.maximum(q[...,1],q[...,0]);grn=q[...,1]-np.maximum(q[...,2],q[...,0])
    key=np.clip((26-red)/14,0,1)*np.clip((14-grn)/8,0,1)*np.clip((.42-sat)/.12,0,1)
    key=cv2.GaussianBlur(cv2.morphologyEx(key,cv2.MORPH_CLOSE,np.ones((9,9))),(0,0),4);key=np.clip((key-.45)/.45,0,1)
    out=q.copy()
    for M,g in((MT,1.0),(ME,.86),(ML,.93)):
        a=M*key;w=(a>.6).astype(np.float32)
        if w.sum()<150:continue
        lo=cv2.GaussianBlur(L*w,(0,0),22)/(cv2.GaussianBlur(w,(0,0),22)+1e-3);d=(L-cv2.GaussianBlur(L,(0,0),2))*.35
        s=np.clip(lo/138,.2,1.25)**.85*g
        c=np.float32([226,226,222])*s[...,None] if kind=='white' else WOOD*(s*1.12)[...,None]
        out=out*(1-a[...,None])+(c+d[...,None])*a[...,None]
    im=im.copy();im[Y0:,:X1]=np.clip(out,0,255).astype(np.uint8);return im
# --- 2. grade: a 33-step colour table
def grade_lut(kind):
    n=33;g=np.linspace(0,1,n,dtype=np.float32);r,G,b=np.meshgrid(g,g,g,indexing='ij');c=np.stack([r,G,b],-1)
    L=(c@np.float32([.299,.587,.114]))[...,None];hsv=cv2.cvtColor(c.reshape(-1,1,3),cv2.COLOR_RGB2HSV).reshape(n,n,n,3);h,s=hsv[...,0],hsv[...,1]
    band=lambda a,w:np.exp(-(((h-a+180)%360-180)/w)**2)[...,None]
    wall=band(48,13)*np.clip(s*3,0,1)[...,None];redm=(band(350,14)*np.clip((s-.55)*4,0,1)[...,None])
    x=c.copy();x=x+(L-x)*redm*.16                                   # the shirt a little calmer
    x=x+.055*np.sin((x-.5)*2*np.pi)*.55                             # gentle contrast
    if kind=='natural':x=x+(L-x)*wall*.30;x=x*(1-wall*.10);x=x+(1-L)**3*np.float32([-.006,.0,.014])
    return np.clip(x,0,1)
_ramp=None
def light(im,kind,amt=.8):                                           # coloured light on the wall only: blue, or blue at his left turning purple
    # the wall is found by colour at a quarter size, softly, so no hard line can appear; skin and shirt are never inside it
    global _ramp
    h,w=im.shape[:2];q=cv2.GaussianBlur(cv2.resize(im,(w//4,h//4),interpolation=cv2.INTER_AREA),(0,0),1.2).astype(np.float32)
    b,g,r=q[...,0],q[...,1],q[...,2];L=q@np.float32([.114,.587,.299]);e=np.maximum(L,12)
    rg=(r-g)/e;gb=(g-b)/e                                           # wall: red and green close, green over blue. skin, shirt: red far over green
    a=np.clip((.32-rg)/.07,0,1)*np.clip((gb-.11)/.07,0,1)*np.clip((L-9)/12,0,1)
    a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((9,9)));a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((7,7)))
    A=cv2.resize(cv2.GaussianBlur(a,(0,0),1.6),(w,h),interpolation=cv2.INTER_LINEAR)
    f=im.astype(np.float32);rgf=(f[...,2]-f[...,1])/np.maximum(f[...,1],14)
    near=cv2.resize(cv2.GaussianBlur(cv2.dilate(a,np.ones((7,7))),(0,0),1.5),(w,h),interpolation=cv2.INTER_LINEAR)
    A=np.maximum(A*np.clip((.55-rgf)/.2,0,1),near*np.clip((.42-rgf)/.14,0,1)*np.clip(((f[...,1]-f[...,0])/np.maximum(f[...,1],14)-.10)/.1,0,1))*amt
    if _ramp is None or _ramp[0]!=(kind,h,w):
        y,x=np.mgrid[0:h,0:w].astype(np.float32);k=np.clip(x/w*.75+(y/1300)*.35-.12,0,1)[...,None]
        B=np.float32([1.36,.95,.72]);P=np.float32([1.42,.76,.98]);c=B if kind=='blue' else B*(1-k)+P*k;_ramp=((kind,h,w),(c*np.ones((h,w,1),np.float32)))
    sh=np.clip(((r-g)/np.maximum(g,14)-1.1)/.4,0,1)*np.clip((r-45)/30,0,1);sh=cv2.morphologyEx(sh,cv2.MORPH_OPEN,np.ones((5,5)))   # his shirt: the orange line where it meets the wall is taken out
    e2=cv2.resize(cv2.GaussianBlur(cv2.dilate(sh,np.ones((5,5))),(0,0),1),(w,h))*cv2.resize(cv2.GaussianBlur(cv2.dilate(a,np.ones((9,9))),(0,0),1),(w,h))
    ex=np.maximum(f[...,1]-f[...,0]*.95,0)*np.clip(e2*1.3,0,1);f[...,1]-=ex*.9;f[...,0]+=ex*.35
    Lf=(f@np.float32([.114,.587,.299]))[...,None]
    return np.clip(f+(Lf*_ramp[1]*.92-f)*A[...,None],0,255).astype(np.uint8)
def apply_lut(im,T):                                                # nearest of 64 steps per channel, after a smooth upsample: fast and even
    global _C
    key=id(T)
    if key not in _C:
        from scipy.ndimage import map_coordinates as mc
        k=np.linspace(0,32,128);co=np.meshgrid(k,k,k,indexing='ij');_C[key]=np.stack([mc(T[...,i],co,order=1) for i in(2,1,0)],-1).reshape(-1,3)*255
        _C[key]=_C[key].astype(np.uint8)
    q=im>>1;i=(q[...,2].astype(np.int32)<<14)|(q[...,1].astype(np.int32)<<7)|q[...,0];return np.take(_C[key],i,axis=0)
_C={}
# --- 3. face
LIP=[61,146,91,181,84,17,314,405,321,375,291,409,270,269,267,0,37,39,40,185];INN=[78,95,88,178,87,14,317,402,318,324,308,415,310,311,312,13,82,81,80,191]
def lips(im,pts,k=1.):
    x0,y0=np.maximum(pts[LIP].min(0).astype(int)-20,0);x1,y1=pts[LIP].max(0).astype(int)+20;q=im[y0:y1,x0:x1].astype(np.float32)
    m=np.zeros(q.shape[:2],np.uint8);o=np.int32([x0,y0]);cv2.fillPoly(m,[np.int32(pts[LIP])-o],255);cv2.fillPoly(m,[np.int32(pts[INN])-o],0)
    a=cv2.GaussianBlur(m,(0,0),3.5)[...,None]/255.*k
    L=(q@np.float32([.114,.587,.299]))[...,None];a=a*np.clip((175-L)/50,0,1)         # teeth and the shine stay as they are
    c=L*np.float32([.80,.86,1.34])*1.10;q=q*(1-a*.55)+c*a*.55
    im=im.copy();im[y0:y1,x0:x1]=np.clip(q,0,255).astype(np.uint8);return im
def skin(im,pts,k=1.):                                               # evens patches and calms shine; keeps pores and lines
    x0,y0=np.maximum(pts.min(0).astype(int)-10,0);x1,y1=pts.max(0).astype(int)+10;q=im[y0:y1,x0:x1]
    m=np.zeros(q.shape[:2],np.uint8);o=np.int32([x0,y0]);cv2.fillConvexPoly(m,cv2.convexHull(np.int32(pts)-o),255)
    for g in(LIP,[33,7,163,144,145,153,154,155,133,173,157,158,159,160,161,246],[362,382,381,380,374,373,390,249,263,466,388,387,386,385,384,398],[70,63,105,66,107,55,65,52,53,46],[300,293,334,296,336,285,295,282,283,276]):
        cv2.fillPoly(m,[cv2.convexHull(np.int32(pts[g])-o)],0)
    a=cv2.GaussianBlur(cv2.erode(m,np.ones((13,13))),(0,0),7)[...,None]/255.*k
    f=q.astype(np.float32);s=cv2.bilateralFilter(q,0,22,7).astype(np.float32);f2=s+(f-s)*.55;L=f2.max(2,keepdims=True)
    f2=f2*np.where(L>200,(200+(L-200)*.72)/np.maximum(L,1),1);im=im.copy();im[y0:y1,x0:x1]=np.clip(f*(1-a)+f2*a,0,255).astype(np.uint8);return im
def landmarker(path):
    import mediapipe as mp;V=mp.tasks.vision
    return V.FaceLandmarker.create_from_options(V.FaceLandmarkerOptions(base_options=mp.tasks.BaseOptions(model_asset_path=path),num_faces=1)),mp
def points(lm,im):
    d,mp=lm;r=d.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(im,cv2.COLOR_BGR2RGB)))
    return np.float32([[p.x*im.shape[1],p.y*im.shape[0]] for p in r.face_landmarks[0]]) if r.face_landmarks else None
