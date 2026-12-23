# WHAT: turns the scenes into frames: page changes, captions, light grain. RUN: render.py stills t1 t2 .. | contact | part k n
import sys,subprocess,random
from PIL import Image,ImageDraw,ImageFont
import sketch;from scenes import *
FPS=30;F1=ImageFont.truetype('PJS.ttf',60)
try:F1.set_variation_by_axes([800])
except Exception:pass
F2=ImageFont.truetype('PJS.ttf',36);F2.set_variation_by_axes([800])
# --- captions: one short line at a time in a white pill, the word being said gets a marker swipe under it
def lines():
    o=[];cur=[];Q=[False]
    for k,w in enumerate(CAP):
        cur.append(w);nx=CAP[k+1] if k+1<len(CAP) else None;n=len(' '.join(x['w'] for x in cur))
        w['q']=Q[0]=(Q[0] and True) or w['w'].startswith('"');
        if re.search(r'"[.,]?$',w['w']):Q[0]=False
        if nx is None or nx['i']!=w['i'] or nx['w'].startswith('"') or w['w'].endswith('"') or re.search(r'[.,?!]"?$',w['w']) and n>5 or n+1+len(nx['w'])>(30 if nx['w']=='AI,' else 25) or nx['s']-w['e']>.45:o.append(cur);cur=[]
    return o
LN=lines();MARK=((255,201,40),(143,211,255),(255,150,180),(150,235,175))
def caption(im,t):
    for j,l in enumerate(LN):
        a=l[0]['s']-.06;b=(LN[j+1][0]['s']-.06) if j+1<len(LN) else l[-1]['e']+.5;b=min(b,l[-1]['e']+.45)
        if a<=t<b:break
    else:return im
    ws=[F1.getlength(x['w']) for x in l];sp=F1.getlength(' ')*1.25;tw=sum(ws)+sp*(len(l)-1);k=back(pr(t,a,.16));PW,PH=int(tw+92),124;P=Image.new('RGBA',(PW+20,PH+20));d=ImageDraw.Draw(P)
    d.rounded_rectangle((14,16,PW+10,PH+12),34,fill=(27,29,58,255));d.rounded_rectangle((6,6,PW,PH),34,fill=(255,238,190,255) if l[0]['q'] else (255,253,246,255),outline=(27,29,58,255),width=6);x=6+(PW-6-tw)/2
    for q,(wd,wl) in enumerate(zip(l,ws)):
        u=(t-wd['s'])/.12
        if u>0 and (q+1==len(l) or t<l[q+1]['s']):d.rounded_rectangle((x-7,34,x-7+(wl+14)*min(u,1),PH-22),12,fill=MARK[wd['i']%4]+(255,))
        d.text((x,65),wd['w'],font=F1,fill=(27,29,58,255),anchor='lm');x+=wl+sp
    if l[0]['q']:                                   # his own words: a small name tag and a cream pill
        O=Image.new('RGBA',(P.width,P.height+44));O.paste(P,(0,44));e=ImageDraw.Draw(O);TG='The contract' if l[0]['i']==13 else 'Anthony';tw2=F2.getlength(TG);e.rounded_rectangle((26,12,26+tw2+44,66),16,fill=(229,38,63,255),outline=(27,29,58,255),width=5);e.text((48,38),TG,font=F2,fill=(255,253,246,255),anchor='lm');P=O
    if k<.999 or k>1.001:P=P.resize((max(int(P.width*(.75+.25*k)),2),max(int(P.height*(.75+.25*k)),2)),Image.LANCZOS)
    im.paste(P,(540-P.width//2,int(1592-P.height)),P);return im
def draw(n,t):
    s=SC[n];d=Pen(s['bg']);d.boil=int(t*7)+n*50;s['f'](d,t);return d.done()
# --- page changes: ink = a hole opens on the next page, wipe = a marker rubs the next page in, page = the page turns over
def frame(t):
    n=max(i for i,s in enumerate(SC) if t>=s['a'] or i==0);im=draw(n,t);u=(t-SC[n]['a'])/.34
    if n and 0<=u<1:
        pv=draw(n-1,SC[n]['a']-.01);q=io(u);tr=SC[n]['tr'];M=np.zeros((H,W),np.uint8)
        if tr=='ink':
            x,y=SC[n]['at'];g=np.linspace(0,6.283,90);rr=1750*q*(1+.035*np.sin(g*9+n)+.02*np.sin(g*17));cv2.fillPoly(M,[np.c_[x+rr*np.cos(g),y+rr*np.sin(g)].astype(np.int32)],255,cv2.LINE_AA);E=cv2.morphologyEx(M,cv2.MORPH_GRADIENT,np.ones((25,25),np.uint8))
        elif tr=='wipe':
            m=7
            for i in range(m):
                z=min(max(q*(m+1.5)-i,0)/2.5,1);y0=int(H*(i+.5)/m)
                if z>0:a,b=((-200,y0+140),(int(-200+1500*z),int(y0+140-280*z)));a,b=(a,b) if i%2==0 else ((W-a[0],a[1]),(W-b[0],b[1]));cv2.line(M,a,b,255,350,cv2.LINE_AA)
            E=None
        else:
            x=int(W*(1.15-1.3*q));cv2.fillPoly(M,[np.array([(x+90,0),(W+300,0),(W+300,H),(x-90,H)],np.int32)],255,cv2.LINE_AA);sh=cv2.GaussianBlur(M,(0,0),30)/255.;pv=(pv*(1-.45*sh[...,None])).astype(np.uint8);E=np.zeros_like(M);cv2.line(E,(x+90,0),(x-90,H),255,12,cv2.LINE_AA)
        a=M[...,None]/255.;im=(im*a+pv*(1-a)).astype(np.uint8)
        if E is not None:e=E[...,None]/255.;im=(im*(1-e)+np.array([58,29,27])*e).astype(np.uint8)
    im=np.clip(im*sketch.GR[...,None],0,255).astype(np.uint8);return caption(Image.fromarray(im[...,::-1].copy()),t)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='stills':
        for x in sys.argv[2:]:frame(float(x)).save(f'st/{float(x):07.2f}.jpg',quality=90)
    elif m=='sheet':                           # sheet name w t1 t2 ...
        w=int(sys.argv[3]);T=[float(x) for x in sys.argv[4:]];h=w*16//9;c_=min(len(T),4 if w>300 else 7);S=Image.new('RGB',(c_*w,-(-len(T)//c_)*h))
        for i,x in enumerate(T):S.paste(frame(x).resize((w,h),Image.LANCZOS),((i%c_)*w,i//c_*h))
        S.save(sys.argv[2],quality=88)
    elif m=='part':
        k,n=int(sys.argv[2]),int(sys.argv[3]);N=round(END*FPS);a,b=N*k//n,N*(k+1)//n;cv2.setNumThreads(1)
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60','-threads','2',f'parts/p{k:02d}.mp4'],stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(frame(i/FPS).tobytes())
        p.stdin.close();p.wait();print('part',k,b-a)
