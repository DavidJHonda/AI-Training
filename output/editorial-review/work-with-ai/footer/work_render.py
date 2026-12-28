"""Rebuild the current Work With AI edits with a slim course footer."""
from pathlib import Path
import sys,subprocess as sp,os,json,shutil,hashlib,time,concurrent.futures as cf
import av,imageio_ffmpeg
from PIL import Image
X=Path(__file__).resolve().parent
Y=X.parent; E=Y.parent; R=E.parents[1]; K=R/'tmp/work-footer'
sys.path.insert(0,str(R/'scripts/video'))
import course_outro
F=imageio_ffmpeg.get_ffmpeg_exe()
names=['opener-connection','direct-opening','home-base-transfer','questions-original','prompting-pauses','context-original','evaluation-dig-deeper','beyond-closing','thinking-phrases']
projects={i:Y/name for i,name in enumerate(names,8)}
def records(html):return json.loads(html.split('cuts}=',1)[1].splitlines()[0][:-1])
films=[None]+records((E/'index.html').read_text())['films']
def original(i):return (E/'screen-space' if i==15 else projects[i])/Path(films[i]['src']).name
def review(i):return X/original(i).name
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def count(i):
 with av.open(str(original(i))) as ip:return ip.streams.video[0].frames
def bar(i):return X/(original(i).stem+'-footer.png')
def spans(i):
 n=count(i)-99
 if i!=8:return [('film',292 if i==9 else 0,n)]
 # Retain both camera holds, the AI callback, and the first-cut insert on their project clocks.
 prior=[('early' if 192<=j<840 or 1936<=j<2408 else 'film',856 if 840<=j<856 else j) for j in range(n+84+464) if not (302<=j<636 or 710<=j<840)]
 path=prior[:1471]+[('film',j) for j in range(1944,2013)]+[('chat',j) for j in range(3300,3481)]+[('film',j) for j in range(2269,2408)]+prior[1944:]
 assert len(path)==n
 parts=[]
 for kind,j in path:
  if parts and parts[-1][0]==kind and parts[-1][1]+parts[-1][2]==j:parts[-1][2]+=1
  else:parts.append([kind,j,1])
 return parts
def footer_code(s):
 for a,b in [('push(0,80);','push(0,720);'),('1280,80),bar','1280,56),bar'),('j=w*(h/9);j<w*h','j=0;j<w*(h*664/720)'),('i/fps;push();','i/fps;push(0,-56);')]:
  assert s.count(a)==1,a
  s=s.replace(a,b)
 return s
def prepare(i, scratch=K, edit=None):
 w=scratch/str(i);w.mkdir(exist_ok=True,parents=True);d=projects[i]
 if not bar(i).exists():
  env=dict(os.environ,NODE_PATH=str(Path.home()/'.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules'))
  sp.run(['node','scripts/video/render_title_bar.cjs','--footer',films[i]['title'],str(bar(i))],cwd=R,env=env,check=True)
 assert Image.open(bar(i)).size==(2560,112)
 shutil.copyfile(bar(i),w/('8.png' if i==8 else 'bar.png'))
 for p in d.glob('*.h'):shutil.copyfile(p,w/p.name)
 if i==15:
  # Preserve the installed layout of the chat with the lawn-care customer.
  s=(d/'motion.h').read_text().replace('#include "layout15.h"','')
  (w/'motion.h').write_text(s.replace('void thought(){','#include "layout15.h"\nvoid thought(){\n if(T>=58.56&&T<76.72){ exchange();return; }'))
 (w/'render.h').write_text(footer_code((d/'render.h').read_text()))
 if edit:edit(i,w)
 for mode in sorted(set(p[0] for p in spans(i))):
  folder=Y/'simple' if mode=='early' else d
  code=(folder/('film.cpp' if mode=='film' else 'reel.cpp')).read_text()
  if mode!='film':
   code=footer_code(code).replace('#include "artwork.h"',f'#include "{folder}/artwork.h"')
  (w/(mode+'.cpp')).write_text(code)
  sp.run(['clang++','-std=c++17','-O3','-ffast-math','-I',str(folder),'-I',str(E/'screen-space'),'-I',str(R/'output'/('build-your-skills-animated' if mode=='film' and i==8 else 'work-with-ai-animated')),'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation',mode+'.cpp','-o',mode],cwd=w,check=True)
 return w
def render(i, output=X, baseline=None, scratch=K, edit=None, sequence=None):
 w=prepare(i,scratch,edit);n=count(i)-99
 prior=baseline or original(i);out=output/prior.name;master=output/(prior.stem+'-master-1080p.mp4')
 start=time.time()
 print('Drawing',i,n,flush=True)
 args=course_outro.ffmpeg_args(n,1920,1080)
 fc=args[args.index('-filter_complex')+1].split(';[1:a]')[0]
 with sp.Popen([F,'-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080','-r','30','-i','pipe:0','-i',str(prior),*args[:args.index('-filter_complex')],'-filter_complex_threads','3','-filter_complex',fc,'-map','[v]','-map','1:a:0','-map','1:s:0','-map_metadata','1','-c:a','copy','-c:s','copy','-disposition:s:0','0','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:v','libx264','-preset','veryfast','-crf','17','-threads','4','-movflags','+faststart',str(master)],stdin=sp.PIPE) as enc:
  for mode,a,length in (sequence or spans(i)):
   sp.run(['./'+mode,'1920',str(a/30),str(length),'30','8'],cwd=w,stdout=enc.stdin,check=True)
  enc.stdin.close()
  assert enc.wait()==0
 print('Web',i,round(time.time()-start,1),flush=True)
 sp.run([F,'-v','error','-y','-i',str(master),'-map','0','-c:a','copy','-c:s','copy','-vf','scale=1280:720:flags=lanczos','-c:v','libx264','-crf','18','-preset','veryfast','-threads','4','-movflags','+faststart',str(w/'ready.mp4')],check=True)
 (w/'ready.mp4').replace(out)
 out.with_suffix('.en.vtt').write_bytes(prior.with_suffix('.en.vtt').read_bytes())
 print('Review ready',i,round(time.time()-start,1),flush=True)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(2) as pool:list(pool.map(render,map(int,sys.argv[1:])))
