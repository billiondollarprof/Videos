# THE PICTURE UNDER EVERYTHING, for a video made at night in front of his own curtain. The curtain stays; only the light changes.
# 1 the slow darkening of the recording is taken out  2 a soft light lifts the shadows on his face, never the shine
# 3 behind him the curtain goes a little darker, with blue light turning purple (through a full cut-out, so no colour can reach his skin)
# Never: lightens his skin tone past what a small lamp would do, changes his face, repaints the curtain.
# use: base.py part <from> <to> <out.mkv> <mask.mkv> | base.py still <out.jpg> <raw seconds ...>
import cv2,json,sys,subprocess,numpy as np,os
import look as K2
from matte import Matte
from keep import SPEED
cv2.setNumThreads(1);W,H,FPS=1080,1920,30;TAIL=1.1;E=json.load(open('edl.json'));P=E['P'];PT=np.array([p['t'] for p in P]);DUR=E['dur']/SPEED+TAIL;N=int(DUR*FPS)
LOOK=os.environ.get('LOOK','D');RAW=os.environ.get('RAW','../raw/v1d.mp4')
def where(t):
    ct=t*SPEED;L=E['dur'];ct=ct if ct<L else L+(ct-L)*.42;i=max(int(np.searchsorted(PT,ct+1e-6))-1,0);p=P[i];return i,p['v'],p['s']+ct-p['t']
class Src:
    def __init__(s):s.c=cv2.VideoCapture(RAW);s.at=-9;s.im=None
    def get(s,i):
        i=min(max(i,0),9698)
        if s.at==i:return s.im
        if not 0<i-s.at<40:s.c.set(cv2.CAP_PROP_POS_FRAMES,i);s.at=i-1
        while s.at<i:
            s.at+=1
            if not s.c.grab():break
        ok,q=s.c.retrieve();s.im=q if ok else s.im;return s.im
SRC=Src();M=Matte(.35,1);LM=None;last=[None];FA=[None,0.]
LUM=np.float32([.114,.587,.299])
TT=[2,42,82,122,162,202,242,282,322];FF=[53,49,41,39,35,30,28,27,24]           # measured: how bright his face is through the recording
_pf=np.polyfit(TT,np.log(FF),2)
def gain(x):return 60/float(np.exp(np.polyval(_pf,x)))
FB=[(37,47,77),(33,43,72),(29,38,65),(27,35,60),(26,30,54),(21,28,49),(22,26,48),(21,25,45),(18,21,41)]      # his skin, blue green red, at the same times
_pc=[np.polyfit(TT,np.log(np.float32(FB)[:,c]),2) for c in range(3)]
def colour(x):                                          # the camera turned him redder as it got darker: every moment is given the colour of the start
    v=np.float32([np.exp(np.polyval(p,x)) for p in _pc]);z=np.float32([np.exp(np.polyval(p,2)) for p in _pc]);k=z/v;return k/float(k@LUM)*1.
def clean(f):                                           # colour specks out (colour only, so no detail is lost); very dark skin a little less red
    y=cv2.cvtColor(np.clip(f,0,255).astype(np.uint8),cv2.COLOR_BGR2YCrCb);q=cv2.resize(y,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA)
    c=cv2.bilateralFilter(q[...,1:].copy() if 0 else cv2.merge([q[...,0],q[...,1],q[...,2]]),0,18,4)[...,1:];c=cv2.resize(cv2.GaussianBlur(c,(0,0),1),(W,H)).astype(np.float32)-128
    L=y[...,0].astype(np.float32);l=cv2.GaussianBlur(L,(0,0),1.6);d=np.clip((70-l)/50,0,1);L=L*(1-d*.8)+l*d*.8                          # grain in the dark parts smoothed
    k=(.62+.30*np.clip((l-18)/70,0,1))[...,None];c=c*k
    o=np.dstack([L,c+128]).clip(0,255).astype(np.uint8);return cv2.cvtColor(o,cv2.COLOR_YCrCb2BGR).astype(np.float32)
