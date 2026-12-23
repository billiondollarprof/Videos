# THE PICTURE UNDER EVERYTHING: him, cut out whole (hands too), in front of his own wall with coloured light (room.py). Soft light and a light touch-up on the face.
# Colour of the wall can never land on his skin, because the wall is a separate picture behind him.
# use: base.py part <from> <to> <out.mkv> <mask.mkv> | base.py clip <t0> <t1> <out.mp4>      (seconds of the finished video)
import cv2,json,sys,subprocess,numpy as np,os
import look as K2,room as RM
from matte import Matte
from gapfix import both as gap
from keep import SPEED
cv2.setNumThreads(1);W,H,FPS=1080,1920,30;TAIL=1.1;E=json.load(open('edl.json'));P=E['P'];PT=np.array([p['t'] for p in P]);DUR=E['dur']/SPEED+TAIL;N=int(DUR*FPS)
KIND=os.environ.get('WALL','bluepurple')
def where(t):
    ct=t*SPEED;L=E['dur'];ct=ct if ct<L else L+(ct-L)*.42;i=max(int(np.searchsorted(PT,ct+1e-6))-1,0);p=P[i];return i,p['v'],p['s']+ct-p['t']
class Src:
    def __init__(s):s.c={v:cv2.VideoCapture(f'../raw/{v}.mp4') for v in('v1','v2','v3')};s.at=dict.fromkeys(s.c,-9);s.im={}
    def get(s,v,i):
        i=max(i,0)
        if s.at[v]==i:return s.im[v]
        if not 0<i-s.at[v]<40:s.c[v].set(cv2.CAP_PROP_POS_FRAMES,i);s.at[v]=i-1
        while s.at[v]<i:
            s.at[v]+=1
            if not s.c[v].grab():break
        ok,q=s.c[v].retrieve();s.im[v]=q[:,::-1].copy() if ok else s.im[v];return s.im[v]
SRC=Src();M=Matte(.35,1);TAB=K2.grade_lut('natural')
last=[None,-9];LM=None;FACE=[None,0.]
OV=K2.LIP+[33,263,1,152,10,234,454]
def FEAT(p,x0,y0,sh):                                    # eyes and mouth are never touched
    m=np.zeros(sh,np.uint8)
    for g in(K2.LIP,[33,7,163,144,145,153,154,155,133,173,157,158,159,160,161,246],[362,382,381,380,374,373,390,249,263,466,388,387,386,385,384,398]):cv2.fillPoly(m,[cv2.convexHull(np.int32(p[g])-np.int32([x0,y0]))],255)
    return cv2.GaussianBlur(cv2.dilate(m,np.ones((9,9))),(0,0),4)[...,None]/255.
def soft(im,p,k):                                        # soft light: lifts the shadows on his face, calms the shine, smooths; tone stays his
    x0,y0=np.maximum(p.min(0).astype(int)-90,0);x1,y1=p.max(0).astype(int)+90;q=im[y0:y1,x0:x1].astype(np.float32);m=np.zeros(q.shape[:2],np.uint8)
    cv2.fillConvexPoly(m,cv2.convexHull(np.int32(p)-np.int32([x0,y0])),255);a=cv2.resize(cv2.GaussianBlur(cv2.resize(m,None,fx=.25,fy=.25),(0,0),7),(m.shape[1],m.shape[0]))[...,None]/255.*k
    L=cv2.GaussianBlur(cv2.resize(q@np.float32([.114,.587,.299]),None,fx=.25,fy=.25),(0,0),4);L=cv2.resize(L,(m.shape[1],m.shape[0]))[...,None]
    g=1+.24*np.clip(1-L/165,0,1)*np.clip(L/40,0,1)
    f=q*g;l=(f@np.float32([.114,.587,.299]))[...,None];sm=lambda z,d,o:cv2.resize(cv2.GaussianBlur(cv2.resize(z,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),(0,0),d),(m.shape[1],m.shape[0])).reshape(m.shape[0],m.shape[1],-1)
    mk=(m>0).astype(np.float32)*(l[...,0]<170)*(l[...,0]>50);tone=sm(f*mk[...,None],14,0)/(sm(mk,14,0)+1e-3);tl=(tone@np.float32([.114,.587,.299]))[...,None]
    hi=np.clip((l-tl*1.32)/np.maximum(tl*.4,1),0,1);want=np.where(l>tl*1.32,tl*1.32+(l-tl*1.32)*.45,l)          # shine: pulled down and given his own skin colour, not white
    hi=hi*(1-FEAT(p,x0,y0,m.shape));c=tone/np.maximum(tl,1)*want*.75+f*(want/np.maximum(l,1))*.25;f=f*(1-hi)+c*hi
    im=im.copy();im[y0:y1,x0:x1]=np.clip(q*(1-a)+f*a,0,255).astype(np.uint8);return im
