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
voice=R/'Prompts/creative-thinking-narration.wav'
assert sha(voice)=='bfe48764f6d6cadd98514c16c47c63171fb78dd536f018829bbe9d7f6822a068'
previous=json.loads((O.parent/'manifest.json').read_text())
assert previous['sha256']==sha(make.movie) and previous['scene']==sha(O.parent/'story.h')
movie=O/'creative-thinking.mp4';master=O/'creative-thinking-master-1080p.mp4';vtt=movie.with_suffix('.en.vtt')
for mod in [build,check]:
 mod.work=lambda i:w;mod.out=lambda i:movie;mod.master=lambda i:master;mod.vtt=lambda i:vtt;mod.src=lambda i:src
build.prepare=build.edit=lambda i:None
build.titles[49]='Creative Thinking'
# Time in the provisional drawing clock, time on the narrated cut.
points=[
 (0,0),(66.8,66.8),(67,67),(71.57,70.3),(76.90,74.79),(82.5,78.98),
 (83.89,80.01),(85.8,81.67),(87.4,83.03),(90.06,85.02),(94,88.08),
 (97.32,90.94),(100.55,93.85),(102.45,94.96),(104.55,96.71),(106.24,98.03),
 (108.55,100.11),(110.17,101.24),(113.5,103.48),(115.78,106.51),(119,108.97),
 (122.42,111.57),(125.47,114.68),(127.38,115.99),(129.06,117.58),(133.53,121.10),
 (136.72,124.02),(139.49,125.3),(141.81,127.48),(144.2,129.64),
 (147.77,132.26),(148.90,133.65),(152.05,136.30),(153.85,137.75),(155.1,138.86),
 (157,140.58),(160.58,144.05),(162.18,145.71),(165,148.5),(168.3,151.8)]
x,y=np.array(points).T
def at(t):return round(float(np.interp(t,x,y)),3)
times=[at(t) for t in make.times]
n=round(at(165)*30)
# Cuts fall in the measured gaps of the single take. The delivery is unaltered.
gaps=[(15.02,1.),(27.12,1.45),(57.32,.55),(62.33,1.1),(66.22,.4)]
def place(t):return round(67+t+sum(d for end,d in gaps if end<=t),4)
def samp(t):return round(t*48000)
def mix():
 a=build.audio(src)
 b=build.audio(voice)
 assert len(b)==samp(68.47)
 track=np.zeros((n*1600,2),np.float32);edits=[]
 def put(t,source,l,r,desc,gain=0,fade=.009):
  buf=source[samp(l):samp(r)].copy()*10**(gain/20)
  f=samp(fade);env=np.linspace(0,1,f)[:,None]
  buf[:f]*=env;buf[-f:]*=env[::-1]
  i=samp(t);assert not np.any(track[i:i+len(buf)]),t
  track[i:i+len(buf)]=buf;edits.append([t,l,r,desc,gain])
 for t,l,r in previous['edits'][:3]:put(t,a,l,r,'Original',fade=.010)
 for l,r in [(0,15.02),(15.02,27.12),(27.12,57.32),(57.32,62.22)]:
  put(place(l),b,l,r,'Studio',3.65,.002 if l==0 else .007)
 put(132.3,a,162.88,163.85,'Three knocks',-1.3)
 # Narrow the bandwidth only on the PA segment and retain the natural consonants.
 fx='highpass=f=355,lowpass=f=3650,equalizer=f=1750:t=q:w=1.2:g=3,acompressor=threshold=0.067:ratio=3:attack=1:release=65:makeup=2.5,alimiter=limit=0.70:attack=3:release=55:level=false:latency=1'
 pa=np.frombuffer(sp.check_output([ff,'-v','error','-i',voice,'-af','aformat=sample_rates=48000:channel_layouts=stereo,'+fx,'-f','f32le','-']),np.float32).reshape(-1,2)
 for l,r in [(62.33,66.22),(66.22,68.47)]: put(place(l),pa,l,r,'Radio',1.55)
 put(144.02,a,177.57,181.39,'Closing',fade=.010)
 print('Peak',np.max(abs(track)),flush=True)
 assert abs(track).max()<.97
 track.tofile(w/'audio.raw')
 return edits,fx
