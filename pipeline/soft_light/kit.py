# shared by both videos: word times, the drawing hand, a small robot, and helpers
import json,math,re,marker as M
from marker import W,Y,G,R,B,ease,io,pr
GOLD=(255,214,120);SOFT=(236,232,222);CY=(120,225,235);nz=lambda s:re.sub(r"[^a-z0-9']",'',s.lower());S=lambda t,a,d=.5:pr(t,a,d)
class Words:
    def __init__(s,d):s.C=json.load(open(d+'/cap.json'))
    def __call__(s,word,after,end=False):
        r=[q for q in s.C if nz(q['w'])==word and q['s']>=after-.06]
        assert r and r[0]['s']<after+6,(word,after);return r[0]['e' if end else 's']
def bot(d,x,y,z=1,p=1,mood='smile',col=CY,arm=0):          # y = the ground
    if p<=0:return
    w=max(5*z,4);d.box(x-34*z,y-128*z,68*z,50*z,p,r=16*z,col=col,w=w,fill=(24,34,44));d.line(x,y-128*z,x,y-146*z,p,col=col,w=w);d.circ(x,y-150*z,5*z,p,col=col,w=w);d.box(x-26*z,y-72*z,52*z,46*z,p,r=12*z,col=col,w=w,fill=(24,34,44))
    d.line(x-13*z,y-24*z,x-13*z,y,p,col=col,w=w);d.line(x+13*z,y-24*z,x+13*z,y,p,col=col,w=w);d.line(x-26*z,y-60*z,x-48*z,y-(38+50*(arm<0))*z,p,col=col,w=w);d.line(x+26*z,y-60*z,x+48*z,y-(38+50*(arm>0))*z,p,col=col,w=w)
    if p>.8:
        for g in(-1,1):
            if mood=='x':d.cross(x+g*14*z,y-107*z,6*z,1,col=R,w=4*z)
            else:d.circ(x+g*14*z,y-107*z,4*z,1,col=W,w=5*z)
        if mood=='smile':d.circ(x,y-97*z,9*z,1,25,155,col=W,w=4*z)
        elif mood=='o':d.circ(x,y-90*z,4*z,1,col=W,w=4*z)
        else:d.line(x-8*z,y-90*z,x+8*z,y-90*z,1,col=W,w=4*z)
def warn(d,x,y,z,p):d.path([(x,y-62*z),(x+66*z,y+50*z),(x-66*z,y+50*z),(x,y-62*z),(x+6*z,y-52*z)],p,col=R,w=9*z,fill=(70,18,20));d.line(x,y-24*z,x,y+14*z,pr(p,.7,.2),col=W,w=9*z);d.circ(x,y+34*z,3*z,pr(p,.85,.15),col=W,w=7*z)
def eye(d,x,y,z,p,t=0,col=GOLD):
    g=[i/14 for i in range(15)];d.path([(x-80*z+160*z*u,y-46*z*math.sin(3.1416*u)) for u in g]+[(x+80*z-160*z*u,y+46*z*math.sin(3.1416*u)) for u in g],p,col=col,w=8*z);k=14*z*math.sin(t*1.5);d.circ(x+k,y,24*z,pr(p,.5,.5),col=col,w=7*z);d.circ(x+k,y,7*z,pr(p,.7,.3),col=W,w=9*z)
def glass(d,x,y,z,p,col=GOLD):d.circ(x,y,36*z,p,col=col,w=8*z);d.line(x+26*z,y+26*z,x+62*z,y+62*z,pr(p,.7,.3),col=col,w=12*z)
def rays(d,x,y,r0,r1,p,n=10,a0=0,a1=360,t=0,col=GOLD,w=7):
    for i in range(n):a=math.radians(a0+(a1-a0)*i/(n if a1-a0==360 else n-1));g=5*math.sin(t*2+i);d.line(x+r0*math.cos(a),y+r0*math.sin(a),x+(r1+g)*math.cos(a),y+(r1+g)*math.sin(a),pr(p,.04*i,.5),col=col,w=w)
