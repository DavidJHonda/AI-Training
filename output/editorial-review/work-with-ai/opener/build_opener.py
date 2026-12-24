from audio import *
from make import cc,B
start=1471
resume=1931
bridge=59
delta=(resume-start-bridge)/30
outfile=X/file(8).name
vtt=outfile.with_suffix('.en.vtt')
def prep():
 assert len(orig)==len(plan(8))*1600 and s==48000
 insert=clip[7200:7200+1600*bridge].copy()*1.19
 insert[:960]*=np.linspace(0,1,960)[:,None]
 insert[-960:]*=np.linspace(1,0,960)[:,None]
 x=np.concatenate([orig[:start*1600],insert,orig[resume*1600:]])
 sf.write(X/'cut.wav',x,48000,subtype='PCM_24')
 rows=file(8).with_suffix('.en.vtt').read_text().strip().split('\n\n')
 assert 'hardware' in rows[14] and 'This section' in rows[19]
 result=rows[:15]+[stamp(49.33)+' --> '+stamp(50.83)+'\nThe same goes for AI.']
 for line in rows[19:]:
  t,words=line.split('\n',1)
  result.append(' --> '.join(stamp(clock(a)-delta) for a in t.split(' --> '))+'\n'+words)
 vtt.write_text('\n\n'.join(result)+'\n')
def compile_scene():
 for name in ['film.cpp','render.h','studio.h','stage.h']:
  shutil.copy2(D/'8'/name,X/name)
 shutil.copy2(D/'8.png',X/'8.png')
 src=(D/'8/lesson.h').read_text()
 src=src[:src.index('case 10:')]+'''case 10:{
  double u=e(77.86,.38),v=e(78.27,.37);
  desk(indigo);
  push(640,325+24*(1-u),1,-2);alpha(u);
  title("It works the same",0,0,87,cream,HEAVY,1140);end();
  push(640,446+18*(1-v),1,-2);alpha(v);
  title("with AI.",0,0,113,butter,SERIF,951);
  line(-188,79,-188+393*e(78.87,.38),71,mint,7);end();
 }break;
''' +src[src.index('case 11:'):]
 (X/'lesson.h').write_text(src)
 cc(X/'film.cpp',B,X/'draw')
def timeline():
 old=plan(8)
 return old[:start]+[(False,n) for n in range(resume+464-bridge,2408)]+old[1944:]
def encode():
 path=timeline()
 assert len(path)*1600==sf.info(X/'cut.wav').frames
 parts=[]
 for a,z in path:
  if parts and parts[-1][0]==a and parts[-1][1]+parts[-1][2]==z:parts[-1][2]+=1
  else:parts.append([a,z,1])
 assert all(z<1936 for a,z,n in parts if a)
 opts=course_outro.ffmpeg_args(len(path),1280,720,captions=str(vtt))
 args=[F,'-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1280x720','-r','30','-i','pipe:0','-i',str(X/'cut.wav'),*opts,'-c:v','libx264','-crf','16','-threads','4','-pix_fmt','yuv420p','-preset','veryfast','-c:a','aac','-b:a','192k','-metadata:s:a:0','language=eng','-metadata:s:s:0','language=eng','-disposition:s:0','0','-movflags','+faststart','-metadata','title=Work With AI | Be Smarter Than the Tool',str(outfile)]
 with sp.Popen(args,cwd=X,stdin=sp.PIPE) as out:
  for a,z,n in parts:
   args=cmd(8,a,z,n)
   if not a:args[0]=str(X/'draw')
   sp.run(args,cwd=D if a else X,stdout=out.stdin,check=True)
  out.stdin.close()
  assert out.wait()==0
 print(len(path),len(path)/30+3.3)
if __name__=='__main__':prep();compile_scene();encode()
