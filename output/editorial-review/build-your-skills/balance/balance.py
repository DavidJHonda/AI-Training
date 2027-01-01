"""Build Your Skills • tracker #44. Run prepare compile render verify, then register.py."""
from pathlib import Path
import sys,os,json,shutil,subprocess as sp
O=Path(__file__).resolve().parent;B=O.parent;BB=B.parent/'navigate-the-future/updated';sys.path.insert(0,str(BB))
import build,check
from build import R,E,V,ff,sha,rows,stamp,np
w=R/'tmp/skills-review/44/balance'; w.mkdir(parents=True,exist_ok=True)
src=B/'build-your-skills-opener.mp4';movie=O/src.name;vtt=movie.with_suffix('.en.vtt');master=O/'build-your-skills-opener-master-1080p.mp4';donor=R/'Prompts/navigate-opener-narration.wav'
build.titles[44]='Build Your Skills';build.names[44]=src.stem
read=[
(0,1.26,"Think about your first bike."),
(1.52,3.54,"You probably outgrew it years ago."),
(3.91,5.87,"But did you outgrow your balance?"),
(6.55,7.85,"That skill stayed with you."),
(8.29,9.76,"It helped you ride your next bike."),
(10.19,12.68,"It even helped when you tried ice skating."),
(13.10,14.72,"Nobody could give you balance."),
(15.02,16.08,"You had to build it."),
(16.56,18.45,"The same idea applies to AI."),
(19.15,20.93,"Imagine you’re writing a history essay."),
(21.27,23.57,"You ask AI to challenge your argument."),
(23.95,25.29,"It asks you a question"),
(25.29,27.10,"that makes you reconsider what you’ve written."),
(27.85,30,"Now, here’s the interesting part."),
(30.43,31.93,"The next time you’re writing an essay,"),
(31.93,33.93,"you might ask yourself that same question."),
(34.47,35.98,"Without AI."),
(36.28,37.98,"In this section, you’ll use AI"),
(37.98,39.61,"to practice thinking carefully,"),
(39.70,41.99,"working with others, finding new ideas,"),
(42.24,43.50,"and staying curious."),
(43.95,46.1,"These are skills you’ll take with you to school,"),
(46.30,49,"to work, and into everyday life.")]
def prepare():
 assert sha(src)=='3e77ad29e69ef491c0edcb3cd722e4b43c023655db4c6bdcab194f82f8b92788'
 assert sha(donor)=='45c4962162b6b1ac634bc09bba06f018064198f08027c16a9eadd3865db85250'
 chain='highpass=f=65,aformat=channel_layouts=stereo,volume=4.1dB,alimiter=limit=0.87:attack=5:release=70:level=0:latency=1'
 new=np.frombuffer(sp.check_output([ff,'-v','error','-i',donor,'-af',chain,'-ar','48000','-ac','2','-f','f32le','-']),np.float32).reshape(-1,2)
 old=build.audio(src);tracks=[];frames=[];joins=[];cues=[];edits=[];n=0
 def add(p,sound,a,b,words,before=0,after=0):
  nonlocal n
  u=sound[round(a*48000):round(b*48000)].copy()
  if p==src:u=np.clip(u,-.98,.98)
  fade=np.linspace(0,1,240)[:,None];u[:240]*=fade;u[-240:]*=fade[::-1]
  m=(len(u)+1599)//1600
  if n:joins.append([n,0])
  tracks.append(np.pad(u,((before*1600,(m+after)*1600-len(u)),(0,0))))
  frames.append(np.pad(np.arange(m,dtype=np.int32)+round(a*30),(before,after),mode='edge'))
  offset=(n+before)/30-a
  for l,h,t in words:cues.append((l+offset,h+offset,t))
  edits.append(dict(path=str(p.relative_to(R)),start=a,end=b,position=(n+before)/30,offset=offset))
  n+=m+after+before
 add(donor,new,0,len(new)/48000,read,6,15)
 add(src,old,59.55,66.55,[(59.73,62.87,"This section will help you answer three specific questions."),(63.32,66.03,"What will set me apart in a world with AI?")],after=6)
 add(src,old,68.06,70.91,[(68.21,70.32,"What skills should I start building now?")],after=8)
 add(src,old,72.445,81.66,[(72.46,76.31,"How can I use AI effectively and responsibly in my future work?"),(76.76,78.18,"The tools will change."),(78.36,80.28,"The skills are yours to keep.")])
 clock=np.concatenate(frames);mix=np.vstack(tracks)
 assert len(mix)==1600*n and abs(mix).max()<.99 and np.diff(clock).min()>=0
 def wrap(t):
  if len(t)<=42:return t
  j=min([i for i,q in enumerate(t) if q==' ' and max(i,len(t)-i-1)<=42],key=lambda i:abs(i-len(t)/2)-(8 if t[i-1]==',' else 0))
  return t[:j]+'\n'+t[j+1:]
 for j,(l,h,t) in enumerate(cues):
  assert h>l and (not j or cues[j-1][1]<=l+.00001),t
 vtt.write_text('WEBVTT\n\n'+'\n\n'.join(stamp(l)+' --> '+stamp(h)+'\n'+wrap(t) for l,h,t in cues)+'\n')
 mix.tofile(w/'audio.raw');clock.tofile(w/'clock.bin')
 meta=dict(id=44,title=build.titles[44],slug=src.stem,source=sha(src),sourcePath=str(src.relative_to(R)),pickup=sha(donor),filters=chain,seconds=(n+99)/30,frames=n+99,cues=len(cues),joins=joins,edits=edits)
 (w/'edit.json').write_text(json.dumps(meta,indent=2))
 print(n,meta['seconds'],len(cues),abs(mix).max(),edits,flush=True)
