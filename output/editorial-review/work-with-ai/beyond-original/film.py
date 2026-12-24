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
spans=[(0,933),(1364,1719),(1757,3367),(3431,3893),(4002,4564),(4611,6038),(6082,6815)]
def path15():return range(sum(b-a for a,b in spans))
def edits15():
 labels=['Introduce each move in context','Go directly to the first conversation','Keep the speaker cue before the profit example','End the calculation on the formula','Go straight to the college prompt','Show the later round as the student starts talking']
 return [[round(sum(v-u for u,v in spans[:i+1])/30,3),round(b/30,3),labels[i],round((spans[i+1][0]-b)/30,3)] for i,(a,b) in enumerate(spans[:-1])]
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
