"""Review export for Vector Space. All frame positions use a 30 fps clock."""
from pathlib import Path
import sys,shutil,struct,xml.etree.ElementTree as ET
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent/'layout'))
import build
from build import *
work=R/'tmp/vector-cut'
work.mkdir(exist_ok=True,parents=True)
source=U/'vector-space.mp4'
assert sha(source).startswith('175d256bff92')
cut_in,cut_out=2204,4475
delta=cut_out-cut_in
frames=6133-delta
def captions():
 cues=[]
 for a,b,words in rows(source.with_suffix('.en.vtt').read_text()):
  if a>=149.2:a-=delta/30;b-=delta/30
  elif a>73:continue
  elif a>70:b=73.14;words='but we can do the same\\nwith more than two numbers.'
  cues.append((a,b,words))
 def stamp(t):
  s,ms=divmod(round(t*1000),1000)
  return f'00:{s//60:02}:{s%60:02}.{ms:03}'
 vtt='WEBVTT\n\n'+'\n\n'.join(f'{stamp(a)} --> {stamp(b)}\n{w}' for a,b,w in cues)+'\n'
 vtt=vtt.replace('\\n','\n')
 (D/'vector-space.en.vtt').write_text(vtt)
 return cues
def audio():
 # Join at the two quiet gaps, preserving the release on “numbers” and the attack on “AI”.
 y=np.frombuffer(sp.check_output([F,'-v','error','-i',str(source),'-map','0:a','-ar','48000','-ac','2','-f','f32le','-']),dtype='float32').reshape(-1,2)
 x=np.concatenate([y[:cut_in*1600],y[cut_out*1600:]])[:frames*1600]
 n=1440;g=np.sin(np.linspace(0,np.pi/2,n))**2
 k=cut_in*1600;x[k-n:k]*=g[::-1,None];x[k:k+n]*=g[:,None]
 sp.run([F,'-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','-','-c:a','pcm_s24le',str(work/'voice.wav')],input=x.tobytes(),check=True)
 sp.run([F,'-v','error','-y','-ss','66','-i',str(work/'voice.wav'),'-t','13','-ac','1','-ar','24000',str(work/'join.wav')],check=True)
def map_paths(w):
 # Reuse the projected Census map and state boundaries from the course.
 with (w/'states.bin').open('wb') as file:
  paths=ET.parse(R/'course-assets/vector-space/vector-space-us-map.svg').findall('{*}path')
  assert len(paths)==51
  for element in paths:
   path=element.get('d')
   commands=re.findall(r'[ML][\d.]+,[\d.]+|Z',path)
   assert ''.join(commands)==path
   file.write(struct.pack('<i',len(commands)))
   for cmd in commands:
    x,y=[0,0] if cmd=='Z' else map(float,cmd[1:].split(','))
    file.write(struct.pack('<iff',ord(cmd[0]),x,y))
def prepare():
 w=work/'vector-space'
 build.rebuild.W=work
 w,n=build.prepare(24)
 clock=np.fromfile(w/'frames.bin',dtype='int32')
 clock=np.r_[clock[:cut_in],clock[cut_out:]]
 assert len(clock)==frames-99 and clock[cut_in]==4394
 clock.tofile(w/'frames.bin')
 map_paths(w)
 cpp=w/'review.cpp'
 cpp.write_text(cpp.read_text().replace('"layout24.h"','"vector-cut.h"'))
 # Keep the entire wipe into the AI explanation across the audio splice.
 stage=w/'stage.h'
 stage.write_text(stage.read_text().replace('double t=starts[k];','if(k==7)k=6; double t=starts[k];').replace('for(double z:wipes)','for(double z:{31.44,73.45,146.45})'))
 d=A/'vector-space'
 sp.run(['clang++','-std=c++17','-O3','-ffast-math','-I',str(w),'-I',str(D),'-I',str(U),'-I',str(d),'-I',str(B),'-I',str(A),'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation','review.cpp','-o','movie'],check=True,cwd=w)
 return w
def preview():
 w=prepare()
 times=[32,39,44,47,50.5,54,58,61,66,69.8,72.8,76,94.5,100,106,111]
 sheet=Image.new('RGB',(1440,8*407))
 for j,t in enumerate(times):
  raw=sp.check_output(['./movie','960',str(round(t*30)),'1','30'],cwd=w)
  frame=Image.frombytes('RGB',(960,540),raw,'raw','BGRX')
  sheet.paste(frame.resize((720,405)),(720*(j%2),407*(j//2)))
 for j in range(2):sheet.crop((0,1628*j,1440,1628*(j+1))).save(work/f'preview{j}.jpg',quality=93)
def render():
 w=prepare();audio();captions()
 n=frames-99
 args=course_outro.ffmpeg_args(n,1920,1080,captions=D/'vector-space.en.vtt')
 enc=['-c:v','libx264','-preset','veryfast','-threads','5','-movflags','+faststart']
 with sp.Popen(['./movie','1920','0',str(n),'30'],cwd=w,stdout=sp.PIPE) as draw:
  sp.run([F,'-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080','-r','30','-i','pipe:0','-i',str(work/'voice.wav'),'-filter_complex_threads','3',*args,'-metadata:s:s:0','language=eng','-disposition:s:0','0','-c:a','aac','-b:a','192k','-crf','17',*enc,str(work/'master.mp4')],stdin=draw.stdout,check=True)
  assert draw.wait()==0
 sp.run([F,'-v','error','-y','-i',str(work/'master.mp4'),'-map','0','-c:a','copy','-c:s','copy','-disposition:s:0','0','-vf','scale=1280:720:flags=lanczos','-crf','18',*enc,str(work/'ready.mp4')],check=True)
 (work/'master.mp4').replace(D/'vector-space-master-1080p.mp4')
 (work/'ready.mp4').replace(D/'vector-space.mp4')
if __name__=='__main__':
 if 'preview' in sys.argv:preview()
 else:render()
