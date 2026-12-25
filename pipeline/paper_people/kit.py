# KIT: crayon drawing tools on paper. Everything is redrawn a little differently every 4 frames, so it feels hand drawn and alive.
import cairo,numpy as np,cv2,math,functools
from numba import njit,prange
W,H,FPS,P=1920,1080,30,.4918
INK=(.165,.155,.15);OR=(.97,.63,.05);DO=(.93,.46,.12);PA=(.972,.937,.888);WH=(1,.985,.96)
rng=np.random.default_rng(5)
def _paper(c):
    n=cv2.GaussianBlur(rng.normal(size=(H,W)).astype(np.float32),(0,0),1.6);n/=n.std();m=cv2.GaussianBlur(rng.normal(size=(H,W)).astype(np.float32),(0,0),9);m/=m.std()
    y,x=np.mgrid[:H,:W];v=1-.07*(((x-W/2)/(W/2))**2+((y-H/2)/(H/2))**2)/2
    return ((np.float32(c[::-1])[None,None]*255)*((1+.011*n+.008*m)*v)[...,None]).clip(0,255).astype(np.float32)
PAPER={'p':_paper(PA),'o':_paper(OR),'k':_paper((.15,.142,.138))}
def _grain(s):
    r=np.random.default_rng(s);g=r.normal(size=(H,W)).astype(np.float32);k=np.zeros((21,21),np.float32);cv2.line(k,(3,19),(17,1),1,1);g=cv2.filter2D(g,-1,k/k.sum());g/=g.std();return 1-np.clip((g-.95)/.7,0,1)*.55
GR=[_grain(s) for s in(1,2,3)]
@njit(parallel=False,fastmath=True,cache=True)
def over(o,s,g,use):
    for y in range(o.shape[0]):
        for x in range(o.shape[1]):
            a=s[y,x,3]
            if a:
                k=g[y,x] if use else 1.
                q=1-a/255.*k
                for c in range(3):o[y,x,c]=o[y,x,c]*q+s[y,x,c]*k
# 1. A frame: back drawings, people, front drawings
class Frame:
    def __init__(s,n,paper='p'):
        s.n=n;s.t=n/FPS;s.b=s.t/P;s.bo=n//4;s.paper=paper;s.buf=[np.zeros((H,W,4),np.uint8) for _ in range(3)]
        s.c=[cairo.Context(cairo.ImageSurface.create_for_data(b,cairo.FORMAT_ARGB32,W,H)) for b in s.buf];s.back,s.ppl,s.front=s.c
        for c in s.c:c.set_line_cap(1);c.set_line_join(1)
    def cam(s,z=1,x=0,y=0,r=0,layers=(0,1,2)):
        for i in layers:
            c=s.c[i];c.translate(W/2+x,H/2+y);c.rotate(r);c.scale(z,z);c.translate(-W/2,-H/2)
    def done(s):
        o=PAPER[s.paper].copy();g=GR[s.bo%3]
        for i,b in enumerate(s.buf):over(o,b,g,i!=1)
        return o.clip(0,255).astype(np.uint8)
# 2. Timing helpers (b = beats)
def cl(x):return max(0.,min(1.,x))
def out(x):x=cl(x);return 1-(1-x)**3
def slam(b,at,d=.3):   # lands on the beat: big, then a small bounce
    x=(b-at)/d
    if x<0:return 0
    return 1+.55*math.exp(-5*x)*math.cos(6*x) if x<2 else 1
def kick(b,k=7):f=b-math.floor(b+1e-6);return math.exp(-k*f)
# 3. Strokes
def jit(pts,seed,amp):
    r=np.random.default_rng(seed);return [(x+r.normal()*amp,y+r.normal()*amp) for x,y in pts]
def line(c,pts,w=8,col=INK,prog=1,seed=0,bo=0,amp=1.6,close=False,fill=None,passes=2):
    if prog<=0:return
    if close:pts=list(pts)+[pts[0]]
    if fill:
        c.set_source_rgb(*fill);q=jit(pts,seed+bo*7,amp);c.move_to(*q[0]);[c.line_to(*p) for p in q[1:]];c.close_path();c.fill()
    if not w:return
    for k in range(passes):
        q=jit(pts,seed+bo*7+k*101+1,amp);d=[math.dist(q[i],q[i+1]) for i in range(len(q)-1)];L=sum(d)*cl(prog);c.set_source_rgb(*col);c.set_line_width(w*(1 if k==0 else .55));c.move_to(*q[0])
        for i,e in enumerate(d):
            if L<=0:break
            f=min(1,L/e) if e else 1;c.line_to(q[i][0]+(q[i+1][0]-q[i][0])*f,q[i][1]+(q[i+1][1]-q[i][1])*f);L-=e
        c.stroke()
