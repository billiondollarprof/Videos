# the picture: his footage (flipped so the shirt reads right), slow zooms, wall drawings, his apps on a split screen, captions
# use: render.py still 12.3 40.5 ...   |   render.py part <from frame> <to frame> <out.mp4>
import cv2,json,sys,math,subprocess,numpy as np,functools,os
from PIL import Image,ImageDraw,ImageFont
import marker as M, scenes as S, look as K2
from keep import SPEED,K
cv2.setNumThreads(1);FPS=30;W,H=1080,1920;TAIL=1.1
E=json.load(open('edl.json'));P=E['P'];CAP=S.CAP;DUR=E['dur']/SPEED+TAIL;N=int(DUR*FPS)
PT=np.array([p['t'] for p in P])
# --- 1. source frame for a moment
class Src:
    def __init__(s):s.c={v:cv2.VideoCapture(f'../raw/{v}.mp4') for v in('v1','v2')};s.at={'v1':-9,'v2':-9};s.im={}
    def get(s,v,i):
        if s.at[v]==i:return s.im[v]
        if not 0<i-s.at[v]<40:s.c[v].set(cv2.CAP_PROP_POS_FRAMES,i);s.at[v]=i-1
        while s.at[v]<i:
            ok=s.c[v].grab();s.at[v]+=1
            if not ok:break
        ok,s.im[v]=s.c[v].retrieve();return s.im[v]
SRC=Src();LOOK=os.environ.get('LOOK','purple');TABLE=os.environ.get('TABLE','white');TAB=K2.grade_lut('natural')
def where(t):                                   # finished time -> (part, take, source seconds)
    ct=t*SPEED;L=E['dur'];ct=ct if ct<L else L+(ct-L)*.42;i=max(int(np.searchsorted(PT,ct+1e-6))-1,0);p=P[i];return p['n'],p['v'],p['s']+ct-p['t']
# --- 2. make V2's colours sit with V1's (measured on the wall, both takes)
def match():
    r={}
    for v,ts in(('v1',(60,150,230,320,400)),('v2',(30,90,140,190,240))):
        q=[]
        for x in ts:
            im=SRC.get(v,int(x*30))[:,::-1];z=im[150:900,20:250] if v=='v1' else im[120:720,16:200];q.append(z.reshape(-1,3).mean(0))
        r[v]=np.mean(q,0)
    return np.clip(r['v1']/r['v2'],.85,1.2)
if os.path.exists('match.json'):GAIN=np.array(json.load(open('match.json')))
else:GAIN=match();json.dump(GAIN.tolist(),open('match.json','w'))
LUT=np.stack([np.clip(np.arange(256)*(1+.35*(g-1)),0,255) for g in GAIN],1).astype(np.uint8)[None]  # a third of the way, as plain light: more than that greyed his face
# --- 3. framing: one slow move per kept part; steady and small while something is on the wall
T0={};T1={}
for p in P:T0.setdefault(p['n'],p['t']/SPEED);T1[p['n']]=(p['t']+p['e']-p['s'])/SPEED
def scene_at(t):
    for s in S.SC:
        if s['a']<=t<s['b']:return s
def film_at(t):
    for f in S.FILM:
        if f['a']<=t<f['b']:return f
