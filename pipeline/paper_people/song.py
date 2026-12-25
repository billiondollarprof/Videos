# the two halves of the song joined on the bar line, TikTok's jingle left out. Beat 0 = time 0, a beat = .4918 s.
import numpy as np,soundfile as sf
P=.4918;a,s=sf.read('a1.wav');b,_=sf.read('a2.wav');OA,OB=.16-.012,.196-.012
n=lambda t:int(round(t*s));J=31*P;pre=.17;f=n(.09)
L=np.zeros((n(71*P+2.4),2));A=a[n(OA):n(OA+J)].copy();r=np.sin(np.linspace(0,np.pi/2,f))[:,None]
A[-f:]*=np.cos(np.linspace(0,np.pi/2,f))[:,None];L[:len(A)]+=A
B=b[n(OB-pre):n(OB+40*P)-n(.06)].copy();B[:f]*=r;B[-n(.05):]*=np.linspace(1,0,n(.05))[:,None]
i=n(J-pre);L[i:i+len(B)]+=B
# last hit: the song's own first beat, left to ring out
h=a[n(OA):n(OA+.40)].copy();h[-n(.15):]*=np.linspace(1,0,n(.15))[:,None];rng=np.random.default_rng(3);m=n(1.7);ir=rng.normal(size=(m,2))*np.exp(-np.arange(m)/s*3.6)[:,None]
from scipy.signal import fftconvolve,butter,sosfilt
ir=sosfilt(butter(2,[180,4200],'band',output='sos',fs=s),ir,axis=0);w=np.stack([fftconvolve(h[:,c],ir[:,c]) for c in(0,1)],1);w*=.35*np.abs(h).max()/np.abs(w).max()
k=n(71*P);L[k:k+len(h)]+=h;e=min(len(w),len(L)-k);L[k:k+e]+=w[:e];D=71*P+1.7;L=L[:n(D)];g=n(.3);L[-g:]*=np.linspace(1,0,g)[:,None]
sf.write('song.wav',L*.8,s);print('length',D,len(L)/s)
