# where his chin, lips and hair are in the recording, 5 times a second (px, before any zoom) -> face.json
import cv2,json,sys,numpy as np
from multiprocessing import Pool
def job(q):
    import look as K
    L=K.landmarker('face_landmarker.task');c=cv2.VideoCapture('../raw/v1.mp4');c.set(1,q[0]);o=[]
    for i in range(q[0],q[1]):
        if i%6:c.grab();continue
        f=c.read()[1];p=K.points(L,np.clip(f.astype(np.float32)*1.6,0,255).astype(np.uint8))
        if p is not None:o.append((i/30,float(p[152][1]),float(p[17][1]),float(p[10][1]),float(p[:,0].min()),float(p[:,0].max())))
    return o
if __name__=='__main__':
    with Pool(3) as p:R=[x for r in p.map(job,[(i,min(i+1620,9699)) for i in range(0,9699,1620)],chunksize=1) for x in r]
    json.dump(R,open('face.json','w'));a=np.array(R);print(len(a),'of',9699//6,'chin',np.percentile(a[:,1],[5,50,95,100]).round(),'forehead',np.percentile(a[:,3],[0,5,50]).round())