def shoulder(y):return np.where(y>165,165+80*(1-np.exp(-np.maximum(y-165,0)/80)),y)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
_k=np.clip(xx/W*.8+yy/H*.3-.05,0,1)[...,None];top=(.52+.48*np.clip((yy-330)/420,0,1))[...,None]          # darker at the top, where the drawings go
_c={'A':np.float32([.80,.90,1.0])*np.ones((H,W,1),np.float32),'B':np.float32([1.55,.86,.66])*(1-_k)+np.float32([1.60,.66,1.0])*_k,'C':np.float32([1.2,.92,.84])*(1-_k)+np.float32([1.25,.80,1.0])*_k,'D':np.float32([1.42,.88,.70])*(1-_k)+np.float32([1.45,.72,.98])*_k}[LOOK]
FIELD=_c*top*.80
_q=(np.clip((yy-1170)/130,0,1)*np.clip((xx-640)/90,0,1))[...,None];FIELD=FIELD*(1-_q)+(FIELD@LUM)[...,None]*_q          # low on the right is only his shoulder: no colour there
def face_light(im,p,A):                                 # im float, exposure already even
    s=8;q=cv2.resize(im,(W//s,H//s),interpolation=cv2.INTER_AREA);a=cv2.resize(A,(W//s,H//s),interpolation=cv2.INTER_AREA)
    L=q@LUM;w=a*(L<150)+1e-3;lo=cv2.GaussianBlur(L*w,(0,0),5)/cv2.GaussianBlur(w,(0,0),5)                  # broad light only: eyes, lips and lines keep their shape
    g=np.clip((80/np.maximum(lo,8))**.5,1,1.8)
    c=p.mean(0);h=p[152][1]-p[10][1];d=np.sqrt(((xx[::s,::s]-c[0])/(h*.62))**2+((yy[::s,::s]-c[1])/(h*.80))**2);m=np.exp(-np.maximum(d-.75,0)**2/.35)
    g=1+(g-1)*m*a;g=cv2.resize(cv2.GaussianBlur(g.astype(np.float32),(0,0),2),(W,H))[...,None]
    return im*g
def shine(im,p):                                        # a bright spot on the nose or cheek is pulled down to a soft light
    x0,y0=np.maximum(p.min(0).astype(int)-20,0);x1,y1=np.minimum(p.max(0).astype(int)+20,[W,H]);q=im[y0:y1,x0:x1];m=np.zeros(q.shape[:2],np.uint8);o=np.int32([x0,y0])
    cv2.fillConvexPoly(m,cv2.convexHull(np.int32(p)-o),255)
    for g in(K2.LIP,[33,7,163,144,145,153,154,155,133,173,157,158,159,160,161,246],[362,382,381,380,374,373,390,249,263,466,388,387,386,385,384,398]):cv2.fillPoly(m,[cv2.convexHull(np.int32(p[g])-o)],0)
    a=cv2.GaussianBlur(cv2.erode(m,np.ones((9,9))),(0,0),6)[...,None]/255.;L=(q@LUM)[...,None];lo=cv2.GaussianBlur(cv2.resize(L[...,0],None,fx=.125,fy=.125,interpolation=cv2.INTER_AREA),(0,0),7);lo=cv2.resize(lo,(q.shape[1],q.shape[0]))[...,None]*1.25
    k=np.where(L>lo,(lo+(L-lo)*.5)/np.maximum(L,1),1);k=cv2.GaussianBlur(k.astype(np.float32),(0,0),2)[...,None];im=im.copy();im[y0:y1,x0:x1]=q*(1-a)+q*k*a;return im
def leaf(f,p):                                          # the cut-out sometimes takes a bright leaf for him: a leaf is yellow-green, skin is red-brown, the vest has no colour
    q=cv2.GaussianBlur(cv2.resize(f,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),1.2);b,g,r=q[...,0],q[...,1],q[...,2];L=np.maximum(q@LUM,10)
    k=np.clip((.34-(r-g)/L)/.10,0,1)*np.clip(((g-b)/L-.16)/.10,0,1)*np.clip((q@LUM-14)/12,0,1)
    if p is not None:                                   # his face, ears and neck are never tested
        m=np.zeros(k.shape,np.uint8);h=cv2.convexHull(np.int32(p/4));cv2.fillConvexPoly(m,h,1);c=p[152]/4;w=(p[:,0].max()-p[:,0].min())/4
        cv2.rectangle(m,(int(c[0]-w*.30),int(c[1]-20)),(int(c[0]+w*.42),H//4),1,-1);k=k*(1-cv2.GaussianBlur(m.astype(np.float32),(0,0),2))
    k[int(min(H*.80,p[152][1]-90 if p is not None else H)/4):]=0
    k=cv2.dilate(cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((3,3))),np.ones((5,5)));return cv2.resize(cv2.GaussianBlur(k,(0,0),1.5),(W,H))
def his(f):                                             # a hand or a strap the cut-out missed: skin colour and white cloth never take the coloured light, wherever they are
    q=cv2.GaussianBlur(cv2.resize(f,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),1.6);b,g,r=q[...,0],q[...,1],q[...,2];L=q@LUM;m=np.maximum(L,10)
    sk=np.clip(((r-g)/m-.30)/.14,0,1)*np.clip((L-9)/9,0,1)
    mx=q.max(2);wh=np.clip((mx-70)/40,0,1)*np.clip((.24-(mx-q.min(2))/np.maximum(mx,1))/.08,0,1);wh[:int(H/4*.55)]=0
    k=np.maximum(cv2.morphologyEx(sk,cv2.MORPH_OPEN,np.ones((7,7))),cv2.morphologyEx(wh,cv2.MORPH_OPEN,np.ones((7,7))));k=cv2.dilate(cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((9,9))),np.ones((3,3)))
    return cv2.resize(cv2.GaussianBlur(k,(0,0),1.5),(W,H))
def make(im,x,new):
    global LM
    f=clean(shoulder(im.astype(np.float32)*gain(x)*colour(x)));f8=np.clip(f,0,255).astype(np.uint8)
    if new:M.reset();[M(f8) for _ in range(2)]
    fg,a=M(f8)
    if LM is None:LM=K2.landmarker('face_landmarker.task')
    p=K2.points(LM,f8)
    if p is None:p=FA[0]
    a=a*(1-np.clip(leaf(f,p)*1.2,0,1));A=np.clip((a-.05)/.9,0,1)
    if p is not None:
        FA[0]=p if FA[0] is None or new else FA[0]*.4+p*.6                        # the light moves smoothly with him
        g=K2.skin(np.clip(f,0,255).astype(np.uint8),p,1.);f=face_light(shine(g.astype(np.float32),p),FA[0],A);f=K2.lips(np.clip(f,0,255).astype(np.uint8),p,.8).astype(np.float32)
    bg=im.astype(np.float32)*gain(x)*colour(x)*FIELD;L=(bg@LUM)[...,None];bg=L+(bg-L)*.85
    mx=f.max(2);v=np.clip((mx-95)/40,0,1)*np.clip((.26-(mx-f.min(2))/np.maximum(mx,1))/.1,0,1);v[:int(H*.55)]=0          # the white vest: light never lands on its edge
    A=np.maximum(A,cv2.GaussianBlur(cv2.dilate((a>.35).astype(np.float32),np.ones((25,25)))*cv2.dilate(v.astype(np.float32),np.ones((5,5))),(0,0),1.5))
    A=np.maximum(A,his(f))
    A=A[...,None];return np.clip(bg*(1-A)+shoulder(f)*A,0,255).astype(np.uint8),(a*255).astype(np.uint8)
def frame(n):
    i,v,x=where(n/FPS);r=make(SRC.get(int(round(x*30))),x,last[0]!=i);last[0]=i;return r
def pipe(o,w,h,pf,x):return subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt {pf} -s {w}x{h} -r {FPS} -i - -an {x} {o}'.split(),stdin=subprocess.PIPE)
X264='-c:v libx264 -preset veryfast -crf {} -threads 1 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf scale=out_color_matrix=bt709'
if __name__=='__main__':
    if sys.argv[1]=='seq':
        a=float(sys.argv[3]);o=[]
        for i in range(int(sys.argv[4])):
            f,m=make(SRC.get(int(a*30)+i),a+i/30,i==0)
            if i%int(sys.argv[5])==0:o.append(cv2.resize(np.hstack([f,cv2.merge([m]*3)]),(560,498),interpolation=3))
        cv2.imwrite(sys.argv[2],np.hstack(o))
    elif sys.argv[1]=='still':cv2.imwrite(sys.argv[2],np.hstack([cv2.resize(make(SRC.get(int(float(t)*30)),float(t),True)[0],(486,864),interpolation=3) for t in sys.argv[3:]]))
    else:
        a,b=int(sys.argv[2]),min(int(sys.argv[3]),N);p=pipe(sys.argv[4],W,H,'bgr24',X264.format(12));q=pipe(sys.argv[5],270,480,'gray','-c:v ffv1')
        for n in range(a,b):f,m=frame(n);p.stdin.write(f.tobytes());q.stdin.write(cv2.resize(m,(270,480),interpolation=cv2.INTER_AREA).tobytes())
        for z in(p,q):z.stdin.close();z.wait()
