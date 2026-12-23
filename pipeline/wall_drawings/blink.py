# blink check: frame to frame change on the wall and table, new picture against version 1 (same frames)
import cv2,numpy as np,sys
from concurrent.futures import ProcessPoolExecutor as X
Z={'wall top':(5,40,10,260),'wall left':(150,225,4,28),'table':(440,478,2,14),'lips/face':(100,330,60,260)}
def go(a):
    c=[cv2.VideoCapture(f) for f in('just_start_v1b.mp4','just_start_v2.mp4')];o=[]
    for q in c:q.set(1,a)
    p=None
    for i in range(1797):
        r=[q.read() for q in c]
        if not all(k for k,_ in r):break
        g=[cv2.resize(x,(270,480),interpolation=cv2.INTER_AREA).astype(np.int16) for _,x in r]
        if p:o.append([a+i]+[float(np.abs(g[j][y0:y1,x0:x1]-p[j][y0:y1,x0:x1]).mean()) for y0,y1,x0,x1 in Z.values() for j in(0,1)])
        p=g
    return o
if __name__=='__main__':
    with X(4) as e:o=np.array(sum(e.map(go,range(0,7186,1797)),[]))
    for k,n in enumerate(Z):
        a,b=o[:,1+2*k],o[:,2+2*k];bad=o[(b>a*1.6+2.5),0];print(n,'mean',a.mean().round(2),b.mean().round(2),'| moments that jump more than before:',[round(float(x)/30,2) for x in bad[:25]],len(bad))
