"""Remove the single 75-frame prediction hold from the reviewed slim footer version."""
from pathlib import Path
import sys
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent/'layout'))
import build
from build import *
work=R/'tmp/vary-cut'
work.mkdir(exist_ok=True,parents=True)
source=U/'why-answers-vary.mp4'
assert sha(source).startswith('82abed3f9a0f')
cuts=[(2120,2195)]
delta=sum(b-a for a,b in cuts)
frames=5548-delta
def editedClock(t):return t-sum(max(0,min(t-a/30,(b-a)/30)) for a,b in cuts)
def shorten(x,step):
 for a,b in reversed(cuts):x=np.concatenate((x[:a*step],x[b*step:]))
 return x
def captions():
 cues=[]
 for a,b,words in rows(source.with_suffix('.en.vtt').read_text()):
  assert b<=2120/30 or a>=2195/30
  cues.append((editedClock(a),editedClock(b),words))
 def stamp(t):
  s,ms=divmod(round(t*1000),1000)
  return f'00:{s//60:02}:{s%60:02}.{ms:03}'
 vtt='WEBVTT\n\n'+'\n\n'.join(f'{stamp(a)} --> {stamp(b)}\n{w}' for a,b,w in cues)+'\n'
 (D/'why-answers-vary.en.vtt').write_text(vtt)
def audio():
 y=np.frombuffer(sp.check_output([F,'-v','error','-i',str(source),'-map','0:a','-ar','48000','-ac','2','-f','f32le','-']),dtype='float32').reshape(-1,2)
 # Join just inside the quiet edges of the original pause, after the trailing consonant.
 assert np.max(np.abs(y[2121*1600:2195*1600]))<.00001
 k=2120*1600+256
 gap=delta*1600
 n=96
 x=np.concatenate([y[:k],y[k+gap:]])[:frames*1600]
 g=np.sin(np.linspace(0,np.pi/2,2*n))**2
 x[k-n:k+n]=y[k-n:k+n]*(1-g[:,None])+y[k-n+gap:k+n+gap]*g[:,None]
 sp.run([F,'-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','-','-c:a','pcm_s24le',str(work/'voice.wav')],input=x.tobytes(),check=True)
def prepare():
 build.rebuild.W=work
 w,n=build.prepare(26)
 clock=np.fromfile(w/'frames.bin',dtype='int32')
 assert np.all(clock[2120:2196]==2191)
 clock=shorten(clock,1)
 assert len(clock)==frames-99
 clock.tofile(w/'frames.bin')
 return w
def render():
 w=prepare();audio();captions()
 n=frames-99
 args=course_outro.ffmpeg_args(n,1920,1080,captions=D/'why-answers-vary.en.vtt')
 enc=['-c:v','libx264','-preset','veryfast','-threads','5','-movflags','+faststart']
 with sp.Popen(['./space','1920','0',str(n),'30'],cwd=w,stdout=sp.PIPE) as draw:
  sp.run([F,'-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080','-r','30','-i','pipe:0','-i',str(work/'voice.wav'),'-filter_complex_threads','3',*args,'-metadata:s:s:0','language=eng','-disposition:s:0','0','-c:a','aac','-b:a','192k','-crf','17',*enc,str(work/'master.mp4')],stdin=draw.stdout,check=True)
  assert draw.wait()==0
 sp.run([F,'-v','error','-y','-i',str(work/'master.mp4'),'-map','0','-c:a','copy','-c:s','copy','-disposition:s:0','0','-vf','scale=1280:720:flags=lanczos','-crf','18',*enc,str(work/'ready.mp4')],check=True)
 (work/'master.mp4').replace(D/'why-answers-vary-master-1080p.mp4')
 (work/'ready.mp4').replace(D/'why-answers-vary.mp4')
if __name__=='__main__':
 render()
