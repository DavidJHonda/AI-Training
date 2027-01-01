"""Where AI Lives. Only write the local neighborhood review version."""
from pathlib import Path
import sys,json,shutil,subprocess as sp
O=Path(__file__).resolve().parent
B=O.parent
sys.path.insert(0,str(B))
import build,check
from build import np,ff,R,E,V,rows,stamp,sha
slug='where-ai-lives'
orig=build.work(43)
w=orig/O.name
w.mkdir(exist_ok=True,parents=True)
src=B/(slug+'.mp4')
movie=O/src.name
master=O/build.master(43).name
vtt=movie.with_suffix('.en.vtt')
donor=R/'Prompts/where-ai-lives-2.mp4'
hall=R/'course-assets/where-ai-lives/where-ai-lives-data-center.jpg'
def prepare():
 assert sha(src)=='8e812257450709114e2f543885bb00397cf5eef5dd95888970f3e38b3f553cbb'
 assert sha(src.with_suffix('.en.vtt'))=='ce2303eab18ca80d70d0bb06a5dcb55e1b20ee6e7210b4247e69bc35ac4e002f'
 assert sha(donor)=='cb67eb97a4282b0faa56b0a736e7f8c73ef4d8fff45e7f46fb984e0257f09660'
 if not (orig/'audio.raw').exists():build.edit(43)
 base=np.fromfile(orig/'audio.raw',np.float32).reshape(-1,2)
 assert len(base)==6800*1600 and np.corrcoef(base[::25,0],build.audio(src)[:len(base):25,0])[0,1]>.99
 audio=build.audio(donor)
 speech=list(rows(src.with_suffix('.en.vtt')))
 # Rebalance cues at the sentence break, then pull back from the rack to the full site.
 j=next(i for i,r in enumerate(speech) if 'The biggest AI data centers' in r[2])
 assert speech[j][2].startswith('to run many calculations')
 speech[j:j+1]=[(132.813,135.52,'to run many calculations at once.'),(135.94,137.65,'The biggest AI data centers cover')]
 speech[j+2]=(137.65,speech[j+2][1],speech[j+2][2])
 alt=[
 (25.8,27.7,'When you hear the phrase “the cloud,”'),
 (27.7,30.65,'it really just means computers connected over the internet,'),
 (30.78,33.43,'holding your files and running programs on your behalf.'),
 (34.26,37.77,'Now, imagine you share that same spreadsheet with ChatGPT'),
 (38.08,39.84,'and type a prompt asking,'),
 (40.18,42.2,'“Why did my expenses jump in March?”'),
 (43.08,46.67,'Keeping a copy of your spreadsheet on a server is a relatively simple job,'),
 (47.13,50.67,'but when AI analyzes data and writes a custom answer,'),
 (50.74,52.67,'it relies on complex mathematics.'),
 (53.67,56.58,'Doing that math requires drastically more computing power'),
 (56.58,58.23,'than simply storing a file.'),
 (70.36,71.57,'To write that answer,'),
 (71.58,74.53,'AI processes text in chunks called tokens.'),
 (75.13,77.72,'It represents every single token as a vector,'),
 (77.91,80.56,'a long row of numbers capturing its baseline meaning.')]
 tracks=[];frames=[];cues=[];edits=[];joins=[];n=0
 def add(p,a,cc,l,h,start,stop=None,gain=1):
  nonlocal n
  low=round(l*48000);num=round((h-l)*30)
  z=a[low:low+num*1600].copy()*gain
  assert len(z)==num*1600
  if n:
   joins.append([n,0])
   z[:288]*=np.linspace(0,1,288)[:,None]
  z[-288:]*=np.linspace(1,0,288)[:,None]
  tracks.append(z)
  clk=round(start*30)+np.arange(num) if stop is None else np.linspace(start*30,stop*30,num,endpoint=False)
  frames.append(clk.round().astype(np.int32))
  for u,v,line in cc:
   if l<=(u+v)/2<h:cues.append([n/30+max(u-l,0),n/30+min(v-l,num/30),line])
  edits.append(dict(donor=str(p.relative_to(R)),sha=sha(p),start=l,end=h,gain=gain,output=n/30,duration=num/30))
  n+=num
 def old(l,h):add(src,base,speech,l,h,l)
 old(0,13.67)
 add(donor,audio,alt,25.37,58.52,13.67,gain=1.37)
 add(donor,audio,alt,69.97,80.87,n/30,gain=1.37)
 old(74,135.70)
 add(src,base,speech,142,150.30,135.70)
 add(src,base,speech,135.70,142,144)
 # Hold the full campus for one second after “a small city.”
 add(src,np.zeros((30*1600,2),np.float32),[],0,1,150.30-1/30,150.30-1/30)
 edits[-1]={'pause':1,'output':(n-30)/30}
 old(150.30,153.50)
 add(src,np.zeros((14*1600,2),np.float32),[],0,14/30,153.5,153.5)
 edits[-1]={'pause':14/30,'output':(n-14)/30}
 old(153.50,173.97)
 pickup=R/'Prompts/where-ai-lives-narration.wav'
 assert sha(pickup)=='911d173b63ffb4ab9bb23f94bdad03ba160c518bcb70bb06143f5f5f429b43fd'
 chain=('asetrate=25008,aresample=48000,highpass=f=68,equalizer=f=175:t=q:w=1:g=-1.1,'
        'equalizer=f=3450:t=q:w=1:g=1.7,aformat=channel_layouts=stereo,volume=5.2dB,'
        'alimiter=limit=0.87:attack=5:release=65:level=0:latency=1')
 a=np.frombuffer(sp.check_output([ff,'-v','error','-i',pickup,'-af',chain,'-ac','2','-ar','48000','-f','f32le','-']),np.float32).reshape(-1,2)
 # Soften the breath between “water” and “may.”
 u=np.arange(len(a))/48000
 a=a.copy();a*=1-.65*np.interp(u,[2.66,2.72,2.99,3.055],[0,1,1,0])[:,None]
 pad=np.zeros((11200,2),np.float32)
 z=np.vstack((pad,a,pad))
 add(pickup,z,[(.22,3.27,"Even a cooling system that reuses water"),(3.30,5.86,"may need fresh water to replace what evaporates.")],0,6.17,173.97,180.23)
 edits[-1].update(start=0,end=5.97,filters=chain,lead=len(pad)/48000)
 pickup=True
 old(180.23,200.10)
 old(6254/30,6800/30)
 clock=np.concatenate(frames);mix=np.vstack(tracks)
 assert abs(mix).max()<.99 and np.diff(clock).min()>=0
 def wrap(t):
  if len(t)<=42:return t
  j=min([i for i,q in enumerate(t) if q==' ' and max(i,len(t)-i-1)<=42],key=lambda i:abs(i-len(t)/2)-(8 if t[i-1]==',' else 0))
  return t[:j]+'\n'+t[j+1:]
 for j,(l,h,t) in enumerate(cues):
  assert h>l and (not j or cues[j-1][1]<=l+.00001),t
 vtt.write_text('WEBVTT\n\n'+'\n\n'.join(stamp(l)+' --> '+stamp(h)+'\n'+wrap(t) for l,h,t in cues)+'\n')
 for x in (84.63,86.2,150.3,153.3,222.7,225.43):joins.append([int(np.searchsorted(clock,round(x*30))),0])
 mix.tofile(w/'audio.raw');clock.tofile(w/'clock.bin')
 meta=dict(id=43,title='Where AI Lives',slug=slug,source=sha(src),sourcePath=str(src.relative_to(R)),image=sha(hall),seconds=(n+99)/30,frames=n+99,cues=len(cues),joins=sorted(joins),edits=edits,pickup=pickup)
 (w/'edit.json').write_text(json.dumps(meta,indent=2))
 print(n,meta['seconds'],len(cues),abs(mix).max(),flush=True)
