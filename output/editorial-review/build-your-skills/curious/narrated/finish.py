from pathlib import Path
import sys,shutil,json,subprocess as sp
O=Path(__file__).resolve().parent
sys.path.insert(0,str(O.parent))
import make
from make import R,sha,build,ff,rows,stamp,np,src
import check
w=make.w/'narrated'
w.mkdir(exist_ok=True)
shutil.copyfile(make.w/'bar.png',w/'bar.png')
make.w=w
voice=R/'Prompts/be-curious-narration.wav'
assert sha(voice)=='830cdea7ef179fd4bdb9d6a7b7367b6014f1affe533cda88d4867712950761a6'
previous=json.loads((O.parent/'manifest.json').read_text())
assert previous['sha256']==sha(make.movie) and previous['scene']==sha(O.parent/'story.h')
movie=O/'curiosity.mp4';master=O/'curiosity-master-1080p.mp4';vtt=movie.with_suffix('.en.vtt')
for mod in [build,check]:
 mod.work=lambda i:w;mod.out=lambda i:movie;mod.master=lambda i:master;mod.vtt=lambda i:vtt;mod.src=lambda i:src
build.prepare=build.edit=lambda i:None
build.titles[50]='Curiosity'
# Original question holds for two seconds before the opening is revealed.
# Room for the essay reply, each bounce, the next question and Thursday's answer.
gaps=[(39.37,.55),(41.18,.36),(57.09,1.83),(61.6,1.54),(63.8,.56),(102.68,1.1)]
def place(t):return round(24.5+t+sum(d for b,d in gaps if b<=t),4)
close=place(107.71)+.66
# Each cue is aligned to the new voice, with two sound-only cues.
beg=[0,2.58,5.16,6.99,10.4,11.95,14.2,15.63,18.48,20.48,22.55,24.29,27.12,29.54,31.36,34.49,35.98,39.58,41.54,43.99,46.82,48.91,50.63,53.27,None,57.35,59.94,None,62.01,64.18,67.53,69.47,72.05,74.12,77.66,79.46,82.86,84.53,87,89.55,91.36,94.55,97.92,100.97,103.2,105.04]
bounce=[place(56.95)+.42,place(61.34)+.42]
starts=[place(t) if t is not None else bounce[int(i==27)]-.06 for i,t in enumerate(beg)]
cc=[(float(l),float(h),s) for l,h,s in (r.split(' ',2) for r in (O.parent/'cues.txt').read_text().splitlines())]
assert len(starts)==len(cc)
points=[(0.,0.),(24.49,24.49)]+[(a,b) for (a,_,_),b in zip(cc,starts) if a not in (88.35,95.65)]+[(88.46,bounce[0]),(95.76,bounce[1]),(149.19,place(102.45)),(157.88,close),(160.07,close+1.92),(161.3,close+3.14),(164,close+5.72),(167.3,close+9.02)]
points=sorted(points)
x,y=np.array(points).T
assert np.all(np.diff(x)>0) and np.all(np.diff(y)>0)
def at(t):return round(float(np.interp(t,x,y)),3)
times=[at(t) for t in make.times]
n=round(at(164)*30)
def samp(t):return round(t*48000)
def mix():
 a=build.audio(src);b=build.audio(voice)
 assert abs(len(b)/48000-107.71)<.001
 # Remove the short isolated lip click before “You don’t have to chase”.
 b=b.copy()
 b[samp(103.21):samp(103.33)]*=np.interp(np.arange(samp(103.21),samp(103.33))/48000,[103.21,103.24,103.30,103.33],[1,0,0,1])[:,None]
 track=np.zeros((n*1600,2),np.float32);edits=[]
 def put(t,source,l,r,desc,gain=0,fade=.009):
  buf=source[samp(l):samp(r)].copy()*10**(gain/20)
  f=samp(fade);env=np.linspace(0,1,f)[:,None]
  buf[:f]*=env;buf[-f:]*=env[::-1]
  i=samp(t);track[i:i+len(buf)]+=buf;edits.append([t,l,r,desc,gain])
 for t,l,r in previous['edits'][:4]:put(t,a,l,r,'Original',-.8,.01)
 l=0.
 for r,_ in gaps+[(107.71,0)]:
  put(place(l),b,l,r,'Studio',1.35,.002 if l==0 else .01);l=r
 for j,(t,fx) in enumerate(zip(bounce,make.sound())):put(t,fx,0,2,['Empty gym','Full bleachers'][j],-2.6,.0001)
 put(close,a,173.68,179.25,'Closing',-.8)
 assert np.max(abs(track))<.98
 track.tofile(w/'audio.raw')
 return sorted(edits)
