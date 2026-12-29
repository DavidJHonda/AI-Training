"""Rebuild the numbered scenes from the approved animations, with an optional Tokens recap cut."""
import sys, shutil, json, subprocess as sp
from pathlib import Path
H=Path(__file__).resolve().parent
U=H.parent
E=U.parent
R=E.parents[1]
K=R/'tmp/understand-numbers'
K.mkdir(exist_ok=True,parents=True)
sys.path[:0]=[str(U/d) for d in ['layout','second','footer','answers-cut','vary-cut']]
import build, rebuild as r
from PIL import Image, ImageDraw
import av
shots={17:[54,55.3,56,58.4,59.3,62,65,66.4,68],
       19:[1,6.9,10.6,12.4,14,16.4,17.56,19.72,22,25.76,28,32,34.6,39.4,41.4,46,53.9,59.5,64.3,70.9,71.8,73.4,76.6,80,85.9,88.8,93.8,98.8,105.8,110.9,113.8,118.8,123.8,130.7,136.9,145.8,150.8,152.9,154.9,155.96,157.5,162.6,166.4,169.6,174.0],
       20:[85.1,130,134,137.5,142,146,149.1,150.3,153,155,156.4,158.5,159.3,161,164],
       22:[4,9,13,18,24.97,29,33.58,37.6,41.7,46.94,52.58,57.3,64.9,70.88,74.5,78.9,83.97,90.58,94.7,98.58,104,112.13,115.7,119.86,127.89,133.48,138,143.6,146.94,151.0,153.53,161.18,167,172,176.6,182,184.24,187.64,189.55,190.62,191.54,194.6,197.9,202],
       25:[21,24,28,33,40,45],
       26:[17.99,29,35.6,36.8,39.7,42,44,66.9,69.5,124.7,126.6,129.1,130,132,139]}
sources={17:'footer',19:'footer',20:'footer',22:'layout',25:'answers-cut',26:'vary-cut'}
def source(i):
 slug=r.slugs[i-17]
 return U/sources[i]/(slug+'.mp4')
def installed(i):
 src=source(i)
 return R/'course-assets'/src.stem/src.name
def footer(i):
 src=source(i)
 return U/('footer' if i<22 else 'layout')/(src.stem+'-footer.png')
def change(path,old,new,count=1):
 s=path.read_text()
 assert s.count(old)==count,(path,old,s.count(old))
 path.write_text(s.replace(old,new))
def prepare(i):
 src=source(i)
 if r.sha(src)!=r.sha(installed(i)):
  proof=next(row for row in json.loads((H/'manifest.json').read_text()) if row['id']==i)
  assert r.sha(src)==proof['prior'] and r.sha(installed(i))==r.sha(H/src.name)==proof['sha256']
 if i in (19,20,22,26) and r.sha(src)!=r.sha(installed(i)):
  assert r.sha(installed(i).with_suffix('.en.vtt'))==proof['captions']
 else:assert src.with_suffix('.en.vtt').read_bytes()==installed(i).with_suffix('.en.vtt').read_bytes()
 scratch=K/str(i)/"source"
 scratch.mkdir(exist_ok=True,parents=True)
 if i in (17,19,20):
  import first_render
  r.W=scratch
  w,n=first_render.prepare(i,installed(i))
  base=E/'screen-space'
  code='detail.cpp' if i==20 else 'review.cpp'
 else:
  base=U/'layout'
  code='review.cpp'
  if i==22:
   r.W=scratch
   w,n=build.prepare(i)
  else:
   if i==25:import answers_cut as cut
   else:import vary_cut as cut
   cut.work=scratch
   w=cut.prepare()
   n=cut.frames-99
 with av.open(str(src)) as f: assert f.streams.video[0].frames==n+99
 assert (w/'frames.bin').stat().st_size==n*4
 w=shutil.copytree(w,K/str(i)/"revised",dirs_exist_ok=True)
 name=f'layout{i}.h'
 if i==25:layout=w/'answers-detail.h'
 else:
  layout=w/name
  shutil.copyfile(base/name,layout)
 lesson=w/'lesson.h'
 if i in (19,22,26):shutil.copyfile(r.A/src.stem/'lesson.h',lesson)
 change(w/'studio.h','double sourceTime(double t)', '#include "numbered_heading.h"\ndouble sourceTime(double t)')
 from numbered_scenes import revise
 revise(i,layout,lesson,w/'studio.h',change)
 if i==22:
  import transformer_cut
  n=transformer_cut.prepare(w)
 if i==26:
  import vary_pauses
  n=vary_pauses.prepare(w)
 if i==19:
  import learn_cut
  n=learn_cut.prepare(w)
 if i==20:
  import tokens_cut
  n=tokens_cut.revise_clock(w)
 args=['clang++','-std=c++17','-O3','-ffast-math']
 for directory in (w,H,R/'scripts/video',base,r.A/src.stem,r.B,r.A):args+=['-I',str(directory)]
 for name in ('CoreText','CoreGraphics','CoreFoundation'):args+=['-framework',name]
 sp.run([*args,code,'-o','space'],cwd=w,check=True)
 return w,n
