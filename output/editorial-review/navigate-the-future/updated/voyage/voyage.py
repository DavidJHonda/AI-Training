"""Build the alternate lesson 35 review cut. Run from project root."""
import sys
from pathlib import Path
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent))
import build as old
from build import *
from tracker import pic,clock
i=35
w=R/'tmp/nav-voyage/35'
w.mkdir(parents=True,exist_ok=True)
movie=D/out(i).name
webvtt=D/vtt(i).name
full=D/master(i).name
source=out(i)
meta=json.loads((B/'manifest.json').read_text())[0]
assert sha(source)==meta['sha256']=='fc10122979607bcb6e11733542aa564133d127d404505cd71418fc1ffd5361f7'
assert sha(vtt(i))==meta['captions']
# Clock in seconds of the previous 2:10 review cut. Preserve quiet lead-in.
cuts=[(0.25,6.945),(59.40,64.7333333333),(98.60,103.5333333333)]
def at(t):
 return round(t-sum(max(0,min(t,y)-x) for x,y in cuts),3)
def prepare_audio():
 a=audio(source)[:(meta['frames']-99)*1600].copy()
 plan=[]
 for x,y in cuts:
  l,r=round(x*48000),round(y*48000)
  plan.append(dict(start=x,end=y,output=at(x),duration=0))
  a[l-432:l]*=np.linspace(1,0,432)[:,None]
  a[r:r+144]*=np.linspace(0,1,144)[:,None]
 keep=np.ones(len(a),bool)
 for x,y in cuts:keep[round(48000*x):round(48000*y)]=False
 a=a[keep]
 frames=round(len(a)/1600)
 a=a[:frames*1600] if len(a)>=frames*1600 else np.pad(a,((0,frames*1600-len(a)),(0,0)))
 a.tofile(w/'audio.raw')
 cues=list(rows(vtt(i)))
 lines=[(.25,9.8,'The question almost everyone is arguing about right now.'),
 (10.24,12.1,'Where does all this actually land?'),(12.58,14.08,"You've definitely heard the voices already.")]
 lines+=cues[3:14]
 lines+=[(65,67.8,'Meanwhile, AI optimists stare at the exact same')]
 lines+=cues[16:23]
 lines+=[(103.77,106.94,'This section will help you answer three specific questions.')]
 lines+=cues[25:28]+[(121.18,123.1,"Nobody has a map of what's coming."),(123.25,125.44,"You're ready to sail into the blank space.")]
 def wrap(s):return textwrap.fill(s,42,break_long_words=False,break_on_hyphens=False)
 webvtt.write_text('WEBVTT\n\n'+'\n\n'.join(stamp(at(s))+' --> '+stamp(at(b))+'\n'+wrap(txt) for s,b,txt in lines)+'\n')
 text=' '.join(t for _,_,t in cues)
 expected=text[text.index('the question almost'):].replace('the question almost','The question almost',1).replace('They picture a technology that destroys jobs, hacks systems, and takes over the world. ','').replace("That doesn't mean it keeps getting better forever, just that the technology isn't going away. ",'')
 assert ' '.join(t for _,_,t in rows(webvtt))==expected
 for (s,b,t),(u,_,_) in zip(list(rows(webvtt)),list(rows(webvtt))[1:]):assert 0<=s<b<=u,(s,b,t,u)
 report=dict(id=35,title=titles[i],slug=names[i],source=sha(source),sourcePath=str(source.relative_to(R)),edits=plan,frames=frames+99,seconds=(frames+99)/30,cues=len(lines),joins=[[round(at(x)*30),0] for x,y in cuts[1:]])
 (w/'edit.json').write_text(json.dumps(report,indent=2))
 print(frames,report['seconds'],report['joins'],flush=True)
 return frames
def compile_film():
 for png in D.glob('*.png'):
  dest=w/png.name
  if dest.is_symlink():assert dest.resolve()==png
  else:shutil.copyfile(png,dest)
 if not (w/'bar.png').exists():
  if (work(i)/'bar.png').exists():shutil.copyfile(work(i)/'bar.png',w/'bar.png')
  else:
   env=dict(os.environ,NODE_PATH=str(Path.home()/'.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules'))
   sp.run(['node',V/'render_title_bar.cjs','--footer',titles[i],w/'bar.png'],check=True,env=env)
 code=(S/'draw.cpp').read_text().split('#if SECTION')[0]
 shared=(B/'scenes.h').read_text()
 code+=shared[shared.index('void thoughtLines'):shared.index('void scene()')]
 code+='void questions(){\n'+shared[shared.index(' bg(0x30225a'):shared.index(' double u=T;T=45;')].replace('end();end();}return;}','end();end();}return;}')
 code+='\n#include "voyage.h"\n'
 code+=(O/'render.h').read_text().replace('push(0,80);','push(0,720);').replace('1280,80),bar','1280,56),bar').replace('j=w*(h/9);j<w*h','j=0;j<w*(h*664/720)').replace('((r>>24)+(r>>16&255)-255)*.013','(int((r>>24)+(r>>16&255))-255)*.024')
 (w/'film.cpp').write_text(code)
 sp.run(['clang++','-O3','-std=c++17','-ffast-math',*['-I'+str(x) for x in [D,S,O,V]],'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation','film.cpp','-o','draw'],cwd=w,check=True)
def preview():
 compile_film()
 times=[1,4.4,8,13,18,23,26,29,34,39,44,49,53,58,62,65,68,71,73,76,80,84,95,107]
 sheet=Image.new('RGB',(4*352,6*198))
 for j,t in enumerate(times):
  data=sp.check_output(['./draw','704',str(t),'1','30'],cwd=w)
  img=Image.frombytes('RGB',(704,396),data,'raw','BGRX').resize((352,198))
  ImageDraw.Draw(img).text((6,165),str(t),fill='white',stroke_width=2,stroke_fill='black')
  sheet.paste(img,(352*(j%4),198*(j//4)))
 sheet.save(w/'shots.jpg',quality=94)
def render():
 n=prepare_audio();compile_film()
 # Share course encoder and footer/outro timing without touching earlier review assets.
 np.arange(n,dtype=np.int32).tofile(w/'clock.bin')
 old.work=lambda i:w
 old.out=lambda i:movie
 old.master=lambda i:full
 old.vtt=lambda i:webvtt
 old.edit=old.prepare=lambda i:None
 old.render(35)
if __name__=='__main__':globals()[sys.argv[1]]()
