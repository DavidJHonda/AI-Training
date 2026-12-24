from make import *
import time
from PIL import Image
import concurrent.futures as cf
from build import sound,mapped
from fractions import Fraction
sys.path.append(str(R/'scripts/video'))
import course_outro
cuts[8]=[(302,636),(710,840)]
ranges[8]=[(6.4,28.01),(64.52,80.28)]
ranges[11]=[(98,186.56)]
def file(i):return D/dest(i).name
def cap8():
 v=['WEBVTT']
 for ix,row in enumerate(films[7]['vtt'].strip().split('\n\n')[1:]):
  if ix in [3,4,6]:continue
  times,txt=row.split('\n',1)
  a,b=map(clock,times.split(' --> '))
  if ix==5:a=21.39;txt='Same tool, different results.'
  if ix==7:a=28.32
  if ix==8:pass
  txt=txt.replace('professional looking','professional-looking')
  if len(max(txt.splitlines(),key=len))>42:
   import textwrap
   txt=textwrap.fill(txt.replace('\n',' '),42)
  v.append(stamp(mapped(8,30*a)/30)+' --> '+stamp(mapped(8,30*b)/30)+'\n'+txt)
 return '\n\n'.join(v)+'\n'
def plan(i):
 n=av.open(str(source(i))).streams.video[0].frames-99
 path=[]
 for j in range(n):
  if any(a<=j<b for a,b in cuts[i]):continue
  a=any(round(l*30)<=j<round(r*30) for l,r in ranges[i])
  z=j+({11:779,14:559}.get(i,0) if not a and j>={11:2557,14:753}.get(i,0) else 0)
  if i==12 and (1185<=j<1195 or 3262<=j<3265):z=1195 if j<1200 else 3265
  if i==8 and 840<=j<856:z=856
  for jf,extra in pauses.get(i,[]):
   if j==jf:path.extend([(a,z+u) for u in range(extra)])
   if j>=jf and a:z+=extra
  path.append((a,z))
 assert len(path)==mapped(i,n)
 return path
def spans2(i):
 p=plan(i);seg=[]
 for a,z in p:
  if seg and seg[-1][0]==a and seg[-1][1]+seg[-1][2]==z:seg[-1][2]+=1
  else:seg.append([a,z,1])
 return seg
def cmd(i,a,z,n,w=1280):
 return [str(D/('reel' if a else str(i)+'/draw')),str(w),str(z/30),str(n),'30',str(i)]
def image(i,t,w=640):
 a,z=plan(i)[round(t*30)]
 buf=sp.check_output(cmd(i,a,z,1,w),cwd=D)
 return Image.frombytes('RGB',(w,w*9//16),buf,'raw','BGRX')
def encode(i):
 t=time.time();n=len(plan(i));f=file(i);side=f.with_suffix('.en.vtt')
 side.write_text(cap8() if i==8 else dest(i).with_suffix('.en.vtt').read_text())
 from build import source as src
 if i==8:
  import soundfile as sf
  sf.write(D/'opening.wav',sound(8)[:n*1600],48000,subtype='PCM_24')
 vo=D/'opening.wav' if i==8 else dest(i)
 # Use the standard fade and hold on the last teaching frame.
 opts=course_outro.ffmpeg_args(n,1280,720,captions=str(side))
 args=[F,'-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1280x720','-r','30','-i','pipe:0','-i',str(vo),*opts,'-c:v','libx264','-crf','16','-threads','3','-pix_fmt','yuv420p','-preset','veryfast','-c:a','aac','-b:a','192k','-metadata:s:a:0','language=eng','-metadata:s:s:0','language=eng','-disposition:s:0','0','-movflags','+faststart','-metadata','title='+films[i-1]['title']+' | Be Smarter Than the Tool',str(f)]
 with sp.Popen(args,cwd=D,stdin=sp.PIPE) as out:
  for a,z,count in spans2(i):
   if count<1:continue
   run(*cmd(i,a,z,count),stdout=out.stdin)
  out.stdin.close()
  assert out.wait()==0
 # Retain identical audio packets and embedded captions in visual-only revisions.
 if i!=8:
  v=f.with_suffix('.video.mp4');f.rename(v)
  run(F,'-loglevel','error','-y','-i',v,'-i',dest(i),'-map','0:v','-map','1:a','-map','1:s','-c','copy','-movflags','+faststart',f)
  v.unlink()
 print(i,'done',n+99,round(time.time()-t),flush=True)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(3) as pool:list(pool.map(encode,map(int,sys.argv[1:])))
