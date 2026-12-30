"""Build tracker lesson 36 from the frozen 2:51 version and short Kokoro pickups."""
from pathlib import Path
import sys
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent))
import build as old
from build import *
from tracker import pic,clock
from pickups import lines
i=36
w=R/'tmp/nav-voyage/36'
w.mkdir(parents=True,exist_ok=True)
source=out(i);movie=D/source.name;full=D/master(i).name;webvtt=D/vtt(i).name
meta=json.loads((B/'manifest.json').read_text())[1]
assert sha(source)==meta['sha256']=='3df3f8f6d5d49c0164064b1f02a8cbed3187105a2392f3c25f5822bfc806d1af'
assert sha(vtt(i))==meta['captions']
def prepare_audio():
 a=audio(source)
 cues=[None]+list(rows(vtt(i)))
 outc=[];audio_parts=[];plan=[];markers={}
 def time():return sum(map(len,audio_parts))/48000
 def add(key,s,b,lo,hi,custom={}):
  t=time();markers[key]=round(t,4)
  take=a[round(s*48000):round(b*48000)].copy()
  for j in range(lo,hi+1):
   st,en,words=custom.get(j,cues[j])
   outc.append((max(s,st)-s+t,min(b,en)-s+t,words))
  put(take)
  plan.append(dict(name=key,start=s,end=b,output=t,duration=time()-t))
 def put(take):
  take[:288]*=np.linspace(0,1,288)[:,None];take[-288:]*=np.linspace(1,0,288)[:,None];audio_parts.append(take)
 def pickup(key,tail=.31,head=.27):
  z=audio(D/(key+'.wav')).copy()
  x=np.mean(z[:len(z)//480*480,0].reshape(-1,480)**2,axis=1)
  idx=np.where(x>.000035)[0];lo=int(idx[0])*480;hi=int(idx[-1]+1)*480
  gain=.14/np.sqrt(np.mean(x[x>.0001]))
  z*=gain
  mask=abs(z)>.79;z[mask]=np.sign(z[mask])*(.79+.17*np.tanh((abs(z[mask])-.79)/.17))
  t=time(); markers[key]=round(t,4)
  z=z[lo-round(head*48000):hi+round(tail*48000)]
  put(z)
  outc.append((t+head-.09,time()-tail+.08,lines[key][0]))
  plan.append(dict(name=key,donor=key+'.wav',sha=sha(D/(key+'.wav')),output=t,duration=time()-t,gain=float(gain)))
 add('intro',0,20.63,1,6,{6:(18.68,20.35,'these massive systems for a living.')})
 pickup('right')
 add('dario',26.33,33.21,8,9)
 add('medicine',34.44,45.92,10,12,{10:(34.55,37.567,'He says, AI-enabled biology and medicine')})
 pickup('wrong',.29)
 add('geoff',63.23,84.88,18,23)
 pickup('second',.33)
 add('society',50.27,60.82,14,16,{14:(50.42,53.607,'Humanity is about to be handed almost unimaginable power,')})
 pickup('hope',.39);pickup('ask',.22)
 # Reuse the original comparison room tone, allowing for the air around pickups.
 put(a[round(95.65*48000):round(98.31*48000)].copy())
 pickup('both');pickup('decade',.34)
 add('hands',106.15,113.18,29,30)
 pickup('poster')
 add('act',113.28,154.53,31,40)
 add('close',158.62,(meta['frames']-99)/30,42,43)
 y=np.concatenate(audio_parts);n=round(len(y)/1600)
 y=np.pad(y,((0,max(n*1600-len(y),0)),(0,0)))[:n*1600];y.tofile(w/'audio.raw')
 markers['endfilm']=round(n/30,4)
 (w/'timeline.h').write_text('namespace at {\n'+''.join(f'constexpr double {k}={t};\n' for k,t in markers.items())+'}\n')
 print(markers,flush=True)
 def wrap(t):return textwrap.fill(t,43,break_long_words=False,break_on_hyphens=False)
 webvtt.write_text('WEBVTT\n\n'+'\n\n'.join(stamp(x)+' --> '+stamp(y)+'\n'+wrap(t) for x,y,t in outc)+'\n')
 for (s,b,t),(u,_,_) in zip(outc,outc[1:]):assert 0<=s<b<=u+.0001,(s,b,t,u)
 report=dict(id=i,title=titles[i],slug=names[i],source=sha(source),sourcePath=str(source.relative_to(R)),edits=plan,frames=n+99,seconds=(n+99)/30,cues=len(outc),markers=markers,joins=[[round(p['output']*30),0] for p in plan[1:]])
 (w/'edit.json').write_text(json.dumps(report,indent=2))
 sp.run([ff,'-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i',w/'audio.raw','-ac','1','-ar','24000',w/'listen.wav'],check=True)
 return n
def compile_film():
 for png in list(D.glob('*.png'))+list(D.glob('*.jpg')):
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
 code+='\n#include "headlines.h"\n'
 code+=(O/'render.h').read_text().replace('push(0,80);','push(0,720);').replace('1280,80),bar','1280,56),bar').replace('j=w*(h/9);j<w*h','j=0;j<w*(h*664/720)').replace('((r>>24)+(r>>16&255)-255)*.013','(int((r>>24)+(r>>16&255))-255)*.024')
 (w/'film.cpp').write_text(code)
 sp.run(['clang++','-O3','-std=c++17','-ffast-math',*['-I'+str(x) for x in [w,D,S,O,V]],'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation','film.cpp','-o','draw'],cwd=w,check=True)
def preview():
 compile_film()
 times=[3,9,14,18,27,39,50,56,64,69,76,85,89,94,96,102,107,116,124,128,140,144,149,156]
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
 old.render(36)
if __name__=='__main__':globals()[sys.argv[1]]()
