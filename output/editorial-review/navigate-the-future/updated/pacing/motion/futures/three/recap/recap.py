"""Text-only recap of the three future concepts. Use original stream copies for sound and captions."""
from pathlib import Path
import sys, json, shutil, subprocess as sp, hashlib
O=Path(__file__).resolve().parent; prev=O.parent
sys.path.insert(0,str(prev.parent.parent))
from motion import build,check,B,compile_scene,sha,rows,R,E,ff,V,np
import av
base=build.W/'37/pacing/motion/futures/three'; w=base/'recap'
src=prev/'pace-of-change.mp4'; movie=O/src.name;master=O/'pace-of-change-master-1080p.mp4';vtt=movie.with_suffix('.en.vtt')
def prepare():
 w.mkdir(exist_ok=True,parents=True)
 for p,h in [(src,'282b3163709f92218461ca453c49418b71b66187ee9919032fd58d4030ee74d4'),(prev/master.name,'f04eb497ea3afae2e41ee9b246cb1a4b791397621d4d1d5378eed8dd25f0509f'),(prev/vtt.name,'3956328b9e431aa408bdfb7cbba070b8ea97c2276812e8b6a24ef99d7c00d64d'),(base/'scene37.h','6b2b91698486b338bc6c5bd02d6afe589663624c5d481dc365c404ab6adb39e1'),(base/'audio.raw','af9fc5c02284abc8d28b0f1037c4f9f69f906c06f835ea7e1cd57560c486a3d3'),(base/'clock.bin','abc2f186ba4d006cb39771115220cfb32b32d6c9b22569a4155e6f2c8d5afd48')]:
  assert sha(p)==h,p
 c=(base/'scene37.h').read_text()
 start=c.index(' bg(0x36296f,2);',c.index(' if(frame<5761){'))
 end=c.rindex('closeLesson(')
 code=c[:start]+(O/'recap.h').read_text()+c[end:]
 compile_scene(code,w)
 for name in ['clock.bin','audio.raw']:shutil.copyfile(base/name,w/name)
 shutil.copyfile(prev/vtt.name,vtt)
 m=json.loads((base/'edit.json').read_text())
 m.update(source=sha(src),sourcePath=str(src.relative_to(R)),priorSeconds=m['seconds'],edits=[],changedFrames=[5761,6018],joins=[[i,0] for i in [5761,6018]])
 (w/'edit.json').write_text(json.dumps(m,indent=2))
def streamhash(p):
 h=hashlib.sha256()
 with av.open(str(p)) as f:
  for pkt in f.demux(audio=0):
   if pkt.size:h.update(f'{pkt.pts}/{pkt.dts}/{pkt.duration}/'.encode()+bytes(pkt))
 return h.hexdigest()
def render():
 build.edit=build.prepare=lambda i:None
 build.render(37)
 for out in (movie,master):
  sp.run([ff,'-v','error','-y','-i',out,'-i',prev/out.name,'-map','0:v:0','-map','1:a:0','-map','1:s:0','-c','copy','-map_metadata','1','-disposition:s:0','0','-movflags','+faststart',w/'copy.mp4'],check=True)
  (w/'copy.mp4').replace(out)
def validate():
 check.allchecks(37)
 m=json.loads((w/'report.json').read_text())
 m['flags']=[k['frame'] for k in json.loads((w/'guard/transition-guard.json').read_text())['boundaries'] if not k['pass']]
 m['aacWithTiming']=streamhash(src)
 assert all(streamhash(p)==m['aacWithTiming'] for p in [movie,prev/master.name,master])
 assert sha(vtt)==sha(prev/vtt.name)
 (O/'manifest.json').write_text(json.dumps(m,indent=2))
 print('Matched every AAC packet and timestamp',m['sha256'][:12])
if __name__=='__main__':
 for module in (build,check):
  module.work=lambda i:w;module.src=lambda i:src;module.out=lambda i:movie;module.master=lambda i:master;module.vtt=lambda i:vtt
 if 'verify' not in sys.argv:
  prepare()
  if 'stills' in sys.argv:sys.exit(0)
  render()
 validate()
