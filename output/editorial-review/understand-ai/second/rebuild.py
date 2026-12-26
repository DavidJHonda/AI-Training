"""Rerender approved visual revisions from the matching live projects.
Run from the repository root with .video-venv/bin/python and lesson numbers 17..26.
The previous edit supplies only the synchronized narration and English captions.
"""
import sys, json, subprocess as sp, hashlib, time, os, re
from pathlib import Path
B=Path(__file__).resolve().parent
E=B.parents[1]; R=E.parents[1]; A=R/'output/understand-ai-animated'
sys.path[:0]=[str(E/'studio'),str(R/'scripts/video')]
import course_outro,imageio_ffmpeg
F=imageio_ffmpeg.get_ffmpeg_exe()
slugs=['understand-ai-opener','probability-and-prediction','how-ai-learns','tokens','embeddings','transformer','layers','vector-space','how-ai-answers','why-answers-vary']
def src(i):
 slug=slugs[i-17]
 previous=B/'published'/(slug+'.mp4')
 return previous if previous.is_file() else R/'course-assets'/slug/(slug+'.mp4')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(vtt):
 def seconds(t):
  h,m,s=t.split(':')
  return 3600*int(h)+60*int(m)+float(s)
 for cue in vtt.strip().split('\n\n')[1:]:
  times,line=cue.split('\n',1)
  yield (*map(seconds,times.split(' --> ')),line)
def grab(path,t):
 with av.open(str(path)) as ip:
  v=ip.streams.video[0];v.thread_count=2;ip.seek(int(t/v.time_base),stream=v)
  return next(fr for fr in ip.decode(v) if fr.time>=t-.001).to_image()
def transitions(i):
 m=base[i-17]
 edits=[(round(round(a*48000)/1600),round(30*(b-a)),0) for a,b,_ in m['cuts']]
 return sorted(edits+[(round(round(t*48000)/1600),0,round(dt*30)) for t,dt in m['pauses']])
import av,numpy as np
from PIL import Image,ImageDraw
W=R/'tmp/understand-second'; W.mkdir(parents=True,exist_ok=True)
base=json.loads((B.parent/'manifest.json').read_text())
def files(i):
 live=src(i)
 return A/live.stem,W/live.stem,B.parent/live.name,B/live.name
def compile(i):
 d,w,prior,out=files(i);w.mkdir(exist_ok=True)
 m=base[i-17]
 assert m['source']==sha(src(i)) and m['sha256']==sha(prior) and m['captions']==sha(prior.with_suffix('.en.vtt'))
 frames=json.loads((d/'timeline.json').read_text())['frames']
 with av.open(str(src(i))) as ip:assert frames+99==ip.streams.video[0].frames
 # Every output frame indexes the live source clock, including prediction holds.
 clock=list(range(frames))
 for start,gone,repeat in reversed(transitions(i)):clock[start:start+gone]=[start]*repeat
 assert len(clock)+99==m['frames']
 (w/'frames.bin').write_bytes(np.array(clock,dtype='int32').tobytes())
 (w/'bar.png').write_bytes((d/'bar.png').read_bytes())
 studio=(A/'studio.h').read_text().replace('checks(649,36,ink,c==dark?grape:0x433a65);','')
 studio=studio.replace('push();clip(x-w*.5-2,y-z,w*ramp(t,dur)+5,z*2);','push();')
 (w/'studio.h').write_text(studio)
 film=(A/'film.cpp').read_text().split('#include "stage.h"')[0]
 (w/'review.cpp').write_text(film+'\n#include "shared.h"\n#include "v'+str(i)+'.h"\n#include "stage.h"\n#include "render.h"\n')
 (w/'stage.h').write_text((A/'stage.h').read_text().replace('draw(k,t);','if(!edited(k,t))draw(k,t);'))
 render=(A/'render.h').read_text().replace('int frames=atoi','FILE *clockFile=fopen("frames.bin","rb");int frames=atoi').replace('T=atof(argv[2])+i/fps;', 'int n=atoi(argv[2])+i; fseek(clockFile,n*4,SEEK_SET);int tm; if(fread(&tm,4,1,clockFile)!=1)return 3; T=tm/30.;')
 (w/'render.h').write_text(render)
 sp.run(['clang++','-std=c++17','-O3','-ffast-math','-I',str(w),'-I',str(B),'-I',str(d),'-I',str(A),'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation','review.cpp','-o','draw'],check=True,cwd=w)
 return len(clock)
