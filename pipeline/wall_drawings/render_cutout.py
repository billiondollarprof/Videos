# THE LAST LAYER: slow zooms, the marker drawings, his hospital software on a split screen, captions. The picture itself is base.mkv + mask.mkv (base.py).
# use: render.py still out.jpg 12.3 40.5 ...   |   render.py part <from frame> <to frame> <out.mp4>
# Never: a drawing over his face (it always passes behind him, by the mask), or the look of his face touched again here.
import cv2,json,sys,subprocess,numpy as np,functools,os
from PIL import Image,ImageDraw,ImageFont
import marker as M, scenes as S
from keep import SPEED
cv2.setNumThreads(1);FPS=30;W,H=1080,1920;TAIL=1.1
E=json.load(open('edl.json'));P=E['P'];CAP=S.CAP;DUR=E['dur']/SPEED+TAIL;N=int(DUR*FPS);PT=np.array([p['t'] for p in P])
Q=(N//12+1)                                      # base.mkv is made of 12 parts of this many frames
class Src:
    def __init__(s):s.i=-1;s.f=None;s.c=None
    def get(s,n):
        k=n//Q
        if s.f!=k:s.f=k;s.c=(cv2.VideoCapture(f'b/{k}.mkv'),cv2.VideoCapture(f'b/m{k}.mkv'));s.i=k*Q-1
        if n<s.i+1 or n>s.i+40:[c.set(cv2.CAP_PROP_POS_FRAMES,n-k*Q) for c in s.c];s.i=n-1
        while s.i<n-1:[c.grab() for c in s.c];s.i+=1
        r=[c.read()[1] for c in s.c];s.i=n;return r[0],r[1][...,0]
SRC=Src()
# --- framing: one slow move per kept part, held from the lower left so his table stays in view
T0={};T1={}
for p in P:T0.setdefault(p['n'],p['t']/SPEED);T1[p['n']]=(p['t']+p['e']-p['s'])/SPEED
def scene_at(t):
    for s in S.SC:
        if s['a']<=t<s['b']:return s
def film_at(t):
    for f in S.FILM:
        if f['a']<=t<f['b']:return f
def zoom(t):
    n=P[max(int(np.searchsorted(PT,t*SPEED+1e-6))-1,0)]['n'];k=min(max((t-T0[n])/max(T1[n]-T0[n],.5),0),1.15);z=1.04+.035*k if n%2==0 else 1.075-.035*k
    return n,z
FT=860;FH=H-FT
def base(n,t,film=False):
    im,m=SRC.get(n);_,z=zoom(t);w,h=W/z,H/z;x0=(W-w)*.25;y0=(H-h)*.72
    if film:h=w*FH/W;y0=455
    A=np.float32([[w/W,0,x0],[0,w/W,y0]]);o=cv2.warpAffine(im,A,(W,FH if film else H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    if film:return o,None
    m=cv2.resize(m,(W,H),interpolation=cv2.INTER_CUBIC);return o,cv2.warpAffine(m,A,(W,1300),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP)
PEN=M.Pen()
def wall(im,t,m):
    s=scene_at(t)
    if not s:return
    if s['m']=='T':PEN.place(66,118,1.25)
    else:PEN.place(26,170,1.04)
    PEN.clear(int(t*6));PEN.al=min(1,max(s['b']-t,0)/.12);s['f'](PEN,t)
    if not PEN.a.any():return
    PEN.a=(PEN.a*(1-m/255.)).astype(np.uint8);PEN.blend(im)
# --- his software (made-up demo data), the same screen as in "Just start"
FL=json.load(open('app/f_money/times.json'))
def film(t,f):
    out=np.zeros((FT,W,3),np.uint8);g=np.linspace(0,1,FT)[:,None,None];out[:]=np.array([77,26,10])*(1-g)+np.array([36,11,5])*g
    u=t-f['a'];im=shot('app/f_money/%04d.png'%min(int(np.searchsorted(FL,.5)),len(FL)-1));y=int(600+M.io(u/3)*110)
    w=800;r=M.ease(u/.35);top=int(70+(1-r)*500);s=w/860;ph=FT-top;sh=int(ph/s);y=min(max(y,0),1864-sh)
    c=cv2.resize(im[y:y+sh],(w,ph),interpolation=cv2.INTER_AREA);m=np.zeros((ph,w),np.uint8);cv2.rectangle(m,(46,0),(w-46,ph),255,-1);cv2.rectangle(m,(0,46),(w,ph),255,-1);cv2.circle(m,(46,46),46,255,-1,cv2.LINE_AA);cv2.circle(m,(w-47,46),46,255,-1,cv2.LINE_AA)
    x=(W-w)//2;b=16;cv2.rectangle(out,(x-b+50,top-b),(x+w+b-50,FT),(20,12,8),-1);cv2.rectangle(out,(x-b,top-b+50),(x+w+b,FT),(20,12,8),-1)
    for cx in(x-b+50,x+w+b-51):cv2.circle(out,(cx,top-b+50),50,(20,12,8),-1,cv2.LINE_AA)
    a=(m/255.)[...,None];out[top:,x:x+w]=(out[top:,x:x+w]*(1-a)+c*a).astype(np.uint8);return out
@functools.lru_cache(8)
def shot(path):return cv2.imread(path)
# --- 6. captions: up to 3 words, the one being said in yellow
F=ImageFont.truetype('PJS.ttf',74)
try:F.set_variation_by_axes([800])
except Exception as e:print('font',e)
G=[];g=[]
for i,w in enumerate(CAP):
    g.append(w);n=CAP[i+1] if i+1<len(CAP) else None;L=sum(len(q['w'])+1 for q in g)
    if n is None or len(g)>=3 or w['w'][-1] in '.,?' or n['n']!=w['n'] and w['w'][-1] in '.,?' or L+len(n['w'])>19 or n['s']-w['e']>.35:G.append(g);g=[]
GS=[q[0]['s'] for q in G]
@functools.lru_cache(64)
def cap(i,j,up):
    ws=[q['w'].rstrip(',.') if k==len(G[i])-1 and not q['w'].endswith('?') else q['w'] for k,q in enumerate(G[i])];f=F;sp=22
    x=[f.getlength(w) for w in ws];tw=sum(x)+sp*(len(ws)-1);im=Image.new('RGBA',(W,130),(0,0,0,0));sh=Image.new('L',(W,130),0);d=ImageDraw.Draw(im);ds=ImageDraw.Draw(sh);X=(W-tw)/2
    for k,w in enumerate(ws):
        ds.text((X,20),w,font=f,fill=230,stroke_width=9,stroke_fill=230);d.text((X,20),w,font=f,fill=(255,210,63,255) if k==j else (255,255,255,255),stroke_width=7,stroke_fill=(8,14,42,255));X+=x[k]+sp
    b=cv2.GaussianBlur(np.array(sh),(0,0),9);a=np.array(im).astype(np.float32);return a[...,2::-1],a[...,3:]/255,(b[...,None]/255.*.45).astype(np.float32)
def caption(im,t,y):
    i=int(np.searchsorted(GS,t+.03))-1
    if i<0:return
    q=G[i];nx=GS[i+1] if i+1<len(G) else 1e9
    if t>min(q[-1]['e']+.3,nx):return
    j=max([k for k,w in enumerate(q) if w['s']<=t+.03] or [0]);c,a,s=cap(i,j,0);r=im[y:y+130].astype(np.float32);r*=1-s;im[y:y+130]=(r*(1-a)+c*a).astype(np.uint8)
def frame(n):
    t=n/FPS;f=film_at(t)
    if f:
        b,_=base(n,t,True);im=np.vstack([film(t,f),b]);cv2.line(im,(0,FT),(W,FT),(63,210,255),6);caption(im,t,FT+14)
    else:im,m=base(n,t);wall(im,t,m);caption(im,t,1385)
    return im
if __name__=='__main__':
    if sys.argv[1]=='still':
        r=[cv2.resize(frame(int(float(x)*FPS)),(360,640),interpolation=cv2.INTER_AREA) for x in sys.argv[3:]]
        while len(r)%8:r.append(np.zeros_like(r[0]))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(r[i:i+8]) for i in range(0,len(r),8)]),[1,88])
    else:
        a,b,o=int(sys.argv[2]),min(int(sys.argv[3]),N),sys.argv[4]
        ff=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -an -c:v libx264 -preset veryfast -crf 17 -threads 1 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf scale=out_color_matrix=bt709 {o}'.split(),stdin=subprocess.PIPE)
        for n in range(a,b):ff.stdin.write(frame(n).tobytes())
        ff.stdin.close();sys.exit(ff.wait())
