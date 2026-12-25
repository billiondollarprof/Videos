# go.py look b1 b2 ... : one sheet of stills.   go.py part j : render scene j
import sys,subprocess;from scenes import *
if sys.argv[1]=='look':
    r=[cv2.resize(frame(int(round(float(x)*P*FPS))),(640,360),interpolation=3) for x in sys.argv[3:]];r+=[r[0]*0]*(-len(r)%3);cv2.imwrite(sys.argv[2],np.vstack([np.hstack(r[i:i+3]) for i in range(0,len(r),3)]))
else:
    j=int(sys.argv[2]);a,b=edges(j);b=min(b,1508);p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 30 -i - -vf format=yuv420p -c:v libx264 -preset medium -crf 19 -g 30 -threads 1 -color_primaries bt709 -color_trc bt709 -colorspace bt709 o/{j:02d}.mp4'.split(),stdin=subprocess.PIPE)
    for n in range(a,b):p.stdin.write(frame(n).tobytes())
    p.stdin.close();p.wait();print(j,a,b,flush=True)
