"""Work Changes · replace the delivery exercise with two ways to build judgment."""
from pathlib import Path
import sys, json, subprocess as sp, shutil
O=Path(__file__).resolve().parent
B=O.parent
sys.path.insert(0,str(B))
import build,check
from build import sha,rows,stamp,np,ff,R,E,V
slug='work-changes'
orig=build.work(42)
w=orig/'knowledge'
src=B/'assignment'/'work-changes.mp4'
movie=O/src.name
master=O/build.master(42).name
vtt=movie.with_suffix('.en.vtt')
donor=R/'Prompts/work-changes-narration-2.wav'
rate=1.036
chain=('aresample=48000,asetrate=49728,aresample=48000,highpass=f=74,'
       'equalizer=f=164:t=q:w=0.87:g=-0.8,equalizer=f=1200:t=q:w=1:g=-1.4,'
       'equalizer=f=3150:t=q:w=0.9:g=1.9,equalizer=f=7600:t=q:w=1.2:g=-0.7,'
       'volume=4.4dB,alimiter=limit=0.865:attack=5:release=70:level=0:latency=1')
def prepare():
 w.mkdir(exist_ok=True,parents=True)
 cap=src.with_suffix('.en.vtt');base=orig/'assignment'
 assert sha(src)=='d402d04e54a759a571b4e1204e3fb61ef1aff8a5bff69441744215fd28809fbe'
 assert sha(cap)=='ee7acce50986558e74ff39ddc5f8e8fb2dad6f03b29af6a717147165eb54f493'
 assert sha(donor)=='0ee30cb62cf149291368db2888039ebc6b4cb91ad66a80fd06cb354bb1e5ee5d'
 assert sha(base/'audio.raw')=='8b8cd9293c0ccdadff99bb52e58b6150b3c07af742442db3e6daac82cc29630e'
 assert sha(base/'clock.bin')=='3bbc709b47c32b45f09c9db68d2a361a34e5391a1ce06dd1109f7e8f4c0c6a36'
 n=4866
 a=np.fromfile(base/'audio.raw',np.float32).reshape(-1,2)[:n*1600].copy()
 a[-480:]*=np.linspace(1,0,480)[:,None]
 z=np.frombuffer(sp.check_output([ff,'-v','error','-i',donor,'-af','aformat=channel_layouts=stereo,'+chain,'-ar','48000','-ac','2','-f','f32le','-']),np.float32).reshape(-1,2).copy()
 z[:96]*=np.linspace(0,1,96)[:,None];z[-480:]*=np.linspace(1,0,480)[:,None]
 lead=9;out=n+lead+round(len(z)/1600)+26
 mix=np.vstack((a,np.zeros((lead*1600,2),np.float32),z,np.zeros(((out-n-lead)*1600-len(z),2),np.float32)))
 assert abs(mix).max()<.97
 mix.tofile(w/'audio.raw')
 ins=n/30
 def at(t):return ins+lead/30+t/rate
 time=np.r_[np.fromfile(base/'clock.bin',np.int32)[:n],np.rint((300+(np.arange(out-n)-lead)*rate/30)*30)].astype(np.int32)
 time.tofile(w/'clock.bin')
 cues=[(a,b,t) for a,b,t in rows(cap) if b<ins]
 text=[(0,2.13,'So how do you build that knowledge?'),
 (2.58,6.18,'On the job, use some of the time AI saves you to learn.'),
 (6.43,8.39,'Read some of those customer reviews yourself.'),
 (8.67,10.37,'Find out what customers care about.'),
 (10.68,14.52,'That’s how you develop the judgment you’ll need to make good recommendations.'),
 (15.05,16.85,'But you don’t have to wait until your first job'),(16.85,18.49,'to start building that knowledge.'),
 (18.67,20.43,'The more you learn in school today,'),
 (20.54,23.11,'the better prepared you’ll be to work with AI tomorrow.'),
 (23.71,25.97,'AI is changing the work you’ll do.'),
 (26.43,28.1,'Now it’s on you to learn.')]
 blocks=cap.read_text().strip().split('\n\n')[:len(cues)+1]
 for l,h,t in text:
  if len(t)>42:
   j=min([i for i,q in enumerate(t) if q==' ' and max(i,len(t)-i-1)<=42],key=lambda i:abs(i-len(t)/2)-(10 if t[i-1]==',' else 0))
   t=t[:j]+'\n'+t[j+1:]
  blocks.append(stamp(at(l))+' --> '+stamp(at(h))+'\n'+t)
 vtt.write_text('\n\n'.join(blocks)+'\n')
 joins=[j for j in json.loads((src.parent/'manifest.json').read_text())['joins'] if j[0]<n]+[[n,0]]
 edits=[dict(output=0,duration=ins,donor=str(src.relative_to(R)),start=0,end=ins,sha=sha(src)),dict(output=ins,duration=out/30-ins,donor=str(donor.relative_to(R)),start=0,end=len(build.audio(donor))/48000,sha=sha(donor),lead=lead/30,rate=rate,filters=chain)]
 m=dict(id=42,slug=slug,title='Work Changes',source=sha(src),sourcePath=str(src.relative_to(R)),frames=out+99,seconds=(out+99)/30,cues=len(blocks)-1,joins=joins,edits=edits,pickup=True,insert=ins,closing=at(23.71))
 (w/'edit.json').write_text(json.dumps(m,indent=2))
 print(m['seconds'],m['cues'],abs(z).max(),len(z)/48000)
