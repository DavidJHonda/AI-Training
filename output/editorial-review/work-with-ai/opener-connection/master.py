from audio import *
from make import cc,B
outfile=X/file(8).name
vtt=outfile.with_suffix('.en.vtt')
def prep():
 mix()
 rows=(previous/vtt.name).read_text().strip().split('\n\n')
 assert 'hardware' in rows[14] and 'The same goes' in rows[15] and 'Give it a clear goal' in rows[16]
 result=rows[:15]+[stamp(49.10)+' --> '+stamp(51.26)+'\nThe result depends on\nhow you use the tool.']
 def shifted(line,dt):
  t,words=line.split('\n',1)
  return ' --> '.join(stamp(clock(a)+dt) for a in t.split(' --> '))+'\n'+words
 result.append(shifted(rows[15],camera/30))
 result.append(stamp(53.37)+' --> '+stamp(57.08)+'\nTwo people can use the same AI system\nand get completely different results.')
 for line in rows[16:]:result.append(shifted(line,added/30))
 vtt.write_text('\n\n'.join(result)+'\n')
def compile_scene():
 for name in ['8.png','film.cpp','render.h','studio.h','stage.h']:
  shutil.copy2(previous/name,X/name)
 src=(previous/'lesson.h').read_text().replace('50.2,64.8,80','50.2,80')
 src=src[:src.index('case 9:')]+'''case 9:{
   desk(indigo);
   double progress=e(64.8,.22);
   push(0,10*(1-progress));alpha(progress);
   head("What changed was how they used it.",161,53);end();
   camera(333,361,.84,1,42.92);camera(944,361,.84,2,57.8);
   chips({"Rushed","Deliberate"},{59.4,60.3},557);
 }break;
''' +src[src.index('case 10:'):]
 (X/'lesson.h').write_text(src)
 cc(X/'film.cpp',B,X/'draw')
 # Keep the opening artwork unchanged and render the callback with its own clock.
 shutil.copy2(D/'reel.cpp',X/'reel.cpp')
 src=(D/'artwork.h').read_text()
 src=src[:src.index('void opener()')]+'''#include "chat.h"
 void revision(int i){comparison();}
'''
 (X/'artwork.h').write_text(src)
 cc(X/'reel.cpp',V,X/'reel')
def timeline():
 original=plan(8)
 # First 49.03 seconds and all frames from the numbered steps on are unchanged.
 tail=list(range(2269,2408))
 return (original[:1471]+[(False,j) for j in range(1944,1944+camera)]
  +[(True,3300+j) for j in range(59+chat)]+[(False,j) for j in tail]+original[1944:])
def encode():
 path=timeline()
 assert len(path)*1600==sf.info(X/'cut.wav').frames
 parts=[]
 for a,z in path:
  if parts and parts[-1][0]==a and parts[-1][1]+parts[-1][2]==z:parts[-1][2]+=1
  else:parts.append([a,z,1])
 assert len(path)==len(old)//1600+added
 opts=course_outro.ffmpeg_args(len(path),1920,1080,captions=str(vtt))
 args=[F,'-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080','-r','30','-i','pipe:0','-i',str(X/'cut.wav'),*opts,'-c:v','libx264','-crf','16','-threads','4','-pix_fmt','yuv420p','-preset','veryfast','-c:a','aac','-b:a','192k','-metadata:s:a:0','language=eng','-metadata:s:s:0','language=eng','-disposition:s:0','0','-movflags','+faststart','-metadata','title=Work With AI | Be Smarter Than the Tool',str(X/"work-with-ai-opener-1080p.mp4")]
 with sp.Popen(args,cwd=X,stdin=sp.PIPE) as out:
  for a,z,n in parts:
   args=cmd(8,a,z,n,1920)
   if a and z>=3300:args[0]=str(X/'reel')
   if not a:args[0]=str(X/'draw')
   sp.run(args,cwd=D if a and z<3300 else X,stdout=out.stdin,check=True)
  out.stdin.close()
  assert out.wait()==0
 print(len(path),len(path)/30+3.3)
if __name__=='__main__':encode()
