from pathlib import Path
import sys,json,subprocess as sp
O=Path(__file__).resolve().parent;prev=O.parent
sys.path.insert(0,str(prev))
import callback,safety
from callback import B,build,check,sha,rows,stamp,np,ff,R,E,V
orig=callback.w;w=orig/'inspection';src=callback.movie;movie=O/src.name;master=O/callback.master.name;vtt=movie.with_suffix('.en.vtt')
def prepare():
 w.mkdir(parents=True,exist_ok=True)
 for p,h in [(src,'ba221f6ce13bf49b80fe4efbe594e716278ccba935f38edbabf7db49c46dab7e'),(callback.vtt,'ccd7b9ea816fe95438f970c08a38e5d626ac12b233e9ca8d832998dd52298a16'),(orig/'audio.raw','45c0cf63c701b6e7eaf45fcba1e02cd4254cd5289b3910f023a3d96e7013434f'),(orig/'clock.bin','5ba83a4b32415bef2423dec62f369232209bcfeb703d8bedf5b5aec40d23b361'),(prev/'safety.h','bacd027b1991ad6f2b21eb31c4595269127a2e6ba8bc98bd518245b4c5206cfc')]:
  assert sha(p)==h,p
 a=np.fromfile(orig/'audio.raw',np.float32).reshape(-1,2)
 c=np.fromfile(orig/'clock.bin',np.int32)
 assert len(a)==len(c)*1600 and len(c)==6931
 frame=5322;n=frame*1600;extra=15
 assert np.max(abs(a[n-960:n+960]))<.015
 x=np.vstack([a[:n],np.zeros((extra*1600,2),np.float32),a[n:]])
 fade=np.linspace(0,1,320)[:,None]
 x[n-320:n]*=fade[::-1];x[n+24000:n+24320]*=fade
 x.tofile(w/'audio.raw')
 # Restore the live inspection clock through the red team introduction.
 c[5897:6063]=np.linspace(6353,c[6063],166,endpoint=False).astype(np.int32)
 clk=np.r_[c[:frame],np.repeat(c[frame-1],extra),c[frame:]]
 assert (np.diff(clk)>=0).all()
 clk.tofile(w/'clock.bin')
 safety.O=O;safety.w=w
 safety.compile_scene()
 blocks=['WEBVTT']
 for (s,b,txt),block in zip(rows(callback.vtt),callback.vtt.read_text().strip().split('\n\n')[1:]):
  assert b<=frame/30 or s>=frame/30
  if s>=frame/30:block=stamp(s+.5)+' --> '+stamp(b+.5)+'\n'+block.split('\n',1)[1]
  blocks.append(block)
 assert len(blocks)==62
 vtt.write_text('\n\n'.join(blocks)+'\n')
 m=json.loads((orig/'edit.json').read_text())
 joins={i+(15 if i>=frame else 0) for i,h in m['joins']}|{frame,frame+15,5912,int(np.searchsorted(clk,5370))}
 for k in ('hold','removed'):m.pop(k,None)
 m.update(source=sha(src),sourcePath=str(src.relative_to(R)),priorSeconds=m['seconds'],frames=len(clk)+99,seconds=(len(clk)+99)/30,cues=61,joins=[[i,0] for i in sorted(joins)],edits=[dict(start=177.4,end=177.4,output=177.4,duration=.5)],inspection=5912/30)
 (w/'edit.json').write_text(json.dumps(m,indent=2))
 print(m['seconds'],m['inspection'],flush=True)
if __name__=='__main__':
 for mod in build,check:
  mod.work=lambda i:w;mod.src=lambda i:src;mod.out=lambda i:movie;mod.master=lambda i:master;mod.vtt=lambda i:vtt
 build.edit=build.prepare=lambda i:None
 if 'prepare' in sys.argv:prepare()
 if 'render' in sys.argv:build.render(38)
 if 'verify' in sys.argv:
  safety.w=w;safety.O=O;safety.validate()
