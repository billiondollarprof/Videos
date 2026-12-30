# ============================================================
# FILM: puts one finished video together. film.py v1 still out.jpg t...  |  film.py v1 part a b out.mp4
# What : his graded picture (base.py) OR a full screen picture that moves (art3d.py), then the drawings behind his head, then the captions.
# Why  : he read from a tablet. Wherever his eyes leave the camera, a full screen picture covers him and the voice carries on.
# Never: change his face, or show him while he looks away.
# ============================================================
import cv2,json,sys,subprocess,importlib,functools,numpy as np
from PIL import Image,ImageDraw,ImageFont
import marker as M,art3d
cv2.setNumThreads(1);W,H=1080,1920;d=sys.argv[1];S=importlib.import_module('sc_'+d);E=json.load(open(d+'/edl.json'));P=E['P'];D=E['D']/1.1;TAIL=2.8;N=int((D+TAIL)*30);NB=int(D*30)+16;KS=[NB*k//8 for k in range(9)]
SH=sorted(S.SHOTS)
# ---- 1. his picture and his outline
class Base:
    k=None
    def get(s,n):
        n=min(n,NB-1);k=max(z for z in range(8) if KS[z]<=n);j=n-KS[k]
        if s.k!=k or j<s.j:s.v=cv2.VideoCapture(f'{d}/b/{k}.mp4');s.q=cv2.VideoCapture(f'{d}/b/{k}_m.mkv');s.k=k;s.j=-1
        while s.j<j-1:s.v.grab();s.q.grab();s.j+=1
        if s.j<j:
            ok,f=s.v.read();o2,m=s.q.read();s.j+=1
            if ok:s.f=f
            if o2:s.m=cv2.resize(m[...,0],(W,H),interpolation=cv2.INTER_LINEAR)
        return s.f,s.m
BASE=Base()
# ---- 2. slow zoom: every time he comes back, or a new sentence group starts, the frame is a little closer or a little wider
NM=[];[NM.append((p['t']/1.1,p['n'])) for p in P if not NM or NM[-1][1]!=p['n']]
MARK=sorted([0]+[a for a,_ in NM]+[s[1] for s in SH]);MARK=[m for i,m in enumerate(MARK) if i==0 or m-MARK[i-1]>.8]+[D+1]
def view(t):
    i=max(k for k in range(len(MARK)-1) if MARK[k]<=t+1e-3);u=min((t-MARK[i])/max(MARK[i+1]-MARK[i],1),1);z=(1.0+.035*u) if i%2==0 else (1.085-.03*u);w,h=W/z,H/z;return np.float32([[1/z,0,(W-w)*.48],[0,1/z,(H-h)*.10]])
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
F=ImageFont.truetype('PJS.ttf',74);F.set_variation_by_axes([800]);CAP=json.load(open(d+'/cap.json'));G=[];g=[]
for i,w in enumerate(CAP):
    g.append(w);n=CAP[i+1] if i+1<len(CAP) else None;L=sum(len(q['w'])+1 for q in g)
    if n is None or len(g)>=3 or w['w'][-1] in '.,?' or L+len(n['w'])>19 or n['s']-w['e']>.35:G.append(g);g=[]
GS=[q[0]['s'] for q in G];CY=1290
@functools.lru_cache(64)
def cap(i,j):
    ws=[q['w'].rstrip(',.') if k==len(G[i])-1 else q['w'] for k,q in enumerate(G[i])];sp=22;x=[F.getlength(w) for w in ws];tw=sum(x)+sp*(len(ws)-1);im=Image.new('RGBA',(W,130),(0,0,0,0));sh=Image.new('L',(W,130),0);dr=ImageDraw.Draw(im);ds=ImageDraw.Draw(sh);X=(W-tw)/2
    for k,w in enumerate(ws):ds.text((X,20),w,font=F,fill=230,stroke_width=9,stroke_fill=230);dr.text((X,20),w,font=F,fill=(255,210,63,255) if k==j else (255,255,255,255),stroke_width=7,stroke_fill=(20,10,14,255));X+=x[k]+sp
    b=cv2.GaussianBlur(np.array(sh),(0,0),9);a=np.array(im).astype(np.float32);return a[...,2::-1],a[...,3:]/255,(b[...,None]/255.*.45).astype(np.float32)
LOW={'city':215,'family':200,'parcels':150}    # pictures where the words would sit on a face
def caption(im,t):
    i=int(np.searchsorted(GS,t+.03))-1
    if i<0:return
    q=G[i];nx=GS[i+1] if i+1<len(G) else 1e9
    if t>min(q[-1]['e']+.35,nx):return
    j=max([k for k,w in enumerate(q) if w['s']<=t+.03] or [0]);c,a,s=cap(i,j);k=state(t);Y=CY+(LOW.get(SH[k][2],0) if k>=0 else 0);r=im[Y:Y+130].astype(np.float32);r*=1-s;im[Y:Y+130]=(r*(1-a)+c*a).astype(np.uint8)
# ---- 5. one frame
def state(t):return next((i for i,s in enumerate(SH) if s[0]<=t<s[1]),-1)
def paint(i,t,n):
    if i>=0:s=SH[i];e=max(1-(t-s[0])/.45,0);im=art3d.shot(s[2],t-s[0],s[1]-s[0],s[3],i+1,.05*e**3);wall(im,t,NOBODY,True);return im
    f,m=BASE.get(n);z=view(t);fl=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP;f=cv2.warpAffine(f,z,(W,H),flags=fl,borderMode=cv2.BORDER_REPLICATE);m=cv2.warpAffine(m,z,(W,H),flags=fl);wall(f,t,m);return f
def frame(n):
    t=n/30;i=state(t);im=paint(i,t,n)
    for k in(1,2,3):                                       # a 3 frame melt between him and a picture
        if n-k>=0 and state((n-k)/30)!=i:im=cv2.addWeighted(im,k/4,paint(state((n-k)/30),t,n),1-k/4,0);break
    im=im.copy();caption(im,t)
    if t>D+TAIL-.5:im=(im*max((D+TAIL-t)/.5,0)).astype(np.uint8)
    return im
if __name__=='__main__':
    if sys.argv[2]=='still':
        r=[cv2.resize(frame(int(round(float(x)*30))),(360,640),interpolation=cv2.INTER_AREA) for x in sys.argv[4:]]
        while len(r)%7:r.append(np.zeros_like(r[0]))
        cv2.imwrite(sys.argv[3],np.vstack([np.hstack(r[i:i+7]) for i in range(0,len(r),7)]),[1,90])
    else:
        a,b,o=int(sys.argv[3]),min(int(sys.argv[4]),N),sys.argv[5]
        ff=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -an -c:v libx264 -preset veryfast -crf 17 -threads 1 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf scale=out_color_matrix=bt709 {o}'.split(),stdin=subprocess.PIPE)
        for n in range(a,b):ff.stdin.write(frame(n).tobytes())
        ff.stdin.close();sys.exit(ff.wait())
