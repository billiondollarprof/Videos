# WHAT: voice + music + small sounds = master.wav. The voice is always the loudest thing. NEVER: a sound with nothing on screen to match it.
import numpy as np,librosa,json,glob,subprocess
from scipy.signal import butter,sosfilt,sosfiltfilt
from scenes import *
SR=48000;N=int(END*SR);SF='../../sfx/'
v=librosa.load('voice_raw.wav',sr=SR)[0];v=np.pad(v,(0,max(N-len(v),0)))[:N]
v=sosfilt(butter(2,75,'hp',fs=SR,output='sos'),v);p=sosfiltfilt(butter(2,[2500,6000],'bp',fs=SR,output='sos'),v);v=v+.22*p      # a little clarity
def env(x,a,r):
    k=int(SR*.005);e=np.abs(x)[:len(x)//k*k].reshape(-1,k).max(1);o=np.zeros(len(e));y=0
    for i,q in enumerate(e):c_=np.exp(-.005/(a if q>y else r));y=c_*y+(1-c_)*q;o[i]=y
    return np.interp(np.arange(len(x)),np.arange(len(o))*k,o)
e=env(v,.008,.12);g=np.minimum(1,(np.maximum(e,1e-4)/.16)**(-.33));v=v*g;v*=.115/np.sqrt(np.mean(v[np.abs(v)>.02]**2))
m,_=librosa.load('mus/City_Sunshine.mp3',sr=SR,mono=False);m=m[:,:N];m=np.pad(m,((0,0),(0,N-m.shape[1])));m*=.1/np.sqrt(np.mean(m**2))
mid=sosfiltfilt(butter(2,[900,4200],'bp',fs=SR,output='sos'),m,axis=1);m=m-.4*mid                                               # room for the words
d=env(v,.05,.45);duck=1-.52*np.clip(d/.12,0,1);T=np.arange(N)/SR;lev=np.interp(T,[0,.25,END-1.5,END],[.4,1,1,0])
bed=m*.55*duck*lev
fx=np.zeros((2,N));C_={}
def play(n,t,g=.2,pan=0):
    f=glob.glob(SF+n+'*')[0];a=C_.setdefault(f,librosa.load(f,sr=SR)[0]);a=a/max(np.abs(a).max(),1e-6);i=int(t*SR)
    if 0<=i<N:q=a[:N-i];fx[0,i:i+len(q)]+=q*g*(1-max(pan,0));fx[1,i:i+len(q)]+=q*g*(1+min(pan,0))
for i,s in enumerate(SC[1:]):play({'ink':'swipe-soft','wipe':'whoosh-air','page':'paper-flick'}[s['tr']],s['a']+.02,{'ink':.13,'wipe':.10,'page':.17}[s['tr']])
P='pop-soft';L_='pop-low';TK='tap-soft'
for n,t,g in [(L_,c(0,'one')+.03,.22),(P,c(0,'enterprise'),.15),(P,c(1,'confidently'),.12),(TK,c(2,'simple')+.35,.2),(TK,c(2,'simple')+.55,.2),(TK,c(2,'simple')+.7,.2),(P,c(3,'platform')-.1,.15),(P,c(3,'hire'),.15),('swipe-soft',c(3,'developer')+.1,.15),(P,c(4,'Claude')-.05,.17),(P,c(4,'build'),.15),(L_,c(5,'called')-.15,.18),(P,c(5,'Amara'),.18),
 (P,c(6,'separated'),.13),(P,c(6,'separated')+.5,.13),(P,c(6,'separated')+1.,.13),('paper-flick',c(6,'organised'),.12),(TK,c(8,'fixed')+.0,.22),(L_,c(8,'break')-.02,.24),(TK,c(8,'another')+.05,.18),(L_,c(9,'less'),.18),(L_,c(9,'rebuild'),.2),(P,c(10,'learning'),.15),(P,c(10,'building'),.15),(P,c(10,'better'),.18),(L_,c(11,'paid'),.24),(P,c(11,'referred')+.15,.15),(P,c(11,'referred')+.35,.15),('whoosh-air',c(12,'reached')+.1,.1),(P,c(12,'StellaXafe'),.17),
 ('tick-warm',c(13,'ai')-.02,.28),(L_,c(13,'ai'),.26),(P,c(15,'because'),.13),(P,c(16,'covered')+.3,.12),(P,c(17,'something'),.13),(L_,c(17,'because')+.3,.2),(L_,c(18,'start'),.26),(P,c(20,'first')+.25,.18),(P,c(20,'how')-.05,.14),(P,c(20,'learn'),.15),('tick-warm',c(20,'know',1),.2),(P,c(19,'pick'),.18),(P,c(19,'build'),.18),(P,c(19,'ask'),.18),(P,c(19,'breaks'),.18),(L_,c(21,'you'),.24),(L_,c(21,'start'),.28),('tick-warm',c(21,'start'),.25)]:play(n,t,g)
for i in range(6):play(TK,c(9,'three')-.0+.17*i+.12,.14)
o=v[None]+bed+fx;import soundfile as sf;sf.write('mix_pre.wav',o.T,SR)
j=subprocess.run(['ffmpeg','-hide_banner','-i','mix_pre.wav','-af','loudnorm=I=-14:TP=-2:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr;J=json.loads(j[j.rindex('{'):]);gain=-14-float(J['input_i']);print(J['input_i'],J['input_tp'],'gain',round(gain,2))
subprocess.run(['ffmpeg','-y','-v','error','-i','mix_pre.wav','-af',f'volume={gain}dB,aresample=192000,alimiter=limit=0.76:attack=3:release=60:level=false,aresample=48000','-ar','48000','master.wav'])
print(subprocess.run("ffmpeg -hide_banner -i master.wav -af ebur128=peak=true -f null - 2>&1 | grep -E ' I:|Peak:' | tail -2",shell=True,capture_output=True,text=True).stdout)
A_=np.abs(v)>.03;print('voice over music, dB:',round(20*np.log10(np.sqrt(np.mean(v[A_]**2))/np.sqrt(np.mean(bed[:,A_]**2))),1))
