from pathlib import Path
import sys,json,subprocess as sp
O=Path(__file__).resolve().parent;prev=O.parent;B=prev.parent
sys.path.insert(0,str(prev))
from revise import build,check,compile_scene,cut,sha,rows,stamp,R,E,ff,V,np
base=build.W/'37/pacing';w=base/'motion'
src=prev/'pace-of-change.mp4';movie=O/src.name;master=O/'pace-of-change-master-1080p.mp4';vtt=movie.with_suffix('.en.vtt')
def prepare():
 w.mkdir(exist_ok=True,parents=True)
 for p,digest in [(src,'8791e1ad58308de9e869fa59d48d6baedbd6385824f6b6a3823c89a08bb89435'),(src.with_suffix('.en.vtt'),'4c51be7f500080857072cc80b03972742083a34e17ea137cf1daa91d788022d8'),(base/'audio.raw','8be3bcfb110e6d68558504a401a72be446abb59b62bc8c7c22f303d63d35cec7'),(base/'clock.bin','03eb4d31d1cf0cc81b09be2aa1bfb48b719b1deb38f4972178ac5af5bd939960'),(prev/'demo.h','313c0540edfab1e62a320c77403ae4a28b66c611537bd7405aa39611ee6581f5'),(prev/'scene37.h','f7d9032f4888fa7e245f0d9740a73d77a159fb1920997ad2b52ff1a788688eb6')]:
  assert sha(p)==digest,p
 c=(prev/'scene37.h').read_text()
 code=(prev/'demo.h').read_text()+'\nif(T<9.4)return classic(T);\n'+c[c.index('if(T<36.86)'):c.index('if(T<104.05)')]+(O/'examples.h').read_text()+c[c.index('if(T<109.3)'):c.index('if(T<158.2)')]+(O/'drivers.h').read_text()+c[c.index('if(T<209.1)'):]
 compile_scene(code,w)
 a,b=3132,3285
 clk=np.fromfile(base/'clock.bin',np.int32)
 x=np.fromfile(base/'audio.raw',np.float32).reshape(-1,2)
 assert len(x)==len(clk)*1600 and len(clk)==6413
 cut(x,a,b).tofile(w/'audio.raw');np.r_[clk[:a],clk[b:]].tofile(w/'clock.bin')
 cap=src.with_suffix('.en.vtt');blocks=['WEBVTT']
 for (s,t,text),block in zip(rows(cap),cap.read_text().strip().split('\n\n')[1:]):
  if s>=a/30 and t<=b/30:
   assert text.startswith('A limitation can disappear')
   continue
  assert t<=a/30 or s>=b/30
  if s>=b/30:block=stamp(s-5.1)+' --> '+stamp(t-5.1)+'\n'+block.split('\n',1)[1]
  blocks.append(block)
 assert len(blocks)==53
 vtt.write_text('\n\n'.join(blocks)+'\n')
 m=json.loads((base/'edit.json').read_text())
 m.update(source=sha(src),sourcePath=str(src.relative_to(R)),frames=6359,seconds=6359/30,cues=52,joins=[[989,0],[1261,0],[a,0],[4494,0]],edits=[dict(start=a/30,end=b/30,output=a/30)],priorSeconds=m['seconds'])
 (w/'edit.json').write_text(json.dumps(m,indent=2))
def validate():
 check.check(37)
 m=json.loads((w/'report.json').read_text())
 changes=[9.4,17.54,25.24,42.26,64.66,71.20,78.95,96.03,104.40,109.60,121.32,137.68,149.8]
 m['guardFrames']=sorted(set(m['guardFrames'])|{int(np.ceil(t*30-1e-6)) for t in changes})
 (w/'report.json').write_text(json.dumps(m,indent=2))
 check.guard(37)
 flags=json.loads((w/'guard/transition-guard.json').read_text())['boundaries']
 m['flags']=[k['frame'] for k in flags if not k['pass']]
 (O/'manifest.json').write_text(json.dumps(m,indent=2))
if __name__=='__main__':
 for module in (build,check):
  module.work=lambda i:w;module.src=lambda i:src;module.out=lambda i:movie;module.master=lambda i:master;module.vtt=lambda i:vtt
 build.edit=build.prepare=lambda i:None
 if 'verify' not in sys.argv:
  prepare()
  if 'stills' in sys.argv:sys.exit(0)
  build.render(37)
 validate()
