"""Re-draw the approved Start Smarter edits using the course footer. No changes to release files."""
from pathlib import Path
import sys,time,concurrent.futures as cf,runpy,itertools
X=Path(__file__).resolve().parent
sys.path.insert(0,str(X.parent/'detail'))
from base import *
from cut import timing
sys.path.insert(0,str(R/'scripts/video'))
import course_outro
prior=runpy.run_path(str(A/'build.py'))
K=R/'tmp/ss-footer'
K.mkdir(exist_ok=True,parents=True)
llm=R/'output/whats-an-llm-animated'
first=R/'output/what-is-ai-animated-v2'
editions={1:first,2:V/'why-learn-ai',3:V/'ai-is-different/v3',4:llm,5:V/'does-ai-think/v2',6:V/'does-school-matter/v2',7:V/'learn-with-ai'}
def bar(i):return X/(dst(i).stem+'-footer.png')
def review(i):return X/dst(i).name
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def count(i):
 with av.open(str(dst(i))) as ip:return ip.streams.video[0].frames
def draw(i,n):
 j=timing(i,n)
 if i==3 and 5458<=n<6175:return ('detail',5644+n-5458)
 if i==7 and 3923<=n<4020:return ('detail',n-3923)
 if i==2 and 2318<=n<2486:return ('film',2340+min(n-2318,164))
 if any(a<=j<b for a,b in prior['scenes'][i]):return ('revision',j)
 a,d=prior['edit'][i]
 if i==1:a=2712
 k=j if j<a else max(a,j-d)
 # Why Learn AI? lost a 589-frame passage in the earlier five-cut edit.
 if i==2 and k>=3465:k+=589
 return 'film',k
def prepare(i):
 w=K/str(i);w.mkdir(exist_ok=True)
 env=os.environ.copy()
 env['NODE_PATH']=str(Path.home()/'.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules')
 if not bar(i).exists():sp.run(['node','scripts/video/render_title_bar.cjs','--footer',films[i]['title'],str(bar(i))],env=env,cwd=R,check=True)
 assert Image.open(bar(i)).size==(2560,112)
 for f in ['editorial.h','more.h','detail.h']:
  s=((S if f=='detail.h' else A)/f).read_text()
  # Keep UI rails flush to the top of the scene, including through the dissolves.
  s=re.sub(r'rect\(0,80,1280,(\d+),',lambda m:'rect(0,56,1280,%d,'%(int(m[1])+24),s)
  # Center the utility labels in each extended rail.
  for pattern,until in [('dot(54,116','double change='),('left("SEARCH','double r=e(92.42'),('bound(70,125','txt("1450s   /   PRINTING",1224,125,23,cream,MONO,403,1);')]:
   if pattern in s:
    a=s.index(pattern);b=s.index(until,a)+(len(until) if pattern.startswith('bound') else 0)
    s=s[:a]+'push(0,-12);'+s[a:b]+'end();'+s[b:]
  if f=='detail.h':
   s=s.replace('for(int k=0;k<5;k++){double h=10','push(0,-12);for(int k=0;k<5;k++){double h=10').replace('eyebrow("AI PLAYLIST"','end();eyebrow("AI PLAYLIST"')
  if f=='more.h':
   s=s.replace('bottle(65,124','push(0,-12);bottle(65,124').replace('// Notebook and working documents','end(); // Notebook and working documents')
  (w/f).write_text(s)
 if i==4:
  s=(llm/'scenes.h').read_text().replace('353+630','334+630').replace('-29*shift','-10*shift').replace('641,620,pop','641,600,pop')
  (w/'scenes.h').write_text(s)
 for mode in sorted(set(draw(i,j)[0] for j in range(count(i)-99))):
  main=mode=='film'
  folder=editions[i] if i in (1,4) else V
  path=folder/'film.cpp' if main else (A/'lunch.cpp' if i==4 else S/'render.cpp')
  text=path.read_text().split('#include "render.h"')[0].split('int main(')[0]
  render=(V/'render.h').read_text().replace('"bar.png"','argv[5]').replace('push(0,80);','push(0,720);').replace('1280,80),bar','1280,56),bar').replace('j=w*(h/9);j<w*h','j=0;j<w*(h*664/720)').replace('((r>>24)+(r>>16&255)-255)','(int((r>>24)+(r>>16&255))-255)')
  if main:
   render=render.replace('(int((r>>24)+(r>>16&255))-255)','((r>>24)+(r>>16&255)-255)')
   if i in (1,4):render=render.replace('*.013','*.019')
  # The body gets the old title area back. Preserve edges of desks and full-bleed examples.
  call='scene()' if main else f'{mode}({i})'
  render=render.replace('T=atof(argv[2])+i/fps;push();scene();end();',f'int frame; if(fread(&frame,4,1,stdin)!=1)return 3;T=frame/30.;push(0,-56);{call};end();')
  cpp=w/(mode+'.cpp');cpp.write_text(text+render)
  sp.run(['clang++','-std=c++17','-O3','-ffast-math','-I',str(editions[i]),'-I',str(folder),'-I',str(A),'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation',str(cpp),'-o',str(w/mode)],check=True)
