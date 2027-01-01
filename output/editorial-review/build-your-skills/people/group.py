from pathlib import Path
import sys,subprocess as sp,json,os
O=Path(__file__).resolve().parent;B=O.parent;sys.path.insert(0,str(B.parent/'navigate-the-future/updated'))
import build
from build import R,ff,V,sha,stamp,np,rows
w=R/'tmp/skills-review/48';w.mkdir(exist_ok=True,parents=True)
S=R/'output/build-your-skills-animated';slug='people-skills'
src=B/(slug+'.mp4');vtt=src.with_suffix('.en.vtt');voice=S/slug/'voice.wav'
assert sha(src)=='88f55c68ffbd3752f1f49d0f20c79b8ac144a02e2df8388581401d674dcbed9a'
assert sha(vtt)=='bdf53a5409343e329aead6779c02aad22e6577d94093b55919cfa1128271128a'
assert sha(voice)=='98e94474964613e7346db94a04576e7c3c59c0e794fdb43024f1a5c58b21622a'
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
cuts=[(732,45,'Allow three seconds to respond'),(1272,173,'Cut the redundant explanation'),(3936,45,'Shorten the wait for Jordan')]
def move(t):return round(t-sum(min(k,max(0,t*30-f)) for f,k,_ in cuts)/30,3)
def prepare():
 a=build.audio(voice)
 assert len(a)==4160*1600
 # Restore the three deliberate holds from the review timeline to work in its clock.
 for at,l in [(718,120),(3925,90),(4074,72)]:
  a=np.concatenate([a[:at*1600],np.zeros((l*1600,2),np.float32),a[at*1600:]])
 assert len(a)==4442*1600
 b=build.audio(src)[:len(a)]
 assert np.corrcoef(a[::10,0],b[::10,0])[0,1]>.998
 clock=np.arange(4442,dtype=np.int32)
 for f,k,name in reversed(cuts):
  i=f*1600;j=(f+k)*1600
  print(name,abs(a[i-300:i+300]).max(),abs(a[j-300:j+300]).max())
  assert max(abs(a[i-300:i+300]).max(),abs(a[j-300:j+300]).max())<.01
  a[i-240:i]*=np.linspace(1,0,240)[:,None];a[j:j+240]*=np.linspace(0,1,240)[:,None]
  a=np.concatenate([a[:i],a[j:]]);clock=np.concatenate([clock[:f],clock[f+k:]])
 assert len(clock)*1600==len(a)
 a.tofile(w/'audio.raw');clock.tofile(w/'clock.bin')
 cues=[(l,r,c.split('\n',1)[1]) for (l,r,_),c in zip(rows(sourcecaps),sourcecaps.read_text().strip().split('\n\n')[1:])]
 cues[8:11]=[(36.75,38.78,'Maya actually has a valid point.'),(39.04,42.23,'The third example they included doesn’t\nmatch the assignment’s instructions.')]
 assert cues[10][2].startswith('Her idea')
 cues[-3]=(134.93,138.53,'[On screen] Maya, you caught what we\nmissed. Thanks for speaking up.')
 cues[-2]=(138.83,142.18,cues[-2][2])
 caps=[(move(l),move(r),s) for l,r,s in cues]
 assert all(h>l and (not k or l>=caps[k-1][1]) for k,(l,h,t) in enumerate(caps))
 vtt.write_text('WEBVTT\n\n'+'\n\n'.join(stamp(l)+' --> '+stamp(r)+'\n'+s for l,r,s in caps)+'\n')
 n=len(clock)+99
 m=dict(id=48,source=sha(src),sourcePath=str(src.relative_to(R)),voice=sha(voice),frames=n,seconds=n/30,joins=[[round(move(f/30)*30),0]for f,k,_ in cuts],cues=len(caps),edits=cuts,pickup=dict(text=(O/'PICKUP.txt').read_text().strip(),range=list(caps[-3][:2]),status='on screen only'))
 (w/'edit.json').write_text(json.dumps(m,indent=2));print(n,n/30,caps[-3:])
boundaries=[3.18,17.23,28.18,36.65,48.31,52.53,58.86,67.76,75.23,82.24,87.07,96.65,107.43,115.34,126.65,129.25,134.93,138.78,142.52]
def verify():
 check.check(48)
 m=json.loads((w/'report.json').read_text())
 m['guardFrames']=sorted(set(m['guardFrames']+m['sceneCuts']+[round(move(t)*30) for t in boundaries]))
 (w/'report.json').write_text(json.dumps(m,indent=2));check.guard(48)
 m['flags']=[k['frame'] for k in json.loads((w/'guard/transition-guard.json').read_text())['boundaries'] if not k['pass']]
 (O/'manifest.json').write_text(json.dumps(m,indent=2))
if __name__=='__main__':
 if 'prepare' in sys.argv:prepare()
 if 'compile' in sys.argv:compile_scene()
 if 'preview' in sys.argv:preview([1.8,4.8,7.8,11.5,15.8,19,23,30,35,37.7,41,51,56,62.5,66,71,74.3,78,81,86,90.2,95,100,106,109,114,117,121,126,128.6,132,136.2,142,146,147.8,133])
 if 'render' in sys.argv:build.render(48)
 if 'verify' in sys.argv:verify()