def curve(p,n=18):  # smooth line through points
    p=[np.array(a,float) for a in p];p=[2*p[0]-p[1]]+p+[2*p[-1]-p[-2]];o=[]
    for i in range(1,len(p)-2):
        for t in np.linspace(0,1,n,endpoint=False):o.append(tuple(.5*(2*p[i]+(p[i+1]-p[i-1])*t+(2*p[i-1]-5*p[i]+4*p[i+1]-p[i+2])*t*t+(3*p[i]-p[i-1]-3*p[i+1]+p[i+2])*t**3)))
    return o+[tuple(p[-2])]
def ell(x,y,rx,ry=None,a0=0,a1=360,n=40):
    ry=ry or rx;return [(x+rx*math.cos(math.radians(a)),y+ry*math.sin(math.radians(a))) for a in np.linspace(a0,a1,n)]
def brush(c,x0,y0,x1,y1,h,col,prog=1,seed=0,bo=0):   # a fat dry brush swipe with ragged ends
    if prog<=0:return
    r=np.random.default_rng(seed);n=max(6,int(h/9));a=math.atan2(y1-y0,x1-x0);L=math.dist((x0,y0),(x1,y1));c.save();c.translate(x0,y0);c.rotate(a);c.set_source_rgb(*col);c.set_line_width(h/n*1.55)
    for i in range(n):
        o=(i+.5)/n-.5;s=r.uniform(-.35,.3)*h*.7;e=L*out(prog)+r.uniform(-.3,.45)*h*.7
        if e>s:c.move_to(s,o*h);c.curve_to(L*.3,o*h+r.normal()*3,L*.6,o*h+r.normal()*3,e,o*h+r.normal()*2);c.stroke()
    c.restore()
def rays(c,x,y,r0,r1,a0,a1,n,col=OR,w=13,prog=1,seed=0,bo=0):
    for i in range(n):
        a=math.radians(a0+(a1-a0)*i/max(1,n-1));q=r0+(r1-r0)*cl(prog);line(c,[(x+r0*math.cos(a),y+r0*math.sin(a)),(x+q*math.cos(a),y+q*math.sin(a))],w,col,1 if prog>0 else 0,seed+i,bo)
def text(c,s,x,y,size,col=INK,sc=1,rot=-3,anchor='l',font='Caveat Brush',bo=0,edge=None,mw=None):
    if sc<=0:return 0
    c.save();c.select_font_face(font);c.set_font_size(size);w=c.text_extents(s).x_advance
    if mw and w>mw:size*=mw/w;c.set_font_size(size);w=mw
    ox={'l':0,'c':w/2,'r':w}[anchor]
    c.translate(x-ox+w/2,y-size*.3);c.rotate(math.radians(rot+[-.35,.3,0][bo%3]));c.scale(sc,sc);c.move_to(-w/2,size*.3)
    if edge:c.text_path(s);c.set_source_rgb(*edge);c.set_line_width(size*.16);c.stroke_preserve();c.set_source_rgb(*col);c.fill()
    else:c.set_source_rgb(*col);c.show_text(s)
    c.restore();return w
# 4. People
@functools.lru_cache(None)
def clip(n):return np.load(f'gen/{n}_s.npy',mmap_mode='r'),np.load(f'gen/{n}_box.npy')
@functools.lru_cache(None)
def loop(n):  # the two frames that match best, so a run can go on without a jump
    a=clip(n)[0][:,::8,::8].astype(np.float32);N=len(a);return min(((np.abs(a[i]-a[j]).mean()+np.abs(a[i+1]-a[j+1]).mean(),i,j) for i in range(0,N-32) for j in range(i+28,N-1)))[1:]
def cyc(n,k):s,e=loop(n);return s+int(k)%(e-s)
def man(c,n,i,x,y,k=1,flip=False,rot=0,sx=1,sy=1,solid=None):   # x,y = middle of his feet line; k = size
    a,b=clip(n);im=np.ascontiguousarray(a[max(0,min(len(a)-1,int(i)))]).copy();h,w=im.shape[:2]
    if solid:q=im[...,3:].astype(np.float32)/255;im[...,:3]=(np.float32([z*255 for z in solid[::-1]])*q).astype(np.uint8)
    s=cairo.ImageSurface.create_for_data(im,cairo.FORMAT_ARGB32,w,h);c.save();c.translate(x,y);c.rotate(math.radians(rot));c.scale(k*sx*(-1 if flip else 1),k*sy);c.set_source_surface(s,-w/2,-h);c.get_source().set_filter(cairo.FILTER_GOOD);c.paint();c.restore()
