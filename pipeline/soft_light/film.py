# ============================================================
# FILM: puts one finished video together. film.py v1 still out.jpg t...  |  film.py v1 part a b out.mp4
# What : his graded picture (base.py) OR a full screen picture that moves (art3d.py), then the drawings behind his head, then the captions.
# Why  : he read from a tablet. Wherever his eyes leave the camera, a full screen picture covers him and the voice carries on.
# Never: change his face, or show him while he looks away.
# ============================================================
import cv2,json,sys,subprocess,importlib,functools,numpy as np
from PIL import Image,ImageDraw,ImageFont
import marker as M,art3d,tm
import os,glowl
cv2.setNumThreads(1);W,H=1080,1920;d=sys.argv[1];S=importlib.import_module('sc_'+d);E=json.load(open(d+'/edl.json'));P=E['P'];D=E['D']/1.1;TAIL=getattr(S,'TAIL',2.7)
T=tm.Map(d);_w=os.environ.get('SPEED');_K=json.load(open(f'{d}/w_{_w}.json')) if _w else dict(D=T.D,K=[[0,0],[T.D,T.D]])      # SPEED=1.025: the slimmed sound (slim.py); the picture follows it
_U=lambda u:float(np.interp(u,*np.array(_K['K']).T)) if u<_K['D'] else T.D+u-_K['D']
N=int((_K['D']+TAIL)*30);OLD=[T.old(_U(n/30)) for n in range(N)];RAW=[int(round(T.raw(_U(n/30))[0]*30)) for n in range(N)];WK=np.array(_K['K'])      # scene times below are in the old finished time; T turns them into the new one
CAP=json.load(open(d+'/cap.json'))+[dict(w=w,s=E['D']/1.1+a,e=E['D']/1.1+b) for w,a,b in getattr(S,'SIGN',[])]
# ---- 0. a picture that stays longer than 3 seconds becomes two views: whole, then close
FOCUS=getattr(S,'FOCUS',{});SH=[]
for s in sorted(S.SHOTS):
    a,b,n,m=s
    if b-a>3 and n!='ending':
        q=[w['s']-.04 for w in CAP if a+1.2<w['s']<b-1.1];c=min(q,key=lambda v:abs(v-(a+(b-a)*.5))) if q else (a+b)/2;SH+=[(a,c,n,m,None),(c,b,n,'in' if m!='in' else 'left',FOCUS.get(n,(.5,.45)))]
    else:SH.append((a,b,n,m,getattr(S,'CLOSE',{}).get(n)))
# ---- 1. his picture and his outline
class Base:                      # rawbase.py has graded the frames of the recording that are seen; d/r/index.json says where each one is
    k=None
    def get(s,n):
        if not hasattr(s,'I'):s.I=json.load(open(d+'/r/index.json'));s.F=np.array([f for f,_,_ in s.I])
        f,k,j=s.I[int(np.abs(s.F-RAW[n]).argmin())]
        if s.k!=k or j<s.j or j>s.j+200:s.v=cv2.VideoCapture(f'{d}/r/{k}.mp4');s.q=cv2.VideoCapture(f'{d}/r/{k}_m.mkv');s.k=k;s.j=-1
        while s.j<j-1:s.v.grab();s.q.grab();s.j+=1
        if s.j<j:s.f=s.v.read()[1];s.m=cv2.resize(s.q.read()[1][...,0],(W,H),interpolation=cv2.INTER_LINEAR);s.j+=1
        return glowl.glow(s.f,s.m.astype(np.float32)/255,n/30),s.m      # the lamp behind him runs on the finished clock, so a cut never makes it jump
BASE=Base()
# ---- 2. slow zoom: every time he comes back, or a new sentence group starts, the frame is a little closer or a little wider
# his view changes at every new thought: whole, close, middle. Nothing stays longer than about 3 seconds
MARK=[0];LV=[1.0,1.17,1.075]
for q in sorted([w['s']-.05 for i,w in enumerate(CAP) if i==0 or CAP[i-1]['w'][-1] in '.,?']+[w['s']-.05 for w in CAP]*1+[x[1] for x in SH]):
    hard=any(abs(q-x[1])<.02 for x in SH) or any(abs(q+.05-w['s'])<.001 and i and CAP[i-1]['w'][-1] in '.,?' for i,w in enumerate(CAP))
    if any(0<x[0]-q<1.1 for x in SH) and not any(abs(q-x[1])<.02 for x in SH):continue      # no quick change just before a picture
    if q-MARK[-1]>(1.5 if hard else 2.9):MARK.append(q)
MARK.append(999)
def view(t):
    i=max(k for k in range(len(MARK)-1) if MARK[k]<=t+1e-3);u=min((t-MARK[i])/3,1.3);z=LV[i%3]+(.03*u if i%2==0 else .012*u);w,h=W/z,H/z;return np.float32([[1/z,0,(W-w)*.40],[0,1/z,(H-h)*.10]])
