"""
glowl.py: a soft lamp behind him, blue that turns slowly to purple and back, on his own yellow wall.
WHY: he asked for it (2026-12-30) so his face stands out. The wall stays yellow in the middle; the light comes in from the side and the top corner.
NEVER: on him. He is cut out by the matte first, so no blue reaches his face or his hand. It runs on the finished video's clock, so it never jumps at a cut.
"""
import cv2,numpy as np
S=4;h,w=1920//S,1080//S;y,x=np.mgrid[0:h,0:w].astype(np.float32);x/=w;y/=h
def glow(im,m,t,k=1.):                      # im: graded frame, m: matte 540x960 (0..1), t: seconds of the finished video
    a=.5-.5*np.cos(2*np.pi*t/16);b=np.sin(2*np.pi*t/11)      # one full turn of colour in 16 s, a slow sway in 11 s
    blue,purple=np.float32([255,96,40]),np.float32([235,60,150])
    c1=blue*(1-a)+purple*a;c2=purple*(1-a)+np.float32([200,40,175])*a      # the small lamp on the left stays in the purples: blue there turned the yellow grey
    g1=np.exp(-(((x-1.06)/.42)**2+((y-(.30+.03*b))/.36)**2));g2=np.exp(-(((x+.06)/.30)**2+((y-(.10-.02*b))/.26)**2))
    halo=np.float32([150,40,190]);e=lambda q,c:c*np.clip((q-.30)/.45,0,1)[...,None]+halo*(1-np.clip((q-.30)/.45,0,1))[...,None]*.9     # blue fades out through purple: blue straight into yellow makes grey, and he wants no grey
    c1=e(g1,c1);c2=e(g2,c2)
    g=(g1[...,None]*c1*.56+g2[...,None]*c2*.34)*(.94+.06*b)*k
    f=im.astype(np.float32);A=np.clip((cv2.GaussianBlur(cv2.erode(cv2.resize(m,(1080,1920)),np.ones((7,7))),(0,0),1.6)-.12)/.8,0,1)[...,None]
    G=cv2.resize(g,(1080,1920));wall=np.clip((1500-np.arange(1920,dtype=np.float32))/160,0,1)[:,None,None]      # not on the table
    lit=255-(255-f*(1-G.max(2,keepdims=True)/255*.40))*(1-G/255)      # light lands on the wall: the yellow gives way where the lamp is strong
    return np.clip(f+(lit-f)*(1-A)*wall,0,255).astype(np.uint8)
