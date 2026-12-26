"""Embeddings detail edit. Source is the previous review and its project clock."""
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'second'))
from rebuild import *
project,scratch,_,old=files(21)
movie=here/old.name
master=project/'review-v4.mp4'
vtt=movie.with_suffix('.en.vtt')
data=json.loads(old.with_suffix('.json').read_text())
assert sha(old)==data['sha256'] and sha(old.with_suffix('.en.vtt'))==data['captions']
# Edit from the intact voice. Begin at 2.000 s, after the preceding consonant.
# Six frames of room before it give the opening vowel 250 ms of lead-in.
prior=here.parent/'embeddings-detail'/old.name
assert sha(prior)==json.loads((prior.parent/'manifest.json').read_text())['sha256']
hold=2680*1600
first=54*1600
cut=3653*1600
resume=3790*1600
edits=[(0,first/48000,'Opening'),(hold/48000,hold/48000+2.5,'Added pause'),(cut/48000,resume/48000,'Comparison table sentence')]
def now(t):return round(t-sum(b-a for a,b,_ in edits if t>=b),3)
def stamp(t):
 n=round(t*1000)
 return f'00:{n//60000:02d}:{n//1000%60:02d}.{n%1000:03d}'
def captions():
 cues=[]
 for i,(a,b,s) in enumerate(rows(old.with_suffix('.en.vtt').read_text())):
  if i==0:a,s=2.03,'AI converts text into tokens\nand assigns each'
  if s.startswith('This comparison table'):continue
  cues.append((now(a),now(b),s))
 assert len(cues)==45 and 'likely' not in cues[0][2]
 vtt.write_text('WEBVTT\n\n'+'\n\n'.join(f'{stamp(a)} --> {stamp(b)}\n{s}' for a,b,s in cues)+'\n')
def prepare():
 n=compile(21)
 clock=np.fromfile(scratch/'frames.bin',dtype='int32')
 assert np.all(clock[2680:2755]==2761)
 clock=np.delete(clock,slice(3653,3790))
 clock=np.delete(clock,slice(2680,2755))[54:]
 assert len(clock)==n-266==5383
 (scratch/'row-clock.bin').write_bytes(clock.tobytes())
 render=(scratch/'render.h').read_text().replace('frames.bin','row-clock.bin')
 (scratch/'rows-render.h').write_text(render)
 cpp=(scratch/'review.cpp').read_text().replace('"v21.h"','"comparison.h"').replace('"render.h"','"rows-render.h"')
 (scratch/'rows.cpp').write_text(cpp)
 sp.run(['clang++','-std=c++17','-O3','-ffast-math','-I',str(scratch),'-I',str(here),'-I',str(B),'-I',str(project),'-I',str(A),'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation','rows.cpp','-o','rows'],check=True,cwd=scratch)
 captions()
 return len(clock)
def build():
 n=prepare()
 args=course_outro.ffmpeg_args(n,1920,1080,captions=vtt)
 j=args.index('-filter_complex')+1
 parts=['[1:a]asplit=3[i0][i1][i2]']
 for i,(start,end) in enumerate([(96000,hold+384),(hold+120000-384,cut+480),(resume-480,data['frames']*1600)]):
  pad=',adelay=9600S:all=1' if i==0 else ''
  parts.append(f'[i{i}]atrim=start_sample={start}:end_sample={end},asetpts=PTS-STARTPTS{pad}[a{i}]')
 parts+=['[a0][a1]acrossfade=ns=768[j1]','[j1][a2]acrossfade=ns=960[j2]']
 args[j]=args[j].replace('[1:a]asetpts=PTS-STARTPTS,',';'.join(parts)+';[j2]asetpts=PTS-STARTPTS,')
 enc=['-c:v','libx264','-preset','veryfast','-threads','5','-movflags','+faststart']
 with sp.Popen(['./rows','1920','0',str(n),'30'],cwd=scratch,stdout=sp.PIPE) as draw:
  sp.run([F,'-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080','-r','30','-i','pipe:0','-i',str(old),'-filter_complex_threads','3',*args,'-c:a','aac','-b:a','192k','-metadata:s:s:0','language=eng','-disposition:s:0','0',*enc,'-crf','17',str(master)],stdin=draw.stdout,check=True)
  assert draw.wait()==0
 print('Master ready',flush=True)
 sp.run([F,'-v','error','-y','-i',str(master),'-map','0','-c:a','copy','-c:s','copy','-vf','scale=1280:720:flags=lanczos',*enc,'-crf','18',str(W/movie.name)],check=True)
 (W/movie.name).replace(movie)
 print('Review ready',flush=True)
if __name__=='__main__':build()
