"""Rebuild private Work With AI review cuts from project assets. Run using .video-venv/bin/python."""
from pathlib import Path
import json,sys,subprocess as sp,os,re,hashlib,time
import numpy as np, av,imageio_ffmpeg as ff
from PIL import Image
S=Path(__file__).resolve().parent
W=S.parent
R=W.parents[2]
V=R/'output/work-with-ai-animated'
F=ff.get_ffmpeg_exe()
tracker=(S/'tracker-original.html').read_text()
films=json.loads(tracker.split('cuts}=',1)[1].splitlines()[0].rstrip(';'))['films']
from timing import *
edit={i:(0,mapped(i,50000)-50000) for i in cuts}
scenes={i:[(t,z[0]) for t,z in spans(i).items()] for i in cuts}
def source(i):
 return (W.parent/films[i-1]['src']).resolve()
def dest(i):
 return W/(source(i).stem+'.mp4')
def sha(file):
 return hashlib.sha256(file.read_bytes()).hexdigest()
def compile_art():
 base=(V/'film.cpp').read_text().split('#include "studio.h"')[0]
 src=(V/'beyond-the-first-answer/lesson.h').read_text()
 base+=src[src.index('void mower'):src.index('void lawn')]+'#include "artwork.h"\n'
 for i in cuts:
  folder=V/source(i).stem if i!=8 else R/'output/build-your-skills-animated/work-with-ai-opener'
  (S/(str(i)+'.png')).write_bytes((folder/'bar.png').read_bytes())
 render=(V/'render.h').read_text().replace('"bar.png"','(string(argv[5])+".png").c_str()').replace('push();scene();end();','push();revision(atoi(argv[5]));end();')
 render=render.replace('((r>>24)+(r>>16&255)-255)','(int((r>>24)+(r>>16&255))-255)')
 (S/'reel.cpp').write_text(base+render)
 for file,inc in [('reel',V)]:
  sp.run(['clang++','-O3','-std=c++17','-ffast-math','-I',str(inc),'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation',file+'.cpp','-o',file],cwd=S,check=True)
def clock(t):
 h,m,s=t.split(':');return int(h)*3600+int(m)*60+float(s)
def stamp(t):
 n=round(t*1000);return f'00:{n//60000:02d}:{n//1000%60:02d}.{n%1000:03d}'
def captions(i):
 a,d=edit[i];a/=30;d/=30
 rows=['WEBVTT'];prev=0
 for row in films[i-1]['vtt'].strip().split('\n\n')[1:]:
  timecode,words=row.split('\n',1);s,t=map(clock,timecode.split(' --> '))
  if i==8 and 'This graphic' in words:s=21.39;words='Same tool, different results.'
  if i==11 and 'Moving to the next graphic' in words:t=142.26;words=words.split(' Moving')[0].split('\nMoving')[0]
  if i==12 and 'A prompt is a briefing' in words:s=198.76;words='A prompt is a briefing, not magic words.'
  if i==13 and 'specific projects' in words:t=101.85;words='saved memory, and specific projects.'
  if i==14 and 'Step 1 is doing' in words:s=40.23;words='Step 1 is doing a quick review.'
  if i==15 and "look at the chat" in words:t=57.03;words='And keep in mind, the student\nmakes the final decisions.'
  if i==15 and "look at the prompt" in words:s=153.88;words='You say, I need to start\nthinking about college,'
  if i==15 and 'when it rains' in words:
   rows.append(stamp(mapped(i,s*30)/30)+' --> '+stamp(mapped(i,220.04*30)/30)+'\nWhat happens when it rains?')
   s=220.45;words='The next level starts after the first answer.'
  if i==16 and 'which model graphic' in words:s=48.08;words='The everyday model is for quick questions,'
  if i==16 and 'next board asks' in words:s=80.25;words='How much thinking?'
  s,t=mapped(i,s*30)/30,mapped(i,t*30)/30
  if t-s<.09:continue
  assert t>s>=prev-.001,(s,t,prev,words)
  rows.append(stamp(s)+' --> '+stamp(t)+'\n'+words);prev=t
 return '\n\n'.join(rows)+'\n'