def sheet(i,video=None):
 frames=shots[i]
 out=Image.new('RGB',(1200,244*((len(frames)+2)//3)))
 if not video:w,n=prepare(i)
 for j,t in enumerate(frames):
  if video:im=r.grab(video,t)
  else:
   buf=sp.check_output(['./space','1280',str(round(t*30)),'1','30'],cwd=w)
   im=Image.frombytes('RGB',(1280,720),buf,'raw','BGRX')
  x=j%3*400;y=j//3*244
  out.paste(im.resize((400,225),Image.Resampling.LANCZOS),(x,y))
  ImageDraw.Draw(out).text((x+3,y+226),f'{int(t//60)}:{int(t%60):02}',fill='white')
 out.save(K/(str(i)+('-web' if video else '')+'.jpg'),quality=94)
def run(cmd,i):
 if cmd=='preview':sheet(i)
 elif cmd=='render':
  if r.sha(source(i))!=r.sha(installed(i)):
   print('Skipping installed review',i)
   return
  w,n=prepare(i)
  prior=source(i)
  if i==19:
   import learn_cut
   prior=learn_cut.tracks(w)
  if i==20:
   import tokens_cut
   prior=tokens_cut.tracks(prior,w)
  if i==22:
   import transformer_cut
   prior=transformer_cut.tracks(prior,w)
  if i==26:
   import vary_pauses
   prior=vary_pauses.tracks(prior,w)
  build.export(i,w,n,prior,H)
 elif cmd=='verify':
  sys.path.insert(0,str(E/'start-smarter/footer'))
  import verify
  verify.U=footer(i).parent
  if i==19:
   import learn_cut
   data=learn_cut.check(source(i),H,verify)
  elif i==20:
   import tokens_cut
   data=tokens_cut.check(source(i),H,verify)
  elif i==22:
   import transformer_cut
   data=transformer_cut.check(source(i),H,verify)
  elif i==26:
   import vary_pauses
   data=vary_pauses.check(source(i),H,verify)
  else:data=verify.check(i,H,source(i))
  sheet(i,H/source(i).name)
  (K/f'proof-{i}.json').write_text(json.dumps(data,indent=2)+'\n')
 else:raise ValueError(cmd)
if __name__=='__main__':
 import concurrent.futures as cf
 # Each historical project uses its own module globals for the animation clock.
 cmd=sys.argv[1]
 ids=list(map(int,sys.argv[2:])) or list(shots)
 if len(ids)==1:run(cmd,ids[0])
 else:
  def invoke(i):sp.run([sys.executable,__file__,cmd,str(i)],check=True)
  with cf.ThreadPoolExecutor(2) as pool:list(pool.map(invoke,ids))
