from pathlib import Path
import sys,json,shutil,subprocess as sp,textwrap,math
O=Path(__file__).resolve().parent
B=O.parent;sys.path.insert(0,str(B))
import build,check
from build import R,E,V,ff,sha,rows,stamp,np
orig=build.W/'38';w=orig/'safety'
src=B/'big-downside.mp4';movie=O/src.name;master=O/'big-downside-master-1080p.mp4';vtt=movie.with_suffix('.en.vtt')
slug='big-downside'
def sound():
 w.mkdir(exist_ok=True,parents=True)
 for p,h in [(src,'aa2f4f189a0dab490c565853bb33f2debbf54fefd1785f01b86e388d9fc7bae2'),(orig/'audio.raw','2a3a348454055af13ccb977801b1271787dbc2551d4d312a3bf7c4099808c509'),(src.with_suffix('.en.vtt'),'294f96d9ea464e20e897b2068cce9cbe8f813e2a0cb05c3329cac141ee94fc63')]:
  assert sha(p)==h,p
 a=np.fromfile(orig/'audio.raw',np.float32).reshape(-1,2)
 assert len(a)==7375*1600
 captions=list(rows(src.with_suffix('.en.vtt')))
 def split(start,at,end,x,y):
  j=next(i for i,(s,b,t) in enumerate(captions) if s==start)
  assert x+' '+y==captions[j][2]
  captions[j:j+1]=[(start,at,x),(at,end,y)]
 split(128.007,130.55,132.287,'making it sound exactly like the person you know.','Step 3 is the attack.')
 split(140.587,142.78,145.467,'right now to help your loved one.','If this happens to you, the defense is simple.')
 first=next(j for j,(s,b,t) in enumerate(captions) if abs(s-189.229)<.001)
 captions[first:first+3]=[(189.229,191.82,'First, the assignment. Solve cybersecurity'),(191.82,193.82,'challenges inside the test environment.'),(196.42,198.58,'They discovered unauthorized ways to communicate,')]
 j=next(j for j,(s,b,t) in enumerate(captions) if abs(s-240.167)<.001)
 captions[j:]=[(240.167,242.62,'More powerful AI. Higher stakes.'),(242.74,244.42,'Safety has to keep up.')]
 # Inputs and donor handles on the 30 fps edit grid, with sample fades in measured silences.
 plan=[(4490,4662,None,0,0,1,[]),
 (5820,5885,6,8997,9102,1.09,[(.25,3.22,'Hundreds of these agents collaborated to cheat the grading system.')]),
 (6356,6509,4,7323,7488,1.07,[(.28,2.48,'To find these flaws before they cause harm,'),(2.82,5.19,'companies employ specialized red teams.')])]
 donors={6:'f8917e04dc20995973d8f7d9db529d02a7c2586d5b47a291a0b929bed0e70e39',4:'c2662f47727f844cccd14b6fdb80d7b5fc3fb7c88a2d059c1c737a1b8a58f8be'}
 m=dict(id=38,slug=slug,title='Big Downside',source=sha(src),sourcePath=str(src.relative_to(R)),priorSeconds=7474/30,edits=[],joins=[[3305,0],[3366,0]])
 delta=0;clock=np.arange(7375,dtype=np.int32)
 for lo,hi,r,u,v,gain,extra in plan:
  k=v-u; i=lo+delta;j=hi+delta
  info=dict(start=lo/30,end=hi/30,output=i/30,duration=k/30)
  add=np.zeros((0,2),np.float32)
  if r:
   p=R/f'Prompts/big-downside-{r}.mp4';assert sha(p)==donors[r]
   add=build.audio(p)[u*1600:v*1600].copy()*gain
   assert np.abs(add).max()<1
   info.update(donor=str(p.relative_to(R)),sha=donors[r],take=[u/30,v/30],gain=gain)
  fade=np.linspace(0,1,480)[:,None]
  for part in [a[:i*1600][-480:],a[j*1600:][:480],add[:480],add[-480:]]:
   if len(part):assert np.sqrt(np.mean(part**2))<.01
  a[i*1600-480:i*1600]*=fade[::-1];a[j*1600:j*1600+480]*=fade
  if k:add[:480]*=fade;add[-480:]*=fade[::-1]
  a=np.vstack((a[:i*1600],add,a[j*1600:]))
  clock=np.r_[clock[:i],np.linspace(lo,hi,k,endpoint=False).astype(np.int32),clock[j:]]
  d=(k-(j-i))/30
  captions=[x for x in captions if x[1]<=i/30]+[(i/30+s,i/30+b,t) for s,b,t in extra]+[(s+d,b+d,t) for s,b,t in captions if s>=j/30]
  delta+=k-(hi-lo);m['edits'].append(info);m['joins'].append([i,0])
  if k:m['joins'].append([i+k,0])
 assert len(a)==1600*len(clock)
 m['joins'].append([7205+delta,0])
 m.update(frames=len(clock)+99,seconds=(len(clock)+99)/30,cues=len(captions))
 a.tofile(w/'audio.raw');clock.tofile(w/'clock.bin')
 vtt.write_text('WEBVTT\n\n'+'\n\n'.join(stamp(s)+' --> '+stamp(b)+'\n'+textwrap.fill(t,42,break_long_words=False,break_on_hyphens=False) for s,b,t in captions)+'\n')
 assert all(0<b-s and (j==0 or s>=captions[j-1][1]-.001) for j,(s,b,t) in enumerate(captions))
 (w/'edit.json').write_text(json.dumps(m,indent=2))
 sp.run([ff,'-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i',w/'audio.raw','-c:a','pcm_s16le',w/'mix.wav'],check=True)
 print(m['seconds'],m['cues'],m['edits'])
def compile_scene():
 for f in 'film.cpp studio.h shared.h hanoi.h draft.h render.h bar.png'.split():shutil.copyfile(orig/f,w/f)
 code=(B/'scenes.h').read_text().split('void scene(){')[0]
 (w/'scenes.h').write_text(code+'\n#include "safety.h"\n')
 sp.run(['clang++','-O3','-std=c++17','-ffast-math','-DID=38',*['-I'+str(x) for x in [w,O,B,build.O/slug,build.O,V]],'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation','film.cpp','-o','draw'],cwd=w,check=True)
def validate():
 check.check(38)
 m=json.loads((w/'report.json').read_text())
 m['guardFrames']=sorted(set(m['guardFrames']+m['sceneCuts']))
 (w/'report.json').write_text(json.dumps(m,indent=2))
 check.guard(38)
 m['flags']=[k['frame'] for k in json.loads((w/'guard/transition-guard.json').read_text())['boundaries'] if not k['pass']]
 (O/'manifest.json').write_text(json.dumps(m,indent=2))
if __name__=='__main__':
 for mod in build,check:
  mod.work=lambda i:w;mod.src=lambda i:src;mod.out=lambda i:movie;mod.master=lambda i:master;mod.vtt=lambda i:vtt
 build.edit=build.prepare=lambda i:None
 if 'sound' in sys.argv:sound()
 if 'compile' in sys.argv:compile_scene()
 if 'render' in sys.argv:build.render(38)
 if 'verify' in sys.argv:validate()
