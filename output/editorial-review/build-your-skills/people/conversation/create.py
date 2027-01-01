from pathlib import Path
import sys,subprocess as sp,json,os
O=Path(__file__).resolve().parent;B=O.parents[1];sys.path.insert(0,str(B.parent/'navigate-the-future/updated'))
import build
from build import R,ff,V,sha,stamp,np,rows
w=R/'tmp/skills-review/48/conversation';w.mkdir(exist_ok=True,parents=True)
S=R/'output/build-your-skills-animated';slug='people-skills'
src=O.parent/'pause'/'people-skills.mp4'
voice=O.parent/'studio-2'/'people-skills-clean.wav'
vtt=src.with_suffix('.en.vtt')
assert sha(src)=='c38d743e795f42c44520e12aae1be3b138a161c4a2aea296d0b7033b36641764'
assert sha(voice)=='b279899076b14c17600f872080fc5769c9338c79e80f4ffa9f8e234149140082'
def compile_scene():
 if not (w/'bar.png').exists():sp.run(['node',str(V/'render_title_bar.cjs'),'--footer','People Skills',str(w/'bar.png')],check=True)
 code=(S/'film.cpp').read_text().split('#include "lesson.h"')[0]
 (w/'film.cpp').write_text(code+'\n#include "people.h"\n#include "render.h"\n')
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
import check
sourcecaps=vtt
movie=O/src.name;master=O/(slug+'-master-1080p.mp4');vtt=O/sourcecaps.name
build.titles[48]='People Skills'
for mod in build,check:
 mod.work=lambda i:w;mod.src=lambda i:src;mod.out=lambda i:movie;mod.master=lambda i:master;mod.vtt=lambda i:vtt
build.edit=build.prepare=lambda i:None
boundaries=[2.86,5.48,8.01,10.34,11.98,14.65,23.4,25.42,28.12,30.6,33.27,37.77,43.87,49.1,51.63,54.7,59.3,62.97,67.48,70.98,74.7,79.02,86.04,89.22,97.55,101.77,106.39,109.87,112.17,118.38,124.32,125.65,127.13,130.17,132.48]
times=[1,4.3,6,9.4,11,13.5,15,17.7,20.8,22.5,24.6,26.8,29,32.6,34,36.6,39,42.8,45,48,50.5,53.5,56.5,59,61.7,64,67,69.8,72,75.5,78,80.8,82.8,85.3,87.6,91,94.7,97,100,103,105.8,109,111.6,113.9,116.9,120.4,123.4,125,126.8,129,131.7,134.8]
def prepare():
 import re
 a=build.audio(voice).copy()
 n=4080
 assert len(a)==6481920
 # Match course level and hold the last thought before the silent URL.
 a*=10**(.4/20)
 assert abs(a).max()<.9
 np.pad(a,((0,n*1600-len(a)),(0,0))).tofile(w/'audio.raw')
 np.arange(n,dtype=np.int32).tofile(w/'clock.bin')
 caps=[]
 for c in (O/'lines.txt').read_text().strip().splitlines():
  l,r,s=c.split(' ',2);l=float(l);r=float(r)
  assert l<r and (not caps or l>=caps[-1][1])
  assert max(map(len,s.split('|')))<=44 and len(s.split('|'))<=2,s
  caps.append((l,r,s.replace('|','\n')))
 assert ' '.join(' '.join(s.split()) for l,r,s in caps)==' '.join((O/'script.md').read_text().split())
 vtt.write_text('WEBVTT\n\n'+'\n\n'.join(stamp(l)+' --> '+stamp(r)+'\n'+s for l,r,s in caps)+'\n')
 m=dict(id=48,source=sha(src),sourcePath=str(src.relative_to(R)),voice=sha(voice),voicePath=str(voice.relative_to(R)),script=sha(O/'script.md'),frames=n+99,seconds=(n+99)/30,joins=[],cues=len(caps),boundaries=boundaries)
 (w/'edit.json').write_text(json.dumps(m,indent=2))
 print('Captions',len(caps),'duration',m['seconds'])
def verify():
 check.check(48)
 m=json.loads((w/'report.json').read_text())
 m['guardFrames']=sorted(set(m['guardFrames']+m['sceneCuts']+[int(np.ceil(t*30)) for t in boundaries]))
 (w/'report.json').write_text(json.dumps(m,indent=2));check.guard(48)
 m['flags']=[k['frame'] for k in json.loads((w/'guard/transition-guard.json').read_text())['boundaries'] if not k['pass']]
 (O/'manifest.json').write_text(json.dumps(m,indent=2))
if __name__=='__main__':
 if 'prepare' in sys.argv:prepare()
 if 'compile' in sys.argv:compile_scene()
 if 'preview' in sys.argv:preview(times)
 if 'render' in sys.argv:build.render(48)
 if 'verify' in sys.argv:verify()
