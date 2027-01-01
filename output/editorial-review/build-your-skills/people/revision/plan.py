"""Assemble a provisional animation. Align these cue boundaries to the new take before mixing."""
from pathlib import Path
import sys,shutil,json,subprocess as sp
import numpy as np
here=Path(__file__).resolve().parent
base=here.parent/'conversation'
sys.path.insert(0,str(base))
import create
w=create.w.parent/'revision'
w.mkdir(exist_ok=True,parents=True)
create.O=here
create.w=w
# Timings of the expressions inside each shot are independent of the new take.
# Values are seconds. The first value in each row is the provisional onset.
plan=[
(0,'chatScene',0,14.65),(14.65,'welcome',0,9.5),
(24.15,'bridge',14.65,23.4),(32.9,'bridge',28.12,30.6),
(35.38,'tomorrow',30.6,37.77),(42.55,'reasons',37.77,43.87),
(48.65,'standout',0,14.6),(63.25,'reasons',54.7,62.97),
(71.52,'reasons',62.97,70.98),(79.53,'intro',70.98,79.02),
(87.57,'listening',79.02,89.22),(97.77,'notice',89.22,101.77),
(110.32,'grateful',0,16.68),(127,'outreach',0,18.6),
(145.6,'finalWords',124.32,136),(157.28,'finish',0,0)]
def program():
 s=(base/'people.h').read_text().split('void scene(){')[0]
 s=s[:s.index(' }else if(T<28.12)')]+s[s.index(' }else{\n  desk(ocean);title("Where does'):]
 s=s[:s.index('void gig(')]+s[s.index('void reasons('):]
 s=s[:s.index(' }else if(T<54.7)')]+s[s.index(' }else if(T<62.97)'):]
 s=s[:s.index('void recognition(')]+s[s.index('void finalWords('):]
 s=s.replace('people skills could','people skills')
 s+='\n#include "changes.h"\nvoid scene(){using namespace team; double t=T;\n'
 for (start,name,u,v),(stop,*_) in zip(plan,plan[1:]):
  s+=f'if(t<{stop}){{T={u}+(t-{start})*{(v-u)/(stop-start):.10f};{name}();return;}}\n'
 s+='T=135.98;finalWords();}\n'
 assert all(x not in s for x in ['LIVE MUSIC','rushing this decision','Turn the question','skills could'])
 (w/'people.h').write_text(s)
 shutil.copyfile(w.parent/'conversation/bar.png',w/'bar.png')
 create.compile_scene()
def motion():
 fps=30
 n=round(plan[-1][0]*fps)
 np.arange(n,dtype=np.int32).tofile(w/'clock.bin')
 with sp.Popen(['./draw','1280','0',str(n),str(fps)],stdout=sp.PIPE,cwd=w) as frames:
  sp.run([create.ff,'-v','error','-y','-f','rawvideo','-s','1280x720','-pix_fmt','bgra','-r','30','-i','-','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-filter_complex_threads','3',*create.build.course_outro.ffmpeg_args(n,1280,720),'-c:a','aac','-pix_fmt','yuv420p','-c:v','libx264','-preset','veryfast','-crf','18','-threads','4','-movflags','+faststart',here/'people-skills-silent-draft.mp4'],stdin=frames.stdout,check=True)
  assert frames.wait()==0
if __name__=='__main__':
 program()
 create.preview([14.9,16.9,18.7,20.2,23.7,25,33.5,45.8,50.8,54.9,56.51,58.99,61.41,112,117,122,126,128,131.3,135,141,144.8,146,154])
 if 'motion' in sys.argv:motion()
