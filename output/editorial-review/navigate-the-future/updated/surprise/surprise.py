"""Where Will AI Land? Rebuild from the three original recordings and prior closing."""
from pathlib import Path
import sys, json, subprocess as sp, shutil, textwrap
O=Path(__file__).resolve().parent
B=O.parent
sys.path.insert(0,str(B))
import build,check
from build import sha,rows,stamp,np,ff,R,E,V
slug='where-will-ai-land'
orig=build.work(40)
w=orig/'surprise'
src=build.out(40)
movie=O/src.name
master=O/build.master(40).name
vtt=movie.with_suffix('.en.vtt')
# Donor, source in/out, caption starts (source seconds), last caption out.
plan=[
(2,0,18.37,[
(0,'AI optimists have plenty of predictions'),
(2.56,'about how artificial intelligence will change your life.'),
(5.97,'And AI worriers have just as many.'),
(8.7,'But what if the biggest change coming our way'),
(11.08,'is something neither group has even considered?'),
(14.02,'To see how that happens, we have to look back to Hanoi in 1902.')],18.17),
(1,28.25,52.61,[
(28.48,'The city’s newly built sewers were overrun with rats,'),
(32.3,'so officials rolled out a plan.'),
(34.28,'They offered a cash reward for every rat’s tail brought in.'),
(37.68,'They figured one tail meant one dead rat.'),
(40.61,'Soon, thousands of tails poured in,'),
(43,'and by all official metrics, the program was working perfectly.'),
(46.88,'Then residents started spotting rats running freely through the streets,'),
(50.74,'completely missing their tails.')],52.48),
(3,64.44,82.51,[
(64.67,'The rat catchers had run the numbers on the bounty.'),
(67.44,'A dead rat pays once, but a live rat pays forever.'),
(71.54,'So they clipped the tails, collected the money,'),
(74.12,'and let the rats go to breed.'),
(76.18,'Enterprising citizens eventually established literal rat farms.'),
(80.03,'The city tried to eliminate a pest')],82.51),
(3,84.29,108.72,[
(84.48,'and instead gave its citizens a very profitable reason'),
(87.99,'to produce more of them.'),
(90.25,'The gap between a creator’s plan and human behavior'),
(93.35,'doesn’t always end in a rat farm.'),
(95.69,'Sometimes the surprise works out well.'),
(98.23,'When phone companies built early text messaging,'),
(100.98,'they intended it to be a highly limited notification system.'),
(104.64,'They used it for simple alerts,'),
(106.33,'like telling a customer they had a new voicemail.')],108.61),
(2,121.07,129.46,[
(121.29,'But young users turned that one-way notification'),
(124.68,'into an active everyday conversation.'),
(127.31,'“Meet at four?”'),
(128.38,'“Sure, where?”')],129.46),
(2,132.1,134.79,[(132.37,'And sometimes, the surprise hits later.')],134.67),
(2,136.12,162.96,[
(136.2,'Houston widened the Katy Freeway to ease traffic,'),
(139.24,'spending $2.8 billion.'),
(142.27,'At first, trips did get faster.'),
(144.99,'But those extra lanes acted as a magnet.'),
(148.06,'Making it easier to drive'),(149.73,'simply encouraged more people to take the highway.'),
(152.69,'From 2011 to 2014, one commute on that widened freeway'),
(157.07,'actually grew 30% longer in the morning'),
(160.31,'and 55% longer in the afternoon.')],162.81),
(2,172.48,178.45,[
(172.78,'So, looking at those track records,'),
(174.99,'what could both sides of today’s AI debate be missing?')],178.25),
(2,185.18,220.19,[
(185.51,'Imagine a scenario where a school decides'),
(187.58,'to give every single student their own personal AI tutor.'),
(191.21,'The optimist points at this and says,'),
(193.45,'“Great, now everyone gets help when they’re stuck.”'),
(196.29,'The worrier says, “Terrible,'),
(198.21,'now everyone just gets their homework done for them.”'),
(201.15,'Then a student tries something different.'),
(203.88,'They tell the tutor,'),
(205.29,'“Solve this math problem, but intentionally make one mistake.'),
(209.15,'And don’t tell me where it is.”'),
(211.09,'The AI generates its response.'),
(213.25,'It calculates that an $80 jacket'),
(215.73,'with a 25% discount applied'),(217.95,'costs $55.')],219.56),
(2,235.18,245.02,[
(235.56,'The student catches the error immediately.'),
(237.67,'They reply, “You took off $25, not 25%.'),
(241.25,'The discount is 20 bucks, so the jacket costs $60.”')],244.7),
(2,248.55,260.4,[
(248.79,'The student is suddenly the one teaching the tutor.'),
(251.73,'Both initial predictions focused entirely'),(254.22,'on what the AI would do to the student.'),
(256.8,'They completely missed what the student would do with the AI.')],260.21),
(2,263.27,267.39,[
(263.38,'The optimists and the worriers might both be right about certain things.')],267.19),
(0,204.15,211.3,[
(204.48,'Some of the biggest results are the ones nobody predicted.'),
(208,'That’s the best reason to stay curious.')],209.95)]
def prepare():
 w.mkdir(parents=True,exist_ok=True)
 assert sha(src)=='68cb3531b8b8b5ca33b57e49e9d5df60b4aeebc90b47741ccd1ac692c2e0bbe8'
 paths=[src]+[R/f'Prompts/where-ai-lands-{i}.mp4' for i in range(1,4)]
 hashes=list(map(sha,paths))
 assert hashes[1:]==['35e01d8be038db34cd0c901367d4cb1a0291192b5d1a31eec208976c443d27bc','621cde1a55ebc21a03825152fd0eed699371f52a24d1f5cca91943178342d9e4','fe9552f9aa75dfaa13806ab4a93ca2b85aa5aff4fc88b3e92b32cf153add4a0f']
 assert [t for a,b,t in list(rows(src.with_suffix('.en.vtt')))[-2:]]==[t for s,t in plan[-1][3]]
 raw=list(map(build.audio,paths))
 data=[];edits=[];blocks=['WEBVTT'];out=0
 for i,l,h,cues,last in plan:
  gain=[1.4,-2,0,-.65][i]
  a=raw[i][round(l*48000):round(h*48000)]*10**(gain/20)
  assert len(a)==round((h-l)*48000)
  fade=np.linspace(0,1,480)[:,None]
  if l:a[:480]*=fade
  a[-480:]*=fade[::-1]
  edits.append(dict(donor=str(paths[i].relative_to(R)),sha=hashes[i],start=l,end=h,output=round(out,3),duration=round(h-l,3),gainDb=gain))
  for (s,t),b in zip(cues,[s for s,_ in cues[1:]]+[last]):
   # Balance two-line captions and favor phrase boundaries.
   txt=t
   if len(t)>42:
    cuts=[j for j,c in enumerate(t) if c==' ' and max(j,len(t)-j-1)<=42]
    j=min(cuts,key=lambda j:abs(j-len(t)/2)-(7 if t[j-1] in ',.!?' else 0))
    txt=t[:j]+'\n'+t[j+1:]
   assert txt.count('\n')<=1,txt
   blocks.append(stamp(out+s-l)+' --> '+stamp(out+b-l)+'\n'+txt)
  data.append(a);out+=h-l
 x=np.vstack(data);n=int(np.ceil(len(x)/1600))
 print('peak',abs(x).max(),n/30)
 assert abs(x).max()<.96
 np.pad(x,((0,n*1600-len(x)),(0,0))).tofile(w/'audio.raw')
 np.arange(n,dtype=np.int32).tofile(w/'clock.bin')
 vtt.write_text('\n\n'.join(blocks)+'\n')
 meta=dict(id=40,slug=slug,title='Where Will AI Land?',source=sha(src),sourcePath=str(src.relative_to(R)),frames=n+99,seconds=(n+99)/30,cues=len(blocks)-1,joins=[[round(a['output']*30),0] for a in edits[1:]],edits=edits)
 (w/'edit.json').write_text(json.dumps(meta,indent=2))
 for a in edits:print(a['output'],a['start'],a['end'])
 for a,b,t in rows(vtt):print(round(a,2),t)
