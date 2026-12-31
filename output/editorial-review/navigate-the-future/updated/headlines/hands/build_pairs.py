"""Use the original artwork through the question and render five new comparisons."""
from pathlib import Path
import sys, json, subprocess as sp,shutil
out=Path(__file__).resolve().parent
D=out.parent
src=D/'narration-2/short-pause'
sys.path.insert(0,str(D.parent))
import build,check
from build import R,S,V,O,ff,sha,rows,stamp,audio,np
from PIL import Image
work=R/'tmp/nav-voyage/36'
w=work/'studio/hands';w.mkdir(parents=True,exist_ok=True)
movie=out/'loudest-voices.mp4';master=out/'loudest-voices-master-1080p.mp4';vtt=out/'loudest-voices.en.vtt'
m=json.loads((src/'manifest.json').read_text())
raw=work/'studio/short-pause/audio.raw'
assert sha(raw)=='bd70c84e91cb85bc832615a5197d2fa2196a784056e0da407cfa5c7ccdb0ed61'
assert sha(src/movie.name)==m['sha256']=='606cdee808b4299b0d5b171692445d9e5dc3e506d989a1f388522f34baa1f4b9'
assert sha(src/vtt.name)==m['captions']
def compile_pairs():
 for name in ['bar.png','dario.jpg','geoff.jpg','timeline.h']:shutil.copyfile(work/name,w/name)
 original=(D/'headlines.h').read_text()
 header=original[:original.index('void microphone(')]+'}\n#include "pairs.h"\n'+original[original.index('void scene(){'):]
 header=header.replace('else if(T<at::poster)','else if(T<at::act)').replace('else if(T<at::close)poster();','else if(T<at::close)inhand::compare(T-2);')
 (w/'hands.h').write_text(header)
 cpp=(work/'film.cpp').read_text().replace('#include "headlines.h"','#include "hands.h"').replace('i/fps;push();scene();','i/fps;if(T>=88.2)T+=2;if(T>=105.63332)T+=100./30;push();scene();')
 (w/'film.cpp').write_text(cpp)
 sp.run(['clang++','-O3','-std=c++17','-ffast-math',*['-I'+str(x) for x in [w,out,D,S,O,V]],'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation','film.cpp','-o','draw'],cwd=w,check=True)
