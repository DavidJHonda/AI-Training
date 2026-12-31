"""AI Agents review. Draw against the approved tracker clock, before the cut."""
from pathlib import Path
import sys, json, subprocess as sp, shutil
O=Path(__file__).resolve().parent
B=O.parent
sys.path.insert(0,str(B))
import build,check
from build import sha,rows,stamp,np,ff,R,E,V
slug='ai-agents'
orig=build.work(41)
w=orig/'agents'
src=build.out(41)
movie=O/src.name
master=O/build.master(41).name
vtt=movie.with_suffix('.en.vtt')
# Frame numbers and graphics use the previous tracker cut's clock.
cuts=[(1785,1998),(3322,3514)]
def newframe(j):
 return j+17-sum(max(0,min(j,b)-a) for a,b in cuts)
def prepare():
 w.mkdir(parents=True,exist_ok=True)
 captions=src.with_suffix('.en.vtt')
 assert sha(src)=='3bf62846409514218d2293b179220e34812cb71c7f1a14412c6755290feb8645'
 assert sha(captions)=='d93b3a3bbe19de8ed462e80081d0c29b0350f46c94d2518f081b5bb51c20512e'
 if not (orig/'audio.raw').exists():build.edit(41)
 assert sha(orig/'audio.raw')=='7ff60e622f4d10f3da5201fd6d8caa826a229d4b95043506ffe37aa3b4bd3c03'
 a=np.fromfile(orig/'audio.raw',np.float32).reshape(-1,1600,2)
 assert len(a)==4441
 c=np.array([j for j in range(len(a)) if all(j<l or j>=r for l,r in cuts)],np.int32)
 donor=R/'Prompts/AI-Agents-Narration.wav'
 assert sha(donor)=='a01774a5b8418670f702bcaab12d21d661aebc0864abf143a272544d5ebf8239'
 # Match the adjacent voice, with a soft knee on only the highest transients.
 voice=build.audio(donor)*10**(3.45/20)
 hi=np.abs(voice)>.73
 voice[hi]=np.sign(voice[hi])*(.73+.08*np.tanh((abs(voice[hi])-.73)/.08))
 first=np.zeros((420*1600,2),np.float32)
 assert len(voice)==660000
 first[11200:11200+len(voice)]=voice
 x=np.vstack([first,a[c[403:]].reshape(-1,2)])
 c=np.r_[np.arange(-17,403,dtype=np.int32),c[403:]]
 assert len(x)==1600*len(c)
 for start,stop in cuts:
  n=newframe(start)*1600
  assert abs(x[n-480:n+480]).max()<.003
  fade=np.linspace(0,1,480)[:,None]
  x[n-480:n]*=fade[::-1];x[n:n+480]*=fade
 x.tofile(w/'audio.raw')
 c.tofile(w/'clock.bin')
 blocks=['WEBVTT']
 opening=[(.23,2.59,"You can ask AI how to fix a problem."),
 (2.86,5.86,"Or, you can ask it to fix\nthe problem for you."),
 (6.18,8.1,"That’s what an AI agent does."),
 (8.51,10.94,"You give it a goal, and it can\nplan the steps"),
 (10.94,13.88,"and use the tools you allow\nto get the job done.")]
 assert ' '.join(' '.join(line.split()) for _,_,line in opening)==' '.join((R/'gemini-notebook/ai-agents/OPENING.txt').read_text().split())
 for s,b,text in opening:blocks.append(stamp(s)+' --> '+stamp(b)+'\n'+text)
 for (s,b,txt),block in zip(rows(captions),captions.read_text().strip().split('\n\n')[1:]):
  if b<=403/30:continue
  if any(s>=l/30 and b<=r/30 for l,r in cuts):continue
  assert all(b<=l/30 or s>=r/30 for l,r in cuts)
  blocks.append(stamp(newframe(s*30)/30)+' --> '+stamp(newframe(b*30)/30)+'\n'+block.split('\n',1)[1])
 assert len(blocks)==40
 vtt.write_text('\n\n'.join(blocks)+'\n')
 meta=dict(id=41,slug=slug,title='AI Agents',source=sha(src),sourcePath=str(src.relative_to(R)),frames=len(c)+99,seconds=(len(c)+99)/30,cues=len(blocks)-1,joins=[[newframe(j),0] for j in [403,1785,3322,3645,4219]],edits=[dict(start=0,end=403/30,output=0,duration=14,donor=str(donor.relative_to(R)),sha=sha(donor),lead=7/30,gainDb=3.45)]+[dict(start=l/30,end=r/30,output=newframe(l)/30,duration=0) for l,r in cuts])
 (w/'edit.json').write_text(json.dumps(meta,indent=2))

def compile_scene():
 if not (orig/'film.cpp').exists():build.prepare(41)
 for f in 'film.cpp studio.h shared.h hanoi.h draft.h render.h bar.png'.split():shutil.copyfile(orig/f,w/f)
 code=(B/'scenes.h').read_text().split('void scene(){')[0]
 (w/'scenes.h').write_text(code+'\n#include "agents.h"\n')
 sp.run(['clang++','-O3','-std=c++17','-ffast-math','-DID=41',*['-I'+str(x) for x in [w,O,B,build.O/slug,build.O,V]],'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation','film.cpp','-o','draw'],cwd=w,check=True)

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
 check.check(41)
 m=json.loads((w/'report.json').read_text())
 m['guardFrames']=sorted(set(m['guardFrames']+m['sceneCuts']))
 (w/'report.json').write_text(json.dumps(m,indent=2))
 check.guard(41)
 m['flags']=[k['frame'] for k in json.loads((w/'guard/transition-guard.json').read_text())['boundaries'] if not k['pass']]
 (O/'manifest.json').write_text(json.dumps(m,indent=2))
if __name__=='__main__':
 for mod in build,check:
  mod.work=lambda i:w;mod.src=lambda i:src;mod.out=lambda i:movie;mod.master=lambda i:master;mod.vtt=lambda i:vtt
 build.edit=build.prepare=lambda i:None
 if 'prepare' in sys.argv:prepare()
 if 'compile' in sys.argv:compile_scene()
 if 'render' in sys.argv:build.render(41)
 if 'verify' in sys.argv:validate()
 if 'preview' in sys.argv:preview(sys.argv[sys.argv.index('preview')+1:])
