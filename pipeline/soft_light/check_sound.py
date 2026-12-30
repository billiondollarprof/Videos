# proves the finished sound is his own recording: every kept piece must match it sample for sample. check_sound.py v1 [finished.mp4]
import sys,json,subprocess,numpy as np,soundfile as sf
d=sys.argv[1];x,r=sf.read('raw_st.wav',dtype='float32');P=json.load(open(d+'/new.json'))['P']
if len(sys.argv)>2:subprocess.run(['ffmpeg','-v','error','-y','-i',sys.argv[2],'-vn','-c:a','pcm_f32le',d+'/chk.wav'],check=True)
y,_=sf.read(d+('/chk.wav' if len(sys.argv)>2 else '/orig.wav'),dtype='float32');W=[];g=int(.006*r)
for p in P:
    a=int(round(p['s']*r));b=int(round(p['t']*r));n=int(round(p['d']*r));u=x[a+g:a+n-g];v=y[b+g:b+n-g];W.append(10*np.log10(((u-v)**2).mean()+1e-14)-10*np.log10((u**2).mean()+1e-14))
z=np.concatenate([x[int(round(p['s']*r)):int(round(p['s']*r))+int(round(p['d']*r))] for p in P]);n=min(len(z),len(y))
db=lambda q:20*np.log10(np.sqrt((q**2).mean()))
print('pieces',len(P),'worst difference %.0f dB, middle %.0f dB; level: recording %.2f, finished %.2f dB'%(max(W),np.median(W),db(z[:n]),db(y[:n])))
