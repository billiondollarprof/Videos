# the advert voice for the ending: Kokoro (open, free, Apache 2.0), a deep voice, made a little warmer and closer
import numpy as np,soundfile as sf,subprocess,sys
from kokoro_onnx import Kokoro
V=('am_onyx','am_fenrir','am_michael','bm_george','bm_lewis','bm_daniel')
np.savez('tts/v.npz',**{v:np.fromfile(f'tts/voices/{v}.bin',np.float32).reshape(-1,1,256) for v in V});k=Kokoro('tts/onnx/model.onnx','tts/v.npz')
L=[('stop','Stop procrastinating.'),('join','Join us.'),('hold',"Let's hold each other accountable."),('link','The group link is on my profile.')]
for v in (sys.argv[1:] or V):
    for n,t in L:
        x,s=k.create(t,voice=v,speed=.92,lang='en-gb' if v[0]=='b' else 'en-us');i=np.where(np.abs(x)>.012)[0];x=x[max(0,i[0]-300):i[-1]+1500];sf.write(f'tts/{v}_{n}_raw.wav',x,s)
        subprocess.run(f'ffmpeg -v error -y -i tts/{v}_{n}_raw.wav -af highpass=f=55,equalizer=f=115:t=q:w=0.9:g=4.5,equalizer=f=320:t=q:w=1.2:g=-2,equalizer=f=3600:t=q:w=1:g=2.5,acompressor=threshold=-22dB:ratio=3.5:attack=8:release=140:makeup=3,aresample=48000 -ac 1 tts/{v}_{n}.wav'.split())
