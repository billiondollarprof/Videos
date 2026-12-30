# how far away everything in a picture is (Depth Anything V2 small, Apache 2.0). depth.py name...  -> art/name_d.png (white = near)
import sys,cv2,numpy as np,onnxruntime as ort
s=ort.InferenceSession(__import__('os').environ.get('MODELS','models')+'/da2s.onnx',providers=['CPUExecutionProvider'])
for n in sys.argv[1:]:
    im=cv2.imread(f'art/{n}.png');x=cv2.resize(im,(518,924),interpolation=cv2.INTER_AREA)[...,::-1].astype(np.float32)/255;x=(x-[.485,.456,.406])/[.229,.224,.225]
    d=s.run(None,{s.get_inputs()[0].name:x.transpose(2,0,1)[None].astype(np.float32)})[0].squeeze();lo,hi=np.percentile(d,[1,99]);d=np.clip((d-lo)/(hi-lo),0,1)
    g=cv2.cvtColor(cv2.resize(im,(518,924)),cv2.COLOR_BGR2GRAY)
    d=cv2.dilate((d*255).astype(np.uint8),np.ones((13,13)));d=cv2.GaussianBlur(d,(0,0),13);cv2.imwrite(f'art/{n}_d.png',cv2.resize(d,(1080,1920),interpolation=cv2.INTER_CUBIC));print(n)
