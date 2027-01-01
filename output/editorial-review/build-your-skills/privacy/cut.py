"""Honesty & Privacy • estimated timing until David supplies the single pickup."""
from pathlib import Path
import sys,os,json,subprocess as sp,textwrap
O=Path(__file__).resolve().parent;B=O.parent
sys.path.insert(0,str(B.parent/'navigate-the-future/updated'))
import build
from build import R,V,ff,sha,np,stamp,rows
S=R/'output/build-your-skills-animated'; slug='honesty-and-privacy'
w=R/'tmp/skills-review/46';w.mkdir(parents=True,exist_ok=True)
src=B/(slug+'.mp4');sub=src.with_suffix('.en.vtt')
meta=next(z for z in json.loads((B/'manifest.json').read_text()) if z['id']==46)
assert sha(src)==meta['sha256'] and sha(sub)==meta['captions']
join=3153; start=join/30
movie=O/'visual-preview.mp4'; vtt=movie.with_suffix('.en.vtt')
def compile_scene():
 if not (w/'bar.png').exists():sp.run(['node',str(V/'render_title_bar.cjs'),'--footer','Honesty & Privacy',str(w/'bar.png')],check=True,cwd=R,env=dict(os.environ,NODE_PATH=str(Path.home()/'.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules')))
 code=(S/'film.cpp').read_text().split('#include "lesson.h"')[0]
 (w/'studio.h').write_text((S/'studio.h').read_text().replace('checks(649,36,ink,c==dark?grape:0x433a65);','').replace('clip(x-w*.5-2,y-z,w*ramp(t,dur)+5,z*2);',''))
 old=(S/slug/'lesson.h').read_text().split('void homework')[0]
 old+='void draw(int k,double t){switch(k){'+(S/slug/'lesson.h').read_text().split('case 1:')[1].split('case 2:')[0].replace('{desk','case 1:{desk').replace('{slide','case 1:{slide')+'}}'
 (w/'film.cpp').write_text(code+old+'\n#include "privacy.h"\n#include "render.h"\n')
 r=(S/'render.h').read_text().replace('((r>>24)+(r>>16&255)-255)*.013','(int((r>>24)+(r>>16&255))-255)*.047').replace('push(0,80);','push(0,720);').replace('1280,80),bar','1280,56),bar').replace('j=w*(h/9);j<w*h','j=0;j<w*(h*664/720)').replace('int frames=', 'int clk[18000];auto f=fopen(argc>5?"preview.bin":"clock.bin","rb");int total=fread(clk,4,18000,f);fclose(f);int frames=').replace('T=atof(argv[2])+i/fps;push();scene();end();','T=clk[min(total-1,(int)round((atof(argv[2])+i/fps)*30))]/30.;push(0,-56);scene();end();')
 (w/'render.h').write_text(r)
 sp.run(['clang++','-O3','-std=c++17','-ffast-math',*['-I'+str(x) for x in [w,O,S,V]],'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation','film.cpp','-o','draw'],cwd=w,check=True)