def sound(i):
 x=np.frombuffer(sp.check_output([F,'-v','error','-i',str(source(i)),'-vn','-f','f32le','-ar','48000','-ac','2','-']),np.float32).reshape(-1,2).copy()
 pieces=[];p=0
 for a,b in cuts[i]+[(a,a-d) for a,d in pauses.get(i,[])]:
  a*=1600;b*=1600
  x[a-500:a]*=np.linspace(1,0,500)[:,None]
  pieces.append(x[p:a]);p=max(a,b)
  if a>b:pieces.append(np.zeros((a-b,2),np.float32))
  x[p:p+500]*=np.linspace(0,1,500)[:,None]
 return np.concatenate(pieces+[x[p:]])
def art(i,a,b,width=1280,rate=30):
 return sp.Popen(['./reel',str(width),str(a/30),str(b-a),str(rate),str(i)],cwd=S,stdout=sp.PIPE)
def preview(i,t):
 t=round(t*30);pr=art(i,t,t+1);buf=pr.communicate()[0];assert not pr.returncode
 return Image.frombytes('RGB',(1280,720),buf,'raw','BGRX')
def encode(i):
 start=time.time();a,d=edit[i];video=W/('silent%d.mp4'%i)
 ip=av.open(str(source(i)));v=ip.streams.video[0];v.thread_count=3
 assert v.width==1280 and v.average_rate==30
 vt=captions(i); assert source(i).with_suffix('.en.vtt').read_text().strip()==films[i-1]['vtt'].strip()
 out=av.open(str(video),'w');enc=out.add_stream('libx264',rate=30)
 enc.width=1280;enc.height=720;enc.pix_fmt='yuv420p';enc.options={'crf':'14','preset':'veryfast','threads':'4','g':'120','bf':'2'}
 parts=spans(i); proc=None;end=0;stream=ip.decode(v);pointer=-1
 for n in range(v.frames+d):
  idx=n
  for a1,b1 in cuts[i]:
   if idx>=a1:idx+=b1-a1
  for a1,d1 in pauses.get(i,[]):
   if idx>=a1:idx=max(a1,idx-d1)
  # Hold the clean first frame after splices that otherwise begin mid-wipe.
  if i==12:
   if 1185<=idx<1195:idx=1195
   if 3262<=idx<3265:idx=3265
  while pointer<idx:orig=next(stream);pointer+=1
  if n in parts:
   end,st=parts[n];proc=art(i,st,st+end-n)
  if n<end:
   raw=proc.stdout.read(1280*720*4)
   fr=av.VideoFrame.from_ndarray(np.frombuffer(raw,'uint8').reshape(720,1280,4),format='bgra').reformat(format='yuv420p')
   if n==end-1: assert proc.wait()==0
  else:fr=orig
  fr.pts=n;fr.time_base=__import__('fractions').Fraction(1,30);fr.pict_type=0
  for pack in enc.encode(fr):out.mux(pack)
 for pack in enc.encode():out.mux(pack)
 out.close();ip.close()
 args=[F,'-y','-v','error','-i',str(video)]
 if d:
  data=sound(i)[:(n+1)*1600].tobytes();args+=['-f','f32le','-ar','48000','-ac','2','-i','-'];aopts=['-c:a','aac','-b:a','192k']
 else:
  data=None;args+=['-i',str(source(i))];aopts=['-c:a','copy']
 dest(i).with_suffix('.en.vtt').write_text(vt)
 sp.run(args+['-i',str(dest(i).with_suffix('.en.vtt')),*aopts,'-map','0:v:0','-map','1:a:0','-map','2:s:0','-c:s','mov_text','-metadata:s:s:0','language=eng','-metadata:s:s:0','handler_name=English','-disposition:s:0','0','-metadata:s:a:0','language=eng','-c:v','copy','-metadata','title='+films[i-1]['title']+' | Be Smarter Than the Tool','-movflags','+faststart',str(dest(i))],input=data,check=True)
 video.unlink()
 print(i,n+1,round(time.time()-start,2),dest(i),flush=True)
if __name__=='__main__':
 for k in sys.argv[1:]:
  if k=='compile':compile_art()
  elif k=='test':
   for i in edit: print(i,len(captions(i)))
  else:encode(int(k))
