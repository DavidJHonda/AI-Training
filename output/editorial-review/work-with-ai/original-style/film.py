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
def path9():return range(4343)
def edits9():
 return [[8.733,8.733,'Pause',1],[9.733,8.733,'New opening from final line',2.233],[18.667,21.133,'Remove screen direction',.767],[43.367,46.6,'Move takeaway to end',3.5],[80.867,87.6,'Cut extra examples',6.4],[108.567,121.7,'Cut experiment',2.667],[124.5,140.3,'Cut training list',8.267],[140.267,164.333,'Replace closing line',3.5]]
def render():
 assert live.read_bytes()==(A/'Where-AI-Works-Best-v1-720p.mp4').read_bytes()
 # Preserve the approved narration edit and cue times at full quality.
 for f in [wav,side]:shutil.copyfile(W/'strengths'/f.name,f)
 n=len(path9())
 assert sf.info(wav).frames==n*1600
 sp.run([sys.executable,'revise.py'],check=True,cwd=root)
 sp.run(['sh','compile','.'],check=True,cwd=root)
 master=root/(live.stem+'-1080p.mp4')
 opts=course_outro.ffmpeg_args(n,1920,1080,captions=str(side))
 with sp.Popen(['./draw','1920','0',str(n),'30'],stdout=sp.PIPE,cwd=root) as draw:
  sp.run([F,'-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080','-r','30','-i','pipe:0','-i',str(wav),*opts,'-c:v','libx264','-crf','18','-threads','6','-pix_fmt','yuv420p','-preset','veryfast','-c:a','aac','-b:a','224k','-metadata:s:a:0','language=eng','-metadata:s:s:0','language=eng','-disposition:s:0','0','-movflags','+faststart','-metadata','title=Where AI Works Best | Be Smarter Than the Tool',str(master)],stdin=draw.stdout,check=True)
  assert draw.wait()==0
 print('Master ready',flush=True)
 sp.run([F,'-v','error','-y','-i',str(master),'-map','0','-c:a','copy','-c:s','copy','-vf','scale=1280:720:flags=lanczos','-c:v','libx264','-crf','21','-threads','6','-preset','veryfast','-movflags','+faststart',str(movie)],check=True)
if __name__=='__main__':render()
