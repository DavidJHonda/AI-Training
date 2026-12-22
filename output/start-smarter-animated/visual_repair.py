"""Render revised artwork from the original animation clock, keeping existing sound and subtitles."""
from project import *
import shutil,cv2
prior={1:2,2:1,3:1}
def previous(i):
 d=Path(slugs[i]);n=prior[i]
 if n>1:d=d/f'v{n}'
 return d,d/('-'.join(names[i].replace('?','').split())+f'-v{n}')
def setup(i):
 slug,d,src,stem=project(i);old,base=previous(i)
 assert editions[i]==prior[i]+1
 d.mkdir(exist_ok=False)
 for name in ['lesson.h','clock.h','bar.png','timeline.json','source.json','script.txt','comparison.h','playlist.jpg']:
  if (old/name).exists():shutil.copyfile(old/name,d/name)
 for suffix in ('','-720p'):
  shutil.copyfile(str(base)+suffix+'.en.vtt',str(stem)+suffix+'.en.vtt')
def build(i):
 from render import compile_movie
 slug,d,src,stem=project(i);old,base=previous(i)
 compile_movie(d)
 n=json.loads((d/'timeline.json').read_text())['frames']
 assert (old/'timeline.json').read_bytes()==(d/'timeline.json').read_bytes()
 c=course_outro.ffmpeg_args(n,1920,1080)
 vf=c[c.index('-filter_complex')+1].split(';[1:a]')[0]
 assert vf.endswith('[v]')
 print(slug,'full',flush=True)
 with sp.Popen(['./draw','1920','0',str(n),'30'],cwd=d,stdout=sp.PIPE) as draw:
  sp.run([F,'-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080','-r','30','-i','pipe:0','-i',str(base)+'.mp4',
    *c[:c.index('-filter_complex')],'-filter_complex',vf,'-map','[v]','-map','1:a','-map','1:s','-map_metadata','1',
    '-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:v','libx264','-crf','19','-preset','fast','-threads','6','-c:a','copy','-c:s','copy','-disposition:s:0','0',
    '-movflags','+faststart',str(stem)+'.mp4'],stdin=draw.stdout,check=True)
  assert draw.wait()==0
 print(slug,'web',flush=True)
 sp.run([F,'-v','error','-y','-i',str(stem)+'.mp4','-map','0','-c:a','copy','-c:s','copy','-vf','scale=1280:720:flags=lanczos','-c:v','libx264','-crf','21','-threads','6','-preset','veryfast','-movflags','+faststart',str(stem)+'-720p.mp4'],check=True)
def verify(i):
 from qa import audit
 slug,d,src,stem=project(i);old,base=previous(i)
 for suffix in ('','-720p'):
  a=str(base)+suffix+'.mp4';b=str(stem)+suffix+'.mp4'
  assert grab(a,'-map','0:a','-c','copy','-f','adts')==grab(b,'-map','0:a','-c','copy','-f','adts')
  assert grab(a,'-map','0:s','-f','webvtt')==grab(b,'-map','0:s','-f','webvtt')
  assert Path(a).with_suffix('.en.vtt').read_bytes()==Path(b).with_suffix('.en.vtt').read_bytes()
  for path in [a,b]:
   cap=cv2.VideoCapture(path)
   assert cap.get(5)==30 and cap.get(7)==json.loads((d/'timeline.json').read_text())['close']['end_frame'];cap.release()
 print(slug,'timing, AAC, subtitle streams, VTT match previous edition',flush=True)
 audit(i)
if __name__=='__main__':
 for x in sys.argv[2:]:
  i=int(x)
  if sys.argv[1]=='setup':setup(i)
  elif sys.argv[1]=='build':build(i);verify(i)
  elif sys.argv[1]=='check':verify(i)
  else:raise ValueError