_G=None
def GAPS(n):
    global _G
    if _G is None:_G=np.load('gaps.npz')['O']
    m=np.unpackbits(_G[n])[:420*380].reshape(420,380)
    if not m.any():return None
    o=np.zeros((H,W),np.uint8);o[1500:,120:500]=m;return o
def frame(n):
    global LM
    t=n/FPS;i,v,x=where(t);k=int(round(x*30));im=SRC.get(v,k)
    if last[0]!=i:                                        # a new piece: let the cut-out settle on it first
        M.reset();[M(im) for _ in range(2)]
    last[0]=i;fg,a=M(im)
    s=GAPS(n)                                             # old wall between arm and body (gaps.py): taken out, everything else down there is solid
    low=a[1300:,:760];h=(low<.985).astype(np.uint8);m_,l_,st,_=cv2.connectedComponentsWithStats(h)
    for i_ in range(1,m_):                                # a hole inside him that touches no edge is a mistake (a fast hand): filled
        x_,y_,w_,h_,A_=st[i_]
        if x_>0 and x_+w_<760 and y_>0 and A_<26000 and (y_+h_<620 or w_<140 and x_>150):low[l_==i_]=1
    if s is not None:a=a*(1-np.clip(cv2.GaussianBlur(cv2.dilate(s,np.ones((11,11))).astype(np.float32),(0,0),1.5)*1.25,0,1))
    c_=cv2.GaussianBlur(im[1125:1255,690:905],(0,0),1).astype(np.int16);c_=(c_[...,2]-c_[...,0]<20).astype(np.uint8);c_=cv2.morphologyEx(c_,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))   # his black chair: kept whole, its own colour
    c_[:5]=c_[-5:]=0;c_[:,:5]=c_[:,-5:]=0;a[1125:1255,690:905]=np.maximum(a[1125:1255,690:905],cv2.GaussianBlur(c_.astype(np.float32),(0,0),1))
    raw=im.astype(np.float32)
    if LM is None:LM=K2.landmarker('face_landmarker.task')
    p=K2.points(LM,im);FACE[1]=min(1,FACE[1]+.25) if p is not None else 0
    if p is not None:im=K2.lips(soft(K2.skin(im,p,1.),p,1.),p,.9)
    im=im.astype(np.float32);fg=(np.clip(fg,0,1)*255).astype(np.float32)
    a=np.clip((a-.06)/.88,0,1);q=np.clip((a-.9)/.1,0,1)[...,None];him=im*q+fg*(1-q)
    ed=(1-cv2.GaussianBlur((a>.97).astype(np.float32),(0,0),5))[...,None];ye=np.clip(np.minimum(him[...,1],him[...,2])-him[...,0],0,None)[...,None]*ed*.45;him=him-ye*np.float32([0,1,1])
    A=a[...,None];WALL=RM.behind(raw,a,v)
    return np.clip(WALL*(1-A)+him*A,0,255).astype(np.uint8),(a*255).astype(np.uint8)
def pipe(o,w,h,pf,x):return subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt {pf} -s {w}x{h} -r {FPS} -i - -an {x} {o}'.split(),stdin=subprocess.PIPE)
X264='-c:v libx264 -preset veryfast -crf {} -threads 1 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf scale=out_color_matrix=bt709'
if __name__=='__main__':
    if sys.argv[1]=='clip':
        a,b=[int(float(z)*FPS) for z in sys.argv[2:4]];p=pipe(sys.argv[4],W,H,'bgr24',X264.format(17));[p.stdin.write(frame(n)[0].tobytes()) for n in range(a,b)];p.stdin.close();p.wait()
    elif sys.argv[1]=='still':cv2.imwrite(sys.argv[2],np.hstack([cv2.resize(frame(int(float(t)*FPS))[0],(540,960),interpolation=3) for t in sys.argv[3:]]))
    else:
        a,b=int(sys.argv[2]),min(int(sys.argv[3]),N);p=pipe(sys.argv[4],W,H,'bgr24',X264.format(12));q=pipe(sys.argv[5],270,480,'gray','-c:v ffv1')
        for n in range(a,b):f,m=frame(n);p.stdin.write(f.tobytes());q.stdin.write(cv2.resize(m,(270,480),interpolation=cv2.INTER_AREA).tobytes())
        for z in(p,q):z.stdin.close();z.wait()
