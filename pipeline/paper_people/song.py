# VERSION 3 sound: both songs whole, one after the other, our own soft sound effects, and the advert voice at the end.
import numpy as np,soundfile as sf,subprocess
from scipy.signal import fftconvolve,butter,sosfilt,resample_poly
P=.4918;a,s=sf.read('a1.wav');b,_=sf.read('a2.wav');OA,OB=.16-.012,.196-.012;n=lambda t:int(round(t*s));END=99;D=END*P+1.6
L=np.zeros((n(D+1.5),2))
def put(src,o,b0,b1,at,pre=.012,post=.0):   # beats b0..b1 of a half, starting at beat 'at'; short crossfade
    f=n(.012);x=src[n(o+b0*P-pre):n(o+b1*P-post)+0].copy();r=np.linspace(0,1,f)[:,None];x[:f]*=np.sqrt(r);x[-f:]*=np.sqrt(1-r);i=n(at*P-pre);j=max(0,-i);L[i+j:i+len(x)]+=x[j:]
# BOTH SONGS PLAY WHOLE (Anthony, 2026-12-25). Only song 1's opening beat, before anybody sings, is repeated to fill the time.
put(a,OA,0,23,0,0);put(a,OA,7,23,23);put(a,OA,15,31,39)    # song 1: its singer comes in at beat 48, with JUST MOVE
x=a[n(OA+31*P):n(OA+33*P)].copy();x*=np.cos(np.linspace(0,np.pi/2,len(x)))[:,None];i=n(55*P);L[i:i+len(x)]+=x   # song 1's last second fades out under song 2
put(b,OB,0,40,55,.17,.0)                                    # song 2: from its first word to its last, never cut
x=a[n(OA+2*P):n(OA+7*P)].copy();f=n(P);x[:f]*=np.sin(np.linspace(0,np.pi/2,f))[:,None];i=n(94*P);L[i:i+len(x)]+=x  # the same beat carries on under the voice to the end
h=a[n(OA):n(OA+.40)].copy();h[-n(.15):]*=np.linspace(1,0,n(.15))[:,None];g=np.random.default_rng(3);m=n(1.7);ir=g.normal(size=(m,2))*np.exp(-np.arange(m)/s*3.6)[:,None];ir=sosfilt(butter(2,[180,4200],'band',output='sos',fs=s),ir,axis=0);w=np.stack([fftconvolve(h[:,c],ir[:,c]) for c in(0,1)],1);w*=.35*np.abs(h).max()/np.abs(w).max()
k=n(END*P);L[k:k+len(h)]+=h;e=min(len(w),len(L)-k);L[k:k+e]+=w[:e];L=L[:n(D)]
L*=10**(-15.2/20)/np.sqrt((L[:n(90*P)]**2).mean())*1.0
# 1. the voice, and the music steps back under it
V=np.zeros(len(L));du=np.zeros(len(L))
for f,at in(('final',84.0),):
    x,_=sf.read(f'tts/{f}.wav');x=x/np.sqrt((x[np.abs(x)>.02]**2).mean())*10**(-14.5/20);i=n(at*P);V[i:i+len(x)]+=x;du[max(0,i-n(.12)):i+len(x)+n(.12)]=1
du=fftconvolve(du,np.hanning(n(.25))/np.hanning(n(.25)).sum(),'same').clip(0,1);nm=np.zeros(len(L));nm[n(84.0*P+2.21-.05):n(84.0*P+3.0)]=1;nm=fftconvolve(nm,np.hanning(n(.2))/np.hanning(n(.2)).sum(),'same').clip(0,1)   # the group name: the music steps back further
L*=(10**(-(7*du+7*nm)/20))[:,None]
# 2. sound effects, each one on something you see
def fx(name,at,db,end=False):
    x,r=sf.read(f'../../../sfx/{name}.wav',always_2d=True);x=resample_poly(x,s,r) if r!=s else x;x=x if x.shape[1]==2 else np.repeat(x,2,1);x=x/np.abs(x).max()*10**(db/20);i=n(at*P)-(len(x) if end else 0);j=max(0,-i);x=x[j:j+len(L)-max(i,0)];L[max(i,0):max(i,0)+len(x)]+=x
for q in((  'whoosh-air',0,-8),('hit-soft',0,-9),('pop-soft',1,-15),('pop-low',3,-9),('tick-warm',3,-14),
  ('paper-flick',7,-9),('paper-flick',9,-9),('paper-flick',11,-9),('swipe-soft',15.4,-13),('pop-soft',17,-13),
  ('zoom-in',20.6,-13),('hit-soft',21,-8),('hit-soft',22,-7),('whoosh-air',26.3,-8),('hit-soft',27,-6),('pop-low',28.2,-9),('snap-short',31,-8),
  ('pop-soft',35,-13),('swipe-soft',36.7,-14),('pop-soft',41,-13),('tap-soft',44,-12),
  ('hit-soft',47,-5),('hit-soft',48,-6),('whoosh-air-short',50.8,-10),('pop-low',56,-13),('swipe-soft',59.6,-14),
  ('whoosh-air-short',66,-11),('whoosh-air-short',67.5,-11),('whoosh-air-short',69,-11),('hit-soft',72,-8),('hit-soft',73,-8),
  ('pop-low',76,-10),('pop-low',78,-10),('pop-low',80,-10),('pop-low',82,-10),('hit-soft',84,-9)):fx(*q)
for at in(15,21,25,35,47,63,71,87):fx('whoosh-air',at-.6,-10)
fx('riser',47,-10,True)
for t in(4,5,6):fx('tick-short',t,-20)
M=L+V[:,None];M[-n(.3):]*=np.linspace(1,0,n(.3))[:,None];sf.write('mix.wav',M*.5,s,subtype='FLOAT');sf.write('voice_only.wav',V*.5,s,subtype='FLOAT')
subprocess.run('ffmpeg -v error -y -i mix.wav -af volume=6dB,alimiter=limit=0.75:attack=3:release=60:level=false -ar 48000 -c:a pcm_s16le song_m.wav',shell=True);print('length',D)
