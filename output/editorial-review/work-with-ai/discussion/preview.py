import sys
from pathlib import Path
S=Path(__file__).resolve().parents[2]/'studio'
sys.path.insert(0,str(S))
from common import *
D=Path(__file__).resolve().parent
os.chdir(D)
def build():
 sp.run(['clang++','-O3','-std=c++17','-I',str(S),'-I',str(R/'output/work-with-ai-animated'),'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation','preview.cpp','-o','preview'],check=True)
def render(t,n):return ['./preview','1280',str(t),str(n),'30','16']
def still(t):return Image.frombytes('RGB',(1280,720),sp.check_output(render(t,1)),'raw','BGRX')
def look():
 build()
 out=Image.new('RGB',(1280,720))
 for j,t in enumerate([17.97,24,49,58.9]):out.paste(still(t).resize((640,360)),(j%2*640,j//2*360))
 out.save('preview.jpg',quality=95)
if __name__=='__main__':look()

def export():
 vtt=['WEBVTT'];total=0
 clips=[(14.90,28.90),(45.8,59.9)]
 x=track(16);sound=[]
 out=sp.Popen([F,'-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1280x720','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-threads','4','-an','cut.mp4'],stdin=sp.PIPE)
 for start,stop in clips:
  n=round(30*(stop-start));r=sp.run(render(start,n),stdout=out.stdin,check=True)
  y=x[round(start*48000):round(stop*48000)].copy()
  y[:720]*=np.linspace(0,1,720)[:,None];y[-720:]*=np.linspace(1,0,720)[:,None]
  sound.append(y)
  for a,b,w in rows(films[16]['vtt']):
   if start==14.9 and 12.2<a<12.5:a=15.24;w="Depending on the app and your"
   if not (start<=a<b<=stop):continue
   vtt.append(stamp(total+a-start)+' --> '+stamp(total+b-start)+'\n'+w)
  total+=stop-start
 out.stdin.close();assert out.wait()==0
 Path('simpler.en.vtt').write_text('\n\n'.join(vtt)+'\n')
 sp.run([F,'-v','error','-y','-i','cut.mp4','-f','f32le','-ar','48000','-ac','2','-i','-','-i','simpler.en.vtt','-map','0:v','-map','1:a','-map','2:s','-c:v','copy','-c:a','aac','-b:a','192k','-c:s','mov_text','-metadata:s:s:0','language=eng','-disposition:s:0','0','-movflags','+faststart','When-You-Need-More-preview.mp4'],input=np.concatenate(sound).tobytes(),check=True)
 Path('cut.mp4').unlink()
 with av.open('When-You-Need-More-preview.mp4') as c:
  assert len(c.streams.audio)==1 and len(c.streams.subtitles)==1
  assert sum(1 for x in c.decode(video=0))==round(total*30)
 print(total,len(vtt)-1)

