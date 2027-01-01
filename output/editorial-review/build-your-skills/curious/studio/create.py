from pathlib import Path
import sys,shutil,json,subprocess as sp
O=Path(__file__).resolve().parent
sys.path.insert(0,str(O.parent))
import make
from make import R,sha,build,ff,rows,stamp,np
import check
w=make.w/'studio';w.mkdir(exist_ok=True)
shutil.copyfile(make.w/'bar.png',w/'bar.png')
make.w=w
voice=R/'Prompts/curiousity-narration.wav'
script=R/'scripts/video/kits/curiosity-narration.txt'
src=O.parent/'definition/curiosity.mp4'
assert sha(voice)=='79a7429d46bb78ae9dc9b2fcabd90f8312e81cd1d90f3541ad3f6de382844cc9'
assert sha(src)==json.loads((src.parent/'manifest.json').read_text())['sha256']
movie=O/'curiosity.mp4';master=O/'curiosity-master-1080p.mp4';vtt=movie.with_suffix('.en.vtt')
for mod in [build,check]:
 mod.work=lambda i:w;mod.out=lambda i:movie;mod.master=lambda i:master;mod.vtt=lambda i:vtt;mod.src=lambda i:src
build.prepare=build.edit=lambda i:None
build.titles[50]='Curiosity'
samp=lambda t:round(48000*t)
n=round(165.4*30)
def at(t):return round(t+2.1*(t>=87.55)+2.1*(t>=92.18),3)
bounce=[87.3,88.05,88.8,93.9,94.65,95.4]
def mix():
 a=build.audio(voice)
 assert len(a)==samp(160.25)
 track=np.zeros((n*1600,2),np.float32);edits=[]
 for l,r in [(0,86.99),(87.72,91.5),(92.4,160.25)]:
  buf=a[samp(l):samp(r)].copy()
  f=samp(.012 if l else .001);buf[:f]*=np.linspace(0,1,f)[:,None]
  buf[-576:]*=np.linspace(1,0,576)[:,None]
  i=samp(at(l));track[i:i+len(buf)]=buf;edits.append([at(l),l,r,'Studio'])
 for j,fx in enumerate(make.sound()):
  for k,t in enumerate(bounce[3*j:3*j+3]):
   i=samp(t);track[i:i+len(fx)]+=fx*[.73,.67,.6][k]
 print('peak',np.max(abs(track)))
 assert np.max(abs(track))<.98
 track.tofile(w/'audio.raw')
 return edits
def captions():
 words=json.loads((O/'words.json').read_text())
 text=script.read_text().split()
 assert len(words)==451 and len(text)==450
 cuts=[0,11,22,32,39,46,55,63,70,71,77,82,94,101,105,110,115,117,125,130,139,141,145,151,158,166,171,180,184,188,193,200,207,213,222,229,233,245,255,259,262,271,276,284,292,302,307,316,320,324,329,338,340,345,352,361,370,375,384,397,403,412,422,429,439,443,446]
 override={32:9.30,39:11.44,125:45.62,130:46.98,292:103.19,0:0,11:2.91,22:7.03,46:14.59,55:17.98,63:21.03,70:23.44,71:24.78,82:29.98,101:35.16,105:36.99,141:51.37,166:60.30,171:62.15,200:72.38,233:83.1,245:87.82,259:92.55,262:94.04,284:101.35,329:116.23,370:132.19,422:149.95,439:155.07}
 cues=[]
 for i,j in zip(cuts,cuts[1:]+[451]):
  if i in [245,259]:cues.append((87.19 if i==245 else 93.76,'[Three bounces echo in the empty gym]' if i==245 else '[Three bounces with much less echo]'))
  cues.append((at(override.get(i,words[i][0])),' '.join(text[i-int(i>382):j-int(j>382)])))
 def wrap(s):
  if len(s)<=42:return s
  a=s.split()
  opts=[(' '.join(a[:i]),' '.join(a[i:])) for i in range(1,len(a))]
  return '\n'.join(min((p for p in opts if max(map(len,p))<=44),key=lambda p:abs(len(p[0])-len(p[1]))+(14 if p[0].split()[-1] in ('the','a','and','to','in','or','of','an','your','that','their') else 0)))
 out=[]
 for (l,s),(h,_) in zip(cues,cues[1:]+[(164.78,'')]):
  if h==87.19 or h==93.76:h-=.12
  assert h>l
  if h-l<.96 or len(s)/(h-l)>23:print('check',l,h,s)
  out.append(stamp(l)+' --> '+stamp(h)+'\n'+wrap(s))
 vtt.write_text('WEBVTT\n\n'+'\n\n'.join(out)+'\n')
 assert ' '.join(s for a,b,s in rows(vtt) if not s.startswith('['))==' '.join(text)
 return len(cues)
cuts=[0,6.93,14.47,17.87,20.93,24.74,32.6,35.13,45.6,51.33,60.27,72.33,83.06,89.86,96.7,103.13,105.5,110.3,114.83,115.06,116.56,120.4,125,132.8,136.3,141.33,147.68,153.98,159.24,165.4]
times=[1.5,5.1,8.5,13,16.8,19.3,23.8,27.9,34.4,44.9,50.5,58,70,80,87.3,95.4,102,104,108,113.9,116.1,119.1,124.5,131.6,135.9,139.3,143.9,147.2,150.1,153.2,156.9,164.8,168.2]
def setup():
 shutil.copyfile(O/'story.h',w/'story.h');make.compile_scene()
 np.arange(n,dtype=np.int32).tofile(w/'clock.bin')
 m=dict(id=50,source=sha(src),sourcePath=str(src.relative_to(R)),voicePath=str(voice.relative_to(R)),voice=sha(voice),script=sha(script),frames=n+99,seconds=(n+99)/30,cues=captions(),edits=mix(),joins=[[round(t*30),0] for t in [86.99,89.82,93.6,96.6]],scene=sha(O/'story.h'),bounces=bounce)
 (w/'edit.json').write_text(json.dumps(m,indent=2))
 make.preview(times[:-1])
def verify():
 check.check(50)
 m=json.loads((w/'report.json').read_text())
 m['guardFrames']=sorted(set(m['guardFrames']+m['sceneCuts']+[round(t*30) for t in cuts[1:]+bounce]))
 (w/'report.json').write_text(json.dumps(m,indent=2));check.guard(50)
 m['flags']=[a['frame'] for a in json.loads((w/'guard/transition-guard.json').read_text())['boundaries'] if not a['pass']]
 (O/'manifest.json').write_text(json.dumps(m,indent=2))
if __name__=='__main__':
 if 'audio' in sys.argv:mix();captions()
 else:
  setup()
  if 'render' in sys.argv:build.render(50);verify()
