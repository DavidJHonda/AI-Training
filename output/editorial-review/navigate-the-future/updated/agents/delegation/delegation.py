"""Insert the delegation example before the original two-line close."""
from pathlib import Path
import sys, json, subprocess as sp, shutil
O=Path(__file__).resolve().parent
P=O.parent
B=P.parent
sys.path.insert(0,str(P))
import agents
from agents import build,check,sha,rows,stamp,np,ff,R,E,V,slug
w=agents.w/'delegation'
src=agents.movie
movie=O/src.name
master=O/agents.master.name
vtt=movie.with_suffix('.en.vtt')
donor=R/'Prompts/AI-Agents-Narration-2.wav'
at=3831
extra=978
delay=.1
cuts=[(2.36,2.89),(6.70,6.80),(10.74,10.96),(12.89,13.49),(14.74,15.24),(29.07,29.55),(33.04,33.17)]
def local(t):return round(delay+t-sum(max(0,min(t,r)-l) for l,r in cuts),5)
def prepare():
 w.mkdir(parents=True,exist_ok=True)
 assert sha(src)=='46382158088418f837acbf242dd89f61eb3e7602a7f29e9ff248aeb004014871'
 assert sha(donor)=='e5c944dd91d98b4c9322ded487c07bf91cc29435ecf7768a1eee354da699c0d8'
 prev=json.loads((P/'manifest.json').read_text())
 if not (agents.w/'audio.raw').exists():agents.prepare()
 assert sha(agents.w/'audio.raw')=='00ad63eb09e87c3b7da80abd9708699228d9938e87521cbc557a5bf599f6a9e2'
 assert sha(agents.vtt)==prev['captions']
 a=np.fromfile(agents.w/'audio.raw',np.float32).reshape(-1,2)
 c=np.fromfile(agents.w/'clock.bin',np.int32)
 assert c[at]==4219 and len(c)*1600==len(a)
 voice=build.audio(donor)*10**(1.35/20)
 assert len(voice)==round(34.87*48000)
 # Leave the spoken audio at its original rate. Fade through room tone only.
 fade=np.linspace(0,1,384)[:,None]
 for l,r in reversed(cuts):
  u,v=round(l*48000),round(r*48000)
  assert max(abs(voice[u-384:u]).max(),abs(voice[v:v+384]).max())<.008
  voice[u-384:u]*=fade[::-1];voice[v:v+384]*=fade
  voice=np.vstack([voice[:u],voice[v:]])
 assert len(voice)==round((local(34.87)-delay)*48000)
 voice[:72]*=np.linspace(0,1,72)[:,None]
 voice[-288:]*=fade[:288][::-1]*383/287
 insert=np.zeros((extra*1600,2),np.float32)
 insert[4800:4800+len(voice)]=voice
 n=at*1600
 np.vstack((a[:n],insert,a[n:])).tofile(w/'audio.raw')
 np.r_[c[:at],np.arange(extra,dtype=np.int32)+9000,c[at:]].tofile(w/'clock.bin')
 cues=[(0,2.19,'So how much of the job would you hand over?'),
 (2.93,4.12,'Say you tell an agent,'),
 (4.12,6.60,'“Find me the best deal on basketball shoes.”'),
 (7.04,8.94,'It finds a pair for ninety dollars.'),
 (9.28,10.69,'Shipping adds another twenty.'),
 (11.29,12.55,'Should it go ahead and buy them?'),
 (13.59,14.73,'Try this instead.'),
 (15.38,18.56,'“Find the best deal on these basketball\nshoes in a size eleven.'),
 (18.85,20.94,'Compare three reputable stores'),
 (20.94,24.56,'and keep the total under a hundred dollars,\nincluding shipping.'),
 (25.04,26.35,'Show me your recommendation'),
 (26.35,28.73,'and wait for my approval\nbefore buying anything.”'),
 (29.66,31.31,'You’ve set the goal and the boundaries.'),
 (31.52,32.99,'The agent compares prices.'),
 (33.40,34.86,'You decide whether to buy.')]
 assert ' '.join(' '.join(t.split()) for l,r,t in cues)==' '.join((R/'gemini-notebook/ai-agents/DELEGATION.txt').read_text().split())
 old=agents.vtt.read_text().strip().split('\n\n')
 parts=old[:-2]
 for l,r,t in cues:parts.append(stamp(at/30+local(l))+' --> '+stamp(at/30+local(r))+'\n'+t)
 for (l,r,t),b in zip(list(rows(agents.vtt))[-2:],old[-2:]):
  parts.append(stamp(l+extra/30)+' --> '+stamp(r+extra/30)+'\n'+b.split('\n',1)[1])
 vtt.write_text('\n\n'.join(parts)+'\n')
 assert all(a[1]<=b[0] for a,b in zip(rows(vtt),list(rows(vtt))[1:]))
 joins=prev['joins'][:-1]+[[at,extra]]
 m=dict(id=41,slug=slug,title='AI Agents',source=sha(src),sourcePath=str(src.relative_to(R)),frames=prev['frames']+extra,seconds=(prev['frames']+extra)/30,cues=len(parts)-1,joins=joins,edits=[dict(start=at/30,end=at/30,output=at/30,duration=extra/30,donor=str(donor.relative_to(R)),sha=sha(donor),lead=delay,gainDb=1.35,trimmedPauses=cuts)])
 (w/'edit.json').write_text(json.dumps(m,indent=2))
 print([(local(l),local(r),t[:13]) for l,r,t in cues])
def compile_scene():
 if not (agents.orig/'film.cpp').exists(): build.prepare(41)
 for f in 'film.cpp studio.h shared.h hanoi.h draft.h render.h bar.png'.split():shutil.copyfile(agents.orig/f,w/f)
 code=(B/'scenes.h').read_text().split('void scene(){')[0]
 (w/'scenes.h').write_text(code+'\n#define scene earlierScene\n#include "agents.h"\n#undef scene\n#include "delegation.h"\n')
 sp.run(['clang++','-O3','-std=c++17','-ffast-math','-DID=41',*['-I'+str(x) for x in [w,O,P,B,build.O/slug,build.O,V]],'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation','film.cpp','-o','draw'],cwd=w,check=True)
if __name__=='__main__':
 if 'prepare' in sys.argv:prepare()
 if 'compile' in sys.argv:compile_scene()
 for mod in build,check:
  mod.work=lambda i:w;mod.src=lambda i:src;mod.out=lambda i:movie;mod.master=lambda i:master;mod.vtt=lambda i:vtt
 build.edit=build.prepare=lambda i:None
 if 'render' in sys.argv:build.render(41)
 if 'verify' in sys.argv:
  agents.w=w;agents.O=O;agents.validate()
 if 'preview' in sys.argv:
  agents.w=w;agents.preview([300+float(t) for t in sys.argv[sys.argv.index('preview')+1:]])
