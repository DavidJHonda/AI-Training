from layout import *
def timeline(i):
 old=plan(i)
 out=[]
 for a,b in chunks(i):
  for j in range(a,b):
   t=j/30
   if a<0:
    out.append((True,out[-1][1]+1) if i==9 else out[-1]);continue
   k=old[j]
   def art(sec):return (True,F30(sec))
   def custom(sec):return art(500+sec)
   if i==9:
    if a==4941:k=custom(8.733+t-164.7)
    elif a==1398:k=custom(300+t-46.6)
    elif 14.43<=t<46.6:k=art(t)
    elif 50.1<=t<50.74:k=old[1523]
   if i==9 and 139.24<=t<148.84:k=old[F30(139.2)]
   if i==12 and (36.4<=t<44.4 or 98.16<=t<109.733 or 130.13<=t<150.06):k=custom(t)
   if i==13 and 168<=t<181.26:k=custom(t)
   if i==14 and 171.66<=t<196.96:k=custom(t)
   if i==15:
    if 8.5<=t<22.7:k=custom(t)
    if 45.46<=t<45.8:k=old[1374]
    if 215.93<=t<223.53:k=art(220.16+t-215.933-(4.267 if t>220 else 0))
   out.append(k)
 return out
def spans(i):
 seg=[]
 for a,z in timeline(i):
  if seg and seg[-1][0]==a and seg[-1][1]+seg[-1][2]==z:seg[-1][2]+=1
  else:seg.append([a,z,1])
 return seg
def draw(i,a,z,count,w=1280):
 args=cmd(i,a,z,count,w)
 if a:args[0]=str(X/'reel')
 return args
def encode(i):
 t=time.time();n=len(timeline(i));f=target(i);side=f.with_suffix('.en.vtt')
 vo=X/f'voice{i}.wav'
 assert sf.info(vo).frames==n*1600
 opts=course_outro.ffmpeg_args(n,1280,720,captions=str(side))
 args=[F,'-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1280x720','-r','30','-i','pipe:0','-i',str(vo),*opts,'-c:v','libx264','-crf','16','-threads','3','-pix_fmt','yuv420p','-preset','veryfast','-c:a','aac','-b:a','192k','-metadata:s:a:0','language=eng','-metadata:s:s:0','language=eng','-disposition:s:0','0','-movflags','+faststart','-metadata','title='+films[i-1]['title']+' | Be Smarter Than the Tool',str(f)]
 with sp.Popen(args,cwd=X,stdin=sp.PIPE) as out:
  for a,z,count in spans(i):
   if count<1:continue
   sp.run(draw(i,a,z,count),cwd=X if a else D,stdout=out.stdin,check=True)
  out.stdin.close()
  assert out.wait()==0
 print(i,'done',n+99,round(time.time()-t),flush=True)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(3) as pool:list(pool.map(encode,map(int,sys.argv[1:])))
