"""Assemble the approved bicycle, the new AI Studio read and the three original questions."""
from skills import O,w,b,original as src,timeline,ff,np,sha,sp,sys,json
from balance import B,R,rows,stamp,build,check
from pathlib import Path
prior=src.parent
base=prior/'manifest.json'
donor=R/'Prompts/Build-Skills-Opener-Narration.wav'
movie=O/src.name
master=O/'build-your-skills-opener-master-1080p.mp4'
vtt=movie.with_suffix('.en.vtt')
slug=movie.stem
old=w.parent/'balance'
def prepare():
 m=json.loads(base.read_text())
 assert sha(src)==m['sha256']=='efae1bd611af69c9d8c58e79fe9740dd99fd92e3ef60c20c15f4c78480867aaa'
 assert sha(src.with_suffix('.en.vtt'))==m['captions']
 assert sha(donor)=='14bdb27ca64f4514c5361b44fbfc0894f7481f6ca632ffb6019f106d0ed7c570'
 sound=np.fromfile(old/'audio.raw',np.float32).reshape(-1,2)
 assert len(sound)==2078*1600 and np.corrcoef(sound[::15,0],build.audio(src)[:len(sound):15,0])[0,1]>.99
 # Source starts with “AI” immediately. Fade only the first millisecond.
 chain='atrim=end=20.4,highpass=f=65,aformat=channel_layouts=stereo,volume=4.65dB,alimiter=limit=0.87:attack=5:release=70:level=0:latency=1'
 take=np.frombuffer(sp.check_output([ff,'-v','error','-i',donor,'-af',chain,'-ar','48000','-ac','2','-f','f32le','-']),np.float32).reshape(-1,2).copy()
 take[:48]*=np.linspace(0,1,48)[:,None];take[-480:]*=np.linspace(1,0,480)[:,None]
 anchors=[0,2.91,5.39,7.36,9.34,11.21,13.37,15.91,18.25,20.4]
 start,mid,end=timeline(anchors)
 assert len(take)==len(mid)*1600
 first=len(start);last=first+len(mid);diff=last-1491
 a=sound[:first*1600].copy();a[-480:]*=np.linspace(1,0,480)[:,None]
 mix=np.vstack((a,take,sound[1491*1600:]))
 clock=np.concatenate((start,mid,end))
 assert len(mix)==1600*len(clock) and abs(mix).max()<1 and np.diff(clock).min()>=0
 t=first/30
 pickup=[
 (0,1.83,'AI is going to keep getting better'),
 (1.83,2.9,'at what it does.'),
 (2.96,4.83,'So what should you get better at?'),
 (5.45,6.93,'Thinking critically.'),
 (7.41,8.89,'Working with other people.'),
 (9.39,10.95,'Making good decisions.'),
 (11.26,13.04,'Finding creative solutions.'),
 (13.42,15.32,'And staying curious.'),
 (15.95,18.27,'These are skills that will matter\nthroughout your life,'),
 (18.30,19.98,'no matter how much AI changes.')]
 assert ' '.join(' '.join(z.split()) for x,y,z in pickup)==' '.join((O/'PICKUP.txt').read_text().split())
 pre=[];post=[]
 for entry in src.with_suffix('.en.vtt').read_text().strip().split('\n\n')[1:]:
  z=list(entry.splitlines());fmt=lambda v:sum(float(q)*k for q,k in zip(v.split(':'),[3600,60,1]))
  x,y=map(fmt,z[0].split(' --> '));text='\n'.join(z[1:])
  if y<=t:pre.append((x,y,text))
  if x>=49.7:post.append((x+diff/30,y+diff/30,text))
 assert len(pre)==8 and len(post)==6
 cues=pre+[(x+t,y+t,z) for x,y,z in pickup]+post
 assert all(y>x and (not j or cues[j-1][1]<=x) for j,(x,y,z) in enumerate(cues))
 vtt.write_text('WEBVTT\n\n'+'\n\n'.join(stamp(x)+' --> '+stamp(y)+'\n'+z for x,y,z in cues)+'\n')
 mix.tofile(w/'audio.raw');clock.tofile(w/'clock.bin')
 joins=[[first,0],[last,0]]+[[j+diff,0] for j,h in m['joins'] if j>1491]
 meta=dict(id=44,title=build.titles[44],slug=slug,source=sha(src),sourcePath=str(src.relative_to(R)),pickup=sha(donor),pickupPath=str(donor.relative_to(R)),filters=chain,seconds=(len(clock)+99)/30,frames=len(clock)+99,cues=len(cues),joins=joins,phraseTimes=anchors,edits=[dict(start=0,end=t,position=0,path=str(src.relative_to(R))),dict(start=0,end=20.40,position=t,path=str(donor.relative_to(R))),dict(start=49.70,end=2078/30,position=last/30,path=str(src.relative_to(R)))])
 (w/'edit.json').write_text(json.dumps(meta,indent=2))
 print(meta['seconds'],meta['frames'],meta['cues'],joins,flush=True)
def verify():
 check.check(44)
 m=json.loads((w/'report.json').read_text())
 c=np.fromfile(w/'clock.bin',np.int32)
 times=[1.55,3.9,6.5,8.3,10.2,13.1,15,16.4,19.8,22.74,24.37,26.25,27.86,29.78,31.94,34.84,62.9,63.3,68.2,72.46,76.75,78.37]
 m['guardFrames']=sorted(set(m['guardFrames']+m['sceneCuts']+[int(np.searchsorted(c,round(t*30))) for t in times]))
 (w/'report.json').write_text(json.dumps(m,indent=2))
 check.guard(44)
 m['flags']=[k['frame'] for k in json.loads((w/'guard/transition-guard.json').read_text())['boundaries'] if not k['pass']]
 (O/'manifest.json').write_text(json.dumps(m,indent=2))
if __name__=='__main__':
 for mod in build,check:
  mod.work=lambda i:w;mod.src=lambda i:src;mod.out=lambda i:movie;mod.master=lambda i:master;mod.vtt=lambda i:vtt
 build.edit=build.prepare=lambda i:None
 if 'prepare' in sys.argv:prepare()
 if 'compile' in sys.argv:b.compile_scene()
 if 'render' in sys.argv:build.render(44)
 if 'verify' in sys.argv:verify()
