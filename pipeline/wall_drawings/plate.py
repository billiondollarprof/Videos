# the empty room: for every pixel, the typical colour over V3 at the moments he does not cover it
import cv2,numpy as np,time
from matte import Matte
m=Matte(.3,2)
c=cv2.VideoCapture('../raw/v3.mp4');n=int(c.get(7));Fr=[];Al=[];t0=time.time()
for i in np.linspace(5,n-40,44).astype(int):
    m.reset();c.set(1,i)
    for k in range(3):
        im=c.read()[1];f,a=m(im)
    Fr.append(im);Al.append(cv2.dilate((a>.02).astype(np.uint8),np.ones((25,25))))
print('per frame',(time.time()-t0)/132)
Fr=np.array(Fr);Al=np.array(Al);X=np.ma.array(Fr,mask=np.repeat(Al[...,None],3,3))
out=np.zeros((1920,1080,3),np.uint8);cnt=(1-Al).sum(0)
for y in range(0,1920,120):out[y:y+120]=np.ma.median(X[:,y:y+120],axis=0).filled(0)
np.save('cnt.npy',cnt);cv2.imwrite('plate_raw.png',out);print('seen',(cnt>2).mean())
