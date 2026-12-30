"""
grade.py: soft warm light on him, his own yellow wall calm and out of focus behind him.
WHY: his sample (a TikTok look): warm, gentle contrast, no white shine on the skin.
NEVER: smooth his skin, change a feature, or touch his eyes and teeth. Only light and colour move.
"""
import cv2,numpy as np
W,H=1080,1920
_y,_x=np.mgrid[0:H,0:W].astype(np.float32)
_vig=1-.34*np.clip((np.hypot((_x-470)/820,(_y-760)/1150)-.3)/.9,0,1)
def gf(I,r,e):
    s=4;q=cv2.resize(I,(W//s,H//s),interpolation=cv2.INTER_AREA);b=lambda z:cv2.blur(z,(2*r//s+1,)*2)
    m=b(q);v=b(q*q)-m*m;a=v/(v+e);c=m-a*m;return cv2.resize(b(a),(W,H))*I+cv2.resize(b(c),(W,H))
def face_guard(lm):              # 1 on eyes and open mouth, so they stay as filmed
    g=np.zeros((H//4,W//4),np.uint8)
    if lm is not None:
        for ids in((33,160,158,133,153,144),(362,385,387,263,373,380),(78,81,13,311,308,402,14,178)):
            cv2.fillPoly(g,[np.int32([(lm[i][0]*W/4,lm[i][1]*H/4) for i in ids])],255)
    return cv2.resize(cv2.GaussianBlur(cv2.dilate(g,np.ones((3,3))),(0,0),1.5),(W,H)).astype(np.float32)/255
# THE TABLE, wiped to clean white (his note 2026-12-30: every video, without him asking). The camera never moves: one fixed area, and in it only the
# grey, bright pixels that are not him. The room's light and his arm's shadow stay on it. Book, black box and tablet keep their own colour.
_ta=np.zeros((H,W),np.uint8);cv2.fillPoly(_ta,[np.int32([[640,1500],[900,1455],[1080,1455],[1080,1920],[640,1920]])],255);_ta=cv2.GaussianBlur(_ta,(0,0),3).astype(np.float32)/255
_CR=-.065
_pa=np.zeros((H,W),np.float32);_pa[1440:1625,870:]=1;_pa=cv2.GaussianBlur(_pa,(0,0),4)
# HIS ARM ON THE TABLE (his note 2026-12-30: the edge of his elbow shook). The edge between arm and table is the one the camera filmed: how white a pixel
# is decides how much of it is wiped. Never cut that edge with the cut-out of him, it moves by a few pixels in every frame.
_bz=np.zeros((H,W),np.float32);_bz[1478:1660,985:]=1;_bz=cv2.GaussianBlur(_bz,(0,0),9)      # where the Bible lies: as filmed in every frame, so its corner never pops
_ramp=lambda v,a,b:(lambda u:u*u*(3-2*u))(np.clip((v-a)/(b-a),0,1))
_ell=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
def white(im):                   # 0 to 1: how much of this pixel is table
    q=cv2.GaussianBlur(im,(0,0),1.6);q=cv2.morphologyEx(q,cv2.MORPH_CLOSE,_ell(15));q=cv2.GaussianBlur(q,(0,0),1.2)      # stains and scratches filled, big edges stay
    mx=q.max(2);sat=(mx-q.min(2))/np.maximum(mx,1);lum=q@np.float32([.114,.587,.299]);blue=np.clip((q[...,0]-q[...,2])/12,0,1)
    rg=q[...,2]/np.maximum(q[...,1],1)      # skin is redder than it is green, a table in shade is not
    k=_ramp(lum,48,80)*(1-_ramp(rg,1.09,1.25))*(1-_ramp(sat-.16*blue,.34,.46))*_ta
    n,lb,st,_=cv2.connectedComponentsWithStats((k>.35).astype(np.uint8));ok=np.maximum(np.r_[0,_ramp(st[1:,4],300,2600)].astype(np.float32)[lb],(lb>0)*(_bz>.5))      # a small patch fades in, it never pops
    return k*cv2.GaussianBlur(cv2.dilate(ok.astype(np.float32),_ell(13)),(0,0),2),lum,q
def table(im,k,lum,q):
    w=(k>.6).astype(np.float32);lo=cv2.GaussianBlur(lum*w,(0,0),26)/(cv2.GaussianBlur(w,(0,0),26)+1e-3)
    # the Bible's page edges: a shade creamier than the table, so clean them but keep them a Bible, with the thin shadow it throws on the table
    cr=cv2.GaussianBlur((q[...,2]-q[...,0])/np.maximum(lum,20)*w,(0,0),7)/(cv2.GaussianBlur(w,(0,0),7)+1e-3)
    pg=np.clip((cr-_CR)/.035,0,1)*_pa*w;pg=cv2.morphologyEx(pg.astype(np.float32),cv2.MORPH_OPEN,np.ones((15,15)));pg=cv2.GaussianBlur(cv2.morphologyEx(pg,cv2.MORPH_CLOSE,np.ones((41,41))),(0,0),3)
    dn=np.clip(cv2.GaussianBlur(np.roll(pg,16,0),(0,0),5)-pg,0,1)
    s=np.clip(lo/170,.28,1.05)*(1-.55*dn)
    return (np.float32([186,189,190])*(1-pg[...,None])+np.float32([166,190,201])*pg[...,None])*s[...,None]
def lips(him,lm,k=.7):          # a little warmth, as on his "Just start" video (the look he chose)
    import lipsrc
    return lipsrc.lips(him,np.float32([[p[0]*W,p[1]*H] for p in lm]),k) if lm is not None else him
def grade(im,a,lm=None,k=1.):
    a=np.clip((a-.04)/.92,0,1).astype(np.float32)
    # 0. The thread of bright wall on his outline: pull the edge in 2 px, and take edge colour from just inside him
    a=np.clip((cv2.GaussianBlur(cv2.erode(a,np.ones((5,5))),(0,0),1.3)-.12)/.8,0,1)
    core=(a>.97).astype(np.float32);nn=cv2.GaussianBlur(core,(0,0),4);inn=cv2.GaussianBlur(im.astype(np.float32)*core[...,None],(0,0),4)/np.maximum(nn,1e-3)[...,None]
    e=((1-cv2.GaussianBlur(cv2.erode(core,np.ones((5,5))),(0,0),1.5))*np.clip(nn/.05,0,1))[...,None];src=im.astype(np.float32);bright=np.clip((src.mean(2)-inn.mean(2)-6)/18,0,1)[...,None]
    src=src*(1-e*bright)+inn*e*bright
    # round the table nothing is cut out: his arm, the table's edge and the chair stay as filmed, and only the white is wiped (white, table)
    raw=im.astype(np.float32);kt,lum,q=white(raw);N=cv2.GaussianBlur(cv2.dilate(_ramp(kt,.15,.55).astype(np.float32),_ell(61)),(0,0),9)*_ta;N=np.maximum(N,_bz);a=a*(1-N)+N;src=src*(1-N[...,None])+raw*N[...,None]
    # 1. The wall: softened with him left out of the sum, light turned down, a warm gold
    sm=lambda p:cv2.resize(p,(W//4,H//4),interpolation=cv2.INTER_AREA)
    f=src;room=cv2.erode(1-sm(a),np.ones((5,5)));s=sm(f)*room[...,None]
    def bl(p,z):return cv2.GaussianBlur(p,(0,0),z)
    n1,n2=bl(room,2.6),bl(room,24);k1=np.clip(n1/.25,0,1)[...,None]
    b=bl(s,2.6)/np.maximum(n1,1e-3)[...,None]*k1+bl(s,24)/np.maximum(n2,1e-3)[...,None]*(1-k1)
    b=cv2.resize(b,(W,H),interpolation=cv2.INTER_CUBIC)*(.76*_vig)[...,None]*np.float32([.80,.95,1.06])
    sh=table(raw,kt,lum,q)
    # 2. His light: split into light (smooth) and detail. Only the light is squeezed
    lab=cv2.cvtColor(np.clip(f,0,255).astype(np.float32)/255,cv2.COLOR_BGR2LAB);L,A,B=[lab[...,i].copy() for i in range(3)]
    skin=np.clip((55-np.hypot(A-14,(B-16)*.8)*2.2)/22,0,1)*a;skin=cv2.GaussianBlur(skin,(0,0),4)*(1-face_guard(lm))
    base=gf(L/100,48,.004)*100;det=L-base
    x=np.array([0,20,35,45,55,65,75,85,100],np.float32);y=np.array([0,22.5,38.5,48.5,56.5,63.5,69.5,74,79],np.float32)
    nb=np.interp(base,x,y).astype(np.float32)
    if lm is not None:           # a soft lamp in front of his face: strongest on the face, gone before it reaches his hand
        cx,cy=np.mean([(p[0]*W,p[1]*H) for p in lm],0);r=(max(p[1] for p in lm)-min(p[1] for p in lm))*H*.62
        nb=nb+2.5*np.exp(-(((_x-cx)/r)**2+((_y-cy)/(r*1.15))**2))*np.clip(nb/30,0,1)
    hot=np.clip((L-60)/22,0,1);d2=np.where(det>0,det*(1.18-.42*hot),det*1.10)
    Ls=nb+d2
    # 3. White shine takes the colour of the skin round it
    w=skin*np.clip(1-(L-66)/30,.05,1)+1e-3;ma=cv2.resize(cv2.GaussianBlur(sm(A*w),(0,0),14)/cv2.GaussianBlur(sm(w),(0,0),14),(W,H));mb=cv2.resize(cv2.GaussianBlur(sm(B*w),(0,0),14)/cv2.GaussianBlur(sm(w),(0,0),14),(W,H))
    h=np.clip((L-50)/25,0,1)*.75
    As=A*(1-h)+np.maximum(A,ma)*h+1.0;Bs=B*(1-h)+np.maximum(B,mb*1.03)*h+2.5
    q=skin*k;L=L*(1-q)+Ls*q;A=A*(1-q)+As*q;B=B*(1-q)+Bs*q
    A=A*(1+.10*q);B=B*(1+.12*q)      # the colour the flat light took out of his skin comes back
    # 4. Clothes and the rest of him: a little calmer and warmer, so it is one light
    o=(1-skin)*k;L=L*(1-o)+(np.interp(L,[0,50,80,100],[0,49,76,92]).astype(np.float32))*o;A=A*(1-.10*o);B=B+3*o
    him=np.clip(cv2.cvtColor(np.dstack([L,A,B]).astype(np.float32),cv2.COLOR_LAB2BGR),0,1)*255
    him=lips(him,lm).astype(np.float32)
    aa=a[...,None];o=b*(1-aa)+him*aa;t=kt[...,None];return np.clip(o*(1-t)+sh*t,0,255).astype(np.uint8)
