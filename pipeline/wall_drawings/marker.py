# ============================================================
# MARKER: draws in white marker on his real wall
# What : lines, boxes, circles, words and a small stick man in a red T-shirt (him), each drawn on as if by hand.
# Why  : the "Just start" video tells his story with drawings on the empty wall beside him.
# How  : a scene is a function s(d, t): t = seconds since it began. Everything is in a 360 wide by 760 high box;
#        the box is placed and scaled on the free wall. Each part takes p = 0 to 1, how much of it is drawn so far.
# Never: draw over his face; the box must stay on empty wall (wallspace.py measures it).
# ============================================================
import cv2, numpy as np, math, functools
from PIL import Image, ImageDraw, ImageFont
FONT = '../../../pipeline/remotion/public/PermanentMarker-Regular.ttf'
W=(255,255,255); Y=(255,210,63); G=(88,214,110); R=(255,92,84); B=(120,175,255); K=(12,20,50); SHIRT=(222,38,62)

def ease(x): x=min(max(x,0),1); return 1-(1-x)**3
def io(x): x=min(max(x,0),1); return x*x*(3-2*x)
def pr(t,a,d=.45): return min(max((t-a)/d,0),1)

@functools.lru_cache(4096)
def glyphs(s,size):
    f=ImageFont.truetype(FONT,size); x0,y0,x1,y1=f.getbbox(s)
    im=Image.new('L',(x1-x0+8,y1-y0+8),0); ImageDraw.Draw(im).text((4-x0,4-y0),s,font=f,fill=255); return np.array(im)

