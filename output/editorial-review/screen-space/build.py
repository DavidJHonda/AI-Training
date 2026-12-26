"""Rebuild the five visual reviews with the installed sound and caption tracks."""
from pathlib import Path
import sys, shutil, runpy
U=Path(__file__).resolve().parent
sys.path.insert(0,str(U.parent/'understand-ai/second'))
import rebuild
from rebuild import *
rebuild.W=W/'screen-space'
rebuild.W.mkdir(exist_ok=True)
C=E/'work-with-ai/beyond-closing'
def original(i):
 name='beyond-the-first-answer' if i==15 else slugs[i-17]
 return R/'course-assets'/name/(name+'.mp4')
def prepare(i):
 old=original(i)
 w=rebuild.W/old.stem
 w.mkdir(exist_ok=True)
 if i==15:
  d=C
  for name in ['film.cpp','bar.png', 'render.h']:
   shutil.copyfile(C/name,w/name)
  (w/'motion.h').write_text((C/'motion.h').read_text().replace('#include "layout15.h"','').replace('void thought(){','#include "layout15.h"\nvoid thought(){\n if(T>=58.56&&T<76.72){ exchange();return; }'))
  n=5931
  code='film.cpp'
 else:
  d=files(i)[0]
  code='review.cpp'
  if i==20:
   detail=runpy.run_path(str(B.parent/'tokens-detail/build.py'))['prepare']
   detail.__globals__['vtt']=w/'clock.en.vtt'
   n=detail()
   assert (w/'clock.en.vtt').read_text().strip()==old.with_suffix('.en.vtt').read_text().strip()
   code='detail.cpp'
   h=w/'tokens-detail.h'
   h.write_text(h.read_text().replace('640,248,','640,438-78*e(193.65,.47),'))
  else:n=compile(i)
  if i==18:
   clock=np.fromfile(w/'frames.bin',dtype='int32')
   np.concatenate((clock[:669],clock[1323:])).tofile(w/'frames.bin')
   n-=654
   stage=w/'stage.h'
   stage.write_text(stage.read_text().replace('if(abs(T-z)<.26){','{ if(z==44.1 && T<22.3)z=22.3; if(abs(T-z)>=.26)continue;'))
   studio=w/'studio.h'
   s=studio.read_text()
   studio.write_text(s[:s.index('void ending(')]+'''void ending(string,string,string,double t){
 bg(dark,2);push(640,360,1+.034*e(t,6),-2);
 title("AI builds answers with probabilities,",0,-48,76,cream,HEAVY,1130);
 title("one prediction at a time.",0,48,78,butter,SERIF,1134);end();
}
'''+s[s.index('void lab(',s.index('void ending(')):])
  (w/code).write_text((w/code).read_text().replace(f'"v{i}.h"',f'"layout{i}.h"'))
 with av.open(str(old)) as ip:assert ip.streams.video[0].frames==n+99,(n,ip.streams.video[0].frames)
 sp.run(['clang++','-std=c++17','-O3','-ffast-math','-I',str(w),'-I',str(U),'-I',str(d),'-I',str(B),'-I',str(A),'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation',code,'-o','space'],check=True,cwd=w)
 return w,n
times={15:[47,53,56,59,64,68],17:[1,4,9,51,56,60,65],18:[104,111,115,120,122,123.5,128,135],19:[61,64,69,174,177,187],20:[113,116,121,127,131,135,142,150,156,160,164,168]}
def preview(i):
 w,n=prepare(i)
 im=Image.new('RGB',(1200,244*((len(times[i])+2)//3)))
 for j,t in enumerate(times[i]):
  raw=sp.check_output(['./space','800',str(t if i==15 else round(30*t)),'1','30'],cwd=w)
  x=j%3*400;y=j//3*244
  im.paste(Image.frombytes('RGB',(800,450),raw,'raw','BGRX').resize((400,225)),(x,y))
  ImageDraw.Draw(im).text((x,y+226),str(t),fill='white')
 im.save(W/f'space{i}.jpg',quality=93)
def render(i):
 w,n=prepare(i)
 prior=original(i);out=U/prior.name;master=U/(prior.stem+'-master-1080p.mp4')
 start=time.time()
 print('Drawing',i,n,flush=True)

 # Follow the shared title-card compositor, retaining the audio stream byte for byte.
 args=course_outro.ffmpeg_args(n,1920,1080)
 fc=args[args.index('-filter_complex')+1].split(';[1:a]')[0]
 with sp.Popen(['./space','1920','0',str(n),'30'],cwd=w,stdout=sp.PIPE) as draw:
  sp.run([F,'-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080','-r','30','-i','pipe:0','-i',str(prior),*args[:args.index('-filter_complex')],'-filter_complex_threads','3','-filter_complex',fc,'-map','[v]','-map','1:a:0','-map','1:s:0','-map_metadata','1','-c:a','copy','-c:s','copy','-disposition:s:0','0','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:v','libx264','-preset','veryfast','-crf','17','-threads','4','-movflags','+faststart',str(master)],stdin=draw.stdout,check=True)
  assert draw.wait()==0
 print('Web',i,round(time.time()-start,1),flush=True)
 sp.run([F,'-v','error','-y','-i',str(master),'-map','0','-c:a','copy','-c:s','copy','-vf','scale=1280:720:flags=lanczos','-c:v','libx264','-crf','18','-preset','veryfast','-threads','4','-movflags','+faststart',str(w/'ready.mp4')],check=True)
 (w/'ready.mp4').replace(out)
 out.with_suffix('.en.vtt').write_bytes(prior.with_suffix('.en.vtt').read_bytes())
 print('Review ready',i,round(time.time()-start,1),flush=True)
if __name__=='__main__':
 for a in sys.argv[1:]:
  if a.startswith('p'):preview(int(a[1:]))
  else:render(int(a))
