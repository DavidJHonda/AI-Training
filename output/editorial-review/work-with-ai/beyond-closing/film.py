from pathlib import Path
import json,sys,hashlib,subprocess as sp,shutil,concurrent.futures as cf
import numpy as np, soundfile as sf,av,imageio_ffmpeg
from PIL import Image
root=Path(__file__).resolve().parent
W=root.parent
R=W.parents[2]
A=R/'output/work-with-ai-animated/beyond-the-first-answer'
live=R/'course-assets/beyond-the-first-answer/beyond-the-first-answer.mp4'
sys.path.append(str(R/'scripts/video'))
import course_outro
F=imageio_ffmpeg.get_ffmpeg_exe()
movie=root/live.name
side=movie.with_suffix('.en.vtt')
wav=root/'narration.wav'
def clock(t):
 h,m,s=t.split(':');return int(h)*3600+int(m)*60+float(s)
def path15():return range(5931)
def edits15():
 return [[34.3,34.3,'Skip the preview list',335/30],
  [46.13,57.3,'Go straight to the student',38/30],
  [99.8,3367/30,'Keep the speaker cue',64/30],
  [111.4,125.967,'Finish on the worked example',223/30],
  [130.13,4564/30,'Go straight to the college prompt',47/30],
  [149.9,173.467,'Use the numbered fourth move from the opening',77/30],
  [157.53,180.3,'Go straight to the early round',261/30],
  [169.8,6038/30,'Introduce the later request',44/30],
  [187.6,220.133,'Pause and replace the old closing',211/30]]
def render():
 source=A/'Beyond-the-First-Answer-v1-720p.mp4'
 assert live.read_bytes()==source.read_bytes()
 shutil.copyfile(live,root/'published.mp4')

 from retime import revise;revise()
 n=len(path15())
 assert sf.info(wav).frames==n*1600
 sp.run(['sh','compile','.'],check=True,cwd=root)
 master=root/(live.stem+'-master-1080p.mp4')
 opts=course_outro.ffmpeg_args(n,1920,1080,captions=str(side))
 with sp.Popen(['./draw','1920','0',str(n),'30'],stdout=sp.PIPE,cwd=root) as draw:
  sp.run([F,'-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080','-r','30','-i','pipe:0','-i',str(wav),*opts,'-c:v','libx264','-crf','18','-threads','6','-pix_fmt','yuv420p','-preset','veryfast','-c:a','aac','-b:a','224k','-metadata:s:a:0','language=eng','-metadata:s:s:0','language=eng','-disposition:s:0','0','-movflags','+faststart','-metadata','title=Beyond the First Answer | Be Smarter Than the Tool',str(master)],stdin=draw.stdout,check=True)
  assert draw.wait()==0
 print('Master ready',flush=True)
 sp.run([F,'-v','error','-y','-i',str(master),'-map','0','-c:a','copy','-c:s','copy','-vf','scale=1280:720:flags=lanczos','-c:v','libx264','-crf','21','-threads','6','-preset','veryfast','-movflags','+faststart',str(movie)],check=True)
if __name__=='__main__':render()
