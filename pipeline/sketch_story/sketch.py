# ============================================================
# SKETCH: the pen, the paper and the little man
# What : draws with ink lines that wobble like a hand, and colours shapes in with a marker while you watch.
# Why  : full-screen sketch stories told by a voice (his request, 2026-12-23: "engaging, colourful, those drawings").
# How  : a scene is a function s(d,t). Every shape takes p = 0 to 1, how much of it is drawn so far. Page is 1080 x 1920.
#        The man reaches: give him hand targets (lh, rh) and his arms bend to get there.
# Never: put anything under the captions (y 1440 to 1640) or in the bottom 280 px, where the apps put their buttons.
# ============================================================
import cairo,math,numpy as np,functools,cv2
W,H=1080,1920
def hx(s):return tuple(int(s[i:i+2],16)/255 for i in(1,3,5))
INK=hx('#1B1D3A');WHITE=hx('#FFFDF6');YEL=hx('#FFC928');RED=hx('#F0443E');BLU=hx('#3D7BFF');GRN=hx('#2FBF71');PUR=hx('#8B5CF6');ORG=hx('#FF8A3D');PNK=hx('#FF7FA8');TEA=hx('#22B8B0');SKY=hx('#8FD3FF');GREY=hx('#C9CCD8');SKIN=hx('#7A4A32');SHIRT=hx('#E5263F');CRM=hx('#FFF3D6')
def ease(x):x=min(max(x,0),1);return 1-(1-x)**3
def io(x):x=min(max(x,0),1);return x*x*(3-2*x)
def back(x):x=min(max(x,0),1);return 1+2.7*(x-1)**3+1.7*(x-1)**2
def pr(t,a,d=.45):return min(max((t-a)/d,0),1)
def mix(a,b,k):return tuple(x+(y-x)*k for x,y in zip(a,b))
def dark(c,k=.12):return mix(c,INK,k)
FACE=None
def marker_font():
    global FACE
    if FACE is None:
        import ctypes
        try:FACE=cairo.ToyFontFace('Permanent Marker')
        except Exception:FACE=cairo.ToyFontFace('Sans')
    return FACE
@functools.lru_cache(40)
def paper(col,grid=True):
    r=np.random.default_rng(3);y,x=np.mgrid[0:H,0:W].astype(np.float32);b=np.array(col[::-1],np.float32)*255
    im=np.ones((H,W,3),np.float32)*b;v=1-.16*(((x-W/2)/W)**2+((y-H*.42)/H)**2)*2
    n=cv2.GaussianBlur(r.normal(0,1,(H,W)).astype(np.float32),(0,0),1.1)*9;f=cv2.GaussianBlur(r.normal(0,1,(H,W)).astype(np.float32),(0,0),40)*160
    im=im*v[...,None]+n[...,None]*.55+f[...,None]*.5
    if grid:
        dots=np.zeros((H,W),np.uint8);dots[30::60,30::60]=255;dots=cv2.GaussianBlur(cv2.dilate(dots,np.ones((5,5))),(0,0),1.2)/255.;lum=np.mean(col)
        im=im*(1-.16*dots[...,None]) if lum>.45 else im+dots[...,None]*26
    out=np.zeros((H,W,4),np.uint8);out[...,:3]=np.clip(im,0,255);out[...,3]=255;return out
