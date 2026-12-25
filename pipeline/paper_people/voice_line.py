# the voice itself says "Join us in Ahead Ahead" slower; the rest keeps its pace. Louder on the name.
import sys,subprocess,numpy as np,soundfile as sf,librosa;sys.path.insert(0,'../../humility/work');import ctc
from kokoro_onnx import Kokoro
from faster_whisper import WhisperModel
k=Kokoro('tts/onnx/model.onnx','tts/v.npz');w=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=4)
def say(t,sp):
    x,s=k.create(t,voice='am_onyx',speed=sp,lang='en-us');i=np.where(np.abs(x)>.01)[0];return x[max(0,i[0]-240):i[-1]+900],s
def master(x,s,f):
    sf.write('tts/q.wav',x,s);subprocess.run(f'ffmpeg -v error -y -i tts/q.wav -af highpass=f=55,equalizer=f=115:t=q:w=0.9:g=4.5,equalizer=f=320:t=q:w=1.2:g=-2,equalizer=f=3600:t=q:w=1:g=2.5,acompressor=threshold=-22dB:ratio=3.5:attack=8:release=140:makeup=3,loudnorm=I=-15:TP=-1.5,aresample=48000 -ac 1 {f}'.split())
A,s=say('Stop procrastinating!',1.25);C,_=say("and let's hold each other accountable. The group link is on my profile, or somewhere around this video.",1.2)
Z=lambda t:np.zeros(int(t*s),np.float32)
B,_=say('Join us in Ahead Ahead,',.93);master(np.concatenate([A,Z(.12),B,Z(.10),C]),s,'tts/n.wav')
W=ctc.words(ctc.load('tts/n.wav'));h=[x for x in W if 'HEAD' in x[0]];a=[x for x in W if x[0]=='IN'][0][2]+.01;b=h[-1][2]+.10
x,s=sf.read('tts/n.wav');x*=np.interp(np.arange(len(x))/s,[a,a+.04,b,b+.08],[1,10**(4.5/20),10**(4.5/20),1]);x*=min(1,.89/abs(x).max());sf.write('tts/final.wav',x,s);print('name',a,b,'length',len(x)/s);print(W)
