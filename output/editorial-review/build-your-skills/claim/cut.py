"""Critical Thinking • build from tracker 45. Authoring clock follows prior recording."""
from pathlib import Path
import sys,os,subprocess as sp,json
O=Path(__file__).resolve().parent;B=O.parent;BB=B.parent/'navigate-the-future/updated';sys.path.insert(0,str(BB))
import build,check
from build import R,E,V,ff,sha,rows,stamp,np
w=R/'tmp/skills-review/45';w.mkdir(parents=True,exist_ok=True)
slug='critical-thinking'
src=B/(slug+'.mp4');movie=O/src.name;vtt=movie.with_suffix('.en.vtt');master=O/(slug+'-master-1080p.mp4')
build.titles[45]='Critical Thinking';build.names[45]=slug
def prepare():
 assert sha(src)=='3db7e97fcd162d6df90a450ef65cdff89d2bfdeb81654eea27675757c6b66269'
 sub=src.with_suffix('.en.vtt')
 assert sha(sub)=='e0618b708610d39bccd7b81e45d7a8de9e9375967063d2361a95f8eb84515b41'
 base=build.audio(src);words=[]
 for block in sub.read_text().strip().split('\n\n')[1:]:
  line,*z=block.splitlines()
  a,b=[sum(float(p)*k for p,k in zip(t.split(':'),[3600,60,1])) for t in line.split(' --> ')]
  words.append((a,b,'\n'.join(z)))
 cues=[];tracks=[];clocks=[];joins=[];edits=[];n=0
 def segment(audio,a,b,low,high,subs,name,hold=None):
  nonlocal n
  length=round((b-a)*30);offset=n/30
  if n:joins.append([n,0])
  start=round(a*48000)
  s=audio[start:start+length*1600].copy() if audio is not None else np.zeros((length*1600,2),np.float32)
  assert len(s)==length*1600
  if n:s[:240]*=np.linspace(0,1,240)[:,None]
  s[-240:]*=np.linspace(1,0,240)[:,None]
  tracks.append(s)
  c=np.linspace(low*30,high*30,length,endpoint=False) if hold is None else np.interp(np.arange(length)/30,*hold)*30
  clocks.append(np.minimum(c.round(),np.ceil(high*30)-1).astype(np.int32))
  for l,h,t in subs:
   if a<=(l+h)/2<b:cues.append((offset+max(0,l-a),offset+min(length/30,h-a),t))
  edits.append(dict(source=name,start=a,end=b,position=offset,duration=length/30,scene=[low,high]))
  n+=length
 def old(a,b,shift=0):segment(base,a,b,a+shift,b+shift,words,str(src.relative_to(R)))
 old(0,55.5)
 old(64.70,94.9)
 old(96.03,116.70)
 def read_take(name):
  spec=json.loads((O/name).read_text())
  path=R/spec['path'];assert sha(path)==spec['sha256']
  raw=sp.check_output([ff,'-v','error','-i',path,'-af',spec['filters'],'-ar','48000','-ac','2','-f','f32le','-'])
  return spec,np.frombuffer(raw,np.float32).reshape(-1,2)
 config,voice=read_take('recordings.json')
 trust,take=read_take('trust.json')
 def pickup(i,low,high):
  p=config['parts'][i]
  segment(voice,p['start'],p['end'],low,high,p['cues'],config['path'],p['anchors'])
 pickup(0,116.70,124.29)
 old(124.29,137.09)
 segment(None,0,1,137.06,137.10,[],'One second pause')
 assert ' '.join(' '.join(z.split()) for x,y,z in trust['cues'])==' '.join((O/'TRUST.txt').read_text().split())
 # Soften a brief mouth click between “that” and “three”, away from either consonant.
 take=take.copy()
 i=int((14.155+.067)*48000);j=int((14.30+.067)*48000)
 take[i:j]*=np.interp(np.arange(j-i),[0,480,j-i-481,j-i-1],[1,.06,.06,1])[:,None]
 segment(take,0,665/30,137.1,137.1+665/30,trust['cues'],trust['path'])
 pickup(1,137.1+665/30,171.14)
 old(171.14,187.25)
 pickup(2,187.25,196.25)
 old(187.25,194.133333333,9)
 mix=np.vstack(tracks);clock=np.concatenate(clocks)
 assert len(clock)==n and np.diff(clock).min()>=0 and abs(mix).max()<=1.1
 assert all(y>x and (not j or cues[j-1][1]<=x+.0001) for j,(x,y,t) in enumerate(cues))
 vtt.write_text('WEBVTT\n\n'+'\n\n'.join(stamp(x)+' --> '+stamp(y)+'\n'+z for x,y,z in cues)+'\n')
 clock.tofile(w/'clock.bin');mix.tofile(w/'audio.raw')
 meta=dict(id=45,title=build.titles[45],slug=slug,source=sha(src),sourcePath=str(src.relative_to(R)),pickup=config,trust=trust,seconds=(n+99)/30,frames=n+99,cues=len(cues),joins=joins,edits=edits)
 (w/'edit.json').write_text(json.dumps(meta,indent=2))
 print(meta['seconds'],meta['cues'],joins,flush=True)
def compile_scene():
 if not (w/'bar.png').exists():sp.run(['node',str(V/'render_title_bar.cjs'),'--footer',build.titles[45],str(w/'bar.png')],check=True,cwd=R,env=dict(os.environ,NODE_PATH=str(Path.home()/'.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules')))
 code=(build.S/'draw.cpp').read_text().split('#if SECTION')[0]
 code+='\nvoid thoughtLines'+(BB/'scenes.h').read_text().split('void scene(){')[0].split('void thoughtLines',1)[1]
 (w/'film.cpp').write_text(code+'\n#include "claim.h"\n#include "render.h"\n')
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
 check.check(45)
 m=json.loads((w/'report.json').read_text())
 c=np.fromfile(w/'clock.bin',np.int32)
 times=[7.45,11.53,15.29,19.66,24.2,27.3,30.52,35.05,39.36,42.48,46.65,46.95,49.48,50.97,64.7,69.35,76.2,80,84.38,88.3,92.25,96.25,99.45,101.92,108.95,116.7,119.1,121.8,124.29,130.4,132.82,137.1,138.95,141.15,142.55,146.2,149.60,151.3,154.7,155.75,156.94,157.58,159.27,171.14,176.36,181.24,187.25,189.4,193.12,196.25,198.85]
 m['guardFrames']=sorted(set(m['guardFrames']+m['sceneCuts']+[int(np.searchsorted(c,round(t*30))) for t in times]))
 (w/'report.json').write_text(json.dumps(m,indent=2))
 check.guard(45)
 m['flags']=[k['frame'] for k in json.loads((w/'guard/transition-guard.json').read_text())['boundaries'] if not k['pass']]
 (O/'manifest.json').write_text(json.dumps(m,indent=2))
if __name__=='__main__':
 for mod in build,check:
  mod.work=lambda i:w;mod.src=lambda i:src;mod.out=lambda i:movie;mod.master=lambda i:master;mod.vtt=lambda i:vtt
 build.edit=build.prepare=lambda i:None
 if 'prepare' in sys.argv:prepare()
 if 'compile' in sys.argv:compile_scene()
 if 'render' in sys.argv:build.render(45)
 if 'verify' in sys.argv:validate()
 if 'preview' in sys.argv:preview(sys.argv[sys.argv.index('preview')+1:])
