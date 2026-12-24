from cut import *
import fractions
def compile():
 for i in [3,7]:(S/f'{i}.png').write_bytes((A/f'{i}.png').read_bytes())
 (S/'playlist.jpg').write_bytes((A/'playlist.jpg').read_bytes())
 source=(A/'reel.cpp').read_text().replace('int main(int argc','#include "detail.h"\nint main(int argc').replace('push();revision(atoi(argv[5]))','push();detail(atoi(argv[5]))')
 (S/'render.cpp').write_text(source)
 sp.run(['clang++','-O3','-std=c++17','-ffast-math','-I',str(A),'-I',str(V),'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation','render.cpp','-o','render'],cwd=S,check=True)
def art(i,t,n):
 return sp.Popen(['./render','1280',str(t),str(n),'30',str(i)],cwd=S,stdout=sp.PIPE)
def testart():
 times=[(3,t) for t in (189,192,196,201,204.5,206.7,208.4,210.6)]+[(7,t) for t in (0.85,2.82)]
 m=Image.new('RGB',(1024,288*5))
 for j,(i,t) in enumerate(times):
  p=art(i,t,1);f=Image.frombytes('RGB',(1280,720),p.communicate()[0],'raw','BGRX')
  m.paste(f.resize((512,288)),(j%2*512,j//2*288))
 m.save(S/'checks/art.jpg',quality=94)
patches={3:{5458:(717,188.1333333333)},7:{3893+dur['rest']:(97,0.)}}
def render(i):
 ip=av.open(str(src(i)));v=ip.streams.video[0];v.thread_count=4
 count=v.frames-sum(d for _,d in ops(i));video=S/f'temp{i}.mp4'
 out=av.open(str(video),'w');enc=out.add_stream('libx264',rate=30)
 enc.width=1280;enc.height=720;enc.pix_fmt='yuv420p';enc.options={'crf':'13','preset':'veryfast','threads':'4','g':'90','bf':'2'}
 stream=ip.decode(v);pointer=-1;end=-1;proc=None
 for n in range(count):
  idx=timing(i,n)
  assert idx>=pointer,(i,n,idx,pointer)
  while pointer<idx:orig=next(stream);pointer+=1
  if n in patches.get(i,{}):
   length,t=patches[i][n];end=n+length;proc=art(i,t,length)
  if n<end:
   raw=proc.stdout.read(1280*720*4)
   fr=av.VideoFrame.from_ndarray(np.frombuffer(raw,'uint8').reshape(720,1280,4),format='bgra').reformat(format='yuv420p')
   if n==end-1:assert proc.wait()==0
  elif i==2 and 2318<=n<2339+dur['why']:
   if n==2318:
    from why import cards
    sequence=cards(orig,2339+dur['why']-2318)
   fr=next(sequence)
  else:fr=orig
  fr.pts=n;fr.time_base=fractions.Fraction(1,30);fr.pict_type=0
  for pack in enc.encode(fr):out.mux(pack)
 for pack in enc.encode():out.mux(pack)
 out.close();ip.close()
 mux(i,video,count)
 video.unlink()
 print(i,count,count/30,flush=True)
def mux(i,video,count):
 track=dst(i).with_suffix('.en.vtt');track.write_text(vtt(i))
 data=mix(i)[:count*1600].tobytes()
 sp.run([F,'-y','-v','error','-i',str(video),'-f','f32le','-ar','48000','-ac','2','-i','-','-i',str(track),'-c:a','aac','-b:a','192k','-map','0:v:0','-map','1:a:0','-map','2:s:0','-c:s','mov_text','-metadata:s:s:0','language=eng','-metadata:s:s:0','handler_name=English','-disposition:s:0','0','-metadata:s:a:0','language=eng','-c:v','copy','-metadata','title='+films[i]['title']+' | Be Smarter Than the Tool','-movflags','+faststart',str(dst(i))],input=data,check=True)
def remix(i):
 f=dst(i);temp=S/('original-'+f.name)
 with av.open(str(f)) as c:count=c.streams.video[0].frames
 f.rename(temp)
 mux(i,temp,count)
 temp.unlink()
if __name__=='__main__':
 for item in sys.argv[1:]:
  if item=='test':compile();testart()
  else:render(int(item))
