"""Original cue sheet and instrumental score. Mix at 48kHz."""
import numpy as np
import soundfile as sf
import subprocess as sp, imageio_ffmpeg as ff
from math import pi
v,sr=sf.read('work/voice.wav',dtype='float32')
N=len(v);assert sr==48000
music=np.zeros((N,2),'float32'); fx=np.zeros_like(music)
rng=np.random.default_rng(831)
def add(t,x,pan=0,track=None):
 i=int(t*sr); n=min(N-i,len(x))
 if n<=0:return
 y=music if track is None else track
 y[i:i+n,0]+=x[:n]*(1-pan)**.5;y[i:i+n,1]+=x[:n]*(1+pan)**.5
def time(d):return np.arange(round(sr*d))/sr
def freq(p):return 440*2**((p-69)/12)
def env(t,d,a=.007,r=.04):return np.minimum(1,t/a)*np.clip((d-t)/r,0,1)
def note(at,p,d,amp,pan=0,kind='rhodes',tr=None):
 t=time(d);f=freq(p);a=2*pi*t*f
 if kind=='rhodes':
  x=np.sin(a+.95*np.sin(a*2.008)*np.exp(-t*9))+.24*np.sin(a*2.001)*np.exp(-t*5)+.072*np.cos(a*3.99)*np.exp(-t*12)
  x*=np.exp(-t*2.5)*env(t,d,.005,.13)
 elif kind=='bass':
  x=(np.sin(a)+.45*np.sin(2*a)*np.exp(-t*3)+.16*np.sin(3*a)*np.exp(-t*7))*env(t,d,.009,.09)*np.exp(-t*2.8)
 else:
  x=(np.sin(a)+.31*np.sin(a*2.01)*np.exp(-t*6)+.13*np.sin(a*3.98)*np.exp(-t*13))*np.exp(-5*t/d)*env(t,d,.003,.1)
 add(at,x*amp,pan,tr)
def noise(t,n=7):
 r=rng.normal(0,1,len(t)+n-1);return np.convolve(r,np.ones(n)/n**.5,'valid')
def rhythm(at,what,strength):
 if what=='kick':
  t=time(.28);x=np.sin(2*pi*(57*t-2.1*np.exp(-t*38)))*np.exp(-t*20)*env(t,.28,.003)
 elif what=='snap':
  t=time(.18);x=(noise(t,10)*.6+np.sin(t*2*pi*715)*.48)*np.exp(-t*40)*env(t,.18,.001)
 else:
  t=time(.10);x=np.diff(noise(t,1),prepend=0)*np.exp(-t*62)*env(t,.10,.003)
 add(at,x*strength,.16 if what=='hat' else -.1)
# Piano voicings in F, 2-bar phrases with space at the edits
chords=[(41,[57,60,64,67]),(38,[53,57,60,64]),(43,[53,58,62,69]),(36,[52,58,62,69]),(41,[55,57,60,64]),(45,[55,60,64,71]),(46,[57,62,65,72]),(36,[53,58,62,67])]
def bed(start,stop,bars,order,energy=1):
 step=(stop-start)/bars/4
 for k in range(bars):
  t0=start+step*4*k
  root,ch=chords[order[k%len(order)]]
  def tick(b):return t0+step*b
  skip=k%8==7
  for j,b in enumerate(([.0,1.61,3.09] if k%2==0 else [0.01,2.08,3.58])[:1 if skip else 3]):
   for l,p in enumerate(ch):
    note(tick(b)+.009*l,p,[1.08,.45,.34][j],energy*[.012,.008,.006][j],(l-1.5)*.22)
  for j,b in enumerate([0,1.63,2.56][:1 if skip else 3]):
   note(tick(b),[root,root+7,root+12][j],[.66,.31,.40][j],energy*[.031,.018,.021][j],0,'bass')
  if skip:continue
  if k%4!=2:
   for b in [0,2.6]:rhythm(tick(b),'kick',energy*.022)
  for b in [1,3]:rhythm(tick(b),'snap',energy*.0125)
  for b in [.59,1.59,2.59,3.59]:rhythm(tick(b),'hat',energy*.0038)
bed(6,40.4,15,[0,1,2,3,4,5,6,7],.84)
bed(40.4,51.24,5,[4,1,2,7,3],.65)
bed(51.24,76.6,11,[1,2,3,4,5,6,2,3],.74)
bed(76.83,103.45,12,[0,1,6,3],.80)
bed(103.67,128.85,11,[1,5,6,7,0,1,2,3],.61)
bed(129,141.58,6,[6,3,5,1,2,3],.74)
def click(at,amp=.038):
 t=time(.09);x=(.55*noise(t,13)+.45*np.sin(2*pi*612*t))*env(t,.09,.001)*np.exp(-t*72)
 add(at,x*amp,-.15,fx)
# Electric piano countdown, followed by the answer over the first chord.
for i,p in enumerate([57,60,64]):
 note(2.37+.56*i,p,.50,.049,-.1+i*.1,'rhodes',fx)
for t in [6.01,11.61,13.04,15.74,35.32,38.46,44.83,46.34,50.32,72.06,80,83.01,86.6,96.34,103.87]:
 click(t,.034)
for i in range(4):click(20.84+i*.32,.024)
for t in [27.36,27.88,28.39,29.04,29.73,59.16,61.74,63.01,64.44]:click(t,.035)
for t in [73.72,74.93,75.4,75.75,76.,76.18,100.58,101.26,101.97,111.74,120.77,125.11]:click(t,.044)
for i in range(11):click(93.39+.080*i,.022)
for i,t in enumerate([108.26,119.16,123.83]):
 note(t,[60,65,67][i],.46,.027,0,'rhodes',fx)
 click(129.19+i*.55,.03)
note(141.58,41,1.8,.048,0,'bass')
for p in [57,60,64,67]:note(141.66,p,1.8,.031)
track=v[:,None]+music*1.23+fx
track[:1200]*=np.linspace(0,1,1200)[:,None]; track[-18000:]*=np.linspace(1,0,18000)[:,None]
for name,x in [('voice',v),('score',music),('cues',fx),('mix',track)]:print(name,20*np.log10(np.mean(x*x)**.5),np.max(abs(x)))
sf.write('work/mix.wav',track,sr,subtype='PCM_24')