def blocks(i,frames,width):
 h=width*9//16
 for mode,group in itertools.groupby(frames,lambda n:draw(i,n)[0]):
  ns=list(group);ids=[draw(i,j)[1] for j in ns]
  cmd=[str(K/str(i)/mode),str(width),'0',str(len(ns)),'30',str(bar(i))]
  import tempfile
  with tempfile.TemporaryFile() as clock:
   clock.write(np.array(ids,dtype=np.int32).tobytes());clock.seek(0)
   p=sp.Popen(cmd,stdin=clock,stdout=sp.PIPE,cwd=editions[i] if mode=='film' else S)
  with p:
   for n in ns:
    data=p.stdout.read(width*h*4)
    assert len(data)==width*h*4,(i,n,mode)
    if i==2 and 2318<=n<2328:
     if 'still' not in locals():still=np.frombuffer(next(blocks(2,[2291],width)),np.uint8).astype(np.float32)
     v=(n-2318)/10
     data=(still*(1-v)+np.frombuffer(data,np.uint8)*v).astype(np.uint8).tobytes()
    yield data
   assert p.wait()==0
def preview(i):
 prepare(i)
 frames=list(np.linspace(0,count(i)-103,30).astype(int))
 m=Image.new('RGB',(1200,6*148))
 for j,data in enumerate(blocks(i,frames,640)):
  im=Image.frombytes('RGB',(640,360),data,'raw','BGRX').resize((240,135))
  x=j%5*240;y=j//5*148
  m.paste(im,(x,y));ImageDraw.Draw(m).text((x,y+135),str(round(frames[j]/30,1)))
 m.save(K/f'{i}.jpg',quality=94);print('Preview',i,flush=True)
def render(i):
 prepare(i)
 n=count(i)-99
 w=K/str(i);prior=dst(i);out=review(i);master=X/(prior.stem+'-master-1080p.mp4')
 start=time.time()
 print('Drawing',i,n,flush=True)
 args=course_outro.ffmpeg_args(n,1920,1080)
 fc=args[args.index('-filter_complex')+1].split(';[1:a]')[0]
 with sp.Popen([F,'-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080','-r','30','-i','pipe:0','-i',str(prior),*args[:args.index('-filter_complex')],'-filter_complex_threads','3','-filter_complex',fc,'-map','[v]','-map','1:a:0','-map','1:s:0','-map_metadata','1','-c:a','copy','-c:s','copy','-disposition:s:0','0','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:v','libx264','-preset','veryfast','-crf','17','-threads','4','-movflags','+faststart',str(master)],stdin=sp.PIPE) as enc:
  for j,chunk in enumerate(blocks(i,range(n),1920)):
   enc.stdin.write(chunk)
   if j and j%1500==0:print(i,j,round(time.time()-start),flush=True)
  enc.stdin.close()
  assert enc.wait()==0
 print('Web',i,round(time.time()-start,1),flush=True)
 sp.run([F,'-v','error','-y','-i',str(master),'-map','0','-c:a','copy','-c:s','copy','-vf','scale=1280:720:flags=lanczos','-c:v','libx264','-crf','18','-preset','veryfast','-threads','4','-movflags','+faststart',str(w/'ready.mp4')],check=True)
 (w/'ready.mp4').replace(out)
 out.with_suffix('.en.vtt').write_bytes(prior.with_suffix('.en.vtt').read_bytes())
 print('Review ready',i,round(time.time()-start,1),flush=True)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(2) as pool:list(pool.map(render,map(int,sys.argv[1:])))