def sheet(i,times,final=False):
 d,w,prior,out=files(i)
 if not final:compile(i)
 width=400;h=225
 im=Image.new('RGB',(width*3,(h+16)*((len(times)+2)//3)));pen=ImageDraw.Draw(im)
 for j,t in enumerate(times):
  if final:frame=grab(out,t)
  else:
   raw=sp.check_output(['./draw','800',str(round(30*t)),'1','30'],cwd=w)
   frame=Image.frombytes('RGB',(800,450),raw,'raw','BGRX')
  x=j%3*width;y=j//3*(h+16);im.paste(frame.resize((width,h)),(x,y));pen.text((x+2,y+h),str(t),fill='white')
 im.save(W/('final' if final else 'check').__add__(str(i)+'.jpg'),quality=92)
def qc(i):
 d,w,prior,out=files(i)
 meta=base[i-17].copy()
 cap=out.with_suffix('.en.vtt')
 assert sha(cap)==meta['captions']
 for file,sz in [(out,1280),(d/'review-v2.mp4',1920)]:
  with av.open(str(file)) as c:
   v=c.streams.video[0];v.thread_count=3
   assert v.average_rate==30 and v.width==sz and v.height==sz*9//16 and v.frames==meta['frames']
   assert c.streams.subtitles[0].metadata['language']=='eng'
   assert abs(c.streams.audio[0].duration*c.streams.audio[0].time_base-v.frames/30)<.06
   if sz==1280:
    for n,fr in enumerate(c.decode(v)):assert abs(fr.time-n/30)<.0001
    assert n+1==v.frames
  def content(p,stream):
   return sp.check_output([F,'-v','error','-i',str(p),'-map','0:'+stream,'-c','copy','-f','hash','-'])
  for stream in ['a','s']:assert content(file,stream)==content(prior,stream)
  text=sp.check_output([F,'-v','error','-i',str(file),'-map','0:s','-f','webvtt','-']).decode()
  actual=list(rows(re.sub(r'(?<![:\d])(\d\d:\d\d\.\d\d\d)',r'00:\1',text)))
  exp=list(rows(cap.read_text()))
  assert len(exp)==len(actual)==meta['cues']
  for (a,b,l),(x,y,z) in zip(exp,actual):assert abs(a-x)<.003 and abs(b-y)<.003 and l.split()==z.split()
  assert exp[-1][1]<=meta['seconds']-2.98
  assert np.abs(np.array(grab(file,meta['seconds']-.4).resize((320,180)),float)-np.array(grab(prior,meta['seconds']-.4).resize((320,180)),float)).mean()<3
 meta.update(sha256=sha(out),master=sha(d/'review-v2.mp4'),prior=sha(prior),scenes=checks[str(i)],audioAndCaptionsMatchPrior=True)
 (B/(out.stem+'.json')).write_text(json.dumps(meta,indent=2)+'\n')
 print('Verified',i,meta['frames'],meta['cues'],flush=True)
def render(i):
 d,w,prior,out=files(i);start=time.time();n=compile(i)
 print('Drawing',i,n,flush=True)
 master=d/'review-v2.mp4'
 # Follow the shared title-card compositor, retaining the audio stream byte for byte.
 args=course_outro.ffmpeg_args(n,1920,1080)
 fc=args[args.index('-filter_complex')+1].split(';[1:a]')[0]
 with sp.Popen(['./draw','1920','0',str(n),'30'],cwd=w,stdout=sp.PIPE) as draw:
  sp.run([F,'-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080','-r','30','-i','pipe:0','-i',str(prior),*args[:args.index('-filter_complex')],'-filter_complex_threads','3','-filter_complex',fc,'-map','[v]','-map','1:a:0','-map','1:s:0','-map_metadata','1','-c:a','copy','-c:s','copy','-disposition:s:0','0','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:v','libx264','-preset','veryfast','-crf','17','-threads','4','-movflags','+faststart',str(master)],stdin=draw.stdout,check=True)
  assert draw.wait()==0
 print('Web',i,round(time.time()-start,1),flush=True)
 sp.run([F,'-v','error','-y','-i',str(master),'-map','0','-c:a','copy','-c:s','copy','-vf','scale=1280:720:flags=lanczos','-c:v','libx264','-crf','18','-preset','veryfast','-threads','4','-movflags','+faststart',str(out)],check=True)
 out.with_suffix('.en.vtt').write_bytes(prior.with_suffix('.en.vtt').read_bytes())
 qc(i);print('Done',i,round(time.time()-start,1),flush=True)
checks=json.loads((B/'checks.json').read_text())
if __name__=='__main__':
 for a in sys.argv[1:]:
  if a[0] in 'pf':sheet(int(a[1:]),checks[a[1:]],a[0]=='f')
  elif a.startswith('q'):qc(int(a[1:]))
  else:render(int(a))
