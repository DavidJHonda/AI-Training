"""Honesty and Privacy. The base is the fully narrated tracker cut, before the three pickups."""
from pathlib import Path
import sys,os,json,subprocess as sp
O=Path(__file__).resolve().parent;B=O.parent
sys.path.insert(0,str(B))
import narrated as parent,cut,build,check
from cut import R,V,ff,sha,np,stamp,rows,slug
from captions import balanced
w=parent.w/'rules';w.mkdir(exist_ok=True,parents=True)
src=parent.movie
assert sha(src)=='2ea43e91a2d11cb6e0248111d7354d7684e18c645722167745dd9e5e6f2bdff9'
assert sha(parent.vtt)==json.loads((B/'manifest.json').read_text())['captions']
def compile_scene():
 cut.w=w
 cut.compile_scene()
 p=w/'film.cpp'
 s=p.read_text().replace('#include "privacy.h"', '#define scene baseline\n#include "privacy.h"\n#undef scene\n#include "decisions.h"')
 p.write_text(s)
 sp.run(['clang++','-O3','-std=c++17','-ffast-math',*['-I'+str(x) for x in [w,O,B,cut.S,V]],'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation','film.cpp','-o','draw'],cwd=w,check=True)
if __name__=='__main__' and 'compile' in sys.argv:
 compile_scene()
 cut.preview([1,5.3,7.7,26.4,301.6,363.5,368.5,377.2,381.8,452,455,463])

