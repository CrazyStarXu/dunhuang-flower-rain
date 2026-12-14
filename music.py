"""Render a 24 second stereo miniature."""
import numpy as np
from scipy import signal
from scipy.io import wavfile
rng=np.random.default_rng(320)
sr=44100
duration=24
n=sr*duration
mix=np.zeros((n,2))
def time(s): return np.arange(round(sr*s))/sr
def noise(t,band):
    a=signal.sosfilt(signal.butter(2,band,fs=sr,btype='bandpass',output='sos'),rng.standard_normal(len(t)))
    return a/a.std()
def play(start,a,pan=0):
    k=round(sr*start)
    end=min(n,k+len(a))
    mix[k:end]+=a[:end-k,None]*np.sqrt([.5-.45*pan,.5+.45*pan])
def hz(pitch): return 440*2**((pitch-69)/12)
def pluck(s,p,g=.32,pan=0,bend=0):
    t=time(3.7)
    f=hz(p)
    phase=2*np.pi*f*(t+.00019*(1-np.exp(-t*52))+bend*np.logaddexp(0,(t-.34)*24)/24)
    a=0
    for i in range(1,14):
        a+=np.sin(i*phase*(1+.0001*i**2)+.23*i)*np.exp(-t*(1.9+.59*i))*np.sin(i*.49)/i**1.02
    a+=noise(t,[950,5200])*.043*np.exp(-94*t)
    play(s,a*g*(1-np.exp(-900*t)),pan)
def bell(s,p,g):
    t=time(6)
    a=sum(w*np.sin(t*hz(p)*r*2*np.pi)*np.exp(-t*d) for w,r,d in [(1,1,.74),(.27,1.004,.64),(.4,2.71,1.21),(.16,4.16,1.66),(.08,6.21,2)])
    play(s,a*g*(1-np.exp(-100*t)),.18)
def flute(s,p,d,g,bend=0):
    t=time(d)
    f=hz(p)
    phase=np.cumsum(2*np.pi*f/sr*(1-.024*np.exp(-t*23)+.004*np.sin(31*t)*np.minimum(1,t*3)+bend*np.exp(-t*7)))
    air=noise(t,[560,2300])
    env=(1-np.exp(-t*12))*(1-np.exp((t-d)*7))*(1+.06*np.sin(t*29)+.06*np.sin(t*9))
    play(s,g*env*(np.sin(phase)+.16*np.sin(phase*2+.3)+.08*np.sin(3*phase)+.042*air+.016*air*np.sin(phase)),-.21)
t=time(duration)
for side in [-.84,.84]:
    play(0,noise(t,[105,410])*.012*(.7+.24*np.sin(t*1.39+side)+.14*np.cos(t*2.02)),side)
for st,p in [(0,38),(4,35),(8,31),(12,33),(16,35),(19.5,38)]:
    u=time(5)
    play(st,.062*(np.sin(2*np.pi*hz(p)*u)+.42*np.sin(2*np.pi*hz(p)*1.998*u))*(1-np.exp(-u*3))*np.exp(-.56*u))
for st,p,g in [(.18,74,.115),(4.1,81,.04),(10,78,.039),(12.23,86,.045),(16.2,69,.071),(19.96,74,.09)]:
    bell(st,p,g)
for st,pitches in [(0.24,[50,57,62]),(2.0,[64,66,69,71,74]),(4.08,[47,54,59,62]),(6.2,[69,66,62]),(8,[43,50,57,59]),(9.52,[62,66,69,74]),(12,[45,52,57]),(13.57,[71,69,66,64]),(16,[47,54,59,62]),(17.9,[57,62,64,66,69,71,74,76,78]),(19.96,[50,57,62,69])]:
    for j,p in enumerate(pitches):
        pluck(st+j*(.11 if st==17.9 else .17 if pitches[0]<51 else .29),p,.36 if p<60 else .23-.008*j,.6*np.sin(j*1.7+st),.057 if p==64 and j==0 else 0)
for s,p,d,b in [(3,69,1.38,-.09),(4.35,71,.56,0),(4.87,74,1.52,-.14),(6.34,71,.71,0),(7,69,1.34,0),(8.68,66,.68,-.1),(9.33,69,1.35,0),(10.64,71,.5,0),(11.1,74,1.48,-.11),(12.55,76,.45,0),(12.95,78,1.32,-.09),(14.2,76,.53,0),(14.71,74,1.62,0),(16.66,71,.95,-.09),(17.57,69,1.5,0),(19.32,66,.57,0),(19.89,62,2.6,-.04)]:
    flute(s,p,d,.087,b)
for ch in [0,1]:
    u=time(3.8)
    ir=noise(u,[180,4900])*np.exp(-u*1.94)*(1-np.exp(-u*29))
    ir[:int(.044*sr)]=0
    wet=signal.fftconvolve(mix[:,ch],ir)[:n]
    mix[:,ch]+=wet*(.5*mix[:,ch].std()/wet.std())
mix*=np.clip(t/.16,0,1)[:,None]*np.clip((duration-t)/1.65,0,1)[:,None]**1.6
mix=np.tanh(mix*1.75)
wavfile.write('music.wav',sr,(mix/np.abs(mix).max()*28600).astype('int16'))
