"""Big Upside review. Draw against the approved tracker clock, before the cut."""
from pathlib import Path
import sys, json, subprocess as sp, shutil
O=Path(__file__).resolve().parent
B=O.parent
sys.path.insert(0,str(B))
import build,check
from build import sha,rows,stamp,np,ff,R,E,V
slug='big-upside'
orig=build.work(39)
w=orig/'upside'
src=build.out(39)
movie=O/src.name
master=O/build.master(39).name
vtt=movie.with_suffix('.en.vtt')
first,last=4125,4404
delta=(last-first)/30

def prepare():
 w.mkdir(parents=True,exist_ok=True)
 captions=src.with_suffix('.en.vtt')
 assert sha(src)=='d86ccea29b492aeb4244a0468c9fa44344311d528e88f968804bee1c32eaf84d'
 assert sha(captions)=='0a75791c2cc1dc4a57ad7118a71d0e5af67ee51648e80702e21ceba29b6653ea'
 if not (orig/'audio.raw').exists():build.edit(39)
 assert sha(orig/'audio.raw')=='b10f721d86592dfdbdb635d3ef3e948bc263b7fea53ce11011317ebdb5caace4'
 a=np.fromfile(orig/'audio.raw',np.float32).reshape(-1,2)
 clock=np.arange(len(a)//1600,dtype=np.int32)
 assert len(clock)==5581
 x=np.vstack((a[:first*1600],a[last*1600:]))
 n=first*1600
 assert abs(x[n-480:n+480]).max()<.003
 fade=np.linspace(0,1,480)[:,None]
 x[n-480:n]*=fade[::-1];x[n:n+480]*=fade
 x.tofile(w/'audio.raw')
 c=np.r_[clock[:first],clock[last:]]
 c.tofile(w/'clock.bin')
 blocks=['WEBVTT']
 for (s,b,txt),block in zip(rows(captions),captions.read_text().strip().split('\n\n')[1:]):
  if s>=first/30 and b<=last/30:continue
  assert b<=first/30 or s>=last/30
  if s>=last/30:block=stamp(s-delta)+' --> '+stamp(b-delta)+'\n'+block.split('\n',1)[1]
  blocks.append(block)
 assert len(blocks)==45
 vtt.write_text('\n\n'.join(blocks)+'\n')
 meta=dict(id=39,slug=slug,title='Big Upside',source=sha(src),sourcePath=str(src.relative_to(R)),frames=len(c)+99,seconds=(len(c)+99)/30,cues=len(blocks)-1,joins=[[j,0] for j in (599,734,first,5218-(last-first))],edits=[dict(start=first/30,end=last/30,output=first/30,duration=0)])
 (w/'edit.json').write_text(json.dumps(meta,indent=2))
 # Match the phone display to the readout's actual level, including the pause.
 env=abs(a[134*48000:138*48000]).reshape(120,-1).max(axis=1)
 vals=np.convolve(np.clip((20*np.log10(env+1e-6)+47)/38,0,1),[.22,.56,.22],'same')
 (w/'voice.h').write_text('const double voice[]={'+','.join(f'{v:.4f}' for v in vals)+'};\n')

def compile_scene():
 if not (orig/'film.cpp').exists():build.prepare(39)
 for f in 'film.cpp studio.h shared.h hanoi.h draft.h render.h bar.png'.split():shutil.copyfile(orig/f,w/f)
 code=(B/'scenes.h').read_text().split('void scene(){')[0]
 (w/'scenes.h').write_text(code+'\n#include "voice.h"\n#include "upside.h"\n')
 sp.run(['clang++','-O3','-std=c++17','-ffast-math','-DID=39',*['-I'+str(x) for x in [w,O,B,build.O/slug,build.O,V]],'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation','film.cpp','-o','draw'],cwd=w,check=True)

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
 check.check(39)
 m=json.loads((w/'report.json').read_text())
 m['guardFrames']=sorted(set(m['guardFrames']+m['sceneCuts']))
 (w/'report.json').write_text(json.dumps(m,indent=2))
 check.guard(39)
 m['flags']=[k['frame'] for k in json.loads((w/'guard/transition-guard.json').read_text())['boundaries'] if not k['pass']]
 (O/'manifest.json').write_text(json.dumps(m,indent=2))
if __name__=='__main__':
 for mod in build,check:
  mod.work=lambda i:w;mod.src=lambda i:src;mod.out=lambda i:movie;mod.master=lambda i:master;mod.vtt=lambda i:vtt
 build.edit=build.prepare=lambda i:None
 if 'prepare' in sys.argv:prepare()
 if 'compile' in sys.argv:compile_scene()
 if 'render' in sys.argv:build.render(39)
 if 'verify' in sys.argv:validate()
 if 'preview' in sys.argv:preview(sys.argv[sys.argv.index('preview')+1:])
