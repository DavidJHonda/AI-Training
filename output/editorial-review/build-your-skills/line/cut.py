from pathlib import Path
import sys,subprocess as sp,json,os
O=Path(__file__).resolve().parent;B=O.parent;sys.path.insert(0,str(B.parent/'navigate-the-future/updated'))
import build
from build import R,ff,V,sha,stamp,np,rows
w=R/'tmp/skills-review/47';w.mkdir(exist_ok=True,parents=True)
S=R/'output/build-your-skills-animated';slug='wheres-the-line'
src=B/(slug+'.mp4');vtt=src.with_suffix('.en.vtt');voice=S/slug/'voice.wav'
assert sha(src)=='dabee6fd227ba3791058c203c95ebb44a5767ce7d634d6f831c37b6fd6c85cbd'
assert sha(vtt)=='183ed7150b3b5ec16785f947a635c6ba7ec23081088471ac15b70cd42d738b69'
assert sha(voice)=='f68e7a7c5f5ef76da07ab97d32aaae4e8044284ea98d03347bc30b9bcc6dd010'
def compile_scene():
 if not (w/'bar.png').exists():sp.run(['node',str(V/'render_title_bar.cjs'),'--footer','Where’s the Line?',str(w/'bar.png')],check=True)
 code=(S/'film.cpp').read_text().split('#include "lesson.h"')[0]
 (w/'film.cpp').write_text(code+'\n#include "lesson.h"\n#include "line.h"\n#include "render.h"\n')
 (w/'studio.h').write_text((S/'studio.h').read_text().replace('checks(649,36,ink,c==dark?grape:0x433a65);','').replace('clip(x-w*.5-2,y-z,w*ramp(t,dur)+5,z*2);',''))
 r=(S/'render.h').read_text().replace('((r>>24)+(r>>16&255)-255)*.013','(int((r>>24)+(r>>16&255))-255)*.047').replace('push(0,80);','push(0,720);').replace('1280,80),bar','1280,56),bar').replace('j=w*(h/9);j<w*h','j=0;j<w*h*664LL/720').replace('int frames=', 'int clk[18000];auto f=fopen(argc>5?"preview.bin":"clock.bin","rb");int total=fread(clk,4,18000,f);fclose(f);int frames=').replace('T=atof(argv[2])+i/fps;push();scene();end();','T=clk[min(total-1,(int)round((atof(argv[2])+i/fps)*30))]/30.;push(0,-56);scene();end();')
 (w/'render.h').write_text(r)
 sp.run(['clang++','-O3','-std=c++17','-ffast-math',*['-I'+str(x) for x in [w,O,S/slug,S,V]],'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation','film.cpp','-o','draw'],cwd=w,check=True)
