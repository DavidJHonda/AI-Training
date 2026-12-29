"""Rebuild the first five Understand AI films from the installed edit clocks."""
from pathlib import Path
import sys,runpy,concurrent.futures as cf,shutil
X=Path(__file__).resolve().parent
sys.path.insert(0,str(X.parent/'second'))
import rebuild
from rebuild import *
K=R/'tmp/understand-footer'
K.mkdir(exist_ok=True,parents=True)
layout=E/'screen-space'
embeddings=X.parent/'embeddings-rows'
prepare_layout=runpy.run_path(str(layout/'build.py'))['prepare']
rebuild.W=K
def records(s):return json.loads(s.split('cuts}=',1)[1].splitlines()[0][:-1])
films=[None]+records((E/'index.html').read_text())['films']
ids=range(17,22)
def original(i):return (layout if i<21 else embeddings)/src(i).name
def review(i):return X/src(i).name
def bar(i):return X/(src(i).stem+'-footer.png')
def count(i):
 with av.open(str(original(i))) as ip:return ip.streams.video[0].frames
def prepare(i,baseline=None):
 assert i in ids
 d,w,_,_=files(i)
 assert sha(baseline or original(i))==sha(E/films[i]['installed'])
 if i==21:
  prep=runpy.run_path(str(embeddings/'build.py'))['prepare']
  prep.__globals__['vtt']=w/'clock.en.vtt'
  n=prep()
  assert (w/'clock.en.vtt').read_text().strip()==original(i).with_suffix('.en.vtt').read_text().strip()
  code='rows.cpp';renderer=w/'rows-render.h'
 else:
  w,n=prepare_layout(i)
  code='detail.cpp' if i==20 else 'review.cpp';renderer=w/'render.h'
 assert count(i)==n+99
 if not bar(i).exists():
  env=dict(os.environ,NODE_PATH=str(Path.home()/'.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules'))
  sp.run(['node','scripts/video/render_title_bar.cjs','--footer',films[i]['title'],str(bar(i))],env=env,cwd=R,check=True)
 assert Image.open(bar(i)).size==(2560,112)
 shutil.copyfile(bar(i),w/'footer.png')
 s=renderer.read_text()
 for a,b in [('"bar.png"','"footer.png"'),('push(0,80);','push(0,720);'),('1280,80),bar','1280,56),bar'),('j=w*(h/9);j<w*h','j=0;j<w*(h*664/720)'),('push();scene();end();','push(0,-56);scene();end();')]:
  assert s.count(a)==1,(a,i)
  s=s.replace(a,b)
 renderer.write_text(s)
 sp.run(['clang++','-std=c++17','-O3','-ffast-math','-I',str(w),'-I',str(layout),'-I',str(embeddings),'-I',str(d),'-I',str(B),'-I',str(A),'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation',code,'-o','footer'],check=True,cwd=w)
 return w,n
def render(i):
 w,n=prepare(i)
 prior=original(i);out=X/prior.name;master=X/(prior.stem+'-master-1080p.mp4')
 start=time.time()
 print('Drawing',i,n,flush=True)

 # Follow the shared title-card compositor, retaining the audio stream byte for byte.
 args=course_outro.ffmpeg_args(n,1920,1080)
 fc=args[args.index('-filter_complex')+1].split(';[1:a]')[0]
 with sp.Popen(['./footer','1920','0',str(n),'30'],cwd=w,stdout=sp.PIPE) as draw:
  sp.run([F,'-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080','-r','30','-i','pipe:0','-i',str(prior),*args[:args.index('-filter_complex')],'-filter_complex_threads','3','-filter_complex',fc,'-map','[v]','-map','1:a:0','-map','1:s:0','-map_metadata','1','-c:a','copy','-c:s','copy','-disposition:s:0','0','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:v','libx264','-preset','veryfast','-crf','17','-threads','4','-movflags','+faststart',str(master)],stdin=draw.stdout,check=True)
  assert draw.wait()==0
 print('Web',i,round(time.time()-start,1),flush=True)
 sp.run([F,'-v','error','-y','-i',str(master),'-map','0','-c:a','copy','-c:s','copy','-vf','scale=1280:720:flags=lanczos','-c:v','libx264','-crf','18','-preset','veryfast','-threads','4','-movflags','+faststart',str(w/'ready.mp4')],check=True)
 (w/'ready.mp4').replace(out)
 out.with_suffix('.en.vtt').write_bytes(prior.with_suffix('.en.vtt').read_bytes())
 print('Review ready',i,round(time.time()-start,1),flush=True)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(2) as pool:list(pool.map(render,list(map(int,sys.argv[1:])) or ids))
