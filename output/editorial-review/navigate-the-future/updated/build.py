"""Review exports built on the previous tracker media and caption clocks."""
from pathlib import Path
import sys,os,json,re,shutil,subprocess as sp,hashlib,time,textwrap,concurrent.futures as cf
import numpy as np, av,imageio_ffmpeg
from PIL import Image,ImageDraw
B=Path(__file__).resolve().parent;E=B.parents[1];R=E.parents[1];O=R/'output/navigate-the-future-animated'
W=R/'tmp/nav-revision';V=R/'scripts/video';sys.path.insert(0,str(V))
import course_outro
ff=imageio_ffmpeg.get_ffmpeg_exe()
S=E/'studio'
names=dict(enumerate('navigate-the-future-opener loudest-voices pace-of-change big-downside big-upside where-will-ai-land ai-agents work-changes where-ai-lives'.split(),35))
titles=dict(enumerate(['Navigate the Future','Loudest Voices','Pace of Change','Big Downside','Big Upside','Where Will AI Land?','AI Agents','Work Changes','Where AI Lives'],35))
prior=json.loads((B.parent/'manifest.json').read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def src(i):return B.parent/(names[i]+'.mp4')
def out(i):return B/src(i).name
def work(i):return W/str(i)
def vtt(i):return out(i).with_suffix('.en.vtt')
def master(i):return B/(names[i]+'-master-1080p.mp4')
def rows(p):
 def sec(x):
  h,m,s=x.split(':');return int(h)*3600+int(m)*60+float(s)
 for c in p.read_text().strip().split('\n\n')[1:]:
  t,*w=c.splitlines();yield (*map(sec,t.split(' --> ')),' '.join(w))
def stamp(t):
 n=round(t*1000);return f'00:{n//60000:02d}:{n//1000%60:02d}.{n%1000:03d}'
def render(i):
 edit(i);prepare(i);w=work(i);n=(w/'clock.bin').stat().st_size//4
 args=course_outro.ffmpeg_args(n,1920,1080,captions=vtt(i))
 print('drawing',i,time.ctime(),flush=True)
 with sp.Popen(['./draw','1920','0',str(n),'30'],stdout=sp.PIPE,cwd=w) as draw:
  sp.run([ff,'-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080','-r','30','-i','pipe:0','-f','f32le','-ar','48000','-ac','2','-i',w/'audio.raw','-filter_complex_threads','3',*args,'-c:v','libx264','-crf','17','-preset','veryfast','-threads','4','-c:a','aac','-b:a','224k','-disposition:s:0','0','-metadata:s:a:0','language=eng','-metadata:s:s:0','language=eng','-metadata:s:s:0','handler_name=English','-metadata','title='+titles[i]+' | Be Smarter Than the Tool','-movflags','+faststart',w/'master.mp4'],stdin=draw.stdout,check=True)
  assert draw.wait()==0
 sp.run([ff,'-v','error','-y','-i',w/'master.mp4','-map','0','-c:a','copy','-c:s','copy','-vf','scale=1280:720:flags=lanczos','-c:v','libx264','-crf','18','-preset','veryfast','-threads','4','-movflags','+faststart',w/'ready.mp4'],check=True)
 (w/'master.mp4').replace(master(i));(w/'ready.mp4').replace(out(i));print('ready',i,time.ctime(),flush=True)
def prepare(i):
 w=work(i);w.mkdir(parents=True,exist_ok=True)
 if not (w/'bar.png').exists():
  env=dict(os.environ,NODE_PATH=str(Path.home()/'.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules'))
  sp.run(['node',str(V/'render_title_bar.cjs'),'--footer',titles[i],str(w/'bar.png')],check=True,cwd=R,env=env)
 if i==37:shutil.copyfile(B/"dogs.png",w/"dogs.png")
 code=(S/'draw.cpp').read_text().split('#if SECTION')[0]
 code=code.replace('clip(x-2,y-z,min(w,tw(s,z,f))*sat((T-start)/dur)+4,z*2);','')
 code+='''
#include "numbered_heading.h"
namespace base{
#include "studio.h"
#include "toolkit.h"
#include "traps.h"
#include "lesson.h"
}
#include "scenes.h"
#include "render.h"
'''
 (w/'film.cpp').write_text(code)
 (w/'studio.h').write_text((O/'studio.h').read_text().replace('checks(649,36,ink,c==dark?grape:0x433a65);','').replace('clip(x-w*.5-2,y-z,w*ramp(t,dur)+5,z*2);',''))
 (w/'shared.h').write_text((S/'shared.h').read_text())
 (w/'hanoi.h').write_text((S/'hanoi.h').read_text().replace('../../../course-assets/',str(R)+'/course-assets/').replace('clip(0,80,1280,horizon-80)','clip(0,0,1280,horizon)'))
 a=(S/'future.h').read_text()
 for before,after in [
 ('ribbon(last?', 'if(last)ribbon(last?'),('path(-1,80);','path(-1,50);'),('double y=80+4*k','double y=50+4.22*k'),('lt(last?', 'if(T<131||last)lt(last?'),
 ('cap("STRUCTURAL BIOLOGY    /    CONCEPT MODEL",56,131,880,aqua);',''),('push(370,402);','push(338,419,1.21);'),('cap("ILLUSTRATIVE FOLD",131,651,520,muted);',''),
 ('push(335,395,1,-5)','push(335,422,.94,-5)'),('push(918,403+55*(1-e(130.9)),1)','push(918,427,.92)'),('pill("ILLUSTRATIVE FORECAST",341,147,502,navy,white,25);',''),
 ('stage("MARCH EXPENSES","ILLUSTRATIVE SPREADSHEET")','bg(deep,2,muted)'),('stage("INSIDE A DATA CENTER","ILLUSTRATION")','bg(deep,2,muted)'),('stage("COMPUTE  /  WORKED EXAMPLE","APPROXIMATE COUNTS")','bg(deep,2,muted)')]:
  a=a.replace(before,after)
 (w/'draft.h').write_text(a)
 r=(O/'render.h').read_text().replace('((r>>24)+(r>>16&255)-255)*.013','(int((r>>24)+(r>>16&255))-255)*.047').replace('push(0,80);','push(0,720);').replace('1280,80),bar','1280,56),bar').replace('j=w*(h/9);j<w*h','j=0;j<w*(h*664/720)').replace('int frames=', 'int clk[18000];auto f=fopen(argc>5?"preview.bin":"clock.bin","rb");int total=fread(clk,4,18000,f);fclose(f);int frames=').replace('T=atof(argv[2])+i/fps;push();scene();end();','T=clk[min(total-1,(int)round((atof(argv[2])+i/fps)*30))]/30.;push(0,-56);scene();end();')
 (w/'render.h').write_text(r)
 sp.run(['clang++','-O3','-std=c++17','-ffast-math','-DID='+str(i),*['-I'+str(x) for x in [w,B,O/names[i],O,V]],'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation','film.cpp','-o','draw'],cwd=w,check=True)
def preview(i):
 prepare(i)
 from edits import samples
 w=work(i);ts=samples[i]
 np.arange(11000,dtype='int32').tofile(w/'preview.bin')
 sheet=Image.new('RGB',(4*304,((len(ts)+3)//4)*171))
 for j,t in enumerate(ts):
  raw=sp.check_output(['./draw', '608',str(t),'1','30',"preview"],cwd=w)
  pic=Image.frombytes('RGB',(608,342),raw,'raw','BGRX').resize((304,171))
  ImageDraw.Draw(pic).text((0,0),str(t),fill='yellow',stroke_width=2,stroke_fill='black')
  sheet.paste(pic,(j%4*304,j//4*171))
 sheet.save(w/'preview.jpg',quality=92)
def audio(p):
 return np.frombuffer(sp.check_output([ff,'-v','error','-i',str(p),'-vn','-ar','48000','-ac','2','-f','f32le','-']),np.float32).reshape(-1,2)
def edit(i):
 from edits import edits,split
 p=src(i);w=work(i);w.mkdir(exist_ok=True,parents=True)
 assert sha(p)==prior[i-35]['sha256']
 with av.open(str(p)) as f:n=f.streams.video[0].frames-99
 a=audio(p)[:n*1600].copy();clock=np.arange(n,dtype=np.int32)
 rr=[list(x) for x in rows(p.with_suffix('.en.vtt'))]
 for t,phrase in split.get(i,[]):
  j=next(j for j,(s,b,txt) in enumerate(rr) if phrase in txt and s-1<t<b+1)
  s,b,txt=rr[j];l,r=txt.split(phrase,1)
  rr[j:j+1]=([[s,t,l.strip()]] if l.strip() else [])+[[t,b,phrase+r]]
 data=dict(id=i,slug=names[i],title=titles[i],source=sha(p),edits=[],joins=[])
 offset=0
 for u,v,*spec in sorted(edits[i]):
  lo=round(u*30)+offset;hi=round(v*30)+offset
  assert hi<=len(clock) and lo<=hi
  shot=dict(start=u,end=v,output=lo/30)
  if spec:
   path,start,stop,gain,captions=spec
   path=R/path
   k=round((stop-start)*30)
   add=audio(path)[round(start*48000):round(start*48000)+k*1600]*gain
   if i==40 and start==86.27:
    # Remove "Originally" and "just" to describe one use of early texting.
    # Keep the overall picture clock and add space between the sentences.
    donor=add.copy()
    def sample(t):return round((t-start)*48000)
    add[sample(88.46):sample(92.84)]=0
    shot['phrases']=[[89.22,89.407,88.81],[89.64,92.70,89.024]]
    for a1,a2,at in shot['phrases']:
     piece=donor[sample(a1):sample(a2)].copy()
     piece[:144]*=np.linspace(0,1,144)[:,None];piece[-144:]*=np.linspace(1,0,144)[:,None]
     add[sample(at):sample(at)+len(piece)]=piece
   assert len(add)==k*1600
   shot.update(donor=str(path.relative_to(R)),sha=sha(path),take=[start,stop],gain=gain)
   added=[[lo/30+s-start,lo/30+b-start,txt] for s,b,txt in captions]
  else:
   k=0;add=np.zeros((0,2),np.float32);added=[]
  if lo>0:a[lo*1600-480:lo*1600]*=np.linspace(1,0,480)[:,None]
  if hi<len(clock):a[hi*1600:hi*1600+480]*=np.linspace(0,1,480)[:,None]
  if k:add[:480]*=np.linspace(0,1,480)[:,None];add[-480:]*=np.linspace(1,0,480)[:,None]
  a=np.concatenate([a[:lo*1600],add,a[hi*1600:]])
  clock=np.concatenate([clock[:lo],np.linspace(round(u*30),round(v*30),k,endpoint=False).astype('int32'),clock[hi:]])
  delta=k-(hi-lo)
  rr=[[s,min(b,lo/30),txt] for s,b,txt in rr if (s+b)/2<lo/30]+added+[[max(s,hi/30)+delta/30,b+delta/30,txt] for s,b,txt in rr if (s+b)/2>=hi/30]
  if lo:data['joins'].append([lo,0])
  if k:data['joins'].append([lo+k,0])
  shot.update(duration=k/30);data['edits'].append(shot)
  offset+=delta
 if i==39:
  j=next(i for i,x in enumerate(rr) if x[2]=="cancer,")
  rr[j-1:j+1]=[[rr[j-1][0],17.85,"It can help scientists investigate diseases,"],[17.85,rr[j][1],"assist doctors in finding cancer,"]]
 for j,r in enumerate(rr):
  if i==36 and r[2].endswith("ideas behind AI"):r[2]+="."
  if r[2].startswith(('more powerful AI','the agent','you have','what you','when an answer','what happens','how to','young','he won')) and (j==0 or rr[j-1][2][-1] in '.!?'):r[2]=r[2][0].upper()+r[2][1:]
  if j and r[0]<rr[j-1][1]:rr[j-1][1]=r[0]
  assert r[1]-r[0]>.13,(i,r)
 assert len(a)==1600*len(clock) and (np.diff(clock)>=0).all()
 data.update(frames=len(clock)+99,seconds=(len(clock)+99)/30,cues=len(rr))
 def wrap(txt):
  return textwrap.fill(txt,42,break_long_words=False,break_on_hyphens=False)
 a.tofile(w/'audio.raw');clock.tofile(w/'clock.bin')
 vtt(i).write_text('WEBVTT\n\n'+'\n\n'.join(stamp(s)+' --> '+stamp(b)+'\n'+wrap(txt) for s,b,txt in rr)+'\n')
 (w/'edit.json').write_text(json.dumps(data,indent=2))
 print(i,len(clock),len(rr),flush=True)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(2) as pool:list(pool.map(globals()[sys.argv[1]],list(map(int,sys.argv[2:])) or names))