GR=np.random.default_rng(9).normal(0,1,(H,W)).astype(np.float32);GR=cv2.GaussianBlur(GR,(0,0),.8);GR=np.clip(1+GR*.045,.9,1.1)
class Pen:
    def __init__(s,bg):
        s.buf=paper(bg).copy();s.sf=cairo.ImageSurface.create_for_data(s.buf,cairo.FORMAT_RGB24,W,H);s.c=cairo.Context(s.sf);s.c.set_line_cap(1);s.c.set_line_join(1);s.boil=0;s.n=0;s.ink=INK if np.mean(bg)>.33 else WHITE;s.bg=bg
    # --- camera
    def cam(s,z=1,cx=540,cy=800,rot=0,dx=0,dy=0):s.c.translate(540+dx,800+dy);s.c.rotate(rot);s.c.scale(z,z);s.c.translate(-cx,-cy)
    def push(s,x=0,y=0,z=1,rot=0):s.c.save();s.c.translate(x,y);s.c.rotate(rot);s.c.scale(z,z)
    def pop(s):s.c.restore()
    # --- lines
    def wob(s,P,amp):
        s.n+=1;r=np.random.RandomState((s.n*131+s.boil*7919)%100003);q=np.arange(len(P))/6.;j=np.zeros((len(P),2))
        for f in(1.,2.3):j+=np.sin(q[:,None]*f+r.rand(2)*6.28)*amp/f
        return P+j
    def trace(s,Q,close=False):
        s.c.move_to(*Q[0]);[s.c.line_to(*q) for q in Q[1:]]
        if close:s.c.close_path()
    def path(s,P,p=1,col=None,w=9,fill=None,amp=2.2,al=1,hatch=True,seg=14,off=(5,6)):
        if p<=0:return
        P=np.asarray(P,float);L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
        if L[-1]<=0:return
        N=max(int(L[-1]/seg),2);u=np.linspace(0,L[-1],N);Q=s.wob(np.c_[np.interp(u,L,P[:,0]),np.interp(u,L,P[:,1])],amp);c=s.c;col=col or s.ink
        if fill is not None:                      # coloured in like a marker: a zigzag that grows, then full
            f=pr(p,.35,.65)
            if f>0:
                x0,y0=Q.min(0);x1,y1=Q.max(0);c.save();c.translate(*off);s.trace(Q,True);c.clip();c.set_source_rgba(*fill,al)
                if f>=1:
                    c.paint()
                    if hatch and x1-x0>60:
                        c.set_source_rgba(*dark(fill,.5),.13*al);c.set_line_width(7);h=y1-y0;st=26
                        for x in np.arange(x0-h,x1,st):c.move_to(x,y1);c.line_to(x+h,y0)
                        c.stroke()
                else:
                    st=max(24,(x1-x0+y1-y0)/26);c.set_line_width(st*1.25);h=y1-y0;xs=np.arange(x0-h,x1+st,st);m=int(len(xs)*f)+1;c.move_to(xs[0],y1)
                    for i,x in enumerate(xs[:m]):
                        a,b=((x,y1),(x+h,y0)) if i%2 else ((x+h,y0),(x,y1));c.line_to(*a);c.line_to(*b)
                    c.stroke()
                c.restore()
        if w>0:
            g=min(p/.6,1) if fill is not None else p;s.trace(Q[:max(int(N*g),2)]);c.set_source_rgba(*col,al);c.set_line_width(w);c.stroke()
    def line(s,x0,y0,x1,y1,p=1,**k):s.path([(x0,y0),(x1,y1)],p,**k)
    def poly(s,P,p=1,**k):s.path(list(P)+[P[0]],p,**k)
    def box(s,x,y,w_,h,p=1,r=16,**k):
        P=[]
        for cx,cy,a in((x+w_-r,y+r,-90),(x+w_-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)):P+=[(cx+r*math.cos(math.radians(a+g)),cy+r*math.sin(math.radians(a+g))) for g in(0,30,60,90)]
        s.path(P+[P[0]],p,**k)
    def circ(s,x,y,r,p=1,a0=-90,a1=275,ry=None,**k):k.setdefault('seg',min(14,max(r*.32,2.5)));k.setdefault('amp',min(2.2,r*.05));g=np.radians(np.linspace(a0,a1,40));s.path(np.c_[x+r*np.cos(g),y+(ry or r)*np.sin(g)],p,**k)
    def curve(s,P,p=1,**k):                      # a smooth line through the points
        P=np.asarray(P,float);Z=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
        for i in range(1,len(Z)-2):
            for u in np.linspace(0,1,12,endpoint=False):a,b,c,d=Z[i-1:i+3];o.append(.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3))
        s.path(o+[P[-1]],p,**k)
    def arrow(s,x0,y0,x1,y1,p=1,bend=0,w=11,**k):
        mx,my=(x0+x1)/2-(y1-y0)*bend,(y0+y1)/2+(x1-x0)*bend;s.curve([(x0,y0),(mx,my),(x1,y1)],p,w=w,**k)
        if p>.85:
            a=math.atan2(y1-my,x1-mx)
            for g in(2.55,-2.55):s.line(x1,y1,x1+42*math.cos(a+g),y1+42*math.sin(a+g),1,w=w,**k)
    def text(s,t,x,y,size=70,p=1,col=None,rot=0,out=None,al=1,mid=True):       # drawn on from the left
        if p<=0:return
        c=s.c;c.save();c.set_font_face(marker_font());c.set_font_size(size);e=c.text_extents(t);c.translate(x,y);c.rotate(math.radians(rot+.5*math.sin(s.boil*2.1+len(t))));ox=-(e.width/2+e.x_bearing) if mid else 0
        if p<1:c.rectangle(ox-20,-size*1.2,(e.width+40)*p,size*2.2);c.clip()
        c.move_to(ox,size*.36);c.text_path(t)
        if out:c.set_source_rgba(*out,al);c.set_line_width(size*.24);c.stroke_preserve()
        c.set_source_rgba(*(col or s.ink),al);c.fill();c.restore()
    def burst(s,x,y,r0,r1,p,n=12,col=None,w=10):
        if 0<p<1:
            for i in range(n):
                a=i*6.283/n+.2;q=ease(p);a0=r0+(r1-r0)*max(q-.35,0)/.65;a1=r0+(r1-r0)*q;s.line(x+a0*math.cos(a),y+a0*math.sin(a),x+a1*math.cos(a),y+a1*math.sin(a),1,col=col,w=w)
    def confetti(s,t,n=46,seed=1,x=540,y=500,spread=1.):
        if t<=0:return
        r=np.random.RandomState(seed);C=(YEL,RED,BLU,GRN,PUR,PNK,ORG)
        for i in range(n):
            vx,vy=r.normal(0,430)*spread,-r.uniform(300,1250);X=x+vx*t*(1/(1+.5*t));Y=y+vy*t+760*t*t;a=r.rand()*6+t*r.uniform(-7,7);k=abs(math.cos(t*6+i))*.8+.2
            if Y<2000:s.push(X,Y,1,a);s.c.rectangle(-14,-9*k,28,18*k);s.c.set_source_rgb(*C[i%7]);s.c.fill();s.pop()
    def cloud(s,x,y,z=1,p=1,fill=WHITE,**k):s.path([(x+z*a,y+z*b) for a,b in [(-120+18*math.cos(g)-0,20-40*math.sin(g)) for g in np.linspace(-1.5,-4,6)]+[(-60+52*math.cos(g),-30-52*math.sin(g)) for g in np.linspace(3,.6,9)]+[(30+66*math.cos(g),-24-66*math.sin(g)) for g in np.linspace(2.4,.3,9)]+[(110+40*math.cos(g),20-40*math.sin(g)) for g in np.linspace(1.5,-1.5,7)]+[(-120,60)]],p,fill=fill,**k)
    # --- things
    def page(s,x,y,w,h,p=1,lines=8,fill=WHITE,seed=0,col=None):
        s.box(x,y,w,h,p,r=8,fill=fill,hatch=False);C=(BLU,PUR,GRN,ORG,PNK,GREY);r=np.random.RandomState(seed)
        for i in range(lines):
            yy=y+(i+1)*h/(lines+1);a=x+w*(.1+.08*r.randint(0,3));b=a+(x+w*.92-a)*r.uniform(.35,1);s.line(a,yy,b,yy,pr(p,.4+.5*i/lines,.15),col=col or C[r.randint(6)],w=8,amp=1.2)
    def folder(s,x,y,w,h,p=1,fill=YEL,label=None,size=44):
        s.poly([(x,y+h),(x,y),(x+w*.36,y),(x+w*.45,y+h*.16),(x+w,y+h*.16),(x+w,y+h)],p,fill=fill)
        if label:s.text(label,x+w/2,y+h*.6,size,pr(p,.6,.4),col=INK)
    def building(s,x,y,w,h,p=1,fill=SKY,cols=4,rows=6,lit=0,cross=False,door=True):
        s.box(x,y,w,h,p,r=6,fill=fill);gx=w/cols;top=130 if cross else 40;gy=(h-top-120)/rows
        for r in range(rows):
            for c in range(cols):
                on=(r*7+c*5)%(rows*cols)<lit*rows*cols;s.box(x+gx*(c+.24),y+top+gy*(r+.14),gx*.52,gy*.6,pr(p,.45+.4*(r*cols+c)/(rows*cols),.2),r=4,fill=YEL if on else WHITE,w=6,hatch=False)
        if door:s.box(x+w/2-34,y+h-96,68,96,pr(p,.7,.3),r=4,fill=dark(fill,.35),w=7)
        if cross:
            X,Y=x+w/2,y+72;a,b=16,44;s.poly([(X-a,Y-b),(X+a,Y-b),(X+a,Y-a),(X+b,Y-a),(X+b,Y+a),(X+a,Y+a),(X+a,Y+b),(X-a,Y+b),(X-a,Y+a),(X-b,Y+a),(X-b,Y-a),(X-a,Y-a)],pr(p,.5,.4),fill=RED,w=6,hatch=False)
    def bubble(s,x,y,w,h,p=1,tail=(0,0),fill=WHITE,**k):
        a=x+w*.35;P=[(x+30,y),(x+w-30,y),(x+w,y+30),(x+w,y+h-30),(x+w-30,y+h),(a+70,y+h),(tail[0],tail[1]),(a,y+h),(x+30,y+h),(x,y+h-30),(x,y+30)];s.poly(P,p,fill=fill,**k)
    def laptop(s,x,y,z=1,p=1,glow=None):
        s.box(x-150*z,y-200*z,300*z,190*z,p,r=14*z,fill=INK if not glow else glow,hatch=False);s.poly([(x-190*z,y),(x+190*z,y),(x+160*z,y-14*z),(x-160*z,y-14*z)],p,fill=GREY,hatch=False)
    def bulb(s,x,y,z=1,p=1,on=1):
        s.circ(x,y,62*z,p,a0=120,a1=420,fill=YEL if on else WHITE,hatch=False);s.box(x-26*z,y+56*z,52*z,40*z,p,r=6,fill=GREY,hatch=False)
        if on:s.rays(x,y,90*z,130*z,9)
    def rays(s,x,y,a,b,n=10,col=None,w=9):
        for i in range(n):g=-math.pi/2+(i-(n-1)/2)*.42;s.line(x+a*math.cos(g),y+a*math.sin(g),x+b*math.cos(g),y+b*math.sin(g),1,col=col,w=w)
    def coin(s,x,y,r=40,p=1):s.circ(x,y,r,p,fill=YEL,w=7,hatch=False);s.text('₦',x,y,r*1.1,p) if False else (s.line(x-r*.3,y-r*.5,x-r*.3,y+r*.5,p,w=6),s.line(x-r*.3,y-r*.5,x+r*.3,y+r*.5,p,w=6),s.line(x+r*.3,y-r*.5,x+r*.3,y+r*.5,p,w=6),s.line(x-r*.55,y-r*.12,x+r*.55,y-r*.12,p,w=5),s.line(x-r*.55,y+r*.14,x+r*.55,y+r*.14,p,w=5))
    # --- him (and other people): feet at x,y. lh / rh = where each hand goes, in his own units (0,0 = feet; shoulder is about -122)
    def man(s,x,y,z=2.4,p=1,lh=(-46,-66),rh=(46,-66),mood='smile',look=(0,0),lean=0,walk=None,sq=0,shirt=SHIRT,skin=SKIN,hair=INK,legs=None,sit=False,tie=False,blink=True,hat=None,front=True):
        if p<=0:return
        ph=(s.boil/6*.31+x*.01)%1;by=1.6*math.sin(s.boil/6*4+x);c=s.c;c.save();c.translate(x,y);c.scale(z*(1+sq*.5),z*(1-sq));k=INK if s.ink==INK else WHITE;lw=5.2
        def q(a,b):return(a+lean*(-b)/100,b+(by*(-b)/160))
        # legs
        if sit:P=[[(-9,-64),(-34,-60),(-34,-6),(-48,-4)],[(9,-64),(34,-60),(34,-6),(48,-4)]]
        elif walk is not None:P=[[(0,-64),(15*math.sin(g)+7,-34),(27*math.sin(g),-max(0,9*math.cos(g)))] for g in(walk,walk+math.pi)];P=[l+[(l[-1][0]+13,l[-1][1])] for l in P]
        else:P=legs or [[(-9,-64),(-14,-32),(-15,0),(-28,0)],[(9,-64),(14,-32),(15,0),(28,0)]]
        for l in P:s.path([q(*l[0])]+l[1:],p,col=k,w=lw*1.35,amp=.6,seg=5)
        # arms: two bones that bend to reach the hand
        def arm(sh,hnd,sg):
            S=np.array(q(*sh));T=np.array(hnd,float);v=T-S;dd=max(np.hypot(*v),1e-3);R=31.;dd2=min(dd,2*R-.5);u=v/dd;T=S+u*dd2;hgt=math.sqrt(max(R*R-(dd2/2)**2,0));n=np.array([-u[1],u[0]])*sg
            if (n[1]<0 if hnd[1]>-120 else n[0]*sh[0]<0):n=-n      # elbows bend down or out, never across the face
            E=S+u*dd2/2+n*hgt;s.path([S,E,T],p,col=k,w=lw*1.15,amp=.5,seg=5);c.arc(T[0],T[1],6.2,0,6.3);c.set_source_rgba(*skin,min(p*1.5,1));c.fill_preserve();c.set_source_rgba(*k,min(p*1.5,1));c.set_line_width(3);c.stroke()
        if not front:arm((-19,-119),lh,1);arm((19,-119),rh,-1)
        s.poly([q(-13,-131),q(-33,-118),q(-27,-99),q(-19,-105),q(-20,-62),q(20,-62),q(19,-105),q(27,-99),q(33,-118),q(13,-131)],p,col=k,w=lw*.8,fill=shirt,amp=.6,seg=6,hatch=False,off=(1.3,1.5))
        if tie:s.poly([q(-4,-129),q(4,-129),q(6,-92),q(0,-84),q(-6,-92)],p,col=k,w=2.5,fill=YEL,amp=.3,seg=5,hatch=False,off=(.5,.5))
        if front:[arm(a,h_,g) for a,h_,g in(((-23,-119),lh,1),((23,-119),rh,-1)) if h_[1]>-140]
        # head
        X,Y=q(0,-166);X+=look[0]*3;s.circ(X,Y,35,p,col=k,w=lw*.9,fill=skin,amp=.5,seg=7,ry=37,hatch=False,off=(0,0))
        if p>.7 and hair:
            g=np.radians(np.linspace(196,344,18));s.poly([(X+35.5*math.cos(a),Y+38*math.sin(a)) for a in g]+[(X+24,Y-20),(X,Y-24),(X-24,Y-20)],1,col=hair,w=3,fill=hair,amp=.5,seg=6,hatch=False,off=(0,0))
        if p>.75:
            ex,ey=X+look[0]*8,Y-3+look[1]*6;bl=blink and ph>.965
            for sg in(-1,1):
                a=ex+sg*13
                if mood in('laugh','happy') :s.path([(a-7,ey+3),(a,ey-6),(a+7,ey+3)],1,col=WHITE,w=3.8,amp=.2,seg=4)
                elif bl:s.path([(a-7,ey),(a+7,ey)],1,col=WHITE,w=3.4,amp=.2,seg=4)
                else:
                    r=8.6 if mood in('o','shock') else 7.2;c.arc(a,ey,r,0,6.3);c.set_source_rgb(1,1,1);c.fill();c.arc(a+look[0]*3.2,ey+look[1]*3.2,3.7,0,6.3);c.set_source_rgb(*INK);c.fill()
                b={'sad':(5,-2),'worry':(5,-2),'smile':(0,0),'o':(-3,-3),'shock':(-5,-5),'grin':(-1,-2),'laugh':(-2,-4),'happy':(-1,-3),'flat':(1,1),'smug':(0,-4 if sg>0 else 1),'angry':(-3,4)}.get(mood,(0,0));s.path([(a-8,ey-15+(b[0] if sg<0 else b[1])),(a+8,ey-15+(b[1] if sg<0 else b[0]))],1,col=INK,w=3.6,amp=.3,seg=4)
            mx,my=X+look[0]*8,Y+17+look[1]*3
            if mood in('smile','happy','smug'):s.path([(mx+a*12,my-5+7*(1-a*a)) for a in np.linspace(-1,1,9)],1,col=WHITE,w=3.8,amp=.2,seg=3)
            elif mood in('grin','laugh'):
                o=1+.35*math.sin(s.boil*2.4) if mood=='laugh' else 1;c.move_to(mx-14,my-5);c.line_to(mx+14,my-5);c.curve_to(mx+12,my+15*o,mx-12,my+15*o,mx-14,my-5);c.set_source_rgb(*hx('#4A1520'));c.fill_preserve();c.set_source_rgb(1,1,1);c.set_line_width(2.6);c.stroke();c.rectangle(mx-10,my-4.5,20,4.5);c.set_source_rgb(1,1,1);c.fill()
            elif mood in('sad','worry'):s.path([(mx+a*10,my+1-6*(1-a*a)) for a in np.linspace(-1,1,9)],1,col=WHITE,w=3.8,amp=.3,seg=3)
            elif mood in('o','shock'):c.save();c.translate(mx,my);c.scale(1,1.25);c.arc(0,0,6.5 if mood=='o' else 8,0,6.3);c.restore();c.set_source_rgb(*hx('#4A1520'));c.fill_preserve();c.set_source_rgb(1,1,1);c.set_line_width(2.4);c.stroke()
            else:s.path([(mx-9,my),(mx+9,my-1)],1,col=WHITE,w=3.8,amp=.3,seg=4)
        if front and p>.6:[arm(a,h_,g) for a,h_,g in(((-23,-119),lh,1),((23,-119),rh,-1)) if h_[1]<=-140]
        c.restore()
    def done(s):s.sf.flush();return s.buf[...,:3]
