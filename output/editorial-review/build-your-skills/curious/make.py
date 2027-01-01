from pathlib import Path
import sys,subprocess as sp,json,os
O=Path(__file__).resolve().parent;B=O.parent;sys.path.insert(0,str(B.parent/'navigate-the-future/updated'))
import build
from build import R,ff,V,sha,stamp,np,rows
w=R/'tmp/skills-review/50';w.mkdir(exist_ok=True,parents=True)
S=R/'output/build-your-skills-animated';slug='curiosity'
src=B/(slug+'.mp4');vtt=src.with_suffix('.en.vtt');voice=S/slug/'voice.wav'
def compile_scene():
 if not (w/'bar.png').exists():sp.run(['node',str(V/'render_title_bar.cjs'),'--footer','Curiosity',str(w/'bar.png')],check=True)
 code=(S/'film.cpp').read_text().split('#include "lesson.h"')[0]
 (w/'film.cpp').write_text(code+'\n#include "story.h"\n#include "render.h"\n')
 (w/'studio.h').write_text((S/'studio.h').read_text().replace('checks(649,36,ink,c==dark?grape:0x433a65);','').replace('clip(x-w*.5-2,y-z,w*ramp(t,dur)+5,z*2);',''))
 r=(S/'render.h').read_text().replace('((r>>24)+(r>>16&255)-255)*.013','(int((r>>24)+(r>>16&255))-255)*.047').replace('push(0,80);','push(0,720);').replace('1280,80),bar','1280,56),bar').replace('j=w*(h/9);j<w*h','j=0;j<w*h*664LL/720').replace('int frames=', 'int clk[18000];auto f=fopen(argc>5?"preview.bin":"clock.bin","rb");int total=fread(clk,4,18000,f);fclose(f);int frames=').replace('T=atof(argv[2])+i/fps;push();scene();end();','T=clk[min(total-1,(int)round((atof(argv[2])+i/fps)*30))]/30.;push();scene();end();')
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
assert sha(src)=='6ec78e1ba8090e484f5a45ef1639e7f2a53393eeb9386ad54e7797aefd4122e6'
assert sha(vtt)=='2ef4de2e5a85615e9d2f950270ad0de2a3361061b4140d6657ac8fb4d2caa808'
movie=O/'curiosity-preview.mp4';sub=movie.with_suffix('.en.vtt')
master=O/'curiosity-master-1080p.mp4'
times=[2,5.2,8.8,12,15,18.5,21,23.85,27,30,33.8,37.4,41.7,44.6,48.1,51,55.2,59.9,65.2,69,71.3,75,81,85,88.53,89.4,93,96.2,99,103,108,112,116,119.4,122,127,130,133,136.8,141.3,145,148.1,151.6,156.7,159,162.5]
def sound():
 # One identical floor impact and ball resonance, through two room responses.
 sr=48000;rng=np.random.default_rng(402)
 t=np.arange(sr//3)/sr
 a=(np.sin(2*np.pi*(158*t+1.8*(1-np.exp(-55*t))))*.52*np.exp(-31*t)
    +.32*np.sin(2*np.pi*80*t)*np.exp(-42*t)+.21*np.sin(2*np.pi*352*t)*np.exp(-53*t)
    +.17*np.sin(2*np.pi*615*t)*np.exp(-64*t)+.19*rng.normal(size=len(t))*np.exp(-182*t))
 a*=np.minimum(1,t*2500)
 def fftconvolve(a,b):return np.fft.irfft(np.fft.rfft(a,131072)*np.fft.rfft(b,131072))
 def room(full):
  channels=[]
  for j in range(2):
   u=np.arange(sr*2)/sr
   tail=rng.standard_normal(len(u))*np.minimum(1,np.maximum(0,(u-.037)*16))*np.exp(-(10 if full else 3.9)*u)*(.004 if full else .012)
   for i,k in enumerate([.038,.065,.098,.128,.18,.247,.31]):
    tail[round(sr*(k+.001*j*(-1)**i))]=(.12 if full else .39)*(.7 if full else .86)**i
   tail[0]=1
   channels.append(fftconvolve(a,tail)[:len(u)])
  return np.array(channels).T
 return room(False),room(True)
def prepare():
 import textwrap
 n=164*30
 mix=np.zeros((1600*n,2),np.float32);a=build.audio(src)
 cues=[];edits=[]
 def add(at,start,stop,copy=True):
  i,j,k=[round(x*48000) for x in (at,start,stop)]
  cut=a[j:k].copy();cut[:480]*=np.linspace(0,1,480)[:,None];cut[-480:]*=np.linspace(1,0,480)[:,None]
  mix[i:i+len(cut)]=cut;edits.append([at,start,stop])
  if copy:
   for l,h,s in rows(vtt):
    if l>=start and h<=stop:cues.append((l+at-start,h+at-start,s))
 add(0,0,13.94)
 add(13.94,24.52,27.06,False)
 add(16.48,16.29,19.27,False)
 add(19.46,23.04,24.54,False)
 add(157.85,173.68,179.2,False)
 cues.extend([(14.08,16.35,"What could you learn by watching that play again?"),(16.6,19.17,"What exactly is the opponent doing differently?"),(19.65,20.82,"Where is the new opening?"),(158.12,159.74,"Curiosity keeps you growing."),(160.14,161.22,"Keep asking questions."),(161.36,163.0,"Keep learning as you live.")])
 for t,snd in zip([88.46,95.76],sound()):
  i=round(t*48000);mix[i:i+len(snd)]=snd*.76
 mix*=.89/max(1,np.max(abs(mix)))
 extra=[]
 for line in (O/'cues.txt').read_text().splitlines():
  l,h,s=line.split(' ',2);extra.append((float(l),float(h),s.replace('|',' ')))
 assert ' '.join(s for l,h,s in extra if not s.startswith('['))==' '.join((O/'NARRATION.txt').read_text().split())
 cues+=extra;cues.sort()
 def wrap(s):
  if len(s)<=42:return s
  words=s.split();opts=[(' '.join(words[:i]),' '.join(words[i:])) for i in range(1,len(words))]
  return '\n'.join(min((p for p in opts if max(map(len,p))<=44),key=lambda p:abs(len(p[0])-len(p[1]))+(12 if p[0].split()[-1] in ('the','a','and','to','in','or','of','an') else 0)))
 assert all(h>l and (i==0 or l>=cues[i-1][1]-.001) for i,(l,h,s) in enumerate(cues))
 sub.write_text('WEBVTT\n\n'+'\n\n'.join(stamp(l)+' --> '+stamp(h)+'\n'+wrap(s) for l,h,s in cues)+'\n')
 mix.tofile(w/'audio.raw');np.arange(n,dtype=np.int32).tofile(w/'clock.bin')
 m=dict(id=50,source=sha(src),sourcePath=str(src.relative_to(R)),frames=n+99,seconds=(n+99)/30,cues=len(cues),edits=edits,joins=[[round(at*30),0] for at,x,y in edits[1:]],pending=[[24.5,157.5,'NARRATION.txt']],scene=sha(O/'story.h'))
 (w/'edit.json').write_text(json.dumps(m,indent=2))
 print(n,len(cues),flush=True)
def verify():
 import check
 check.src=lambda i:src;check.work=lambda i:w;check.out=lambda i:movie;check.master=lambda i:master;check.vtt=lambda i:sub
 check.check(50)
 m=json.loads((w/'report.json').read_text())
 m['guardFrames']=sorted(set(m['guardFrames']+m['sceneCuts']+[round(t*30) for t in [3.7,6.5,10.7,14,16.5,19.45,22.75,24.5,29,31,36.3,39,42,44.2,46,50,53,56.3,59,64,67.3,70.5,73.5,79,84,88.46,91,95.76,98.2,101,105.2,110.4,117.6,119.6,124,128.7,132,134,138.6,142.6,146.7,149.2,153.5,157.9,160.1,161.35]]))
 (w/'report.json').write_text(json.dumps(m,indent=2));check.guard(50)
 m['flags']=[a['frame'] for a in json.loads((w/'guard/transition-guard.json').read_text())['boundaries'] if not a['pass']]
 (O/'manifest.json').write_text(json.dumps(m,indent=2))
if __name__=='__main__':
 compile_scene();prepare();preview(times)
 if 'render' in sys.argv:
  build.edit=build.prepare=lambda i:None
  build.work=lambda i:w;build.out=lambda i:movie;build.master=lambda i:master;build.vtt=lambda i:sub
  build.titles[50]='Curiosity · Visual preview · Recording pending'
  build.render(50)
 if 'verify' in sys.argv:verify()