def compile_scene():
 if not (orig/'film.cpp').exists():build.prepare(40)
 for f in 'film.cpp studio.h shared.h hanoi.h draft.h render.h bar.png'.split():shutil.copyfile(orig/f,w/f)
 (w/"atlas.h").write_text((B/"voyage/voyage.h").read_text().split("void chart(){")[0]+"}")
 code=(B/'scenes.h').read_text().split('void scene(){')[0]
 (w/'scenes.h').write_text(code+'\n#include "surprise.h"\n')
 sp.run(['clang++','-O3','-std=c++17','-ffast-math','-DID=40',*['-I'+str(x) for x in [w,O,B,build.O/slug,build.O,V]],'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation','film.cpp','-o','draw'],cwd=w,check=True)

def preview(times):
 from PIL import Image,ImageDraw
 ts=list(map(float,times))
 np.array([round(t*30) for t in ts],np.int32).tofile(w/'preview.bin')
 cols=min(3,len(ts));width=384;h=216
 sheet=Image.new('RGB',(width*cols,((len(ts)+cols-1)//cols)*h))
 raw=sp.check_output(['./draw','768','0',str(len(ts)),'30','preview'],cwd=w)
 for j,t in enumerate(ts):
  pic=Image.frombytes('RGB',(768,432),raw[j*768*432*4:(j+1)*768*432*4],'raw','BGRX').resize((width,h),Image.Resampling.LANCZOS)
  ImageDraw.Draw(pic).text((1,1),str(t),fill='yellow',stroke_width=1,stroke_fill='black')
  sheet.paste(pic,(j%cols*width,j//cols*h))
 sheet.save(w/'preview.jpg',quality=95)

def validate():
 check.check(40)
 m=json.loads((w/'report.json').read_text())
 m['plannedFrames']=[int(np.ceil(30*t)) for t in [13.94,17.36,20.68,24.35,27.72,30.61,37,42.81,45.64,49.75,52.41,54.3,58.24,72.12,74.66,85.38,88.71,93.74,112.72,123.26,129.32,135.09,140.18,145,147.72,154.91,157.1,166.52,174.04,177.09,182.22,190.17,197.1]]
 m['guardFrames']=sorted(set(m['guardFrames']+m['sceneCuts']+m['plannedFrames']))
 (w/'report.json').write_text(json.dumps(m,indent=2))
 check.guard(40)
 m['flags']=[k['frame'] for k in json.loads((w/'guard/transition-guard.json').read_text())['boundaries'] if not k['pass']]
 (O/'manifest.json').write_text(json.dumps(m,indent=2))
if __name__=='__main__':
 for mod in build,check:
  mod.work=lambda i:w;mod.src=lambda i:src;mod.out=lambda i:movie;mod.master=lambda i:master;mod.vtt=lambda i:vtt
 build.edit=build.prepare=lambda i:None
 if 'prepare' in sys.argv:prepare()
 if 'compile' in sys.argv:compile_scene()
 if 'render' in sys.argv:build.render(40)
 if 'verify' in sys.argv:validate()
 if 'preview' in sys.argv:preview(sys.argv[sys.argv.index('preview')+1:])
