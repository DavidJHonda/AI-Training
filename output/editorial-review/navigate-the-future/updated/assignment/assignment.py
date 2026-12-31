"""Work Changes. Source timestamps for retained speech and a separate clock for the recommendation."""
from pathlib import Path
import sys, json, subprocess as sp, shutil, textwrap
O=Path(__file__).resolve().parent
B=O.parent
sys.path.insert(0,str(B))
import build,check
from build import sha,rows,stamp,np,ff,R,E,V
slug='work-changes'
orig=build.work(42)
w=orig/'assignment'
src=build.out(42)
movie=O/src.name
master=O/build.master(42).name
vtt=movie.with_suffix('.en.vtt')
donor=R/'Prompts/work-changes-v7.mp4'
# Frame-exact intervals in the prior tracker. The last two spans surround the pickup.
spans=[(382,812),(1010,3076),(3289,4469),(4665,6256),(6306,6581),(6581,6873)]
def prepare():
 w.mkdir(exist_ok=True,parents=True)
 cap=src.with_suffix('.en.vtt')
 assert sha(src)=='f15bc2f6332e862199ea03305e7405b088a1c391ec802e28fba90e8a38bc4a1a'
 assert sha(cap)=='dfc7d2f2638f165891e9650078af81945ef944dbe590d5da879fb15704a08f95'
 assert sha(donor)=='f9d35b9faab6d947d8559d9d43e8d0e73022698a07431a1265d00b93fccca8e9'
 assert sha(orig/'audio.raw')=='d0c424bae8d5825a311bf3098372c6a30cb277e631c7af4f01a5e4dfe5ee94b6'
 raw=np.fromfile(orig/'audio.raw',np.float32).reshape(-1,2)
 assert np.corrcoef(raw[::40,0],build.audio(src)[:len(raw):40,0])[0,1]>.99
 data=[];clock=[];edits=[];out=0
 blocks=['WEBVTT'];prev=0
 def cue(s,h,t):
  nonlocal prev
  assert h>s and round(s*1000)>=round(prev*1000),(s,h,t,prev)
  prev=h
  if len(t)>42:
   cuts=[j for j,c in enumerate(t) if c==' ' and max(j,len(t)-j-1)<=43]
   j=min(cuts,key=lambda j:abs(j-len(t)/2)-(6 if t[j-1] in ',.!?' else 0))
   t=t[:j]+'\n'+t[j+1:]
  blocks.append(stamp(s)+' --> '+stamp(h)+'\n'+t)
 def append(audio,frames,path,start,gain=0):
  nonlocal out
  a=audio.copy()*10**(gain/20)
  assert len(a)==1600*len(frames)
  f=np.linspace(0,1,480)[:,None]
  a[:480]*=f;a[-480:]*=f[::-1]
  edits.append(dict(output=out/30,duration=len(frames)/30,donor=str(path.relative_to(R)) if path else None,start=start,end=start+len(frames)/30,gainDb=gain,sha=sha(path) if path else None))
  clock.append(frames);data.append(a);out+=len(frames)
 rr=list(rows(cap))
 def retain(l,h):
  for s,b,t in rr:
   if not l/30<=s<h/30:continue
   if s>=228.63:continue
   if t.startswith('Your manager comes'):t='Your manager comes to you and says,'
   if t.startswith('bad customer'):t='“We’re getting bad customer feedback on our new product.'
   if t.startswith('Read the last'):t+='”'
   if t.startswith('Your manager comes'):b=39.55
   if t.startswith('“We’re getting'):s=39.55
   if t.startswith('Your job becomes'):t='Your job becomes spot-checking those results'
   if t.startswith('results and investigating'):t='and investigating anything that looks wrong.'
   if t.startswith('and created that first'):
    cue((out-l)/30+s,(out-l)/30+133.21,'and created that first summary.')
    s=133.76;t='The second term is augment.'
   if t.startswith('This active comparison'):
    t='This active comparison is how you build your own expertise.';b=223.26
   if t.startswith('you are in school'):
    s=223.89;t='Right now, you are in school, which is the best environment in the world to practice this.'
   if t.startswith('Right now, you are in school'):
    cue((out-l)/30+s,(out-l)/30+225.53,'Right now, you are in school,')
    s=225.53;t='which is the best environment in the world to practice this.';b=228.98
   cue((out-l)/30+s,(out-l)/30+min(b,h/30),t)
  append(raw[1600*l:1600*h],np.arange(l,h),src,l/30)
 for l,h in spans[:-1]:retain(l,h)
 ins=out/30
 config=O/'pickup.json'
 if config.exists():
  spec=json.loads(config.read_text());p=R/spec['path']
  assert sha(p)==spec['sha']
  voice=build.audio(p)
  for a,b,t in spec['cues']:cue(ins+a,ins+b,t)
  pieces=[];pos=0
  for l,h in spec['trimSilence']:
   j,k=round(l*48000),round(h*48000)
   assert pos<j<k<len(voice) and abs(voice[j:k]).max()<.004
   pieces.append(voice[pos:j]);pos=k
  a=np.vstack([*pieces,voice[pos:]])
  lead=round(spec['lead']*48000)
  n=round((len(a)+lead+spec['tail']*48000)/1600)
  a=np.pad(a,((lead,n*1600-len(a)-lead),(0,0)))
  mapped=np.interp(np.arange(n)/30,spec['seconds'],spec['animation'])
  append(a,np.rint((300+mapped)*30),p,0,spec['gain'])
  edits[-1].update(end=len(voice)/48000,lead=spec['lead'],tail=spec['tail'],trimSilence=spec['trimSilence'])
 else:
  # Short, self-contained silent illustration in the review only. No substitute narration.
  n=387
  mapped=np.interp(np.arange(n)/30,[0,2.6,5.45,8.38,12.9],[0,4.15,8.9,15.41,22])
  append(np.zeros((n*1600,2),np.float32),np.rint((300+mapped)*30),None,0)
 resume=out/30
 retain(*spans[-1])
 closing=out/30
 cue(closing+.19,closing+1.95,'AI is changing the work you’ll do.')
 cue(closing+2.23,closing+3.77,'Now it’s on you to learn.')
 n=146
 voice=build.audio(donor)[15790*480:15790*480+n*1600]
 voice=voice[:round(3.94*48000)]
 append(np.pad(voice,((0,n*1600-len(voice)),(0,0))),np.arange(n)+12000,donor,157.9,1.85)
 edits[-1].update(end=161.84,silentHold=n/30-3.94)
 x=np.vstack(data);assert abs(x).max()<.97
 x.tofile(w/'audio.raw')
 np.concatenate(clock).astype(np.int32).tofile(w/'clock.bin')
 vtt.write_text('\n\n'.join(blocks)+'\n')
 meta=dict(id=42,slug=slug,title='Work Changes',source=sha(src),sourcePath=str(src.relative_to(R)),frames=out+99,seconds=(out+99)/30,cues=len(blocks)-1,joins=[[round(a['output']*30),0] for a in edits[1:]],edits=edits,pickup=config.exists(),insert=ins,resume=resume,closing=closing)
 (w/'edit.json').write_text(json.dumps(meta,indent=2))
 for a in edits:print('cut',a['output'],a['start'],a['end'])
 for a,b,t in rows(vtt):print(round(a,2),t)
def compile_scene():
 if not (orig/'film.cpp').exists():build.prepare(42)
 for f in 'film.cpp studio.h shared.h hanoi.h draft.h render.h bar.png'.split():shutil.copyfile(orig/f,w/f)
 code=(B/'scenes.h').read_text().split('void scene(){')[0]
 (w/'scenes.h').write_text(code+'\n#include "assignment.h"\n')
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
 times=[18.68,23.1,33.7,37.75,46.78,49.87,53.85,63,69.82,74.67,82.1,90.1,109.7,116.58,120.7,133.65,155.5,160.38,165,174,181.8,185.8,195.4,199,212,215.35,219.6,223.85,304.15,308.9,315.41,400,402.23]
 m["plannedFrames"]=sorted(set([int(np.where(c>=round(t*30))[0][0]) for t in times if t<300 or t>=400]+[int(np.where((c>=round(t*30))&(c<9800))[0][0]) for t in times if 300<=t<400]))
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