def compile_scene():
 if not (orig/'film.cpp').exists():build.prepare(43)
 shutil.copyfile(hall,w/'hall.jpg')
 for f in 'film.cpp studio.h shared.h hanoi.h draft.h render.h bar.png'.split():shutil.copyfile(orig/f,w/f)
 code=(B/'scenes.h').read_text().split('void scene(){')[0]
 (w/'scenes.h').write_text(code+'\n#include "neighborhood.h"\n')
 sp.run(['clang++','-O3','-std=c++17','-ffast-math','-DID=43',*['-I'+str(x) for x in [w,O,B,build.O/slug,build.O,V]],'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation','film.cpp','-o','draw'],cwd=w,check=True)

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
 check.check(43)
 m=json.loads((w/'report.json').read_text())
 c=np.fromfile(w/'clock.bin',np.int32)
 times=[11,22.5,35.6,46.8,52.8,74,84.65,89.4,95.4,108.75,114.4,125,130.5,135.7,139.4,144,146.35,150.3,153.65,160,164.75,174,180.37,190.7,197,208.5,219.4,222.85]
 m['guardFrames']=sorted(set(m['guardFrames']+m['sceneCuts']+[int(np.searchsorted(c,round(t*30))) for t in times]))
 (w/'report.json').write_text(json.dumps(m,indent=2))
 check.guard(43)
 m['flags']=[k['frame'] for k in json.loads((w/'guard/transition-guard.json').read_text())['boundaries'] if not k['pass']]
 (O/'manifest.json').write_text(json.dumps(m,indent=2))
if __name__=='__main__':
 for mod in build,check:
  mod.work=lambda i:w;mod.src=lambda i:src;mod.out=lambda i:movie;mod.master=lambda i:master;mod.vtt=lambda i:vtt
 build.edit=build.prepare=lambda i:None
 if 'prepare' in sys.argv:prepare()
 if 'compile' in sys.argv:compile_scene()
 if 'render' in sys.argv:build.render(43)
 if 'verify' in sys.argv:validate()
 if 'preview' in sys.argv:preview(sys.argv[sys.argv.index('preview')+1:])
