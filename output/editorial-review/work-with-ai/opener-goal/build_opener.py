from audio import *
from make import cc,B
start=1471
resume=1931
added=126
bridge=59+added
delta=(resume-start-bridge)/30
outfile=X/file(8).name
vtt=outfile.with_suffix('.en.vtt')
def prep():
 old,s=sf.read(previous/'cut.wav',dtype='float32')
 sample,hz=sf.read(approved,dtype='float32')
 assert s==hz==48000
 # Use the exact approved sample between the two silent boundaries.
 clip=sample[round(s*(50.98-46.4)):len(sample)-round(s*(54.46-51))]
 pad=added*1600-len(clip)-round(s*(50.98-51))
 assert 0<=pad<1600
 x=np.concatenate([old[:round(s*50.98)],clip,np.zeros((pad,2)),old[51*s:]])
 sf.write(X/'cut.wav',x,48000,subtype='PCM_24')
 rows=(previous/vtt.name).read_text().strip().split('\n\n')
 assert 'The same goes' in rows[15] and 'This section' in rows[16]
 result=rows[:16]+[stamp(51.055)+' --> '+stamp(52.855)+'\nGive it a clear goal up front.',
                  stamp(52.96)+' --> '+stamp(54.99)+'\nCheck the answer before you use it.']
 for line in rows[16:]:
  t,words=line.split('\n',1)
  result.append(' --> '.join(stamp(clock(a)+added/30) for a in t.split(' --> '))+'\n'+words)
 vtt.write_text('\n\n'.join(result)+'\n')
def compile_scene():
 for name in ['film.cpp','render.h','studio.h','stage.h']:
  shutil.copy2(D/'8'/name,X/name)
 shutil.copy2(D/'8.png',X/'8.png')
 src=(D/'8/lesson.h').read_text()
 src=src[:src.index('case 10:')]+'''case 10:{
  double u=e(73.66,.38),v=e(74.07,.37);
  desk(indigo);
  if(T<75.64){
  push(640,325+24*(1-u),1,-2);alpha(u);
  title("It works the same",0,0,87,cream,HEAVY,1140);end();
  push(640,446+18*(1-v),1,-2);alpha(v);
  title("with AI.",0,0,113,butter,SERIF,951);
  line(-188,79,-188+393*e(74.67,.38),71,mint,7);end();
  }else{
   double first=e(75.64,.27),second=e(77.57,.27);
   double lift=e(77.28,.34);
   for(int j=0;j<2;j++){
    double progress=j?second:first;
    if(progress<=0)continue;
    double y=j?469:389-83*lift;
    push(640,y+22*(1-progress));alpha(progress);
    dot(-424,4,52,ink);dot(-428,0,51,j?mint:butter,ink,4);
    txt(j?"2":"1",-428,0,55,ink,HEAVY);
    title(j?"Check the answer":"Give it a clear goal",77,0,74,cream,HEAVY,812);
    end();
   }
  }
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