def preview(times):
 from PIL import Image,ImageDraw
 ts=list(map(float,times))
 np.array([round(t*30) for t in ts],np.int32).tofile(w/'preview.bin')
 cols=min(3,len(ts));width=336;h=189
 sheet=Image.new('RGB',(width*cols,((len(ts)+cols-1)//cols)*h))
 raw=sp.check_output(['./draw','768','0',str(len(ts)),'30','preview'],cwd=w)
 for j,t in enumerate(ts):
  pic=Image.frombytes('RGB',(768,432),raw[j*768*432*4:(j+1)*768*432*4],'raw','BGRX').resize((width,h),Image.Resampling.LANCZOS)
  ImageDraw.Draw(pic).text((1,1),str(t),fill='yellow',stroke_width=1,stroke_fill='black')
  sheet.paste(pic,(j%cols*width,j//cols*h))
 sheet.save(w/'preview.jpg',quality=95)

if __name__=='__main__':
 if 'compile' in sys.argv:compile_scene()
 if 'preview' in sys.argv:preview([*map(float,sys.argv[sys.argv.index('preview')+1:])])

# Reference caption starts in the provisional privacy animation, relative to the recording.
phrases=[
 (0.12,'Let’s say it’s physics.'),
 (1.75,'You could send a screenshot of your grades.'),
 (4.12,'It takes a second.'),
 (5.72,'But you just sent your name, your student ID,'),
 (9.0,'and your grades in every other class, too.'),
 (13,'So before you hit send, ask yourself three questions.'),
 (17,'First, what does AI actually need?'),
 (19.55,'If you want study tips, try saying,'),
 (21.65,'“I keep mixing up speed and acceleration.”'),
 (25.4,'That tells AI more than your grade does.'),
 (29,'But if you want to know what you need on the final'),
 (32.05,'to bring your grade up to eighty-five percent,'),
 (35,'now your grade matters.'),
 (37.3,'Second, who am I sharing it with?'),
 (40,'You might put your Social Security number'),
 (42.55,'on an official college financial aid application.'),
 (45.9,'But if you want AI to explain a question on that form,'),
 (49.55,'just share the question.'),
 (52.1,'Third, what could happen if this got out?'),
 (55.1,'Someone with access to your account could read your chats.'),
 (59.1,'What if they saw a private message a friend had trusted you with?'),
 (64.7,'Even the companies that build AI recommend keeping'),
 (67.5,'sensitive information out of your conversations.'),
 (70.35,'That includes passwords, sign-in codes,'),
 (72.9,'account numbers, and ID numbers.'),
 (75.6,'Be especially careful with other people’s private information.'),
 (79.3,'Before uploading a screenshot, photo, or document,'),
 (82.6,'check what else you’re sending.'),
 (84.7,'You might be sharing more than you realize.'),
 (87.9,'Own what you submit.'),
 (89.8,'Check what you share.'),
 (91.8,'Is the help worth what you’re sharing?')]
def draft():
 assert ' '.join(x for t,x in phrases)==' '.join((O/'PICKUP.txt').read_text().split())
 cues=[(a,b,s) for a,b,s in rows(sub) if b<=start]
 assert len(cues)==26 and cues[-1][2].endswith('grade in physics?')
 for (a,x),b in zip(phrases,[t for t,_ in phrases[1:]]+[95.55]):
  cues.append((start+a,start+b-.10,x))
 def wrap(x):
  return '\n'.join(textwrap.wrap(x,width=42,break_on_hyphens=False))
 assert max(len(wrap(x).splitlines()) for a,b,x in cues)<=2
 vtt.write_text('WEBVTT\n\n'+'\n\n'.join(stamp(a)+' --> '+stamp(b)+'\n'+wrap(x) for a,b,x in cues)+'\n')
 n=join+97*30;np.arange(n,dtype=np.int32).tofile(w/'clock.bin')
 voice=build.audio(src)[:join*1600].copy()
 voice[-480:]*=np.linspace(1,0,480)[:,None]
 voice.tofile(w/'intro.raw')
 args=build.course_outro.ffmpeg_args(n,1280,720,captions=vtt)
 with sp.Popen(['./draw','1280','0',str(n),'30'],stdout=sp.PIPE,cwd=w) as draw:
  sp.run([ff,'-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1280x720','-r','30','-i','pipe:0','-f','f32le','-ar','48000','-ac','2','-i',w/'intro.raw','-filter_complex_threads','3',*args,'-c:v','libx264','-crf','17','-preset','veryfast','-threads','5','-c:a','aac','-b:a','192k','-metadata:s:s:0','language=eng','-metadata','title=Honesty & Privacy • visual preview • voice pending after 1:45','-movflags','+faststart',w/'draft.mp4'],stdin=draw.stdout,check=True)
  assert draw.wait()==0
 (w/'draft.mp4').replace(movie)
 print('Draft',sha(movie),n+99,len(cues))
if __name__=='__main__' and 'draft' in sys.argv:draft()