scripts=[
 [(0.14,"So, how should you use AI in school?")],
 [(0.12,"Even when your teacher allows AI,"),
  (2.05,"you’re still responsible for the work."),
  (4.95,"Make sure you understand it well enough"),
  (7.55,"to explain the ideas and choices yourself."),
  (10.92,"And keep a record of how you used AI."),
  (13.67,"Save your drafts, sources, and AI conversations"),
  (17.31,"so you can explain what you did and where AI helped."),
  (22.58,"If your name is on the work, you own how it was made.")],
 [(0.15,"First, what does AI actually need?"),
  (3.04,"If you want to know what score you need on your physics final,"),
  (6.25,"AI needs just three things."),
  (8.56,"Your current grade, your goal,"),
  (11.68,"and how much the final counts toward your grade.")]
]
assert [' '.join(x for t,x in group) for group in scripts]==(O/'PICKUPS.txt').read_text().strip().split('\n\n')
scripts.append([
 (0.0,"First, check the rules."),
 (1.95,"AI help may be allowed in one class and prohibited in another."),
 (6.23,"Check the policy and disclose your use."),
 (9.22,"So what’s acceptable?"),
 (10.91,"When your teacher allows it,"),
 (12.30,"use AI to learn, practice, get feedback,"),
 (15.45,"or improve your own work."),
 (17.70,"And what’s unacceptable?"),
 (19.32,"Submitting AI-generated work as your own"),
 (22.08,"or using AI when the assignment prohibits it.")
])
assert ' '.join(s for t,s in scripts[-1])==' '.join((O/'SCHOOL.txt').read_text().split())
def assemble(takes=None):
 # Recreate the source mix from the originals if the preceding take isn't cached.
 if not (parent.w/'audio.raw').exists() or not (parent.w/'clock.bin').exists():parent.prepare()
 old=np.fromfile(parent.w/'audio.raw',np.float32).reshape(-1,2)
 clock=np.fromfile(parent.w/'clock.bin',np.int32)
 assert len(old)==5790*1600 and len(clock)==5790
 prev=list(rows(parent.vtt))
 audio=[];ts=[];cues=[];edits=[];n=0
 def part(name,x,c,captions,origin=None):
  nonlocal n
  assert len(x)==len(c)*1600
  y=x.copy()
  if n:y[:192]*=np.linspace(0,1,192)[:,None]
  y[-192:]*=np.linspace(1,0,192)[:,None]
  audio.append(y);ts.append(c)
  edits.append(dict(name=name,frame=n,start=n/30,source=origin,frames=len(c)))
  for a,b,s in captions:cues.append((a+n/30,b+n/30,s))
  n+=len(c)
 def retain(i,j):
  c=clock[i:j].copy()
  if i==2637:c=np.maximum(c,2637)
  if j==3637:c=np.minimum(c,3662)
  if i==4204:
   # The recording starts six frames before the financial aid illustration.
   # Start on question 2 and resume the unmodified animation as soon as it catches up.
   aid=round((105.1+37.3)*30)
   c=np.maximum(c,aid)
  part('retained',old[i*1600:j*1600],c,[(a-i/30,b-i/30,s) for a,b,s in prev if i<=(a+b)*15<j],i/30)
 def new(k,design,dur):
  length=round(dur*30)
  if takes:
   x,anchor=takes[k];length=len(x)//1600
   times=np.interp(np.arange(length)/30,*zip(*anchor))
   onsets=np.interp([t for t,s in scripts[k]],*zip(*[(b,a) for a,b in anchor]))
  else:
   times=np.arange(length)/30;x=np.zeros((length*1600,2),np.float32)
   onsets=[t for t,s in scripts[k]]
  if k==3:onsets=[t+.10 for t,s in scripts[k]]
  ends=list(onsets[1:])+[length/30-.24]
  part('pickup '+str(k+1),x,round(design*30)+np.rint(times*30).astype(np.int32),[(a,b-.07,s) for a,b,(_,s) in zip(onsets,ends,scripts[k])])
 retain(0,665)
 part('one second total pause',np.zeros((22*1600,2),np.float32),np.full(22,664,dtype=np.int32),[])
 # Skip the learning comparison, keeping the approved pause before the school question.
 new(0,300,3.4)
 new(3,600,25)
 # Existing 0.30 s tail and 0.29 s lead leave 12 frames for a one-second beat.
 part('Hold the three school rules',np.zeros((12*1600,2),np.float32),np.full(12,18749,dtype=np.int32),[])
 new(1,360,26.8)
 retain(2637,3637)
 new(2,450,15.9)
 retain(4204,5790)
 assert all(0<=a<b and (not j or cues[j-1][1]<=a) for j,(a,b,s) in enumerate(cues))
 vtt=O/('honesty-and-privacy.en.vtt' if takes else 'preview.en.vtt')
 vtt.write_text('WEBVTT\n\n'+'\n\n'.join(stamp(a)+' --> '+stamp(b)+'\n'+balanced(s) for a,b,s in cues)+'\n')
 np.concatenate(ts).tofile(w/'clock.bin');np.vstack(audio).tofile(w/'audio.raw')
 m=dict(id=46,title='Honesty & Privacy',slug=slug,source=sha(src),sourcePath=str(src.relative_to(R)),frames=n+99,seconds=(n+99)/30,cues=len(cues),edits=edits,joins=[[k['frame'],0] for k in edits[1:]],pending=not bool(takes))
 (w/'edit.json').write_text(json.dumps(m,indent=2))
 print(m['seconds'],[(part['name'],round(part['start'],2)) for part in edits],flush=True)
 return n,vtt
def draft():
 n,vtt=assemble()
 with sp.Popen(['./draw','1280','0',str(n),'30'],stdout=sp.PIPE,cwd=w) as draw:
  sp.run([ff,'-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1280x720','-r','30','-i','pipe:0','-f','f32le','-ar','48000','-ac','2','-i',w/'audio.raw','-filter_complex_threads','3',*build.course_outro.ffmpeg_args(n,1280,720,captions=vtt),'-c:v','libx264','-crf','17','-preset','veryfast','-threads','5','-c:a','aac','-b:a','192k','-metadata:s:s:0','language=eng','-metadata','title=Honesty & Privacy • three pickups pending','-movflags','+faststart',w/'preview.mp4'],stdin=draw.stdout,check=True)
  assert draw.wait()==0
 (w/'preview.mp4').replace(O/'preview.mp4')
if __name__=='__main__' and 'preview' in sys.argv:draft()