def preview(times):
 from PIL import Image,ImageDraw
 np.array([round(t*30) for t in times],np.int32).tofile(w/'preview.bin')
 raw=sp.check_output(['./draw','768','0',str(len(times)),'30','preview'],cwd=w)
 sheet=Image.new('RGB',(3*320,((len(times)+2)//3)*180))
 for j,t in enumerate(times):
  im=Image.frombytes('RGB',(768,432),raw[j*768*432*4:(j+1)*768*432*4],'raw','BGRX').resize((320,180))
  sheet.paste(im,(j%3*320,j//3*180))
 sheet.save(w/'preview.jpg',quality=93)
if __name__=='__main__' and 'compile' in sys.argv:
 compile_scene()
 preview([12,19,38,45,51,64,71,78.6,89,94,114,127,140,306,319,331,342,354,364,192,198])
intro=[(7.24,'That means deciding what we ask AI to do,'),(10.26,'and thinking about who could be affected.')]
game=[
(300.2,'An AI system can make an accurate prediction and still cause harm.'),
(305.1,'The question is, what do we choose to do with that prediction?'),
(310.1,'Imagine you’re designing a game.'),
(312.3,'A player loses three times in a row.'),
(315.4,'Just then, the game offers a paid upgrade.'),
(318.4,'They’ve got five minutes to decide.'),
(321.2,'Before you turn that feature on, try these four moves.'),
(325.14,'First, consider everyone affected.'),
(327.75,'Who benefits from the sale?'),
(329.8,'Who might feel pressured to spend money they hadn’t planned to spend?'),
(335.1,'Second, be clear with people.'),
(337.2,'Would players know that AI picked this moment'),
(340.69,'because they’d just lost three times?'),
(344.16,'Third, build in protection.'),
(346.0,'Test for harm.'),
(347.35,'Block timed offers after a losing streak,'),
(351.2,'and give players a way to challenge mistakes.'),
(356.1,'Fourth, own the outcome.'),
(358.1,'Check what actually happens.'),
(360.4,'If players still feel pressured, change the feature or turn it off.')]
assert ' '.join(z for _,z in intro+game)==' '.join((O/'PICKUP.txt').read_text().split())
def prepare():
 a=build.audio(voice)
 old=[(l-(4 if l>99 else 0),h-(4 if l>99 else 0),s) for l,h,s in rows(vtt)]
 tracks=[];clocks=[];cues=[];edits=[];n=0
 def leg(lo,hi,name='original',script=None,hold=0):
  nonlocal n
  i=round(lo*30);j=round(hi*30);c=np.arange(i,j,dtype=np.int32)
  if hold:c=np.full(hold,i-1,np.int32)
  size=len(c)
  if script or hold:
   x=np.zeros((size*1600,2),np.float32)
  else:
   x=a[i*1600:j*1600].copy()
   assert len(x)==size*1600
   if n:x[:240]*=np.linspace(0,1,240)[:,None]
   x[-240:]*=np.linspace(1,0,240)[:,None]
  if not hold:
   items=old if not script else [(l,r-.12,s) for (l,s),r in zip(script,[t for t,_ in script[1:]]+[hi-.1])]
   for l,h,s in items:
    if i<=(l+h)*15<j:cues.append((max(n/30,(n-i)/30+l),min((n+size)/30,(n-i)/30+h),s))
  edits.append(dict(scene=name,frame=n,start=n/30,source=lo,end=hi,frames=size))
  tracks.append(x);clocks.append(c);n+=size
 leg(0,7.0333);leg(7.0333,13.6667,'Opening pickup',intro)
 leg(13.6667,21.067);leg(29.90,96.0667)
 leg(96.0667,96.0667,'Think time',hold=54)
 leg(96.5,141.60);leg(300,365.8,'Game pickup',game)
 leg(189.3,5969/30)
 assert all(0<=x<y and (not i or cues[i-1][1]<=x+.00001) for i,(x,y,s) in enumerate(cues))
 def wrap(s):
  if len(s)<=42:return s
  a=s.split();opts=[(' '.join(a[:i]),' '.join(a[i:])) for i in range(1,len(a))]
  return '\n'.join(min((p for p in opts if max(map(len,p))<=42),key=lambda p:abs(len(p[0])-len(p[1]))+(12 if p[0].split()[-1] in ('the','a','and','to','in','or','of','an') else 0)))
 sub=O/'visual-preview.en.vtt'
 sub.write_text('WEBVTT\n\n'+'\n\n'.join(stamp(x)+' --> '+stamp(y)+'\n'+wrap(t) for x,y,t in cues)+'\n')
 np.vstack(tracks).tofile(w/'audio.raw');np.concatenate(clocks).tofile(w/'clock.bin')
 meta=dict(id=47,title='Where’s the Line?',source=sha(src),audio=sha(voice),frames=n+99,seconds=(n+99)/30,cues=len(cues),edits=edits,pending=['Opening pickup','Game pickup'])
 print(meta,flush=True);(w/'edit.json').write_text(json.dumps(meta,indent=2))
 return n,sub
def draft():
 n,sub=prepare()
 with sp.Popen(['./draw','1280','0',str(n),'30'],stdout=sp.PIPE,cwd=w) as draw:
  sp.run([ff,'-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1280x720','-r','30','-i','pipe:0','-f','f32le','-ar','48000','-ac','2','-i',w/'audio.raw','-filter_complex_threads','3',*build.course_outro.ffmpeg_args(n,1280,720,captions=sub),'-c:v','libx264','-crf','17','-preset','veryfast','-threads','5','-c:a','aac','-b:a','192k','-metadata:s:s:0','language=eng','-metadata','title=Where’s the Line? · Visual preview · Two narration passages pending','-movflags','+faststart',w/'preview.mp4'],stdin=draw.stdout,check=True)
  assert draw.wait()==0
 (w/'preview.mp4').replace(O/'visual-preview.mp4')
if __name__=='__main__' and 'draft' in sys.argv:draft()