# ---- 3. drawings
PEN=M.Pen(700);_K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17))
NOBODY=np.zeros((H,W),np.uint8)
def wall(im,t,m,pic=False):
    s=next((s for s in S.SC if s['a']<=t<s['b']),None)
    if not s or hasattr(s['f'],'on_picture')!=pic:return
    PEN.place(72,104,1.26);PEN.clear(int(t*4));PEN.al=min(1,max(s['b']-t,0)/.16);s['f'](PEN,t)
    if not PEN.a.any():return
    m=m[:700].astype(np.float32)/255;A=cv2.resize(cv2.GaussianBlur(cv2.dilate(cv2.resize(PEN.a,(W//2,350),interpolation=cv2.INTER_AREA),_K),(0,0),7),(W,700)).astype(np.float32)/255*.5*PEN.al;A*=1-m
    im[:700]=(im[:700]*(1-A[...,None])+np.float32([8,18,26])*A[...,None]).astype(np.uint8);PEN.a=(PEN.a*(1-m)).astype(np.uint8);PEN.blend(im)
# ---- 4. captions: up to 3 words, the spoken one yellow
F=ImageFont.truetype('PJS.ttf',74);F.set_variation_by_axes([800]);G=[];g=[]
for i,w in enumerate(CAP):
    g.append(w);n=CAP[i+1] if i+1<len(CAP) else None;L=sum(len(q['w'])+1 for q in g)
    if n is None or len(g)>=3 or w['w'][-1] in '.,?' or L+len(n['w'])>19 or n['s']-w['e']>.35:G.append(g);g=[]
GS=[q[0]['s'] for q in G];CY=1290
@functools.lru_cache(64)
def cap(i,j):
    ws=[q['w'].rstrip(',.') if k==len(G[i])-1 else q['w'] for k,q in enumerate(G[i])];sp=22;x=[F.getlength(w) for w in ws];tw=sum(x)+sp*(len(ws)-1);im=Image.new('RGBA',(W,130),(0,0,0,0));sh=Image.new('L',(W,130),0);dr=ImageDraw.Draw(im);ds=ImageDraw.Draw(sh);X=(W-tw)/2
    for k,w in enumerate(ws):ds.text((X,20),w,font=F,fill=230,stroke_width=9,stroke_fill=230);dr.text((X,20),w,font=F,fill=(255,210,63,255) if k==j else (255,255,255,255),stroke_width=7,stroke_fill=(20,10,14,255));X+=x[k]+sp
    b=cv2.GaussianBlur(np.array(sh),(0,0),9);a=np.array(im).astype(np.float32);return a[...,2::-1],a[...,3:]/255,(b[...,None]/255.*.45).astype(np.float32)
LOW={'ending':260,'robotcode':330,'bigbutton':330,'noai':330,'ending2':330,'brainup':330,'puzzled':300,'speed':300,'city':215,'family':200,'parcels':330,'welcome':330}    # pictures where the words would sit on a face
def caption(im,t):
    i=int(np.searchsorted(GS,t+.03))-1
    if i<0:return
    q=G[i];nx=GS[i+1] if i+1<len(G) else 1e9
    if t>min(q[-1]['e']+.35,nx):return
    j=max([k for k,w in enumerate(q) if w['s']<=t+.03] or [0]);c,a,s=cap(i,j);k=state(t);Y=CY+(LOW.get(SH[k][2],0) if k>=0 else 0);r=im[Y:Y+130].astype(np.float32);r*=1-s;im[Y:Y+130]=(r*(1-a)+c*a).astype(np.uint8)
# ---- 5. one frame
def state(t):return next((i for i,s in enumerate(SH) if s[0]<=t<s[1]),-1)
def paint(i,t,n):
    if i>=0:s=SH[i];e=max(1-(t-s[0])/.45,0);im=art3d.shot(s[2],t-s[0],min(s[1]-s[0],6),s[3],i+1,.05*e**3+(.30 if s[4] else 0),s[4]);wall(im,t,NOBODY,True);return im
    f,m=BASE.get(n);z=view(t);fl=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP;f=cv2.warpAffine(f,z,(W,H),flags=fl,borderMode=cv2.BORDER_REPLICATE);m=cv2.warpAffine(m,z,(W,H),flags=fl);wall(f,t,m);return f
def frame(n):
    t=OLD[n];i=state(t);im=paint(i,t,n)
    for k in(1,2,3):                                       # a 3 frame melt between him and a picture; two views of one picture cut straight
        if n-k>=0:
            o=state(OLD[n-k])
            if o!=i:
                if not(i>=0 and o>=0 and SH[i][2]==SH[o][2]):im=cv2.addWeighted(im,k/4,paint(o,t,n),1-k/4,0)
                break
    im=im.copy();caption(im,t);z=(N-1-n)/30
    if z<1.5:                                              # the end: the picture closes to a small circle and goes, like the end of a film
        u=np.clip((z-.35)/1.15,0,1);R=1250*u**1.5;c=S.IRIS;m=np.clip(R-np.hypot(XX-c[0],YY-c[1])+.5,0,1)[...,None];ring=np.clip(1-abs(np.hypot(XX-c[0],YY-c[1])-R)/7,0,1)[...,None]*(R>6);im=(im*m*(1-ring)+ring*np.float32([120,210,250])).astype(np.uint8)
    return im
YY,XX=np.mgrid[0:H,0:W].astype(np.float32)
if __name__=='__main__':
    if sys.argv[2]=='still':
        r=[cv2.resize(frame(min(int(round(np.interp(T.new(float(x)),WK[:,1],WK[:,0])*30)),N-1) if float(x)<900 else N-1-int((float(x)-900)*30)),(360,640),interpolation=cv2.INTER_AREA) for x in sys.argv[4:]]
        while len(r)%7:r.append(np.zeros_like(r[0]))
        cv2.imwrite(sys.argv[3],np.vstack([np.hstack(r[i:i+7]) for i in range(0,len(r),7)]),[1,90])
    else:
        a,b,o=int(sys.argv[3]),min(int(sys.argv[4]),N),sys.argv[5]
        ff=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -an -c:v libx264 -preset veryfast -crf 17 -threads 1 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf scale=out_color_matrix=bt709 {o}'.split(),stdin=subprocess.PIPE)
        for n in range(a,b):ff.stdin.write(frame(n).tobytes())
        ff.stdin.close();sys.exit(ff.wait())
