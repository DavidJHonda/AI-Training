from pathlib import Path
import sys,shutil,json
O=Path(__file__).resolve().parent
sys.path.insert(0,str(O.parent/'narrated'))
import finish as old
from finish import make,build,check,sha,rows,stamp,np,R,voice
src=old.movie;w=old.w.parent/'definition';w.mkdir(exist_ok=True)
prev=json.loads((old.O/'manifest.json').read_text())
assert sha(src)==prev['sha256']=='ae446d37bd035d356b3fef115f99acc47aed19fdd3927208e188a7798e29ceab'
assert sha(old.master)==prev['master'] and sha(old.vtt)==prev['captions']
movie=O/src.name;master=O/old.master.name;vtt=O/old.vtt.name
for mod in (build,check):
 mod.work=lambda i:w;mod.out=lambda i:movie;mod.master=lambda i:master;mod.vtt=lambda i:vtt;mod.src=lambda i:src
def shift(t):return round(t if t<=22.3 or t>=123.8 else max(22.3,t-2.2),4)
def at(t):return shift(old.at(t))
times=sorted(set([shift(t) for t in old.times if t<20 or t>=24.5]+[20.7,21.1,21.8,22.23,22.7,23.8,25.5,27.25,120.3,121.25,122.7,123.7]))
def setup():
 h=(make.O/'story.h').read_text()
 h=h.replace('22.75','20.85').replace('22.85','20.93').replace('e(20.93,.68)','e(20.93,.51)')
 h=h[:h.index(' else if(T<29){desk(indigo')]+''' else if(T<29){
  desk(indigo,1);
  double p=e(24.5,.68);
  push(273,310,1,-8);
  bball(0,0,112,16+36*p);
  double x=-50+85*p,y=-34+27*p;
  line(x-63,y+68,x-152,y+180,ink,49);
  line(x-67,y+72,x-152,y+180,butter,29);
  dot(x,y,100,cream,ink,8);dot(x,y,81,sky,ink,6);
  push();CGContextAddEllipseInRect(g,CGRectMake(x-78,y-78,156,156));CGContextClip(g);
  bball(-x*.23,-y*.23,145,16+36*p);end();
  line(x-42,y-38,x-22,y-52,white,9);end();
  title("Curiosity",830,212,96,butter,HEAVY,706);
  txt("The desire to learn more",830,365,56,white,BOLD,736);
  txt("or explore something new.",830,445,56,white,BOLD,736);
 }
'''+h[h.index(' else if(T<46)protect()'):]
 h=h[:h.index(' else{title("What can AI do today"')]+''' else{
  double p=e(137.12,.46);
  title("What can AI do today",640,266-99*p,64,cream,HEAVY);
  txt("that it couldn’t do six months ago?",640,359-99*p,54,white,BOLD,1150);
  if(T>=137.42){
   enter(640,471,137.42);
   title("What will AI do",0,-37,64,butter,HEAVY);
   title("six months from now?",0,51,62,butter,SERIF);end();}
 }}
}
'''+h[h.index('void upload(){'):]
 (O/'story.h').write_text(h)
 shutil.copyfile(old.w/'bar.png',w/'bar.png')
 make.w=w
 shutil.copyfile(O/'story.h',w/'story.h');make.compile_scene()
 a=np.fromfile(old.w/'audio.raw',np.float32).reshape(-1,2)
 clk=np.fromfile(old.w/'clock.bin',np.int32)
 assert len(a)==len(clk)*1600 and len(clk)+99==prev['frames']
 # Removing 66 frames of pure silence moves the definition up without speeding speech.
 l=669;r=735
 assert np.max(abs(a[l*1600:r*1600]))==0
 # Move the same silence to a reading pause after the question about today.
 cut=3714
 j=cut*1600;assert np.max(abs(a[j-480:j+480]))<.02
 q=a.copy();f=np.linspace(0,1,480)[:,None];q[j-480:j]*=1-f;q[j:j+480]*=f
 np.concatenate((q[:l*1600],q[r*1600:j],q[l*1600:r*1600],q[j:])).tofile(w/'audio.raw')
 np.concatenate((clk[:l],clk[r:cut],np.repeat(clk[cut],66),clk[cut:])).tofile(w/'clock.bin')
 print('Reading hold',clk[cut]/30,flush=True)
 vtt.write_text('WEBVTT\n\n'+'\n\n'.join(stamp(shift(u))+' --> '+stamp(121.10 if abs(v-123.89)<.001 else shift(v))+'\n'+s for (u,v,_),s in zip(rows(old.vtt),['\n'.join(c.splitlines()[1:]) for c in old.vtt.read_text().strip().split('\n\n')[1:]]))+'\n')
 d={**prev,'source':sha(src),'sourcePath':str(src.relative_to(R)),'scene':sha(O/'story.h'),'frames':prev['frames'],'seconds':(prev['frames'])/30,'joins':[[round(shift(t/30)*30),0] for t,_ in prev['joins']]+[[l,0],[cut-66,0],[cut,0]],'edits':[[shift(t),*s] for t,*s in prev['edits']],'bounces':[shift(t) for t in prev['bounces']],'timing':[[x,shift(y)] for x,y in prev['timing']],'change':'At 20.85 reveal the pass. At 22.30 show the definition during the existing transition. 66 silent frames moved to the six-month follow-up question.'}
 (w/'edit.json').write_text(json.dumps(d,indent=2))
 make.preview([20.8,21.12,21.65,22.19,24.6,25.9,134.15,137.34,137.93,138.4,139.6,141])
def verify():
 check.check(50)
 m=json.loads((w/'report.json').read_text())
 m['guardFrames']=sorted(set(m['guardFrames']+m['sceneCuts']+[round(shift(t/30)*30) for t in prev['guardFrames'] if t<620 or t>=735]+[626,643,669,688,820,3555,3629,3640,3705]))
 (w/'report.json').write_text(json.dumps(m,indent=2));check.guard(50)
 m['flags']=[a['frame'] for a in json.loads((w/'guard/transition-guard.json').read_text())['boundaries'] if not a['pass']]
 (O/'manifest.json').write_text(json.dumps(m,indent=2))
if __name__=='__main__':
 setup()
 if 'render' in sys.argv:build.render(50); verify()
