"""
art3d.py: makes a still illustration move like a real camera shot.
HOW: every pixel moves by how near it is (depth map), the camera drifts and pushes in, warm dust floats at 3 depths, light breathes.
NEVER: stretch a face. The shift stays small (about 26 px at the nearest point).
"""
import cv2,numpy as np,functools,math
W,H=1080,1920;_y,_x=np.mgrid[0:H,0:W].astype(np.float32);_vig=(1-.30*np.clip(np.hypot((_x-540)/760,(_y-960)/1300)-.45,0,1))[...,None]
@functools.lru_cache(3)
def load(n):
    im=cv2.imread(f'art/{n}.png')
    if im is None:return np.full((2112,1188,3),60,np.uint8),np.zeros((H,W),np.float32),np.zeros((H,W,3),np.float32)   # not painted yet
    im=cv2.resize(im,(1188,2112),interpolation=cv2.INTER_LANCZOS4);d=cv2.imread(f'art/{n}_d.png',0).astype(np.float32)/255
    g=im.astype(np.float32);l=np.clip((g.max(2)-190)/60,0,1)[...,None];glow=cv2.resize(cv2.GaussianBlur(cv2.resize(g*l,(297,528),interpolation=cv2.INTER_AREA),(0,0),14),(W,H))
    return im,d-.45,glow
STILL={'city':.15}   # thin rails bend: mostly a plain push here
MOVES={'in':(1.0,.14,(0,0),(0,-20)),'out':(1.14,-.14,(0,0),(0,16)),'left':(1.05,.04,(46,0),(-46,-8)),'right':(1.05,.04,(-46,0),(46,-8)),'up':(1.05,.04,(8,40),(-8,-40)),'down':(1.05,.04,(-8,-40),(8,40))}
def shot(n,t,dur,move='in',seed=1,punch=0,at=None):
    im,d,glow=load(n);d=d*STILL.get(n,1);u=min(max(t/dur,0),1);u=u*.75+.25*(1-(1-u)**2.2);z0,dz,a,b=MOVES[move];z=z0+dz*u+punch;cx=a[0]+(b[0]-a[0])*u;cy=a[1]+(b[1]-a[1])*u
    ox,oy=(0,0) if at is None else (np.clip(at[0]*1188,.5*1188/z+8,1188-.5*1188/z-8)-594,np.clip(at[1]*2112,.5*2112/z+8,2112-.5*2112/z-8)-1056)     # a closer view of one place
    k=1.1/z;push=1-.10*u*d*(1 if dz>=0 else -1)
    mx=(_x-540)*k*push+594+ox+d*cx*1.1;my=(_y-960)*k*push+1056+oy+d*cy*1.1
    f=cv2.remap(im,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101).astype(np.float32)
    f+=glow*(.10+.05*math.sin(t*2.1+seed))
    dust=np.zeros((H//2,W//2),np.float32);r=np.random.default_rng(seed)
    for i in range(46):
        q=r.uniform(.3,1);x=(r.uniform(0,W)+math.sin(t*.7+i)*26*q+cx*q*2)%W;y=(r.uniform(0,H)-t*34*q)%H;cv2.circle(dust,(int(x*8),int(y*8)),int((1.1+2.6*q*r.uniform(.3,1))*8),float(.35+.5*abs(math.sin(t*1.3+i*2))),-1,cv2.LINE_AA,4)
    dust=cv2.resize(cv2.GaussianBlur(dust,(0,0),1.6),(W,H))[...,None];f+=dust*np.float32([70,140,190])
    return np.clip(f*_vig,0,255).astype(np.uint8)
