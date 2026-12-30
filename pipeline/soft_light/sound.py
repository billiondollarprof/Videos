# his own sound: volume only, up to -14 finished; a guard catches single peaks. Then a very soft air sound under each full screen picture. sound.py v1
import sys,json,subprocess,importlib,numpy as np,soundfile as sf
d=sys.argv[1];S=importlib.import_module('sc_'+d);x,r=sf.read(d+'/fast.wav');x=x if x.ndim==1 else x.mean(1);D=json.load(open(d+'/edl.json'))['D']/1.1
import pyloudnorm as pl;L=pl.Meter(r).integrated_loudness(x);g=-16.5-L;x=x*10**(g/20);x=np.r_[x,np.zeros(int(max((D+2.8)*r-len(x),0)))][:int((D+2.8)*r)];fx=np.zeros(len(x));last=-9
def load(f):
    y,q=sf.read('../../../sfx/'+f);y=y if y.ndim==1 else y.mean(1);import librosa;return librosa.resample(y,orig_sr=q,target_sr=r) if q!=r else y
A,B=load('whoosh-air.wav'),load('whoosh-air-short.wav')
SH=sorted(S.SHOTS)
for i,s in enumerate(SH):
    y=B if i and s[0]-SH[i-1][1]<.1 else A;pk=int(np.abs(y).argmax());y=y/np.sqrt((y[max(pk-2400,0):pk+2400]**2).mean());k=int(s[0]*r)-pk;y=y*10**(-39/20)*(.7 if y is B else 1);a=max(k,0);y=y[a-k:];n=min(len(y),len(x)-a);fx[a:a+n]+=y[:n]
sf.write(d+'/mix.wav',x+fx,r,'FLOAT');print('volume change %.1f dB'%g)
subprocess.run(['ffmpeg','-v','error','-y','-i',d+'/mix.wav','-af','pan=stereo|c0=c0|c1=c0,aresample=192000,alimiter=limit=0.8:attack=1:release=30:level=disabled,aresample=48000','-c:a','pcm_f32le',d+'/master.wav'],check=True)
print(subprocess.run(f'ffmpeg -hide_banner -i {d}/master.wav -af ebur128=peak=true -f null -',shell=True,capture_output=True,text=True).stderr[-420:])
