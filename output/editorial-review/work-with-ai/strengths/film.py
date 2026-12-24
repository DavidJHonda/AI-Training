from pathlib import Path
import sys
root=Path(__file__).resolve().parent
prev=root.parent/'detail'
sys.path.insert(0,str(prev))
from build_detail import *
movie=root/'where-ai-works-best.mp4'
side=movie.with_suffix('.en.vtt')
wav=root/'narration.wav'
pause=262
lo=2396
hi=2588
net=(hi-lo-30)/30
def new(t):return t+(1 if t>=pause/30 else 0)-((hi-lo)/30 if t>=hi/30 else 0)
def soundedit():
 y,sr=sf.read(prev/'voice9.wav',dtype='float32')
 assert sr==48000 and len(y)==len(timeline(9))*1600
 a,b,c=[y[:pause*1600],y[pause*1600:lo*1600],y[hi*1600:]]
 for arr in (a,b):arr[-360:]*=np.linspace(1,0,360)[:,None]
 for arr in (b,c):arr[:360]*=np.linspace(0,1,360)[:,None]
 sf.write(wav,np.concatenate([a,np.zeros((sr,2)),b,c]),sr,subtype='PCM_24')
 result=['WEBVTT']
 for block in (prev/side.name).read_text().strip().split('\n\n')[1:]:
  tm,txt=block.split('\n',1)
  t,u=map(clock,tm.split(' --> '))
  if lo/30<=t<hi/30:
   if 'The third strength' not in txt:continue
   t=86.55;txt='The third strength is find what matters.'
  result.append(stamp(new(t))+' --> '+stamp(new(u))+'\n'+txt)
 side.write_text('\n\n'.join(result)+'\n')
if __name__=='__main__':
 soundedit()
 last=None
 for n,(a,z) in enumerate(timeline(9)):
  if last is None or last[0]!=a or z not in (last[1]+1,last[1]):
   print(round(n/30,3),a,z,round(z/30,2))
  last=a,z
def path9():
 old=timeline(9)
 out=[]
 for j,(a,z) in enumerate(old):
  if j==pause:out.extend([out[-1]]*30)
  if lo<=j<hi:continue
  if 329<=j<1271 or 1487<=j<3605:out.append((2,j))
  else:out.append((int(a),z))
 return out
def blocks():
 seg=[]
 for a,z in path9():
  if seg and seg[-1][0]==a and seg[-1][1]+seg[-1][2]==z:seg[-1][2]+=1
  else:seg.append([a,z,1])
 return seg
def render(w=1280):
 f=movie if w==1280 else root/'where-ai-works-best-1080p.mp4'
 h=w*9//16
 n=len(path9())
 assert n*1600==sf.info(wav).frames
 opts=course_outro.ffmpeg_args(n,w,h,captions=str(side))
 args=[F,'-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{w}x{h}','-r','30','-i','pipe:0','-i',str(wav),*opts,'-c:v','libx264','-crf','16','-threads','4','-pix_fmt','yuv420p','-preset','veryfast','-c:a','aac','-b:a','192k','-metadata:s:a:0','language=eng','-metadata:s:s:0','language=eng','-disposition:s:0','0','-movflags','+faststart','-metadata','title=Where AI Works Best | Be Smarter Than the Tool',str(f)]
 with sp.Popen(args,cwd=root,stdin=sp.PIPE) as out:
  for a,z,count in blocks():
   if a==2:cmdline=[str(root/'reel'),str(w),str(z/30),str(count),'30','9'];wd=root
   else:cmdline=draw(9,bool(a),z,count,w);wd=prev if a else D
   sp.run(cmdline,cwd=wd,stdout=out.stdin,check=True)
  out.stdin.close();assert out.wait()==0
 print(f,n+99,flush=True)
def edits9():
 return [[round(pause/30,3),round(pause/30,3),'Pause',1],[round(lo/30+1,3),round(lo/30,3),'Cut',round((hi-lo)/30,3)]]
