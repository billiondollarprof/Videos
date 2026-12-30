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
def grade(im,a,lm=None,k=1.):
    a=np.clip((a-.04)/.92,0,1).astype(np.float32)
    # 0. The thread of bright wall on his outline: pull the edge in 2 px, and take edge colour from just inside him
    a=np.clip((cv2.GaussianBlur(cv2.erode(a,np.ones((5,5))),(0,0),1.3)-.12)/.8,0,1)
    core=(a>.97).astype(np.float32);nn=cv2.GaussianBlur(core,(0,0),4);inn=cv2.GaussianBlur(im.astype(np.float32)*core[...,None],(0,0),4)/np.maximum(nn,1e-3)[...,None]
    e=((1-cv2.GaussianBlur(cv2.erode(core,np.ones((5,5))),(0,0),1.5))*np.clip(nn/.05,0,1))[...,None];src=im.astype(np.float32);bright=np.clip((src.mean(2)-inn.mean(2)-6)/18,0,1)[...,None]
    src=src*(1-e*bright)+inn*e*bright
    # 1. The wall: softened with him left out of the sum, light turned down, a warm gold
    sm=lambda p:cv2.resize(p,(W//4,H//4),interpolation=cv2.INTER_AREA)
    f=src;room=cv2.erode(1-sm(a),np.ones((5,5)));s=sm(f)*room[...,None]
    def bl(p,z):return cv2.GaussianBlur(p,(0,0),z)
    n1,n2=bl(room,2.6),bl(room,24);k1=np.clip(n1/.25,0,1)[...,None]
    b=bl(s,2.6)/np.maximum(n1,1e-3)[...,None]*k1+bl(s,24)/np.maximum(n2,1e-3)[...,None]*(1-k1)
    b=cv2.resize(b,(W,H),interpolation=cv2.INTER_CUBIC)*(.68*_vig)[...,None]*np.float32([.80,.95,1.06])
    # 2. His light: split into light (smooth) and detail. Only the light is squeezed
    lab=cv2.cvtColor(np.clip(f,0,255).astype(np.float32)/255,cv2.COLOR_BGR2LAB);L,A,B=[lab[...,i].copy() for i in range(3)]
    skin=np.clip((55-np.hypot(A-14,(B-16)*.8)*2.2)/22,0,1)*a;skin=cv2.GaussianBlur(skin,(0,0),4)*(1-face_guard(lm))
    base=gf(L/100,48,.004)*100;det=L-base
    x=np.array([0,20,35,45,55,65,75,85,100],np.float32);y=np.array([0,21.5,37,46.5,54,60,64.5,68,72],np.float32)
    nb=np.interp(base,x,y).astype(np.float32);hot=np.clip((L-60)/22,0,1)
    d2=np.where(det>0,det*(1-.35*hot),det*.92)
    Ls=nb+d2
    # 3. White shine takes the colour of the skin round it
    w=skin*np.clip(1-(L-66)/30,.05,1)+1e-3;ma=cv2.resize(cv2.GaussianBlur(sm(A*w),(0,0),14)/cv2.GaussianBlur(sm(w),(0,0),14),(W,H));mb=cv2.resize(cv2.GaussianBlur(sm(B*w),(0,0),14)/cv2.GaussianBlur(sm(w),(0,0),14),(W,H))
    h=np.clip((L-50)/25,0,1)*.75
    As=A*(1-h)+np.maximum(A,ma)*h+1.0;Bs=B*(1-h)+np.maximum(B,mb*1.03)*h+2.5
    q=skin*k;L=L*(1-q)+Ls*q;A=A*(1-q)+As*q;B=B*(1-q)+Bs*q
    # 4. Clothes and the rest of him: a little calmer and warmer, so it is one light
    o=(1-skin)*k;L=L*(1-o)+(np.interp(L,[0,50,80,100],[0,46,70,86]).astype(np.float32))*o;A=A*(1-.10*o);B=B+3*o
    him=np.clip(cv2.cvtColor(np.dstack([L,A,B]).astype(np.float32),cv2.COLOR_LAB2BGR),0,1)*255
    aa=a[...,None];return np.clip(b*(1-aa)+him*aa,0,255).astype(np.uint8)