# 5. Drawn things
def bulb(c,x,y,s,on=1,seed=0,bo=0):
    line(c,curve([(x-.28*s,y+.45*s),(x-.5*s,y),(x-.3*s,y-.45*s),(x,y-.58*s),(x+.3*s,y-.45*s),(x+.5*s,y),(x+.28*s,y+.45*s)],8),7,INK,1,seed,bo,fill=OR if on else None);[line(c,[(x-.24*s,y+(.55+.12*i)*s),(x+.24*s,y+(.53+.12*i)*s)],8,INK,1,seed+i,bo) for i in range(3)]
    line(c,curve([(x-.12*s,y+.4*s),(x-.15*s,y),(x,y+.12*s),(x+.15*s,y),(x+.12*s,y+.4*s)],6),4,INK,1,seed+9,bo)
    if on:rays(c,x,y,.8*s,1.15*s,-190,10,7,OR,9,1,seed,bo)
def mountain(c,x,y,w,h,seed=0,bo=0,fill=PA):
    r=np.random.default_rng(seed);p=[(x-w/2,y),(x-w*.3,y-h*.45),(x-w*.22,y-h*.4),(x,y-h),(x+w*.12,y-h*.7),(x+w*.18,y-h*.74),(x+w/2,y)];line(c,p,7,INK,1,seed,bo,fill=fill)
    for i in range(26):
        u=r.uniform(-.02,.42);t=y-h*(1-u*2)*.97;l=h*r.uniform(.12,.3);X=x+w*u*.9;line(c,[(X,min(t+10,y)),(X-l*.35,min(t+10+l,y))],4,INK,1,seed+i,bo,passes=1)
def palm(c,x,y,h,seed=0,bo=0):
    line(c,curve([(x,y),(x+h*.05,y-h*.5),(x+h*.12,y-h)],10),14,INK,1,seed,bo)
    for a in(-160,-130,-95,-60,-25,10):
        e=(x+h*.12+h*.42*math.cos(math.radians(a)),y-h+h*.36*math.sin(math.radians(a))+h*.12);m=((x+h*.12+e[0])/2,min(y-h,e[1])-h*.07);line(c,curve([(x+h*.12,y-h),m,e],8),11,INK,1,seed+a,bo)
def house(c,x,y,w,h,seed=0,bo=0,col=PA):
    line(c,[(x,y),(x,y-h),(x+w,y-h),(x+w,y)],7,INK,1,seed,bo,fill=col);line(c,[(x-14,y-h),(x+w+14,y-h)],13,INK,1,seed+1,bo)
    for i in range(max(1,int(w//85))):
        for j in range(max(1,int(h//115))):
            X,Y=x+26+i*85,y-h+34+j*112;line(c,[(X,Y),(X+42,Y),(X+42,Y+56),(X,Y+56)],5,INK,1,seed+i*7+j,bo,close=True,fill=OR if (i*3+j+seed)%4==0 else None)
def bus(c,x,y,s,seed=0,bo=0):   # the yellow Lagos bus
    line(c,[(x,y-30*s),(x,y-190*s),(x+20*s,y-215*s),(x+300*s,y-215*s),(x+360*s,y-120*s),(x+400*s,y-105*s),(x+400*s,y-30*s)],7,INK,1,seed,bo,close=True,fill=OR)
    line(c,[(x,y-88*s),(x+395*s,y-88*s)],11*s,INK,1,seed+1,bo);line(c,[(x,y-70*s),(x+395*s,y-70*s)],6*s,INK,1,seed+2,bo)
    for i in range(3):line(c,[(x+(22+88*i)*s,y-190*s),(x+(96+88*i)*s,y-190*s),(x+(96+88*i)*s,y-120*s),(x+(22+88*i)*s,y-120*s)],5,INK,1,seed+3+i,bo,close=True,fill=PA)
    for q in(80,320):line(c,ell(x+q*s,y-28*s,36*s,n=18),7,INK,1,seed+q,bo,fill=INK);line(c,ell(x+q*s,y-28*s,13*s,n=12),4,PA,1,seed+q+1,bo,fill=PA)
def speed(c,n,b,y0,y1,seed=0,bo=0,col=INK,sp=3200,w=6):
    r=np.random.default_rng(seed)
    for i in range(n):
        y=r.uniform(y0,y1);l=r.uniform(160,520);x=W+300-((b*P*sp*r.uniform(.8,1.3)+r.uniform(0,3200))%(W+1100));line(c,[(x,y),(x+l,y-l*.03)],w*r.uniform(.6,1.4),col,1,seed+i,bo,passes=1)
def wipe(f,at,col):   # a fat brush passes over the screen, the cut is under it
    d=(f.b-at)/.55
    if abs(d)>=1:return
    c=f.front;c.save();c.identity_matrix();r=np.random.default_rng(int(at));x0=-300+(W+900)*cl(d);x1=-400+(W+900)*cl(1+d)
    for i in range(16):
        y=-60+i*80;a=x0+r.uniform(-240,240) if d>0 else -400;e=x1+r.uniform(-240,240)
        if e>a:c.set_source_rgb(*col);c.set_line_width(106);c.move_to(a,y+30);c.line_to(e,y-30);c.stroke()
    c.restore()