def base(t,film=None):
    n,v,x=where(t);im=SRC.get(v,int(round(x*30)))
    if v=='v1' and LOOK:im=np.ascontiguousarray(K2.table(im[:,::-1],TABLE)[:,::-1])
    k=(t-T0[n])/max(T1[n]-T0[n],.5);k=min(max(k,0),1.15);z=1+.035*k if n%2==0 else 1.035-.035*k
    if v=='v2':w=864/z;h=1536/z;x0=0;y0=0
    else:w=W/z;h=H/z;x0=0;y0=(H-h)*.1
    if film:                                     # lower half: same width, the slice with his face
        cw=w;ch=w*FH/W;x0=0;y0=y0+(.115 if v=='v1' else .12)*h;w,h=cw,ch
    M_=np.float32([[-w/(film and W or W),0,1080-x0],[0,h/(FH if film else H),y0]])
    out=cv2.warpAffine(im,M_,(W,FH if film else H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    if v=='v2':out=cv2.LUT(cv2.addWeighted(out,1.35,cv2.GaussianBlur(out,(0,0),2),-.35,0),LUT)
    return out,v,n,z
FT=860;FH=H-FT
# --- 4. the drawing
PEN=M.Pen()
def wall(im,t,v,z,ref):
    s=scene_at(t)
    if not s:return
    ox=34 if v=='v1' else 14;k=max(min(1.2 if v=='v1' else 1.0,(FREE.get(s['name'],999)-30-ox)/368),.74);PEN.place(ox,165 if v=='v1' else 180,k*z);PEN.clear(int(t*6));PEN.al=min(1,(s['b']-t)/.12)
    s['f'](PEN,t)
    if not PEN.a.any():return
    sm=cv2.GaussianBlur(cv2.resize(ref[:1300],(270,325),interpolation=cv2.INTER_AREA),(0,0),1.5).astype(np.int16)
    m=((sm[...,2]-sm[...,1]>30)|(sm.max(2)<40)).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    a=cv2.resize(PEN.a,(270,325))
    if (m&(a>0)).sum()>12:                        # he leans across it: the drawing passes behind him
        g=cv2.GaussianBlur(cv2.resize(m*255,(1080,1300),interpolation=cv2.INTER_CUBIC),(0,0),3);PEN.a=(PEN.a*(1-g/255.)).astype(np.uint8)
    PEN.blend(im)
def free():
    o={}
    for s in S.SC:
        xs=[]
        for t in np.arange(s['a']+.03,min(s['b'],(N-1)/FPS),.12):
            im,v,_,z=base(t);sm=cv2.GaussianBlur(cv2.resize(im[170:960],(270,198),interpolation=cv2.INTER_AREA),(0,0),1.5).astype(np.int16)
            m=((sm[...,2]-sm[...,1]>30)|(sm.max(2)<40)).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((7,7),np.uint8));q=np.where(m.sum(0)>14)[0];q=q[q>45]
            xs.append(int(q.min()*4) if len(q) else 1080)
        o[s['name']]=int(np.percentile(xs,4))
    return o
FREE=json.load(open('free.json')) if os.path.exists('free.json') else {}
# --- 5. his apps
@functools.lru_cache(8)
def shot(path):return cv2.imread(path)
FL={}
for k,d in(('stella','app/f_stella'),('hospital1','app/f_money'),('hospital2','app/f_activity')):FL[k]=(d,json.load(open(d+'/times.json')))
def still(k,x):
    d,T=FL[k];i=int(np.searchsorted(T,x));i=min(max(i,0),len(T)-1);return shot(f'{d}/{i:04d}.png')
cc=S.c
KEY=[(cc(34,'platform')-.05,0.4,850),(cc(34,'StellaXafe'),0.7,850),(cc(34,'helps'),2.2,850),(cc(35,'prompts'),4.1,850),(cc(35,'prompts')+.25,5.4,60),(cc(35,'company')-.2,6.6,60),(cc(35,'tell'),7.4,60),(cc(35,'kind'),8.2,420),(cc(35,'asks')-.3,9.0,470),(cc(35,'questions'),11.6,480),(cc(35,'questions')+.3,12.6,800),(cc(35,'produces')-.15,14.0,820),(cc(35,'produces')+.15,17.4,440),(S.at(35,True)+.5,19.2,440),(S.at(35,True)+9,19.3,470)]
def film(t,f):
    out=np.zeros((FT,W,3),np.uint8);g=np.linspace(0,1,FT)[:,None,None];out[:]=np.array([77,26,10])*(1-g)+np.array([36,11,5])*g
    u=t-f['a']
    if f['k']=='hospital':
        im=still('hospital1',.5);y=int(600+M.io(u/3)*110)
    else:
        for a,b in zip(KEY,KEY[1:]):
            if a[0]<=t<b[0]:break
        q=(t-a[0])/(b[0]-a[0]);e=M.io(q);im=still('stella',a[1]+(b[1]-a[1])*q);y=int(a[2]+(b[2]-a[2])*e)
    # phone: 800 wide, rises in
    w=800 if f['k']=='hospital' else 740;r=M.ease(u/.35);top=int(70+(1-r)*500);s=w/860;ph=FT-top;sh=int(ph/s);y=min(max(y,0),1864-sh)
    c=cv2.resize(im[y:y+sh],(w,ph),interpolation=cv2.INTER_AREA);m=np.zeros((ph,w),np.uint8);cv2.rectangle(m,(46,0),(w-46,ph),255,-1);cv2.rectangle(m,(0,46),(w,ph),255,-1);cv2.circle(m,(46,46),46,255,-1,cv2.LINE_AA);cv2.circle(m,(w-47,46),46,255,-1,cv2.LINE_AA)
    x=(W-w)//2;b=16;cv2.rectangle(out,(x-b+50,top-b),(x+w+b-50,FT),(20,12,8),-1);cv2.rectangle(out,(x-b,top-b+50),(x+w+b,FT),(20,12,8),-1)
    for cx in(x-b+50,x+w+b-51):cv2.circle(out,(cx,top-b+50),50,(20,12,8),-1,cv2.LINE_AA)
    a=(m/255.)[...,None];out[top:,x:x+w]=(out[top:,x:x+w]*(1-a)+c*a).astype(np.uint8);return out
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
# --- 7. the look (look.py): grade, coloured light on the wall, lips and shine. LOOK='' gives the plain picture
LM=None;FACE={'p':None,'k':0.}
def dress(im):
    global LM
    if not LOOK:return im
    if LM is None:LM=K2.landmarker(os.environ.get('FACE_MODEL','face_landmarker.task'))
    p=K2.points(LM,im)
    if p is not None:                             # the touch-up fades in and out, so it never pops when he turns away
        FACE['p']=p;FACE['k']=min(1,FACE['k']+.25)
    else:FACE['k']=max(0,FACE['k']-.25)
    if FACE['p'] is not None and FACE['k']>0 and p is not None:im=K2.lips(K2.skin(im,p,FACE['k']),p,FACE['k'])
    return K2.light(K2.apply_lut(im,TAB),LOOK) if LOOK!='natural' else K2.apply_lut(im,TAB)
def frame(n):
    t=n/FPS;f=film_at(t)
    if f:
        b,v,_,z=base(t,True);b=dress(b);im=np.vstack([film(t,f),b]);cv2.line(im,(0,FT),(W,FT),(63,210,255),6);caption(im,t,FT+14)
    else:
        ref,v,_,z=base(t);im=dress(ref);im=im.copy() if im is ref else im;wall(im,t,v,z,ref);caption(im,t,1385)
    return im
if __name__=='__main__':
    if sys.argv[1]=='free':json.dump(free(),open('free.json','w'))
    elif sys.argv[1]=='still':
        FACE['k']=1.
        r=[cv2.resize(frame(int(float(x)*FPS)),(360,640),interpolation=cv2.INTER_AREA) for x in sys.argv[3:]]
        while len(r)%8:r.append(np.zeros_like(r[0]))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(r[i:i+8]) for i in range(0,len(r),8)]),[1,88])
    else:
        a,b,o=int(sys.argv[2]),min(int(sys.argv[3]),N),sys.argv[4]
        ff=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -an -c:v libx264 -preset veryfast -crf 17 -threads 1 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf scale=out_color_matrix=bt709 {o}'.split(),stdin=subprocess.PIPE)
        if LOOK:FACE['k']=1.                    # each part starts in the middle of the video: no fade in there
        for n in range(a,b):ff.stdin.write(frame(n).tobytes())
        ff.stdin.close();sys.exit(ff.wait())