def compile_scene():
 if not (w/'bar.png').exists():sp.run(['node',str(V/'render_title_bar.cjs'),'--footer',build.titles[44],str(w/'bar.png')],check=True,cwd=R,env=dict(os.environ,NODE_PATH=str(Path.home()/'.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules')))
 code=(build.S/'draw.cpp').read_text().split('#if SECTION')[0]
 code+='\nvoid thoughtLines'+(BB/'scenes.h').read_text().split('void scene(){')[0].split('void thoughtLines',1)[1]
 (w/'film.cpp').write_text(code+'\n#include "balance.h"\n#include "render.h"\n')
 r=(build.O/'render.h').read_text().replace('((r>>24)+(r>>16&255)-255)*.013','(int((r>>24)+(r>>16&255))-255)*.047').replace('push(0,80);','push(0,720);').replace('1280,80),bar','1280,56),bar').replace('j=w*(h/9);j<w*h','j=0;j<w*(h*664/720)').replace('int frames=', 'int clk[18000];auto f=fopen(argc>5?"preview.bin":"clock.bin","rb");int total=fread(clk,4,18000,f);fclose(f);int frames=').replace('T=atof(argv[2])+i/fps;push();scene();end();','T=clk[min(total-1,(int)round((atof(argv[2])+i/fps)*30))]/30.;push(0,-56);scene();end();')
 (w/'render.h').write_text(r)
 sp.run(['clang++','-O3','-std=c++17','-ffast-math',*['-I'+str(x) for x in [w,O,build.O,build.S,V]],'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation','film.cpp','-o','draw'],cwd=w,check=True)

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
 check.check(44)
 m=json.loads((w/'report.json').read_text())
 c=np.fromfile(w/'clock.bin',np.int32)
 times=[1.55,3.9,6.5,8.3,10.2,13.1,15,16.55,19.1,21.25,23.95,26,27.85,30.4,32,34.47,36.27,39.7,40.8,42.2,43.95,46.3,47.2,62.9,63.3,68.2,72.46,76.75,78.37]
 m['guardFrames']=sorted(set(m['guardFrames']+m['sceneCuts']+[int(np.searchsorted(c,round(t*30))) for t in times]))
 (w/'report.json').write_text(json.dumps(m,indent=2))
 check.guard(44)
 m['flags']=[k['frame'] for k in json.loads((w/'guard/transition-guard.json').read_text())['boundaries'] if not k['pass']]
 (O/'manifest.json').write_text(json.dumps(m,indent=2))
if __name__=='__main__':
 for mod in build,check:
  mod.work=lambda i:w;mod.src=lambda i:src;mod.out=lambda i:movie;mod.master=lambda i:master;mod.vtt=lambda i:vtt
 build.edit=build.prepare=lambda i:None
 if 'prepare' in sys.argv:prepare()
 if 'compile' in sys.argv:compile_scene()
 if 'render' in sys.argv:build.render(44)
 if 'verify' in sys.argv:validate()
 if 'preview' in sys.argv:preview(sys.argv[sys.argv.index('preview')+1:])
