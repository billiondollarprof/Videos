# finds a glow round him: bright wall-yellow pixels where the wall should be dimmed. every frame, 4 processes
import cv2,sys,numpy as np
from concurrent.futures import ProcessPoolExecutor as T
F=sys.argv[1]
def go(k):
    v=cv2.VideoCapture(F);n=int(v.get(7));a,b=n*k//4,n*(k+1)//4;v.set(1,a);o=[]
    for i in range(a,b):
        ok,f=v.read()
        if not ok:break
        q=f[330:1000:4,520:1076:4].astype(int);r,g,bl=q[...,2],q[...,1],q[...,0];o.append((i,int(((r>168)&(g>.7*r)&(g<.92*r)&(bl<.62*r)).sum())))
    return o
if __name__=='__main__':
    R=np.array([x for r in T(4).map(go,range(4)) for x in r]);c=R[:,1];print('median',np.median(c),'99%',np.percentile(c,99));h=[int(i) for i in np.where(c>60)[0]];g=[]
    for i in h:
        if g and i-g[-1][1]<=3:g[-1][1]=i
        else:g.append([i,i])
    print([(round(a/30,2),b-a+1,int(c[a:b+1].max())) for a,b in g])
