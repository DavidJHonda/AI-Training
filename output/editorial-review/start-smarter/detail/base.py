from pathlib import Path
import av, numpy as np, imageio_ffmpeg as ff, subprocess as sp,json,sys,os,re,hashlib,io,wave
from PIL import Image,ImageDraw
S=Path(__file__).resolve().parent; W=S.parent; A=W/'source'; E=W.parent; R=E.parents[1]; V=R/'output/start-smarter-animated'; F=ff.get_ffmpeg_exe()
tracker=(S/'tracker-original.html').read_text()
def records(t):return json.loads(t.split('cuts}=',1)[1].splitlines()[0].rstrip(';'))
films=[None]+records(tracker)['films'][:7]
def src(i):return S/'before'/Path(films[i]['src']).name
def dst(i):return S/src(i).name
def read(path):
 return np.frombuffer(sp.check_output([F,'-v','error','-i',str(path),'-vn','-f','f32le','-ar','48000','-ac','2','-']),np.float32).reshape(-1,2).copy()
def snd(i):return np.load(S/f'{i}.npy',mmap_mode='r')
def grab(p,t):
 with av.open(str(p)) as c:
  v=c.streams.video[0];v.thread_count=3;c.seek(int(t/v.time_base),stream=v)
  return next(fr for fr in c.decode(v) if fr.time>=t-.001).to_image()
def strip(pairs,name,w=270,n=4):
 h=round(w*9/16);m=Image.new("RGB",(n*w,h*((len(pairs)+n-1)//n)))
 for k,(file,t) in enumerate(pairs):
  img=grab(src(file) if type(file)==int else file,t).resize((w,h));ImageDraw.Draw(img).text((1,1),str(t),fill='yellow',stroke_width=2,stroke_fill='black')
  m.paste(img,(k%n*w,k//n*h))
 m.save(S/'checks'/f'{name}.jpg',quality=93)
if __name__=='__main__':
 for i in range(1,10):
  p=src(i) if i<8 else V/('why-learn-ai' if i==8 else 'learn-with-ai')/'source.wav'
  np.save(S/f'{i}.npy',read(p))
 strip([(i,t) for i,l in enumerate([[],[127,130,132,133],[77.5,78.5,108.3,109.5],[16.9,19.8,48.5,54,56.8,188,202,210],[45.9,46.6,46.9,47.3],[44.6,51,60,114,118,119],[85.3,89.3,163,166,173,177.5],[54.5,56.1,57.7,110.6,111.7,131.1,132,164]]) for t in l],"old")
