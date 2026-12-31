from pathlib import Path
import sys,subprocess as sp,json,shutil
O=Path(__file__).resolve().parent;B=O.parent;sys.path.insert(0,str(B))
import build,check
from build import R,E,V,ff,sha,rows,stamp,np
orig=build.W/'37';w=orig/'pacing'
src=B/'pace-of-change.mp4';movie=O/src.name;master=O/'pace-of-change-master-1080p.mp4';vtt=movie.with_suffix('.en.vtt')
def compile_scene(code,folder=w):
 folder.mkdir(exist_ok=True,parents=True)
 for f in 'film.cpp studio.h shared.h hanoi.h draft.h render.h dogs.png bar.png'.split():shutil.copyfile(orig/f,folder/f)
 shutil.copyfile(B/'scenes.h',folder/'scenes.h')
 (folder/'scene37.h').write_text(code)
 sp.run(['clang++','-O3','-std=c++17','-ffast-math','-DID=37',*['-I'+str(x) for x in [folder,O,B,build.O/'pace-of-change',build.O,V]],'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation','film.cpp','-o','draw'],cwd=folder,check=True)
def cut(x,start,end):
 y=np.vstack([x[:start*1600],x[end*1600:]])
 gain=np.linspace(0,1,288)[:,None]
 y[start*1600-288:start*1600]*=gain[::-1];y[start*1600:start*1600+288]*=gain
 return y
def prepare():
 assert sha(src)=='57283b4eed263cf4af498c867fd2f60012d5ab2e0c2c9d0396ce93ae3f254fae'
 assert sha(orig/'audio.raw')=='8dbe29aaae869bfd9b2e3bd833ed309b9261107fcd42ccc74715dc45dc26a6b2'
 w.mkdir(exist_ok=True)
 c=(B/'scene37.h').read_text()
 c=c[:c.index('bg(deep);mid("“Show')]+'''bg(deep);
 static auto dogs=[](){auto p=CGDataProviderCreateWithFilename("dogs.png");auto img=CGImageCreateWithPNGDataProvider(p,nullptr,false,kCGRenderingIntentDefault);CGDataProviderRelease(p);return img;}();
 double u=e(33.4,1.05);
 for(int j=0;j<2;j++){
 if(j&&u<=0)continue;
 double x=j?1610-660*u:640-310*u;
 push(x,388,j?1.065:1.32-.255*u);
 clip(-282,-217,564,434);CGContextScaleCTM(g,1,-1);CGContextDrawImage(g,CGRectMake(-282-564*j,-217,1128,434),dogs);end();
 double scale=j?1.065:1.32-.255*u;
 rr(x-282*scale+87,388+217*scale-48,132,56,12,deep);txt(j?"2026":"2023",x-282*scale+87,388+217*scale-48,34,cream,HEAVY);
 }
 return;}
'''+c[c.index('if(T<104.05)'):]
 c=c.replace('With the right tools','Agents do the work').replace('mid(T<150?', 'mid(T<146?')
 (O/'scene37.h').write_text(c);compile_scene(c)
 a,b=4647,4911
 x=np.fromfile(orig/'audio.raw',np.float32).reshape(-1,2);clk=np.fromfile(orig/'clock.bin',np.int32)
 assert len(clk)==6677 and len(x)==len(clk)*1600
 # Animate on real frames across the longer replacement recording, then rejoin the source clock.
 clk[989:1261]=np.minimum(np.arange(989,1261),1105)
 cut(x,a,b).tofile(w/'audio.raw');np.r_[clk[:a],clk[b:]].tofile(w/'clock.bin')
 cap=src.with_suffix('.en.vtt');blocks=['WEBVTT']
 for (s,t,text),block in zip(rows(cap),cap.read_text().strip().split('\n\n')[1:]):
  if s>=a/30 and t<=b/30:continue
  assert t<=a/30 or s>=b/30
  if s>=b/30:block=stamp(s-8.8)+' --> '+stamp(t-8.8)+'\n'+block.split('\n',1)[1]
  blocks.append(block)
 assert len(blocks)==54
 vtt.write_text('\n\n'.join(blocks)+'\n')
 m=json.loads((orig/'edit.json').read_text())
 m.update(source=sha(src),sourcePath=str(src.relative_to(R)),frames=6512,seconds=6512/30,cues=53,joins=m['joins']+[[a,0]],edits=[dict(start=a/30,end=b/30,output=a/30)],priorSeconds=m['seconds'])
 (w/'edit.json').write_text(json.dumps(m,indent=2))
def validate():
 check.allchecks(37)
 m=json.loads((w/'report.json').read_text())
 flags=json.loads((w/'guard/transition-guard.json').read_text())['boundaries']
 m['flags']=[k['frame'] for k in flags if not k['pass']]
 (O/'manifest.json').write_text(json.dumps(m,indent=2))
if __name__=='__main__':
 for module in (build,check):
  module.work=lambda i:w;module.src=lambda i:src;module.out=lambda i:movie;module.master=lambda i:master;module.vtt=lambda i:vtt
 build.edit=build.prepare=lambda i:None
 if 'verify' not in sys.argv:prepare();build.render(37)
 validate()
