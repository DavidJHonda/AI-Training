from pathlib import Path
import json,sys,hashlib,subprocess as sp,shutil,concurrent.futures as cf
import numpy as np, soundfile as sf,av,imageio_ffmpeg
from PIL import Image
root=Path(__file__).resolve().parent
W=root.parent
R=W.parents[2]
A=R/'output/thinking-and-research-animated/narration'
live=R/'course-assets/thinking-and-research/thinking-and-research.mp4'
sys.path.append(str(R/'scripts/video'))
import course_outro
F=imageio_ffmpeg.get_ffmpeg_exe()
movie=root/'thinking-and-research.mp4'
side=movie.with_suffix('.en.vtt')
original=W/'thinking-research'
wav=original/'narration.wav'
def clock(t):
 h,m,s=t.split(':');return int(h)*3600+int(m)*60+float(s)
def path16():return range(4160)
def edits16():return []
def render():
 assert live.read_bytes()==(original/movie.name).read_bytes()
 assert live.with_suffix('.en.vtt').read_bytes()==(original/side.name).read_bytes()
 shutil.copy2(original/side.name,side)

 n=len(path16())
 assert sf.info(wav).frames==n*1600
 sp.run(['sh','compile','.'],check=True,cwd=root)
 master=root/(movie.stem+'-master-1080p.mp4')
 opts=course_outro.ffmpeg_args(n,1920,1080,captions=str(side))
 with sp.Popen(['./draw','1920','0',str(n),'30'],stdout=sp.PIPE,cwd=root) as draw:
  sp.run([F,'-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080','-r','30','-i','pipe:0','-i',str(wav),*opts,'-c:v','libx264','-crf','18','-threads','6','-pix_fmt','yuv420p','-preset','veryfast','-c:a','aac','-b:a','224k','-metadata:s:a:0','language=eng','-metadata:s:s:0','language=eng','-disposition:s:0','0','-movflags','+faststart','-metadata','title=Thinking & Research | Be Smarter Than the Tool',str(master)],stdin=draw.stdout,check=True)
  assert draw.wait()==0
 # Copy both original tracks directly. Only the animation changes.
 for_track=master.with_suffix('.mux.mp4')
 sp.run([F,'-v','error','-y','-i',str(master),'-i',str(original/movie.name),'-map','0:v:0','-map','1:a:0','-map','1:s:0','-c','copy','-movflags','+faststart',str(for_track)],check=True)
 for_track.replace(master)
 print('Master ready',flush=True)
 sp.run([F,'-v','error','-y','-i',str(master),'-map','0','-c:a','copy','-c:s','copy','-vf','scale=1280:720:flags=lanczos','-c:v','libx264','-crf','21','-threads','6','-preset','veryfast','-movflags','+faststart',str(movie)],check=True)
if __name__=='__main__':render()
