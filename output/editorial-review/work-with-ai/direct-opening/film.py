from pathlib import Path
import json,sys,hashlib,subprocess as sp,shutil,concurrent.futures as cf
import numpy as np, soundfile as sf,av,imageio_ffmpeg
from PIL import Image
root=Path(__file__).resolve().parent
W=root.parent
R=W.parents[2]
A=R/'output/work-with-ai-animated/where-ai-works-best'
live=R/'course-assets/where-ai-works-best/where-ai-works-best.mp4'
sys.path.append(str(R/'scripts/video'))
import course_outro
F=imageio_ffmpeg.get_ffmpeg_exe()
movie=root/live.name
side=movie.with_suffix('.en.vtt')
wav=root/'narration.wav'
def clock(t):
 h,m,s=t.split(':');return int(h)*3600+int(m)*60+float(s)
prior=W/'original-style'
skip=292
def path9():return range(4343-skip)
def edits9():
 before=json.loads((prior/'manifest.json').read_text())[0]
 return [[0,0,'Open with the main point',14.433]]+[[round(t-skip/30,3),old,label,d] for t,old,label,d in before['edits'][2:]]
def stamp(t):
 ms=round(1000*(t-skip/30))
 assert ms>=0
 return f'{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02}.{ms%1000:03}'
def prepare():
 # The original title starts on frame 292. The two spoken lines already
 # have half a second of air between them. Keep the original PCM samples.
 with sf.SoundFile(prior/wav.name) as src:
  assert src.samplerate==48000 and src.frames==4343*1600
  src.seek(skip*1600)
  sf.write(wav,src.read(dtype='int32'),src.samplerate,subtype=src.subtype)
 blocks=(prior/side.name).read_text().strip().split('\n\n')
 out=['WEBVTT']
 for block in blocks[1:]:
  timing,words=block.split('\n',1)
  a,b=map(clock,timing.split(' --> '))
  if b<=skip/30:continue
  out.append(stamp(a)+' --> '+stamp(b)+'\n'+words)
 assert len(out)==40 and out[1].endswith('AI does some things better than others.')
 side.write_text('\n\n'.join(out)+'\n')
def render():
 prepare()
 n=len(path9())
 assert sf.info(wav).frames==n*1600
 sp.run(['sh','compile','.'],check=True,cwd=root)
 master=root/(live.stem+'-1080p.mp4')
 opts=course_outro.ffmpeg_args(n,1920,1080,captions=str(side))
 with sp.Popen(['./draw','1920',str(skip/30),str(n),'30'],stdout=sp.PIPE,cwd=root) as draw:
  sp.run([F,'-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080','-r','30','-i','pipe:0','-i',str(wav),*opts,'-c:v','libx264','-crf','18','-threads','6','-pix_fmt','yuv420p','-preset','veryfast','-c:a','aac','-b:a','224k','-metadata:s:a:0','language=eng','-metadata:s:s:0','language=eng','-disposition:s:0','0','-movflags','+faststart','-metadata','title=Where AI Works Best | Be Smarter Than the Tool',str(master)],stdin=draw.stdout,check=True)
  assert draw.wait()==0
 print('Master ready',flush=True)
 sp.run([F,'-v','error','-y','-i',str(master),'-map','0','-c:a','copy','-c:s','copy','-vf','scale=1280:720:flags=lanczos','-c:v','libx264','-crf','21','-threads','6','-preset','veryfast','-movflags','+faststart',str(movie)],check=True)
if __name__=='__main__':render()
