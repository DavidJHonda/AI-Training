"""Visual fixes and an audition of two narration trims on the approved review clock."""
from pathlib import Path
import sys
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent/'layout'))
import build
from build import *
work=R/'tmp/answers-cut'
work.mkdir(exist_ok=True,parents=True)
source=U/'how-ai-answers.mp4'
assert sha(source).startswith('ee139ddccdea')
cuts=[(4046,4279),(5702,5772)]
delta=sum(b-a for a,b in cuts)
frames=6197-delta
def editedClock(t):return t-sum(max(0,min(t-a/30,(b-a)/30)) for a,b in cuts)
def shorten(x,step):
 for a,b in reversed(cuts):x=np.concatenate((x[:a*step],x[b*step:]))
 return x
def captions():
 cues=[]
 for a,b,words in rows(source.with_suffix('.en.vtt').read_text()):
  if 135<a<142.5:continue
  if abs(a-187.56)<.01:
   b=189.94;words='Finishing the reply, AI adds a period.'
  cues.append((editedClock(a),editedClock(b),words))
 def stamp(t):
  s,ms=divmod(round(t*1000),1000)
  return f'00:{s//60:02}:{s%60:02}.{ms:03}'
 vtt='WEBVTT\n\n'+'\n\n'.join(f'{stamp(a)} --> {stamp(b)}\n{w}' for a,b,w in cues)+'\n'
 (D/'how-ai-answers.en.vtt').write_text(vtt)
def audio():
 y=np.frombuffer(sp.check_output([F,'-v','error','-i',str(source),'-map','0:a','-ar','48000','-ac','2','-f','f32le','-']),dtype='float32').reshape(-1,2)
 x=shorten(y,1600)[:frames*1600]
 n=1056;g=np.sin(np.linspace(0,np.pi/2,n))**2
 for a,b in cuts:
  k=round(editedClock(a/30)*48000)
  x[k-n:k]*=g[::-1,None];x[k:k+n]*=g[:,None]
 sp.run([F,'-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','-','-c:a','pcm_s24le',str(work/'voice.wav')],input=x.tobytes(),check=True)
def prepare():
 build.rebuild.W=work
 w,n=build.prepare(25)
 clock=shorten(np.fromfile(w/'frames.bin',dtype='int32'),1)
 assert len(clock)==frames-99
 clock.tofile(w/'frames.bin')
 # In the source animation the previous 12.3 s trim is still on the clock.
 s=(U/'layout25.h').read_text()
 for before,after in [
  ('head(heads[i],133,56);','head(i<4?to_string(i+1)+"   "+heads[i]:heads[i],133,56);'),
  ('   word("Example odds for the next token",637,451,41,mint,BOLD);\n',''),
  ('202.31,.54','204.78,.54'),('202.85','205.02'),
  ('146.4,.55','141.54,.55'),('if(T>146.95)','if(T>142.18)'),
  ('150.4','143.18'),('152.46','144.93')]:
  assert before in s,before
  s=s.replace(before,after)
 (w/'answers-detail.h').write_text(s)
 cpp=w/'review.cpp'
 cpp.write_text(cpp.read_text().replace('"layout25.h"','"answers-detail.h"'))
 d=A/'how-ai-answers'
 sp.run(['clang++','-std=c++17','-O3','-ffast-math','-I',str(w),'-I',str(D),'-I',str(U),'-I',str(d),'-I',str(B),'-I',str(A),'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation','review.cpp','-o','movie'],check=True,cwd=w)
 return w
def render():
 w=prepare();audio();captions()
 n=frames-99
 args=course_outro.ffmpeg_args(n,1920,1080,captions=D/'how-ai-answers.en.vtt')
 enc=['-c:v','libx264','-preset','veryfast','-threads','5','-movflags','+faststart']
 with sp.Popen(['./movie','1920','0',str(n),'30'],cwd=w,stdout=sp.PIPE) as draw:
  sp.run([F,'-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080','-r','30','-i','pipe:0','-i',str(work/'voice.wav'),'-filter_complex_threads','3',*args,'-metadata:s:s:0','language=eng','-disposition:s:0','0','-c:a','aac','-b:a','192k','-crf','17',*enc,str(work/'master.mp4')],stdin=draw.stdout,check=True)
  assert draw.wait()==0
 sp.run([F,'-v','error','-y','-i',str(work/'master.mp4'),'-map','0','-c:a','copy','-c:s','copy','-disposition:s:0','0','-vf','scale=1280:720:flags=lanczos','-crf','18',*enc,str(work/'ready.mp4')],check=True)
 (work/'master.mp4').replace(D/'how-ai-answers-master-1080p.mp4')
 (work/'ready.mp4').replace(D/'how-ai-answers.mp4')
if __name__=='__main__':
 render()
