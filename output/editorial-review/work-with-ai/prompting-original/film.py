from pathlib import Path
import json,sys,hashlib,subprocess as sp,shutil,concurrent.futures as cf
import numpy as np, soundfile as sf,av,imageio_ffmpeg
from PIL import Image
root=Path(__file__).resolve().parent
W=root.parent
R=W.parents[2]
A=R/'output/work-with-ai-animated/prompting-matters'
live=R/'course-assets/prompting-matters/prompting-matters.mp4'
sys.path.append(str(R/'scripts/video'))
import course_outro
F=imageio_ffmpeg.get_ffmpeg_exe()
movie=root/live.name
side=movie.with_suffix('.en.vtt')
wav=root/'narration.wav'
def clock(t):
 h,m,s=t.split(':');return int(h)*3600+int(m)*60+float(s)
def path12():return range(5366)
def edits12():
 cuts=[(1092,1185,'Go straight to move one'),(2749,3038,'Remove the recap after the essay prompt'),(3038,3262,'Go straight to move three'),(5770,5959,'Close on the briefing')]
 return [[36.4,36.4,cuts[0][2],3.1],[88.533,91.633,'Skip the recap and introduce move three directly',17.1],[172.133,192.333,cuts[3][2],6.3]]
def voice():
 a,r=sf.read(W/'detail/voice12.wav')
 for l,h in [(82.41,83.245),(85.44,86.24)]:
  seg=a[round(l*r):round(h*r)]
  gain=10**(-31/20);ramp=np.linspace(1,gain,round(.035*r))
  seg[:len(ramp)]*=ramp[:,None];seg[len(ramp):-len(ramp)]*=gain;seg[-len(ramp):]*=ramp[::-1,None]
 sf.write(wav,a,r,subtype='PCM_24')
def render():
 source=A/'Prompting-Matters-v1-720p.mp4'
 assert live.read_bytes()==source.read_bytes()
 shutil.copyfile(live,root/'published.mp4')
 voice()
 from retime import revise;revise()
 n=len(path12())
 assert sf.info(wav).frames==n*1600
 sp.run(['sh','compile','.'],check=True,cwd=root)
 master=root/(live.stem+'-1080p.mp4')
 opts=course_outro.ffmpeg_args(n,1920,1080,captions=str(side))
 with sp.Popen(['./draw','1920','0',str(n),'30'],stdout=sp.PIPE,cwd=root) as draw:
  sp.run([F,'-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080','-r','30','-i','pipe:0','-i',str(wav),*opts,'-c:v','libx264','-crf','18','-threads','6','-pix_fmt','yuv420p','-preset','veryfast','-c:a','aac','-b:a','224k','-metadata:s:a:0','language=eng','-metadata:s:s:0','language=eng','-disposition:s:0','0','-movflags','+faststart','-metadata','title=Prompting Matters | Be Smarter Than the Tool',str(master)],stdin=draw.stdout,check=True)
  assert draw.wait()==0
 print('Master ready',flush=True)
 sp.run([F,'-v','error','-y','-i',str(master),'-map','0','-c:a','copy','-c:s','copy','-vf','scale=1280:720:flags=lanczos','-c:v','libx264','-crf','21','-threads','6','-preset','veryfast','-movflags','+faststart',str(movie)],check=True)
if __name__=='__main__':render()
