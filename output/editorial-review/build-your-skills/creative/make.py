from pathlib import Path
import sys,subprocess as sp,json,os
O=Path(__file__).resolve().parent;B=O.parent;sys.path.insert(0,str(B.parent/'navigate-the-future/updated'))
import build
from build import R,ff,V,sha,stamp,np,rows
w=R/'tmp/skills-review/49';w.mkdir(exist_ok=True,parents=True)
S=R/'output/build-your-skills-animated';slug='creative-thinking'
src=B/(slug+'.mp4');vtt=src.with_suffix('.en.vtt');voice=S/slug/'voice.wav'
def compile_scene():
 if not (w/'bar.png').exists():sp.run(['node',str(V/'render_title_bar.cjs'),'--footer','Creative Thinking',str(w/'bar.png')],check=True)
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
assert sha(src)=='e919849c2c69b68710151f7eeca98383f7cdf7843c36074e82618e2a52bd92a6'
assert sha(vtt)=='fb34328081443d5d826a8313e66282d7cfa0976d0c67fcfba4ddb054aec7d502'
movie=O/'creative-thinking-preview.mp4';sub=movie.with_suffix('.en.vtt')
master=O/'creative-thinking-master-1080p.mp4'
times=[2,6,10,12.4,15,18.8,23,26.7,31,37,39.6,42.5,46.5,51.8,55.9,59.2,62.8,65.6,69,74.1,81,84.6,88,92,95.5,101,105.8,109,112.2,116,120.5,127,132,137.8,140.7,143,146.6,148.5,150.8,155,158.7,161.5,164]
def prepare():
 import textwrap
 n=165*30
 mix=np.zeros((1600*n,2),np.float32);a=build.audio(src)
 cues=[];edits=[]
 def add(at,start,stop,copy=True):
  i,j,k=[round(x*48000) for x in (at,start,stop)]
  cut=a[j:k].copy();cut[:480]*=np.linspace(0,1,480)[:,None];cut[-480:]*=np.linspace(1,0,480)[:,None]
  mix[i:i+len(cut)]=cut;edits.append([at,start,stop])
  if copy:
   for l,h,s in rows(vtt):
    if l>=start and h<=stop:cues.append((l+at-start,h+at-start,s))
 add(0,0,44.3)
 add(44.3,51.55,61.22)
 add(54.08,68.23,80.7)
 add(147.8,162.88,163.85,False)
 add(160.55,177.57,181.39)
 extra=[]
 for line in (O/'cues.txt').read_text().splitlines():
  l,h,s=line.split(' ',2);extra.append((float(l),float(h),s.replace('|',' ')))
 assert ' '.join(s for l,h,s in extra if h<147.8)==' '.join((O/'NARRATION.txt').read_text().split())
 assert ' '.join(s for l,h,s in extra if l>148.78).replace('[School radio] ','')==' '.join((O/'TRAILER.txt').read_text().split())
 cues+=extra;cues.sort()
 def wrap(s):
  if len(s)<=42:return s
  words=s.split();opts=[(' '.join(words[:i]),' '.join(words[i:])) for i in range(1,len(words))]
  return '\n'.join(min((p for p in opts if max(map(len,p))<=44),key=lambda p:abs(len(p[0])-len(p[1]))+(12 if p[0].split()[-1] in ('the','a','and','to','in','or','of','an') else 0)))
 assert all(h>l and (i==0 or l>=cues[i-1][1]-.001) for i,(l,h,s) in enumerate(cues))
 sub.write_text('WEBVTT\n\n'+'\n\n'.join(stamp(l)+' --> '+stamp(h)+'\n'+wrap(s) for l,h,s in cues)+'\n')
 mix.tofile(w/'audio.raw');np.arange(n,dtype=np.int32).tofile(w/'clock.bin')
 m=dict(id=49,source=sha(src),sourcePath=str(src.relative_to(R)),frames=n+99,seconds=(n+99)/30,cues=len(cues),edits=edits,joins=[[round(at*30),0] for at,x,y in edits[1:]],pending=[[67,147.17,'NARRATION.txt'],[148.9,156.65,'TRAILER.txt']],scene=sha(O/'story.h'))
 (w/'edit.json').write_text(json.dumps(m,indent=2))
 print(n,len(cues),flush=True)
def verify():
 import check
 check.src=lambda i:src;check.work=lambda i:w;check.out=lambda i:movie;check.master=lambda i:master;check.vtt=lambda i:sub
 check.check(49)
 m=json.loads((w/'report.json').read_text())
 m['guardFrames']=sorted(set(m['guardFrames']+m['sceneCuts']+[round(t*30) for t in [7.5,12.5,15.65,19.84,24.9,28.2,35.1,40.4,44.4,48,54.1,57.6,60.7,63.6,66.8,71.6,76.9,83.9,87.4,94,97.3,104.5,106.2,113.5,119,122.4,129,133.5,139.5,141.8,144.2,147.8,148.9,152,154,157,160.6,162.2]]))
 (w/'report.json').write_text(json.dumps(m,indent=2));check.guard(49)
 m['flags']=[a['frame'] for a in json.loads((w/'guard/transition-guard.json').read_text())['boundaries'] if not a['pass']]
 (O/'manifest.json').write_text(json.dumps(m,indent=2))
if __name__=='__main__':
 compile_scene();prepare();preview(times)
 if 'render' in sys.argv:
  build.edit=build.prepare=lambda i:None
  build.work=lambda i:w;build.out=lambda i:movie;build.master=lambda i:master;build.vtt=lambda i:sub
  build.titles[49]='Creative Thinking · Visual preview · Two recordings pending'
  build.render(49)
 if 'verify' in sys.argv:verify()