def compile_scene():
 if not (orig/'film.cpp').exists():build.prepare(42)
 for f in 'film.cpp studio.h shared.h hanoi.h draft.h render.h bar.png'.split():shutil.copyfile(orig/f,w/f)
 code=(B/'scenes.h').read_text().split('void scene(){')[0]
 (w/'scenes.h').write_text(code+'\n#include "knowledge.h"\n')
 sp.run(['clang++','-O3','-std=c++17','-ffast-math','-DID=42',*['-I'+str(x) for x in [w,O,B,build.O/slug,build.O,V]],'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation','film.cpp','-o','draw'],cwd=w,check=True)

def preview(times):
 from PIL import Image,ImageDraw
 ts=list(map(float,times))
 np.array([round(t*30) for t in ts],np.int32).tofile(w/'preview.bin')
 cols=min(3,len(ts));width=384;h=216
 sheet=Image.new('RGB',(width*cols,((len(ts)+cols-1)//cols)*h))
 raw=sp.check_output(['./draw','768','0',str(len(ts)),'30','preview'],cwd=w)
 for j,t in enumerate(ts):
  pic=Image.frombytes('RGB',(768,432),raw[j*768*432*4:(j+1)*768*432*4],'raw','BGRX').resize((width,h),Image.Resampling.LANCZOS)
  ImageDraw.Draw(pic).text((1,1),str(t),fill='yellow',stroke_width=1,stroke_fill='black')
  sheet.paste(pic,(j%cols*width,j//cols*h))
 sheet.save(w/'preview.jpg',quality=95)

def validate():
 check.check(42)
 m=json.loads((w/'report.json').read_text())
 c=np.fromfile(w/"clock.bin",np.int32)
 times=[18.68,23.1,33.7,37.75,46.78,49.87,53.85,63,69.82,74.67,82.1,90.1,109.7,116.58,120.7,133.65,155.5,160.38,165,174,181.8,185.8,299.69,302.58,306.43,308.67,310.68,315.05,318.67,323.71,326.43]
 m["plannedFrames"]=sorted(set([int(np.where(c>=round(t*30))[0][0]) for t in times if t<299]+[int(np.where((c>=round(t*30))&(c<10000))[0][0]) for t in times if 299<=t<400]))
 m['guardFrames']=sorted(set(m['guardFrames']+m['sceneCuts']+m['plannedFrames']))
 (w/'report.json').write_text(json.dumps(m,indent=2))
 check.guard(42)
 m['flags']=[k['frame'] for k in json.loads((w/'guard/transition-guard.json').read_text())['boundaries'] if not k['pass']]
 (O/'manifest.json').write_text(json.dumps(m,indent=2))
if __name__=='__main__':
 for mod in build,check:
  mod.work=lambda i:w;mod.src=lambda i:src;mod.out=lambda i:movie;mod.master=lambda i:master;mod.vtt=lambda i:vtt
 build.edit=build.prepare=lambda i:None
 if 'prepare' in sys.argv:prepare()
 if 'compile' in sys.argv:compile_scene()
 if 'render' in sys.argv:build.render(42)
 if 'verify' in sys.argv:validate()
 if 'preview' in sys.argv:preview(sys.argv[sys.argv.index('preview')+1:])
