"""Render the three approved trims on the clock of the previous Tokens review."""
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'second'))
from rebuild import *
project,scratch,_,old=files(20)
movie=here/old.name
master=project/'review-v3.mp4'
vtt=movie.with_suffix('.en.vtt')
data=json.loads(old.with_suffix('.json').read_text())
assert sha(old)==data['sha256'] and sha(old.with_suffix('.en.vtt'))==data['captions']
edits=[(78,85.1,'Basketball'),(94.5,100.8,'Web address'),(125.1,134.1,'Street address')]
cuts=[(round(a*30),round(b*30)) for a,b,_ in edits]
skip=sum(b-a for a,b in cuts)
def now(t):return round(t-sum(b-a for a,b,_ in edits if t>=b),3)
def stamp(seconds):
 n=round(1000*seconds)
 return f'00:{n//60000:02d}:{n//1000%60:02d}.{n%1000:03d}'
def captions():
 cues=[]
 for i,(a,b,s) in enumerate(rows(old.with_suffix('.en.vtt').read_text())):
  if i in (20,23,24,32,33):continue
  if i==19:b,s=77.96,'Un.'
  if i==31:b,s=124.86,'known as its token ID.'
  if i==46:
   cues.append((now(a),now(185.16),'joins them together into the final answer.'))
   a,s=185.76,'Words become numbers.'
  cues.append((now(a),now(b),s))
 assert len(cues)==44
 vtt.write_text('WEBVTT\n\n'+'\n\n'.join(f'{stamp(a)} --> {stamp(b)}\n{s}' for a,b,s in cues)+'\n')
def prepare():
 body=compile(20)
 clock=np.fromfile(scratch/'frames.bin',dtype='int32')
 for a,b in reversed(cuts):clock=np.concatenate((clock[:a],clock[b:]))
 assert len(clock)==body-skip
 # Extend the preceding scene through quiet handles, never showing a fragment of a removed example.
 for start,end in [(79.2,85.45),(96.25,102.7),(126,135.7)]:
  lo,hi=round(start*30),round(end*30)
  clock[(clock>=lo)&(clock<hi)]=lo-1
 (scratch/'frames.bin').write_bytes(clock.tobytes())
 # Regenerate the close directly from the two spoken lines. Wrap only for phone legibility.
 lesson=(project/'lesson.h').read_text().replace('114.2,135.7,157.9','114.2,157.9').replace('181.8,192.1','181.8,191.96')
 a=lesson.index('case 29:')
 (scratch/'detail.cpp').write_text((scratch/'review.cpp').read_text().replace('#include "lesson.h"','#include "tokens-detail.h"'))
 (scratch/'tokens-detail.h').write_text(lesson[:a]+'''case 29:{
 bg(dark,2);push(640,248,1+.034*e(t,6),-2);
 title("Words become numbers.",0,-80,80,cream,HEAVY,1120);
 if(T>=194.12){
  title("That lets AI work with",0,7,69,butter,SERIF,1120);
  title("your language using math.",0,80,69,butter,SERIF,1120);
 }
 end();
}break;
}}
''')
 sp.run(['clang++','-std=c++17','-O3','-ffast-math','-I',str(scratch),'-I',str(B),'-I',str(project),'-I',str(A),'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation','detail.cpp','-o','detail'],check=True,cwd=scratch)
 captions()
 return len(clock)
def build():
 n=prepare()
 # Keep both sides of each 20 ms crossfade within measured quiet handles.
 args=course_outro.ffmpeg_args(n,1920,1080,captions=vtt)
 j=args.index('-filter_complex')+1
 parts=['[1:a]asplit=4[i0][i1][i2][i3]']
 for i,(start,end) in enumerate(zip([0]+[b*1600-480 for a,b in cuts],[a*1600+480 for a,b in cuts]+[data['frames']*1600])):
  parts.append(f'[i{i}]atrim=start_sample={start}:end_sample={end},asetpts=PTS-STARTPTS[a{i}]')
 parts+=['[a0][a1]acrossfade=ns=960[j1]','[j1][a2]acrossfade=ns=960[j2]','[j2][a3]acrossfade=ns=960[j3]']
 args[j]=args[j].replace('[1:a]asetpts=PTS-STARTPTS,',';'.join(parts)+';[j3]asetpts=PTS-STARTPTS,')
 enc=['-c:v','libx264','-preset','veryfast','-threads','5','-movflags','+faststart']
 with sp.Popen(['./detail','1920','0',str(n),'30'],cwd=scratch,stdout=sp.PIPE) as draw:
  sp.run([F,'-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080','-r','30','-i','pipe:0','-i',str(old),'-filter_complex_threads','3',*args,'-c:a','aac','-b:a','192k','-metadata:s:s:0','language=eng','-disposition:s:0','0',*enc,'-crf','17',str(master)],stdin=draw.stdout,check=True)
  assert draw.wait()==0
 print('Master ready',flush=True)
 sp.run([F,'-v','error','-y','-i',str(master),'-map','0','-c:a','copy','-c:s','copy','-vf','scale=1280:720:flags=lanczos',*enc,'-crf','18',str(W/movie.name)],check=True)
 (W/movie.name).replace(movie)
 print('Review ready',flush=True)
if __name__=='__main__':build()
