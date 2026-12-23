# THE WALL: paints the empty room once. Rough cast ("krokro": small stones thrown on the wall), lit by his own room light.
# Never: a flat colour, a line near him, or a wall that moves. It is one still picture, he is placed over it.
import cv2,numpy as np
H,W=1920,1080
def room():                                             # flipped, holes filled softly (he always covers them)
    p=cv2.imread('plate_raw.png')[:,::-1].copy();hole=(p.max(2)==0).astype(np.uint8);hole=cv2.dilate(hole,np.ones((21,21)))
    f=p.astype(np.float32);k=1-hole[...,None].astype(np.float32);acc=f*k;w=k.copy();o=f.copy();done=k[...,0]>0
    for s in(12,30,70,160,320):
        q=cv2.resize(acc,None,fx=.125,fy=.125,interpolation=cv2.INTER_AREA);z=cv2.resize(w,None,fx=.125,fy=.125,interpolation=cv2.INTER_AREA)
        q=cv2.GaussianBlur(q,(0,0),s/8);z=cv2.GaussianBlur(z,(0,0),s/8);g=cv2.resize(q/(z[...,None]+1e-6),(W,H));z=cv2.resize(z,(W,H));t=(~done)&(z>.02);o[t]=g[t];done|=t
    return np.clip(o,0,255)
def bumps(seed=7,dens=1.,lo=2.2,hi=7.5):                # height of the plaster: stones of many sizes, thrown unevenly
    r=np.random.default_rng(seed);S=1;h=np.zeros((H,W),np.float32)
    patch=cv2.resize(r.random((26,15)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
    n=int(46000*dens);x=r.integers(0,W,n);y=r.integers(0,H,n);rad=lo+(hi-lo)*r.random(n)**2.6
    for i in range(n):
        if r.random()>.35+.75*patch[y[i],x[i]]:continue
        R=rad[i];k=int(R+2);x0,x1,y0,y1=max(x[i]-k,0),min(x[i]+k+1,W),max(y[i]-k,0),min(y[i]+k+1,H);yy,xx=np.mgrid[y0:y1,x0:x1]
        a=r.random()*3.14;dx,dy=xx-x[i],yy-y[i];u=dx*np.cos(a)+dy*np.sin(a);v=(-dx*np.sin(a)+dy*np.cos(a))*(1+.45*r.random())
        d=np.sqrt(np.clip(1-(u*u+v*v)/(R*R),0,1))*R*.62;h[y0:y1,x0:x1]=np.maximum(h[y0:y1,x0:x1],d+.25*h[y0:y1,x0:x1])
    grit=cv2.GaussianBlur(r.standard_normal((H,W)).astype(np.float32),(0,0),1.1);return h+grit*.9
def shade(h,k=.55):                                     # light from upper left, plus the small dark gaps between stones
    h=cv2.GaussianBlur(h,(0,0),1.0);gx=cv2.Sobel(h,5,1,0,ksize=3)/8;gy=cv2.Sobel(h,5,0,1,ksize=3)/8
    s=(gx*.62+gy*.78);s=s/(np.abs(s).std()*1+1e-6);s=np.tanh(s*.55)
    ao=cv2.GaussianBlur(h,(0,0),5)-h;ao=np.clip(ao/3.2,-1,1);return 1+k*(.62*s-.34*ao)
def poly(p,b=1.1):
    m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.int32(np.float32(p)*16)],255,cv2.LINE_AA,4);return cv2.GaussianBlur(m,(0,0),b)[...,None]/255.
IPAD=[(-5,1322),(146,1301),(158,1304),(163,1312),(185,1555),(182,1567),(172,1575),(-5,1613)]
TOP=[(-5,1600),(180,1558),(178,1502),(340,1462),(340,1541),(-5,1660)];EDGE=[(-5,1660),(340,1541),(340,1606),(-5,1752)];LEG=[(78,1722),(133,1702),(136,1925),(81,1925)]
def furniture(im,p):                                    # clean white table, drawn as three plain shapes; his real iPad on it
    y,x=np.mgrid[0:H,0:W].astype(np.float32);r=np.random.default_rng(3);n=cv2.GaussianBlur(r.standard_normal((H,W)).astype(np.float32),(0,0),.8)*2.2
    fall=np.clip(1.02-(x/900),.6,1)
    under=poly([(-5,1740),(340,1596),(340,1640),(-5,1830)],16);im=im*(1-under*.5)                      # shadow the table throws on the wall
    for P,v,g in((LEG,168-18*np.abs(x-106)/28,1.),(EDGE,176-.12*(y-1600),1.),(TOP,206+.10*(y-1560),1.)):
        c=(v*fall+n)[...,None]*np.float32([1.0,.985,.975]);a=poly(P);im=im*(1-a)+c*a
    sh=poly([(-5,1604),(186,1566),(215,1578),(-5,1634)],6);im=im*(1-sh*poly(TOP)*.45)                    # the iPad sits on it
    q=cv2.imread('ipad.png')[:,::-1].astype(np.float32);a=poly(IPAD);return im*(1-a)+q*a
def paint(kind,rough=.46,seed=7):
    p=room();y,x=np.mgrid[0:H,0:W].astype(np.float32);k=np.clip(x/W*.75+y/1300*.35-.12,0,1)[...,None]
    ok=np.ones((H,W),np.float32);ok[1270:,:330]=0;Y=p@np.float32([.114,.587,.299])                    # his own room light, read from the wall only
    f=lambda a:cv2.resize(cv2.GaussianBlur(cv2.resize(a,(W//8,H//8),interpolation=cv2.INTER_AREA),(0,0),7),(W,H),interpolation=cv2.INTER_CUBIC)
    g=lambda a:cv2.resize(cv2.GaussianBlur(cv2.resize(a,(W//8,H//8),interpolation=cv2.INTER_AREA),(0,0),32),(W,H),interpolation=cv2.INTER_CUBIC)
    w1=f(ok);L1=f(Y*ok)/(w1+1e-3);L2=g(Y*ok)/(g(ok)+1e-3);t=np.clip(w1*1.6-.6,0,1);L=L1*t+L2*(1-t);L=L/np.percentile(L,97)
    A,B={'bluepurple':((150,92,58),(142,62,96)),'teal':((112,100,34),(128,64,38)),'grey':((104,98,94),(112,86,84))}[kind]
    c=np.float32(A)*(1-k)+np.float32(B)*k;s=cv2.GaussianBlur(shade(bumps(seed),rough),(0,0),1.25)
    im=c*1.12*(np.clip(L,0,1.1)**1.25)[...,None]*s[...,None]+np.float32([12,6,5])
    return np.clip(furniture(im,p),0,255).astype(np.uint8)
if __name__=='__main__':
    for k in('bluepurple','teal','grey'):cv2.imwrite(f'wall_{k}.png',paint(k))
