"""Run with .video-venv/bin/python from the repository root."""
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'second'))
from rebuild import *
project,scratch,_,old=files(18)
movie=here/old.name
master=project/'review-v3.mp4'
vtt=movie.with_suffix('.en.vtt')
data=json.loads(old.with_suffix('.json').read_text())
assert sha(old)==data['sha256'] and sha(old.with_suffix('.en.vtt'))==data['captions']
cut,back=669,1323
skip=back-cut
shift=skip/30
def stamp(seconds):
 n=round(1000*seconds)
 return f'00:{n//60000:02d}:{n//1000%60:02d}.{n%1000:03d}'
def build():
 body=compile(18)
 clock=np.fromfile(scratch/'frames.bin',dtype='int32')
 assert (clock==np.arange(body)).all()
 np.concatenate((clock[:cut],clock[back:])).tofile(scratch/'frames.bin')
 n=body-skip
 # Carry the first half of the original 44.1 s wipe over the outgoing odds.
 stage=scratch/'stage.h'
 stage.write_text(stage.read_text().replace('if(abs(T-z)<.26){','{ if(z==44.1 && T<22.3)z=22.3; if(abs(T-z)>=.26)continue;'))
 studio=scratch/'studio.h'
 src0=studio.read_text()
 a=src0.index('void ending(');b=src0.index('void lab(',a)
 studio.write_text(src0[:a]+'''void ending(string,string,string,double t){
 bg(dark,2);push(640,268,1+.034*e(t,6),-2);
 title("AI builds answers with probabilities,",0,-48,76,cream,HEAVY,1130);
 title("one prediction at a time.",0,48,78,butter,SERIF,1134);end();
}
'''+src0[b:])
 sp.run(['clang++','-std=c++17','-O3','-ffast-math','-I',str(scratch),'-I',str(B),'-I',str(project),'-I',str(A),'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation','review.cpp','-o','detail'],check=True,cwd=scratch)
 cues=[]
 for a,b,s in rows(old.with_suffix('.en.vtt').read_text()):
  if a>=back/30:a-=shift;b-=shift
  elif b>cut/30:
   assert a>=cut/30 and b<=back/30
   continue
  cues.append(f'{stamp(a)} --> {stamp(b)}\n{s}')
 assert len(cues)==34
 vtt.write_text('WEBVTT\n\n'+'\n\n'.join(cues)+'\n')
 # Both handles are quiet. Apply a 20 ms crossfade inside the silence.
 args=course_outro.ffmpeg_args(n,1920,1080,captions=vtt)
 j=args.index('-filter_complex')+1
 args[j]=args[j].replace('[1:a]asetpts=PTS-STARTPTS,',f'[1:a]asplit=2[l][r];[l]atrim=end_sample={cut*1600+480},asetpts=PTS-STARTPTS[a1];[r]atrim=start_sample={back*1600-480},asetpts=PTS-STARTPTS[a2];[a1][a2]acrossfade=ns=960,')
 enc=['-c:v','libx264','-preset','veryfast','-threads','5','-movflags','+faststart']
 with sp.Popen(['./detail','1920','0',str(n),'30'],cwd=scratch,stdout=sp.PIPE) as draw:
  sp.run([F,'-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080','-r','30','-i','pipe:0','-i',str(old),'-filter_complex_threads','3',*args,'-c:a','aac','-b:a','192k','-metadata:s:s:0','language=eng','-disposition:s:0','0',*enc,'-crf','17',str(master)],stdin=draw.stdout,check=True)
  assert draw.wait()==0
 print('Master ready',flush=True)
 sp.run([F,'-v','error','-y','-i',str(master),'-map','0','-c:a','copy','-c:s','copy','-vf','scale=1280:720:flags=lanczos',*enc,'-crf','18',str(W/movie.name)],check=True)
 (W/movie.name).replace(movie)
 print('Review ready',flush=True)
if __name__=='__main__':build()
