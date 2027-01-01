from pathlib import Path
import sys,shutil,json,subprocess as sp
O=Path(__file__).resolve().parent;B=O.parent
sys.path.insert(0,str(B.parent/'navigate-the-future/updated'))
import build,check
from build import R,ff,V,sha,stamp,np,rows
w=R/'tmp/skills-review/51';w.mkdir(exist_ok=True,parents=True)
S=R/'output/build-your-skills-animated';slug='whats-next'
voice=R/"Prompts/what's next-narration.wav"
script=R/'scripts/video/kits/whats-next-narration.txt'
src=B/'whats-next.mp4'
assert sha(voice)=='3c981543ef48640f4d895bd42026f564a25676eb2208d644929e8d689bb2a866'
assert sha(src)=='4afe9ef631ff23e45e20de316c91604b2e8c3ded933e586e7004f1e779aed501'
movie=O/'whats-next.mp4';master=O/'whats-next-master-1080p.mp4';vtt=movie.with_suffix('.en.vtt')
for mod in [build,check]:
 mod.work=lambda i:w;mod.out=lambda i:movie;mod.master=lambda i:master;mod.vtt=lambda i:vtt;mod.src=lambda i:src
build.prepare=build.edit=lambda i:None
build.titles[51]='What’s Next?'
samp=lambda t:round(48000*t)
n=4200
def at(t):return round(t+1.1*(t>121.69),3)
def mix():
 a=build.audio(voice)
 assert len(a)==samp(137.11)
 track=np.zeros((n*1600,2),np.float32);edits=[]
 for l,r in [(0,121.69),(121.7,137.11)]:
  buf=a[samp(l):samp(r)].copy()
  f=samp(.01 if l else .0005);buf[:f]*=np.linspace(0,1,f)[:,None]
  buf[-480:]*=np.linspace(1,0,480)[:,None]
  i=samp(at(l));track[i:i+len(buf)]=buf;edits.append([at(l),l,r,'Studio'])
 assert np.max(abs(track))<.98
 track.tofile(w/'audio.raw')
 return edits
def captions():
 words=json.loads((O/'words.json').read_text());text=script.read_text().split()
 assert len(words)==393 and len(text)==391
 cuts=[0,10,18,23,35,44,47,55,64,72,81,92,103,111,120,130,146,151,158,165,172,177,187,194,198,210,214,218,230,238,241,250,255,264,268,277,282,289,296,304,309,313,321,330,340,346,351,355,365,377,386,390]
 override={0:0,10:1.94,18:4.27,23:6.67,35:10.62,44:14.34,47:16.32,55:18.72,64:21.68,72:24.29,81:28.18,92:31.16,103:35.19,111:37.7,120:41.83,130:44.71,151:50.29,158:52.68,165:54.83,172:57.58,177:59.65,187:62.95,194:64.92,198:66.42,210:71.12,214:73.69,230:79.95,238:82.95,241:84.21,255:88.49,264:91.27,268:94.17,282:98.73,296:102.98,304:105.93,309:108.11,313:110.8,321:112.8,340:117.96,346:119.97,351:122.07,355:124.21,365:127.6,377:131.33,386:133.66,390:136.16}
 def idx(i):return i-int(i>172)-int(i>237)
 cues=[(at(override.get(i,words[i][0])),' '.join(text[idx(i):idx(j)])) for i,j in zip(cuts,cuts[1:]+[393])]
 def wrap(s):
  if len(s)<=42:return s
  a=s.split()
  opts=[(' '.join(a[:i]),' '.join(a[i:])) for i in range(1,len(a))]
  return '\n'.join(min((p for p in opts if max(map(len,p))<=44),key=lambda p:abs(len(p[0])-len(p[1]))+(14 if p[0].split()[-1] in ('the','a','and','to','in','or','of','an','your','that','their') else 0)))
 out=[]
 for (l,s),(h,_) in zip(cues,cues[1:]+[(138.7,'')]):
  if l==119.97:h=121.83
  assert h>l
  if h-l<.96 or len(s)/(h-l)>24:print('check',l,h,s)
  out.append(stamp(l)+' --> '+stamp(h)+'\n'+wrap(s))
 vtt.write_text('WEBVTT\n\n'+'\n\n'.join(out)+'\n')
 assert ' '.join(s for a,b,s in rows(vtt) if not s.startswith('['))==' '.join(text)
 return len(cues)
def compile_scene():
 if not (w/'bar.png').exists():sp.run(['node',str(V/'render_title_bar.cjs'),'--footer','What’s Next?',str(w/'bar.png')],check=True)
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

cuts=[0,4.25,10.6,16.3,21.65,28.15,35.17,44.66,50.24,54.78,71.07,91.23,108.07,123.13,132.4]
times=[1,3,5.7,8.8,12,15.8,18,20.75,23,26.6,30.7,33.6,36.6,40.8,43.65,47,49.6,51.9,54,56,59,62,64.5,68.8,72,77,82.9,87.8,90.8,92.6,96,100.6,104.5,107.6,109.6,112.4,116,119.45,121.9,124.8,129.7,131.8,134.5,139.4,142]
def setup():
 shutil.copyfile(R/'icons/logo-mark-white-cropped.png',w/'mark.png')
 shutil.copyfile(O/'story.h',w/'story.h');compile_scene()
 np.arange(n,dtype=np.int32).tofile(w/'clock.bin')
 m=dict(id=51,source=sha(src),sourcePath=str(src.relative_to(R)),voicePath=str(voice.relative_to(R)),voice=sha(voice),script=sha(script),frames=n+99,seconds=(n+99)/30,cues=captions(),edits=mix(),joins=[[round(t*30),0] for t in [121.69,122.8]],scene=sha(O/'story.h'))
 (w/'edit.json').write_text(json.dumps(m,indent=2))
 preview(times[:-1])
def verify():
 check.check(51)
 m=json.loads((w/'report.json').read_text())
 m['guardFrames']=sorted(set(m['guardFrames']+m['sceneCuts']+[round(t*30) for t in cuts[1:]]))
 (w/'report.json').write_text(json.dumps(m,indent=2));check.guard(51)
 m['flags']=[a['frame'] for a in json.loads((w/'guard/transition-guard.json').read_text())['boundaries'] if not a['pass']]
 (O/'manifest.json').write_text(json.dumps(m,indent=2))
if __name__=='__main__':
 if 'audio' in sys.argv:mix();captions()
 else:
  setup()
  if 'render' in sys.argv:build.render(51);verify()
