"""Render second-round Understand AI layouts on the existing review clock."""
from pathlib import Path
import sys
U=Path(__file__).resolve().parent
sys.path.insert(0,str(U.parent/'second'))
import rebuild
from rebuild import *
rebuild.W=W/'understand-layout'
rebuild.W.mkdir(exist_ok=True)
def original(i):return files(i)[3]
def prepare(i):
 d,w,prior,old=files(i)
 n=compile(i)
 # Use the approved second cut as the sole audio and caption source.
 assert sha(old)==json.loads(old.with_suffix('.json').read_text())['sha256']
 code='review.cpp'
 (w/code).write_text((w/code).read_text().replace(f'"v{i}.h"',f'"layout{i}.h"'))
 # Composite the footer over the full animation, before the shared outro dissolve.
 footer=U/(old.stem+'-footer.png')
 with Image.open(footer) as mark:assert mark.size==(2560,112)
 (w/'footer.png').write_bytes(footer.read_bytes())
 renderer=w/'render.h'
 text=renderer.read_text()
 for before,after in [
   ('"bar.png"','"footer.png"'), ('push(0,80);','push(0,720);'),
   ('CGRectMake(0,0,1280,80)','CGRectMake(0,0,1280,56)'),
   ('j=w*(h/9);j<w*h','j=0;j<w*(h*664/720)')]:
  assert text.count(before)==1,before
  text=text.replace(before,after)
 renderer.write_text(text)
 studio=w/'studio.h'
 text=studio.read_text()
 a=text.index('void ending(')
 text=text[:a]+(U/'closing.h').read_text()+text[text.index('void lab(',a):]
 studio.write_text(text)
 with av.open(str(old)) as ip:assert ip.streams.video[0].frames==n+99,(n,ip.streams.video[0].frames)
 sp.run(['clang++','-std=c++17','-O3','-ffast-math','-I',str(w),'-I',str(U),'-I',str(d),'-I',str(B),'-I',str(A),'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation',code,'-o','space'],check=True,cwd=w)
 return w,n
times={22:[3.7,30,37,51,56,90,121,142,172,177,189,207,217,240,253],
23:[6,17.8,34,85,87,90,94,105,118,126,144,170],
24:[39,51,61,78,91,110,114,122,133,171,178,185,192,199],
25:[14,22,28,41,65,93,117,123,131,142,151,172,182,187,194,201],
26:[4.5,12,38,47,59,63,74,84,92,101,108,120,158,173,181]}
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
 export(i,w,n,original(i),U)

def export(i,w,n,prior,output):
 out=output/prior.name;master=output/(prior.stem+'-master-1080p.mp4')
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