class Pen:
    def __init__(s,H=1300): s.c=np.zeros((H,1080,3),np.uint8); s.a=np.zeros((H,1080),np.uint8); s.ox=s.oy=0; s.k=1.; s.boil=0; s.n=0; s.al=1.
    def place(s,x,y,k): s.ox,s.oy,s.k=x,y,k
    def clear(s,boil): s.c[:]=0; s.a[:]=0; s.boil=boil; s.n=0
    def _w(s,P,amp=1.1):                       # hand wobble: smooth, small, changes 6 times a second
        s.n+=1; r=np.random.RandomState((s.n*131+s.boil*7919)%100003); m=len(P)
        q=np.arange(m)/7.; j=np.zeros((m,2))
        for f in(1.,2.3): j+=np.sin(q[:,None]*f+r.rand(2)*6.28)*amp/f
        return P+j
    def _px(s,P): return np.round((np.asarray(P,float)*s.k+[s.ox,s.oy])*16).astype(np.int32)
    def path(s,P,p=1,col=W,w=6,fill=None,wob=True):
        if p<=0: return
        P=np.asarray(P,float); L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
        if L[-1]<=0: return
        N=max(int(L[-1]/7),2); u=np.linspace(0,L[-1],N); Q=np.c_[np.interp(u,L,P[:,0]),np.interp(u,L,P[:,1])]
        if wob: Q=s._w(Q)
        if fill is not None and p>=.98:
            q=s._px(Q); cv2.fillPoly(s.c,[q],fill,cv2.LINE_8,4); cv2.fillPoly(s.a,[q],245,cv2.LINE_AA,4)
        q=s._px(Q[:max(int(N*p),2)]); t=max(int(round(w*s.k)),2)
        cv2.polylines(s.a,[q],False,250,t,cv2.LINE_AA,4); cv2.polylines(s.c,[q],False,col,t+3,cv2.LINE_8,4)
        if fill is not None: cv2.polylines(s.c,[q],False,col,t,cv2.LINE_AA,4)
    def line(s,x0,y0,x1,y1,p=1,**k): s.path([(x0,y0),(x1,y1)],p,**k)
    def box(s,x,y,bw,h,p=1,r=8,**k):
        P=[]
        for cx,cy,a in((x+bw-r,y+r,-90),(x+bw-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)):
            for g in(0,30,60,90): P.append((cx+r*math.cos(math.radians(a+g)),cy+r*math.sin(math.radians(a+g))))
        P.append(P[0]); s.path(P,p,**k)
    def circ(s,x,y,r,p=1,a0=-90,a1=270,ry=None,**k):
        g=np.radians(np.linspace(a0,a1,30)); s.path(np.c_[x+r*np.cos(g),y+(ry or r)*np.sin(g)],p,**k)
    def arrow(s,x0,y0,x1,y1,p=1,**k):
        s.line(x0,y0,x1,y1,p,**k)
        if p>.9:
            a=math.atan2(y1-y0,x1-x0)
            for g in(2.6,-2.6): s.line(x1,y1,x1+20*math.cos(a+g),y1+20*math.sin(a+g),1,**k)
    def text(s,t,x,y,size=40,p=1,col=W,mid=True,rot=0):     # y = middle of the word; wiped on from the left
        if p<=0: return
        g=glyphs(t,max(int(size*s.k),32))
        if rot:
            h,w=g.shape; n=int(abs(w*math.sin(math.radians(rot))))+h+6; g=cv2.copyMakeBorder(g,(n-h)//2,(n-h)//2,3,3,0)
            g=cv2.warpAffine(g,cv2.getRotationMatrix2D((g.shape[1]/2,g.shape[0]/2),rot,1),(g.shape[1],g.shape[0]))
        h,w=g.shape; X=int(s.ox+x*s.k-(w/2 if mid else 0)); Yy=int(s.oy+y*s.k-h/2); w2=int(w*min(p,1))
        x0,y0=max(X,0),max(Yy,0); x1,y1=min(X+w2,1080),min(Yy+h,s.a.shape[0])
        if x1<=x0 or y1<=y0: return
        g=g[y0-Yy:y1-Yy,x0-X:x1-X]; a=s.a[y0:y1,x0:x1]; c=s.c[y0:y1,x0:x1]
        f=(g/255.)[...,None]; c[:]=np.where(g[...,None]>8,(c*(1-f)*(a[...,None]>0)+np.array(col)*np.where(a[...,None]>0,f,1)).clip(0,255),c); a[:]=np.maximum(a,g)
    def tick(s,x,y,z=20,p=1,col=G,w=8): s.path([(x-z,y),(x-z*.3,y+z*.7),(x+z,y-z*.8)],p,col=col,w=w)
    def cross(s,x,y,z=20,p=1,col=R,w=8): s.line(x-z,y-z,x+z,y+z,min(p*2,1),col=col,w=w); s.line(x+z,y-z,x-z,y+z,max(p*2-1,0),col=col,w=w)
    # --- him: head, red T-shirt, arms and legs. la, ra = arm angles (0 down, 90 out, 180 up), le, re = elbow bend
    def man(s,x,y,z=1,p=1,la=20,ra=20,le=0,re=0,walk=None,mood='smile',lean=0,face=0,col=W,shirt=SHIRT):
        if p<=0: return
        lg=rg=12
        if walk is not None: lg=28*math.sin(walk); rg=-lg; la,ra=(20+22*math.sin(walk),20-22*math.sin(walk)) if la==20 and ra==20 else (la,ra)
        q=lambda a,b:(x+(a+lean*(-b)/100)*z,y+b*z)      # y = the ground
        w=max(5*z,4)
        for g,sg in((lg,-1),(rg,1)):
            if walk is None: k=q(sg*14,-32); f=q(sg*17,0)
            else: k=(q(sg*6+32*math.sin(math.radians(g)),-34)); f=q(sg*6+66*math.sin(math.radians(g)),-max(0,6*math.sin(walk*sg)))
            s.path([q(sg*7,-66),k,f,(f[0]+12*z,f[1])],p,col=col,w=w)
        for a,e,sg in((la,le,-1),(ra,re,1)):
            r=math.radians(a); ex,ey=sg*(20+30*math.sin(r)),-116+30*math.cos(r); r2=math.radians(a+e)
            s.path([q(sg*18,-118),q(ex,ey),q(ex+sg*30*math.sin(r2),ey+30*math.cos(r2))],p,col=col,w=w)
        s.path([q(-12,-128),q(-34,-112),q(-27,-98),q(-18,-104),q(-18,-62),q(18,-62),q(18,-104),q(27,-98),q(34,-112),q(12,-128),q(-12,-128)],p,col=col,w=max(3.5*z,3),fill=shirt)
        hx,hy=q(0,-156); s.circ(hx,hy,27*z,p,col=col,w=w,fill=(104,66,48))
        if p>.8:
            for sg in(-1,1): s.circ(hx+(sg*9+face*7)*z,hy-4*z,2.2*z,1,col=W,w=4*z)
            mx=hx+face*7*z
            if mood=='smile': s.circ(mx,hy+5*z,9*z,1,20,160,col=W,w=3.5*z)
            elif mood=='sad': s.circ(mx,hy+18*z,9*z,1,200,340,col=W,w=3.5*z)
            elif mood=='o': s.circ(mx,hy+12*z,4.5*z,1,col=W,w=3.5*z)
            else: s.line(mx-7*z,hy+12*z,mx+7*z,hy+10*z,1,col=W,w=3.5*z)
    def paper(s,x,y,w,h,p=1,lines=5,col=W): 
        s.box(x,y,w,h,p,col=col,w=5)
        for i in range(lines):
            yy=y+(i+1)*h/(lines+1); s.line(x+w*.14,yy,x+w*(.86-.22*((i*7)%3)/2),yy,pr(p,.35+.5*i/lines,.2),col=col,w=4)
    def bubble(s,x,y,bw,h,p=1,left=True,**k):
        w=bw;t=x+w*.2 if left else x+w*.8; g=-1 if left else 1
        s.path([(x+12,y),(x+w-12,y),(x+w,y+12),(x+w,y+h-12),(x+w-12,y+h)]+([(t+22,y+h),(t+g*14,y+h+24),(t-4,y+h)] if left else [(t+4,y+h),(t+g*14,y+h+24),(t-22,y+h)])+[(x+12,y+h),(x,y+h-12),(x,y+12),(x+12,y)],p,**k)
    def building(s,x,y,w,h,p=1,sign=None,col=W,cross=False):
        s.box(x,y,w,h,p,r=3,col=col,w=5)
        n=max(int(w//34),2)
        for r in range(max(int((h-50)//40),1)):
            for c in range(n):
                if cross and r==0: continue
                s.box(x+w*(c+.5)/n-7,y+34+r*36,14,16,pr(p,min(.5+.03*(r*n+c),.8),.2),r=2,col=col,w=3)
        s.box(x+w/2-11,y+h-34,22,34,pr(p,.7,.3),r=2,col=col,w=4)
        if cross: s.line(x+w/2,y+12,x+w/2,y+48,pr(p,.4,.2),col=R,w=9); s.line(x+w/2-18,y+30,x+w/2+18,y+30,pr(p,.5,.2),col=R,w=9)
        if sign: s.text(sign,x+w/2,y-24,34,pr(p,.6,.4),col=Y)
    def blend(s,f):                              # onto the wall: a little of the wall's own texture shows through
        H=s.a.shape[0]; ys,xs=np.where(s.a[::4,::4]>0)
        if not len(ys): return
        y0,y1,x0,x1=max(ys.min()*4-6,0),min(ys.max()*4+10,H),max(xs.min()*4-6,0),min(xs.max()*4+10,1080)
        A=s.a[y0:y1,x0:x1]; r=f[y0:y1,x0:x1].astype(np.float32); sh=cv2.GaussianBlur(A,(0,0),5).astype(np.float32)/255*.42*s.al
        r*=(1-sh)[...,None]; tex=r.mean(2,keepdims=True); tex=np.clip(1+(tex-cv2.blur(tex,(9,9))[...,None])/255*1.2,.8,1.1)
        a=(A.astype(np.float32)/255*.96*s.al)[...,None]; f[y0:y1,x0:x1]=np.clip(r*(1-a)+s.c[y0:y1,x0:x1,::-1]*tex*a,0,255).astype(np.uint8)