def captions():
 old=list(rows(make.sub));cues=old[:7]
 for i,(_,_,s) in enumerate(cc):
  lo=starts[i];hi=(starts+[place(107.71)+.2])[i+1]
  if s.startswith('['):hi=min(hi,lo+1.77)
  if i in (23,26):hi-=.21
  if i==43:hi=place(102.48)+.13
  cues.append((lo,hi,s))
 cues.extend([(close+.25,close+1.74,'Curiosity keeps you growing.'),(close+1.93,close+3.1,'Keep asking questions.'),(close+3.16,close+5.12,'Keep learning as you live.')])
 assert ' '.join(s for l,h,s in cues)==' '.join(s for l,h,s in old)
 def wrap(s):
  if len(s)<=42:return s
  a=s.split()
  return '\n'.join(min([(' '.join(a[:k]),' '.join(a[k:])) for k in range(1,len(a))],key=lambda p:abs(len(p[0])-len(p[1]))+10*(p[0].split()[-1] in ('a','an','the','to','of','at','and','in'))))
 for i,(l,h,s) in enumerate(cues):
  assert h-l>=.95 and (i==0 or l>=cues[i-1][1]) and max(map(len,wrap(s).splitlines()))<=44,(i,l,h,s)
 vtt.write_text('WEBVTT\n\n'+'\n\n'.join(stamp(l)+' --> '+stamp(h)+'\n'+wrap(s) for l,h,s in cues)+'\n')
 return len(cues)
def setup():
 edits=mix();count=captions()
 clock=np.rint(30*np.interp(np.arange(n)/30,y,x)).astype(np.int32)
 assert min(np.diff(clock))>=0 and max(np.diff(clock))<=3
 clock.tofile(w/'clock.bin')
 meta=dict(id=50,source=sha(src),sourcePath=str(src.relative_to(R)),preview=previous['sha256'],scene=previous['scene'],voicePath=str(voice.relative_to(R)),voice=sha(voice),bounces=bounce,declickSource=[[103.21,103.33]],frames=n+99,seconds=(n+99)/30,cues=count,edits=edits,joins=[[round(t*30),0] for t,*_ in edits if t],pending=[],pauses=gaps,timing=points)
 (w/'edit.json').write_text(json.dumps(meta,indent=2))
 print('Frames, captions, impacts, closing',n+99,count,bounce,close,flush=True)
def verify():
 check.check(50)
 m=json.loads((w/'report.json').read_text())
 m['guardFrames']=sorted(set(m['guardFrames']+m['sceneCuts']+[round(at(t/30)*30) for t in previous['guardFrames']]+[round(t*30) for t in bounce+[close]]))
 (w/'report.json').write_text(json.dumps(m,indent=2));check.guard(50)
 m['flags']=[a['frame'] for a in json.loads((w/'guard/transition-guard.json').read_text())['boundaries'] if not a['pass']]
 (O/'manifest.json').write_text(json.dumps(m,indent=2))
if __name__=='__main__':
 setup()
 if 'render' in sys.argv:make.compile_scene();build.render(50)
 if 'verify' in sys.argv:verify()
