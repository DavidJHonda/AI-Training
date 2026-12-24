from pathlib import Path
import av, numpy as np,imageio_ffmpeg as ff,os,re,json,subprocess as sp,sys,time,math,shutil,hashlib,io
from PIL import Image,ImageDraw
S=Path(__file__).resolve().parent;E=S.parent;R=E.parents[1];F=ff.get_ffmpeg_exe()
h=(S/'original.html').read_text()
def meta(x):return json.loads(x.split('cuts}=',1)[1].splitlines()[0].rstrip(';'))
films=[None]+meta(h)['films']
nc=json.loads(h.split('const narrationCuts = ',1)[1].split(';\n',1)[0])
def src(i):return (E/films[i]['src']).resolve()
def group(i):return films[i]['g'].lower().replace(' ','-')
def dst(i):return E/group(i)/src(i).name
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def clock(s):
 a,b,c=s.split(':');return int(a)*3600+int(b)*60+float(c)
def stamp(t):
 n=round(t*1000);return f'00:{n//60000:02d}:{n//1000%60:02d}.{n%1000:03d}'
def rows(vtt):
 for r in vtt.strip().split('\n\n')[1:]:
  tm,w=r.split('\n',1)
  yield (*map(clock,tm.split(' --> ')),w)
def script(i,a=0,b=999):
 print(i,films[i]['title'])
 print(' '.join(f'{x:.1f} '+w.replace('\n',' ') for x,y,w in rows(films[i]['vtt']) if y>a and x<b))
def grab(f,t):
 with av.open(str(f)) as c:
  v=c.streams.video[0];v.thread_count=3;c.seek(int(t/v.time_base),stream=v)
  return next(fr for fr in c.decode(v) if fr.time>=t-.001).to_image()
def sheet(pairs,label,w=280,n=4,art=None):
 H=round(w*9/16);im=Image.new('RGB',(w*n,H*((len(pairs)+n-1)//n)))
 for k,(i,t) in enumerate(pairs):
  pic=(art(i,t) if art else grab(src(i),t)).resize((w,H));ImageDraw.Draw(pic).text((0,0),f'{i}:{t}',fill='yellow',stroke_width=2,stroke_fill='black');im.paste(pic,(k%n*w,k//n*H))
 im.save(S/(label+'.jpg'),quality=94)
def track(i):
 x=np.frombuffer(sp.check_output([F,'-v','error','-i',str(src(i)),'-vn','-f','f32le','-ar','48000','-ac','2','-']),np.float32).reshape(-1,2).copy()
 return x
def compact(a,b):
 for i in range(a,b+1):
  print(i,' '.join(str(t)+' '+s[:80] for _,t,s,c in nc.get(str(i),[]) if c=='Recommended change'))
if __name__=='__main__':
 for i in range(17,54):
  f=src(i);assert f.exists()
  with av.open(str(f)) as c:
   v=c.streams.video[0];print(i,group(i),v.width,v.average_rate,v.frames,films[i]['vtt'].strip()==f.with_suffix('.en.vtt').read_text().strip())
  pic=grab(f,7).resize((1280,720));pic.crop((0,0,1280,80)).save(str(i)+'.png')
  (S/f'{i}.txt').write_text('\n'.join(f'{a:.3f} {b:.3f} '+w.replace('\n',' ') for a,b,w in rows(films[i]['vtt'])))
  dst(i).parent.mkdir(exist_ok=True)
 compact(17,53)
