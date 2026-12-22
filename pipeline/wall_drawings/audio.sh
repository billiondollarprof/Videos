# voice at 1.1x (pitch kept), a soft whoosh when a drawing comes in, a few small taps, then -14 LUFS
set -e
python3 - <<'P'
import numpy as np,scipy.io.wavfile as wf,subprocess,json,scenes as S
SR=48000;D=json.load(open('edl.json'))['dur']/1.1+1.1
subprocess.run('ffmpeg -v error -y -i voice_cut.wav -af atempo=1.1 -ac 1 -c:a pcm_f32le voice11.wav',shell=True,check=True)
v=wf.read('voice11.wav')[1];print('voice',len(v)/SR,'want',D-1.1)
o=np.zeros(int(D*SR),np.float32);v=v[:len(o)];o[:len(v)]=v;fx=np.zeros_like(o)
def load(n):return np.frombuffer(subprocess.run(f'ffmpeg -v error -i ../../../sfx/{n}.wav -ac 1 -ar 48000 -f f32le -',shell=True,capture_output=True).stdout,np.float32)
vr=np.sqrt(np.mean(v**2));A={n:load(n) for n in('whoosh-air-short','swipe-soft','tap-soft','pop-soft','tick-warm','hit-soft','snap-short')}
def put(n,t,db):
    a=A[n];a=a/np.abs(a).max()*np.abs(v).max()*10**(db/20);i=int(t*SR)
    if 0<=i<len(fx):e=min(len(a),len(fx)-i);fx[i:i+e]+=a[:e]
last=-9
for i,s in enumerate(S.SC):
    if s['a']-last>5:put(('whoosh-air-short','swipe-soft')[i%2],max(s['a']-.05,0),-17);last=s['a']
c=S.c
for f in S.FILM:put('whoosh-air-short',f['a']-.1,-14)
put('tap-soft',c(4,'button'),-13);put('pop-soft',c(5,'send'),-15)
for k in(0,.35,.6,.8):put('tick-warm',c(7,'update')+k,-19)
put('hit-soft',c(21,'one'),-13);put('hit-soft',c(24,'break'),-13);put('tick-warm',c(42,'engineer'),-16);put('hit-soft',c(45,'not')+.2,-14)
m=o+fx;m/=np.abs(m).max()*1.02;wf.write('mix.wav',SR,m)
P
C="acompressor=threshold=-20dB:ratio=2.2:attack=8:release=140:makeup=1"
L=$(ffmpeg -hide_banner -i mix.wav -af "$C,ebur128=peak=true" -f null - 2>&1 | grep "I:" | tail -1 | awk '{print $2}')
G=$(python3 -c "print(-14.0-($L))")
for i in 1 2 3 4 5; do
ffmpeg -v error -y -i mix.wav -af "$C,volume=${G}dB,aresample=192000,alimiter=limit=0.78:attack=3:release=90:level=disabled,aresample=48000" -ac 2 -c:a pcm_f32le master.wav
R=$(ffmpeg -hide_banner -i master.wav -af ebur128=peak=true -f null - 2>&1 | grep "I:" | tail -1 | awk '{print $2}'); G=$(python3 -c "print($G+(-14.0-($R)))"); done
ffmpeg -hide_banner -i master.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:|LRA:" | tail -3
