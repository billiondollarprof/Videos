# turns each cut-out person (and the things they touch) into a crayon paper cut-out. style.py name [props]
import sys,cv2,numpy as np
n=sys.argv[1];props=len(sys.argv)>2;d=np.load(f'gen/{n}.npz');RGB,A,RAW=d['rgb'],d['a'],d['raw'];S=2
rng=np.random.default_rng(1);g=rng.normal(size=(576*S,1024*S)).astype(np.float32);k=np.zeros((25,25),np.float32);cv2.line(k,(4,24),(20,0),1,1);g=cv2.filter2D(g,-1,k/k.sum());g=(g-g.mean())/g.std()
out=[]
for f,a,r in zip(RGB,A,RAW):
    a=a.astype(np.float32)/255;f=f.astype(np.float32)
    if props:
        r=r.astype(np.float32);L=r.max(2);sat=(r.max(2)-r.min(2));p=np.maximum(np.clip(((112 if n=="desk" else 150)-L)/45,0,1),np.clip((sat-38)/30,0,1));p[:, -90:]=0
        p=cv2.morphologyEx(p,cv2.MORPH_CLOSE,np.ones((7,7)));f=f*a[...,None]+r*(1-a[...,None]);a=np.maximum(a,p)
    f=cv2.resize(f,None,fx=S,fy=S,interpolation=cv2.INTER_LANCZOS4);a=cv2.resize(a,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
    f=f+.7*(f-cv2.GaussianBlur(f,(0,0),2.2));f=np.clip(f,0,255);a=np.clip((cv2.GaussianBlur(a,(0,0),1.6)-.35)/.35,0,1)
    L=f.max(2,keepdims=True)/255;ink=np.float32([38,40,44]);c=ink+(f*1.12)*(1-ink/255*.6);c=np.clip(c,0,255)
    st=np.clip((g-1.0)/.5,0,1)[...,None]*np.clip((.33-L)/.12,0,1)*.42;c=c*(1-st)+np.float32([225,236,244])*st   # crayon streaks on the dark clothes only
    o=np.clip(cv2.GaussianBlur(cv2.dilate(a,cv2.getStructuringElement(2,(17,17))),(0,0),1.2),0,1)                 # paper edge, like something cut out by hand
    c=c*a[...,None]+np.float32([226,238,247])*(1-a[...,None]);out.append(np.dstack([c*o[...,None],o*255]).clip(0,255).astype(np.uint8))
out=np.array(out);m=out[...,3].max(0)>20;y=np.where(m.any(1))[0];x=np.where(m.any(0))[0];y0,y1,x0,x1=y[0],y[-1]+1,x[0],x[-1]+1
np.save(f'gen/{n}_s.npy',out[:,y0:y1,x0:x1]);np.save(f'gen/{n}_box.npy',[x0,y0,x1,y1]);print(n,x0,y0,x1,y1,flush=True)
