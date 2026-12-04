# Step 1: the person matte (who is in front, 0 to 1) for every frame, at half size, with Robust Video Matting. Saved as work/alpha.npy.
# Why: the background clean-up must never touch his face, hands or shirt. Never: never change the person; this only finds him.
import subprocess, sys, numpy as np, torch
SRC='raw/groove.mp4'; W,H=1080,1920; FPS=30
torch.set_num_threads(3)
m=torch.jit.load('/home/user/videos/models/rvm_mobilenetv3.torchscript').eval(); rec=[None]*4
dec=subprocess.Popen(['ffmpeg','-loglevel','error','-i',SRC,'-vf',f'fps={FPS},scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
out=[]
with torch.no_grad():
    while True:
        b=dec.stdout.read(W*H*3)
        if len(b)<W*H*3: break
        t=torch.from_numpy(np.frombuffer(b,np.uint8).reshape(H,W,3).copy()).permute(2,0,1)[None].float()/255
        fgr,pha,*rec=m(t,*rec,downsample_ratio=0.25)
        a=torch.nn.functional.interpolate(pha,size=(H//2,W//2),mode='bilinear')[0,0].numpy()
        out.append((a*255).astype(np.uint8))
        if len(out)%100==0: print(len(out),flush=True)
np.save('work/alpha.npy',np.stack(out)); print('done',len(out))