def preview():
 compile_pairs()
 sheet=Image.new('RGB',(2*624,5*351))
 for j,t in enumerate([105.1,109.6,114.06,117.9,121.6,125,128.9,133.6,139.6,143.6]):
  data=sp.check_output(['./draw','1248',str(t),'1','30'],cwd=w)
  sheet.paste(Image.frombytes('RGB',(1248,702),data,'raw','BGRX').resize((624,351)),(j%2*624,j//2*351))
 sheet.save(w/'shots.jpg',quality=93)
def render():
 compile_pairs()
 x=np.fromfile(raw,np.float32).reshape(-1,2)
 l,h=3109*1600,3209*1600
 assert abs(x[l-960:l+960]).max()<.001 and abs(x[h-960:h+960]).max()<.001
 y=np.vstack([x[:l],x[h:]])
 y[l-288:l]*=np.linspace(1,0,288)[:,None]
 y[l:l+288]*=np.linspace(0,1,288)[:,None]
 y.tofile(w/'audio.raw')
 delta=100/30
 n=len(y)//1600
 assert n+99==m['frames']-100
 np.arange(n,dtype=np.int32).tofile(w/'clock.bin')
 # Split cues on the change of comparison and each change of side.
 import textwrap
 parts=(src/vtt.name).read_text().strip().split('\n\n')
 assert 'poster' in parts[30]
 cues=parts[:30]
 def cue(a,b,text):
  cues.append(stamp(a-delta)+' --> '+stamp(b-delta)+'\n'+textwrap.fill(text,43,break_long_words=False))
 for j,(a,b,t) in enumerate(rows(src/vtt.name),1):
  if j<=30:continue
  if j==33:
   cue(a,115.49,'in a subject you actually care about.')
   cue(116.01,b,"You can't control how quickly AI changes.")
  elif j==37:
   cue(a,133.91,'You have no say in how other people use AI,')
   cue(134.25,137.94,'but you have complete agency over how you choose to use it,')
  elif j==38:cue(138.38,b,'and how you work alongside others.')
  else:cue(a,b,t)
 vtt.write_text('\n\n'.join(cues)+'\n')
 assert ' '.join(t for a,b,t in rows(vtt))==' '.join(t for a,b,t in rows(src/vtt.name) if 'poster' not in t)
 assert max(len(c.splitlines()) for c in cues)==3
 def newclock(t):return round(t-delta,5)
 edges=[(t,k) for t,k in m['scenePlan'] if t<103.28]
 for j,(t,a) in enumerate(zip([107.06,115.94,123.34,130.64,140.6],[110.52,118.64,126.29,134.23,144.59]),1):
  edges.extend([(newclock(t),'pair'+str(j)),(newclock(a),'choice'+str(j))])
 edges+=[(newclock(t),k) for t,k in m['scenePlan'] if t>=148.31]
 m['markers']={k:v for k,v in m['markers'].items() if v<103.28}
 m['markers'].update({k:t for t,k in edges if t>103.28 and k!='scene'})
 m.update(source=sha(src/movie.name),sourcePath=str((src/movie.name).relative_to(R)),pcmSource=sha(raw),priorSeconds=m['seconds'],frames=n+99,seconds=(n+99)/30,cues=len(cues)-1,cutSeconds=[l/48000,h/48000],edits=m['edits'][:-1],scenePlan=edges,joins=[[round(t*30),0] for t,k in edges if k!='scene']+[[3109,0]])
 m['art']['pairs.h']=sha(out/'pairs.h')
 (w/'edit.json').write_text(json.dumps(m,indent=2))
 build.work=lambda i:w
 build.out=lambda i:movie
 build.master=lambda i:master
 build.vtt=lambda i:vtt
 build.edit=build.prepare=lambda i:None
 build.render(36)
 test()
def test():
 check.work=lambda i:w
 check.src=lambda i:src/movie.name
 check.out=lambda i:movie
 check.master=lambda i:master
 check.vtt=lambda i:vtt
 check.check(36)
 t=json.loads((w/'report.json').read_text())
 sp.run([sys.executable,V/'transition_guard.py',movie,'--outdir',w/'guard','--handle','9',*[v for ts,label in t['scenePlan'] for v in ['--boundary',str(round(ts*30))+':'+label]]],stdout=sp.DEVNULL,check=True)
 a=json.loads((w/'guard/transition-guard.json').read_text())
 assert len(a['boundaries'])==len(t['scenePlan']) and a['decoded_frames']==t['frames']
 t.update(guardFrames=[b['frame'] for b in a['boundaries']],flags=[b for b in a['boundaries'] if not b['pass']])
 def packets(p):return sp.check_output([ff,'-v','error','-i',p,'-map','0:a','-c','copy','-f','hash','-']).decode().strip()
 t['audioPackets']=packets(movie)
 assert packets(master)==t['audioPackets']
 y=audio(movie)
 assert abs(y[(t['frames']-99)*1600:]).max()<.0001 and abs(y).max()<1
 z=y[86*48000:90*48000,0].reshape(-1,240)
 b=np.where(np.mean(z*z,axis=1)>.0001)[0]*.005+86
 pause=round(min(b[b>88])-max(b[b<88])-.005,3)
 assert .94<=pause<=1.06,pause
 t['questionPause']=float(pause)
 (out/'manifest.json').write_text(json.dumps(t,indent=2)+'\n')
 print('New hash, pause, flags',t['sha256'],pause,t['flags'])
if __name__=='__main__':globals()[sys.argv[1]]()