def captions():
 old=list(rows(make.sub));cues=[(l,h,s) for l,h,s in old if h<=66.6]
 part=[' '.join(r.split(' ',2)[2].split('|')) for r in (O.parent/'cues.txt').read_text().splitlines()]
 # Combine fragments around natural speech boundaries and keep the question on screen for think time.
 def cue(l,h,t):cues.append((l,h,t))
 cue(66.95,68.56,part[0]);cue(68.56,70.05,part[1])
 cue(70.34,72.88,part[2]);cue(72.88,74.18,part[3])
 cue(74.78,76.88,part[4]);cue(76.88,78.59,part[5])
 cue(78.96,80.02,part[6]);cue(80.02,82.15,part[7])
 cue(83.0,84.95,part[8]);cue(85.02,87.62,part[9])
 cue(88.08,90.53,part[10]);cue(90.96,93.58,part[11])
 cue(93.89,96.47,part[12]);cue(96.7,98.03,part[13]);cue(98.03,99.96,part[14])
 cue(100.06,101.22,part[15]);cue(101.22,103.1,part[16])
 cue(103.53,106.1,part[17]);cue(106.46,108.9,part[18]);cue(108.95,110.86,part[19])
 cue(111.58,114.44,part[20]);cue(114.68,117.57,part[21]);cue(117.57,120.41,part[22])
 cue(121.12,123.84,part[23]);cue(124.03,125.49,part[24]);cue(125.49,126.85,part[25])
 cue(127.47,129.4,part[26]);cue(129.64,132.11,part[27]);cue(132.3,133.27,part[28])
 cue(133.65,135.86,part[29]);cue(136.28,137.66,part[30]);cue(137.73,140.22,part[31])
 cue(144.20,145.74,'AI widens the options.');cue(145.74,147.93,'You still pick the better angle.')
 assert ' '.join(s for l,h,s in cues)==' '.join(s for l,h,s in old)
 def wrap(s):
  if s==part[29]:return '[School radio] Who’s knocking\nin an empty theater?'
  if len(s)<=42:return s
  a=s.split()
  return '\n'.join(min([(' '.join(a[:k]),' '.join(a[k:])) for k in range(1,len(a))],key=lambda p:abs(len(p[0])-len(p[1]))+10*(p[0].split()[-1] in ('a','an','the','to','of','at','and','in'))))
 assert all(h-l>=.95 and (i==0 or l>=cues[i-1][1]) and max(map(len,wrap(s).splitlines()))<=44 for i,(l,h,s) in enumerate(cues))
 vtt.write_text('WEBVTT\n\n'+'\n\n'.join(stamp(l)+' --> '+stamp(h)+'\n'+wrap(s) for l,h,s in cues)+'\n')
 return len(cues)
def setup():
 edits,fx=mix();count=captions()
 clock=np.rint(30*np.interp(np.arange(n)/30,y,x)).astype(np.int32)
 assert min(np.diff(clock))>=0 and max(np.diff(clock))<=3
 clock.tofile(w/'clock.bin')
 meta=dict(id=49,source=sha(src),sourcePath=str(src.relative_to(R)),preview=previous['sha256'],scene=previous['scene'],voicePath=str(voice.relative_to(R)),voice=sha(voice),fx=fx,frames=n+99,seconds=(n+99)/30,cues=count,edits=edits,joins=[[round(t*30),0] for t,*_ in edits if t],pending=[],pauses=gaps,timing=points)
 (w/'edit.json').write_text(json.dumps(meta,indent=2))
 print('Frames, captions',n+99,count,flush=True)
def verify():
 check.check(49)
 m=json.loads((w/'report.json').read_text())
 m['guardFrames']=sorted(set(m['guardFrames']+m['sceneCuts']+[round(at(t/30)*30) for t in previous['guardFrames']]+[round(t*30) for t in [82.02,95.12,126.77,132.33,137.32]]))
 (w/'report.json').write_text(json.dumps(m,indent=2));check.guard(49)
 m['flags']=[a['frame'] for a in json.loads((w/'guard/transition-guard.json').read_text())['boundaries'] if not a['pass']]
 (O/'manifest.json').write_text(json.dumps(m,indent=2))
if __name__=='__main__':
 setup()
 if 'render' in sys.argv:make.compile_scene();build.render(49)
 if 'verify' in sys.argv:verify()
