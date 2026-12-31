from pathlib import Path
import sys,json,shutil,subprocess as sp
O=Path(__file__).resolve().parent
prev=O.parent;B=prev.parent
sys.path.insert(0,str(prev))
import safety
from safety import build,check,sha,rows,stamp,np,ff,R,E,V
orig=safety.w;w=orig/'callback';src=safety.movie;movie=O/src.name;master=O/safety.master.name;vtt=movie.with_suffix('.en.vtt')
def prepare():
 w.mkdir(exist_ok=True,parents=True)
 for p,h in [(src,'400a714a1a02355ecab8132bc128ae8f147654d849f9e6caf7a074b4aee0a556'),(safety.vtt,'b45c251aec62904d911e334e61d943c5fd355e50f63569178e8d4f5df4f47b64'),(orig/'audio.raw','64cc844ccacac9ed74436a4452831f380c02deeed03c051d93267a1f3d3db201'),(orig/'clock.bin','6134cdbfb470045676d7fbb486882aae9edd5051ceb6385855c1127234f3a828'),(prev/'safety.h','39c66b51c7f7322628a75065f976e5eb0d01aa71a2e3b870009b76cd896a6dfe')]:
  assert sha(p)==h,p
 lo,hi=4488,4812;delta=hi-lo
 a=np.fromfile(orig/'audio.raw',np.float32).reshape(-1,2)
 c=np.fromfile(orig/'clock.bin',np.int32)
 assert len(a)==len(c)*1600 and len(c)==7255
 for i in (lo,hi):
  assert np.sqrt(np.mean(a[i*1600-960:i*1600+960]**2))<.005
 x=np.vstack((a[:lo*1600],a[hi*1600:]))
 n=lo*1600;fade=np.linspace(0,1,384)[:,None]
 x[n-384:n]*=fade[::-1];x[n:n+384]*=fade
 x.tofile(w/'audio.raw')
 c=np.r_[c[:lo],c[hi:]]
 # Keep the phone until idea three, and hold the last test frame until the whole sentence has ended.
 third=int(np.searchsorted(c,4990));assert third==4494
 c[lo:third]=c[lo-1]
 hold=int(np.searchsorted(c,6353));release=round((212.9-delta/30)*30)
 assert hold<release and c[hold-1]<211.75*30 and c[release]>=216.8*30
 c[hold:release]=c[hold-1];c.tofile(w/'clock.bin')
 safety.O=O;safety.w=w
 code=(prev/'safety.h').read_text().replace('e(214.51,3.4)','e(216.90,2.60)')
 (O/'safety.h').write_text(code)
 safety.compile_scene()
 blocks=['WEBVTT'];removed=[]
 for (s,b,txt),block in zip(rows(safety.vtt),safety.vtt.read_text().strip().split('\n\n')[1:]):
  if s>=lo/30 and b<=hi/30:
   removed.append(txt);continue
  assert b<=lo/30 or s>=hi/30
  if s>=hi/30:block=stamp(s-delta/30)+' --> '+stamp(b-delta/30)+'\n'+block.split('\n',1)[1]
  blocks.append(block)
 assert len(blocks)==62 and len(removed)==3
 vtt.write_text('\n\n'.join(blocks)+'\n')
 m=json.loads((orig/'edit.json').read_text())
 joins=[[i if i<lo else i-delta,0] for i,h in m['joins'] if i<lo or i>=hi]
 m.update(source=sha(src),sourcePath=str(src.relative_to(R)),priorSeconds=m['seconds'],frames=len(c)+99,seconds=(len(c)+99)/30,cues=61,joins=sorted(joins+[[i,0] for i in (lo,third,hold,release)]),edits=[dict(start=lo/30,end=hi/30,output=lo/30,duration=0)],removed=' '.join(removed),hold=[hold/30,release/30],third=third/30)
 (w/'edit.json').write_text(json.dumps(m,indent=2))
 print(m['seconds'],m['hold'],m['third'],m['removed'],flush=True)
if __name__=='__main__':
 for mod in build,check:
  mod.work=lambda i:w;mod.src=lambda i:src;mod.out=lambda i:movie;mod.master=lambda i:master;mod.vtt=lambda i:vtt
 build.edit=build.prepare=lambda i:None
 if 'prepare' in sys.argv:prepare()
 if 'render' in sys.argv:build.render(38)
 if 'verify' in sys.argv:
  safety.w=w;safety.O=O;safety.validate()
