"""Remove two seconds of room tone and the matching held question frames."""
from pathlib import Path
import json,sys,subprocess as sp,shutil
out=Path(__file__).resolve().parent
src=out.parent
sys.path.insert(0,str(src.parents[1]))
import build,check
from build import R,ff,sha,rows,stamp,audio,np,V
work=R/'tmp/nav-voyage/36'
w=work/'studio/short-pause';w.mkdir(parents=True,exist_ok=True)
movie=out/'loudest-voices.mp4';master=out/'loudest-voices-master-1080p.mp4';vtt=out/'loudest-voices.en.vtt'
m=json.loads((src/'manifest.json').read_text())
raw=work/'studio/full/audio.raw'
assert sha(raw)=='9451ba0e55800aaa5a204c613620cdc73556e0db59b615ada1953700513810d9'
assert sha(src/movie.name)==m['sha256']=='dc4e3dea2d6c373275f29a9f1a41250d7a99d335f285ff0a003b10a9108f40d7'
assert sha(src/vtt.name)==m['captions']
cut=88.2;skip=2
def shift(t):
 assert not cut<t<cut+skip
 return round(t-skip,6) if t>=cut+skip else t
def prepare():
 x=np.fromfile(raw,np.float32).reshape(-1,2)
 l,h=round(cut*48000),round((cut+skip)*48000)
 assert abs(x[l-480:h+480]).max()<.001
 y=np.vstack([x[:l],x[h:]])
 assert len(y)==(m['frames']-99-60)*1600
 y.tofile(w/'audio.raw')
 cues=(src/vtt.name).read_text().strip().split('\n\n')
 for i,(a,b,t) in enumerate(rows(src/vtt.name),1):
  cues[i]=stamp(shift(a))+' --> '+stamp(shift(b))+'\n'+cues[i].split('\n',1)[1]
 vtt.write_text('\n\n'.join(cues)+'\n')
 old=m['sha256']
 m.update(source=old,sourcePath=str((src/movie.name).relative_to(R)),pcmSource=sha(raw),priorSeconds=m['seconds'],frames=m['frames']-60,seconds=(m['frames']-60)/30,cutSeconds=[cut,cut+skip])
 for edit in m['edits']:edit['output']=shift(edit['output'])
 m['markers']={k:shift(v) for k,v in m['markers'].items()}
 m['joins']=sorted([[round(shift(n/30)*30),j] for n,j in m['joins']]+[[2646,0]])
 m['scenePlan']=sorted([[shift(t),label] for t,label in m['scenePlan']]+[[cut,'shorter pause']])
 m['retainedShift']['start']-=2;m['retainedShift']['end']-=2
 (w/'edit.json').write_text(json.dumps(m,indent=2))
 n=m['frames']-99
 np.arange(n,dtype=np.int32).tofile(w/'clock.bin')
 # Draw the exact two retained spans on the previous renderer's timeline.
 wrapper=w/'draw'
 wrapper.write_text('#!/bin/sh\nset -eu\ncd ../..\n./draw 1920 0 2646 30\nexec ./draw 1920 90.2 '+str(n-2646)+' 30\n')
 wrapper.chmod(0o755)
 build.work=lambda i:w
 build.out=lambda i:movie
 build.master=lambda i:master
 build.vtt=lambda i:vtt
 build.edit=build.prepare=lambda i:None
 build.render(36)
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
if __name__=='__main__':prepare();test()
