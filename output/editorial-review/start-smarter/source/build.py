"""Rebuild private Start Smarter review cuts from project assets. Run using .video-venv/bin/python."""
from pathlib import Path
import json,sys,subprocess as sp,os,re,hashlib,time
import numpy as np, av,imageio_ffmpeg as ff
from PIL import Image
S=Path(__file__).resolve().parent
W=S.parent
R=W.parents[2]
V=R/'output/start-smarter-animated'
F=ff.get_ffmpeg_exe()
tracker=(S/'tracker-original.html').read_text()
films=json.loads(tracker.split('cuts}=',1)[1].splitlines()[0].rstrip(';'))['films'][:7]
# Source frame where time changes, number of frames inserted (+) or excised (-).
edit={1:(2642,-80),2:(2330,-195),3:(2860,-160),4:(2512,45),5:(0,0),6:(0,0),7:(4865,114)}
# New art is rendered on the output clock, [first,last). The first film retimes its own icons.
scenes={1:[],2:[(1413,2339)],3:[(2524,2860),(5693,6352)],4:[(2457,2754)],5:[(2193,2440),(2638,3557)],6:[(1356,3173)],7:[(2721,2949),(3948,5307)]}
def source(i):
 # The course now serves the finished edits. Reuse the exact pre-release source.
 return W/'detail/checks/pre-release'/Path(films[i-1]['src']).name
def dest(i):
 return W/(source(i).stem+'.mp4')
def sha(file):
 return hashlib.sha256(file.read_bytes()).hexdigest()
def compile_art():
 base=(V/'film.cpp').read_text().split('#include "clock.h"')[0]
 def extract(file,a,b):
  s=(V/file).read_text();return s[s.index(a):s.index(b,s.index(a))]+'\n'
 base+=extract("ai-is-different/v3/lesson.h","string songs","void lp")
 base+='#include "comparison-edit.h"\n'
 base+=extract('does-school-matter/v2/lesson.h','void bottle','void cap')
 base+=extract('why-learn-ai/lesson.h','void press','void skill')
 base+=extract('does-ai-think/v2/lesson.h','void pizza','void example') if 'void pizza' in (V/'does-ai-think/v2/lesson.h').read_text() else ''
 base+='#include "editorial.h"\n'
 c=(V/'ai-is-different/v3/comparison.h').read_text()
 c=c.replace('244.32','241.35').replace('244.78','241.76').replace('246.1','245.18').replace('246.2','245.28').replace('246.26','245.34').replace('245.22','245.25')
 c=c.replace('244.22','241.26').replace('Spot the mistake.','Check the generated playlist.').replace('if(T>=245.28)ring','if(T>=245.28)ring')
 c=c.replace('gridTable();handwritten();','''gridTable();handwritten();
 if(T>=241.26){
  string m=T<245.18?"Does every song belong?":T<248.5?"The AI included a song the writer crossed out.":"Check the order, too. Which song goes last?";
  txt(m,640,615,35,butter,HEAVY,1160);
 }''')
 (S/'comparison-edit.h').write_text(c)
 (S/'playlist.jpg').write_bytes((V/'ai-is-different/v3/playlist.jpg').read_bytes())
 for i in [2,3,5,6,7]:
  folder={2:'why-learn-ai',3:'ai-is-different',5:'does-ai-think',6:'does-school-matter',7:'learn-with-ai'}[i]
  (S/(str(i)+'.png')).write_bytes((V/folder/'bar.png').read_bytes())
 render=(V/'render.h').read_text().replace('"bar.png"','(string(argv[5])+".png").c_str()').replace('push();scene();end();','push();revision(atoi(argv[5]));end();')
 render=render.replace('((r>>24)+(r>>16&255)-255)','(int((r>>24)+(r>>16&255))-255)')
 (S/'reel.cpp').write_text(base+render)
 llm=R/'output/whats-an-llm-animated'
 (S/'4.png').write_bytes((llm/'bar.png').read_bytes())
 b=(llm/'film.cpp').read_text().split('#include "scenes.h"')[0]
 ctx=(llm/'scenes.h').read_text().split('void context(){')[1].split('void phone()')[0]
 ctx=ctx.replace('84.04','83.53').replace('86.45','87.95').replace('86.62','88.12').replace('87.45','88.95').replace('87.5','89.0')
 ctx=ctx.replace('if(T>87.95)', '''if(T>83.86 && T<87.95){
  double r=ramp(83.86,.26)*(1-e(87.65,.28));
  push(1025,470,r);txt("Your guess?",0,-16,52,berry,SERIF,340);line(-153,36,153,36,ink,4);end();}
 if(T>87.95)''')
 (S/'lunch.cpp').write_text(b+'\nvoid revision(int){'+ctx+render.replace('*.013','*.019'))
 for file,inc in [('reel',V),('lunch',llm)]:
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
  if i==1 and words=="AI can create.":t=88.04
  if i==1 and 'This graphic' in words:continue
  if i==1 and 'of exactly where' in words:words=words.replace('of exactly where ','');s=90.74
  if i==2 and 77.78<=s<84.5:continue
  if i==3 and 'This graphic' in words:words=words.split('\n')[0];t=95.21
  if i==3 and 97.5<s<100.9:continue
  if s>=a and d:
   s+=d;t+=d
  if i==4 and 'the context shifts' in words:
   rows.append(stamp(83.79+d)+' --> '+stamp(87.92)+'\nthe context shifts, and the likely\nnext word becomes')
   s=87.95;words='“sandwich.”'
  if i==4 and 'and banana' in words:t=83.68
  if i==7 and 'Wait for mine' in words:t=162.19
  assert t>s>=prev-.001,(s,t,prev,words)
  rows.append(stamp(s)+' --> '+stamp(t)+'\n'+words);prev=t
 return '\n\n'.join(rows)+'\n'
def sound(i):
 x=np.frombuffer(sp.check_output([F,'-v','error','-i',str(source(i)),'-vn','-f','f32le','-ar','48000','-ac','2','-']),np.float32).reshape(-1,2).copy()
 a,d=edit[i];a*=1600;d*=1600
 if not d:return x
 before=x[:a];after=x[a-min(d,0):]
 for v,n in [(before[::-1],500),(after,220 if i==1 else 500)]:
  v[:n]*=np.linspace(0,1,n)[:,None]
 return np.concatenate((before,np.zeros((max(0,d),2),np.float32),after))
def art(i,a,b,width=1280,rate=30):
 return sp.Popen(['./lunch' if i==4 else './reel',str(width),str(a/30),str(b-a),str(rate),str(i)],cwd=S,stdout=sp.PIPE)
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
 spans=dict(scenes[i]); proc=None;end=0;stream=ip.decode(v);pointer=-1
 for n in range(v.frames+d):
  idx=n if n<a else max(a,n-d)
  if i==1:idx=n if n<2712 else n-d
  while pointer<idx:orig=next(stream);pointer+=1
  if n in spans:
   end=spans[n];proc=art(i,n,end)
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
