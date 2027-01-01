from pathlib import Path
import sys,re,shutil
O=Path(__file__).resolve().parent;D=O.parent/'decision'
sys.path.insert(0,str(D))
import narrated as prev,build,check
from narrated import R,ff,sha,np,sp,json,rows,stamp,slug
w=prev.w.parent/'opening';w.mkdir(parents=True,exist_ok=True)
record=R/'Prompts/wheres-the-line-3.wav'
src=prev.movie;movie=O/src.name;master=O/prev.master.name;vtt=O/prev.vtt.name
base=json.loads((D/'manifest.json').read_text())
assert sha(src)==base['sha256']=='50bbeb7fcddf5b9e965a3f622973f85439b45c889ec405fff501c1aea84a90f3'
assert sha(prev.vtt)==base['captions']
assert sha(record)=='d3ab0bfe9d46d5838feef03bc00a1060850097d16251fcfc2f9a948a79fe4ccd'
for mod in build,check:
 mod.work=lambda i:w;mod.src=lambda i:src;mod.out=lambda i:movie;mod.master=lambda i:master;mod.vtt=lambda i:vtt
join=1465;end=1354;shift=join-end
filters='aformat=channel_layouts=stereo,highpass=f=65,volume=5.6dB,alimiter=limit=0.83:attack=5:release=70:level=0:latency=1'
def prepare():
 for file,expected in [('clock.bin','d8567dfaa1c47a404bd81c1294305643c5ed69b3d83ae7494f1450c5cff9b6c3'),('audio.raw','e4adeb2fb494148193f3c03abe3db160d1a9ac48bdceecf2d17c9db926b4deae')]:
  assert sha(prev.w/file)==expected
 for file in ('draw','bar.png'):shutil.copy2(prev.w/file,w/file)
 oldclock=np.fromfile(prev.w/'clock.bin',np.int32)
 oldaudio=np.fromfile(prev.w/'audio.raw',np.float32).reshape(-1,2)
 take=np.frombuffer(sp.check_output([ff,'-v','error','-i',record,'-af',filters,'-ar','48000','-ac','2','-f','f32le','-']),np.float32).reshape(-1,2).copy()
 assert len(take)==round(48.42*48000)
 take[:64]*=np.linspace(0,1,64)[:,None];take[-240:]*=np.linspace(1,0,240)[:,None]
 first=np.zeros((join*1600,2),np.float32)
 first[9600:9600+len(take)]=take
 np.vstack([first,oldaudio[end*1600:]]).tofile(w/'audio.raw')
 # Animate to the take, keeping hard scene changes at the edges of the case transition.
 anchors=[[(0,0),(4.52,3.33),(7.96,7.0334),(11.36,10.27),(13.8,13.67),(15.35,15.35),(16.38,16.17),(21.23,21.03)],
 [(21.24,400),(24.25,403.56)],
 [(24.26,29.90),(27.18,31.45),(28.68,33),(29.98,34.38),(30.45,35.04),(35.91,40.67),(39.63,43.90),(44.01,47.74),(46.19,49.3),(48.83,52.26)]]
 c=np.zeros(join,np.int32)
 for seq in anchors:
  k=round(seq[0][0]*30);u=min(join,round(seq[-1][0]*30)+1)
  c[k:u]=np.rint(30*np.interp(np.arange(k,u)/30,*zip(*seq))).astype(np.int32)
 assert np.all(c[2:]>0) and c[-1]<oldclock[end]
 np.concatenate([c,oldclock[end:]]).tofile(w/'clock.bin')
 cues=[(.16,2.51,'AI can do remarkable things.'),(2.84,4.56,'But as creators,'),(4.60,7.88,'we the people are responsible\nfor how we use it.'),(8.16,11.16,'That means deciding what we ask AI to do,'),(11.24,13.38,'and thinking about who could be affected.'),(13.86,16.15,'There’s a word for this. Ethics.'),(16.36,18.54,'It means thinking through\nwhat you should do'),(18.55,20.93,'and how your decisions\naffect other people.'),(21.55,23.70,'Let’s see how this plays\nout in the real world.'),(24.52,26.88,'DraftKings is an online platform\nwhere customers'),(26.89,30.03,'play casino games and make sports bets.'),(30.23,32.55,'The company earns money\nwhen customers lose.'),(32.77,35.43,'Traditional casinos\noperate the exact same way.'),(36.03,39.26,'However, some people struggle\nto control their gambling.'),(39.49,43.86,'The challenge is that gambling addiction\nis a recognized mental health condition,'),(44.09,48.62,'one that can seriously impact a person’s\nfinances, health, and relationships.')]
 def norm(s):return re.sub('[^a-z]','',s.lower())
 assert norm(' '.join(t for l,h,t in cues))==norm((D/'OPENING.txt').read_text())
 assert max(len(line)for l,h,t in cues for line in t.splitlines())<=42
 tail=prev.vtt.read_text().strip().split('\n\n')[1:];prior=list(rows(prev.vtt));assert prior[14][2].startswith('When customers')
 for k,(l,h,t) in enumerate(prior[14:],14):
  cues.append((l+shift/30,h+shift/30,tail[k].split('\n',1)[1]))
 assert all(l<h and (k==0 or l>=cues[k-1][1]-.00001) for k,(l,h,t) in enumerate(cues))
 vtt.write_text('WEBVTT\n\n'+'\n\n'.join(stamp(l)+' --> '+stamp(h)+'\n'+t for l,h,t in cues)+'\n')
 n=base['frames']+shift
 m=dict(id=47,source=sha(src),sourcePath=str(src.relative_to(R)),frames=n,seconds=n/30,joins=[[join,0]]+[[f+shift,h]for f,h in base['joins'] if f>end],cues=len(cues),pickup=dict(path=str(record.relative_to(R)),sha256=sha(record),filters=filters,lead=.2,seconds=48.42,anchors=anchors),edits=[dict(scene='Opening',frame=0,frames=join),dict(scene='Betting history onward',frame=join,frames=len(oldclock)-end,source=end)])
 (w/'edit.json').write_text(json.dumps(m,indent=2))
 print(n,m['seconds'],m['cues'],flush=True)
def verify():
 check.check(47)
 m=json.loads((w/'report.json').read_text())
 assert np.array_equal(np.fromfile(w/'clock.bin',np.int32)[join:],np.fromfile(prev.w/'clock.bin',np.int32)[end:])
 assert np.array_equal(np.fromfile(w/'audio.raw',np.float32)[join*3200:],np.fromfile(prev.w/'audio.raw',np.float32)[end*3200:])
 m['guardFrames']=sorted(set(m['guardFrames']+m['sceneCuts']))
 m['questionPause']=base['questionPause']
 (w/'report.json').write_text(json.dumps(m,indent=2));check.guard(47)
 m['flags']=[k['frame'] for k in json.loads((w/'guard/transition-guard.json').read_text())['boundaries'] if not k['pass']]
 (O/'manifest.json').write_text(json.dumps(m,indent=2))
if __name__=='__main__':
 if 'prepare' in sys.argv:prepare()
 if 'render' in sys.argv:build.render(47)
 if 'verify' in sys.argv:verify()
