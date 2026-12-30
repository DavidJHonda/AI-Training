"""Build review exports from the installed course, using original source clocks."""
from pathlib import Path
import sys,os,json,re,shutil,subprocess as sp,hashlib,time,textwrap,concurrent.futures as cf
import numpy as np, av,imageio_ffmpeg
from PIL import Image,ImageDraw
B=Path(__file__).resolve().parent;E=B.parents[1];R=E.parents[1];O=R/'output/avoid-traps-animated'
W=R/'tmp/avoid-update';V=R/'scripts/video';sys.path.insert(0,str(V))
import course_outro
ff=imageio_ffmpeg.get_ffmpeg_exe()
names=dict(enumerate('avoid-traps-opener hallucination training-bias document-trap trust-trap flattery-trap support-trap fake-trap'.split(),27))
titles=dict(enumerate(['Avoid Traps','Hallucination','Training Bias','Document Trap','Trust Trap','Flattery Trap','Support Trap','Fake Trap'],27))
prior=json.loads((B.parent/'manifest.json').read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def src(i):
 # After installation, the pre-edit timestamps still refer to the original.
 saved=B/'original'/(names[i]+'.mp4')
 return saved if saved.exists() else R/'course-assets'/names[i]/saved.name
def out(i):return B/src(i).name
def work(i):return W/str(i)
def vtt(i):return out(i).with_suffix('.en.vtt')
def master(i):return B/(names[i]+'-master-1080p.mp4')
def rows(p):
 def sec(x):
  h,m,s=x.split(':');return int(h)*3600+int(m)*60+float(s)
 for c in p.read_text().strip().split('\n\n')[1:]:
  t,*w=c.splitlines();yield (*map(sec,t.split(' --> ')),' '.join(w))
def stamp(t):
 n=round(t*1000);return f'00:{n//60000:02d}:{n//1000%60:02d}.{n%1000:03d}'
# Source seconds. Pairs removed by the earlier edit were auditioned against the installed track.
cuts={i:[(a,b) for a,b,_ in prior[i-27]['cuts']] for i in names}
cuts[27]=[(0,20.46),(65.2,79.08)]
# Keep the natural silence in the recording. The playlist offer ends at
# 24.55 and the reveal begins at 25.70, so five frames come out of the gap.
cuts[28]=[(0,2.0625),(25.06,25.06+5/30)]
cuts[29]=[]  # Replace the two old board references with full spoken bridges.
cuts[31]=[(0,5.98),(22.62,23.73),(45.0,48.07)]
cuts[32]=[]  # New recording order and pause lengths are in flattery.py.
# End each 'response' after its final s, before the vowel of 'on'.
cuts[33]=[(8.05,10.88),(22.131,22.131+16/30),(35.109,35.109+16/30),(143.17,160.77),(169.32,188.94)]
cuts[34]=[]  # The two questions and the calendar challenge use fake_focus.py.
from support_pickup import support_gap, add_pickup
holds={27:[],28:[],29:[],30:[(83.82,1.65),(108.82,13/30)],31:[(56.35,14/30)],32:[],33:[(7.95,.28),(143.08,1.05),(169.17,support_gap)],34:[]}
# Split caption boundaries that cross edits or holds at the relevant spoken phrase.
split={27:[(20.46,'When a language'),(31.7,'think about a coastal'),(98.62,'If AI can'),(107.25,'This section teaches')],28:[(2.0625,"The user asks"),(74.1525,'This infographic'),(115.04,'AI companies are'),(145.48,'Second, find'),(154.44,'Third, check')],29:[],30:[(83.88,'Because of that omission')],31:[(22.62,'On the left side'),(23.73,'your mom says'),(84.0775,'First, AI sounds')],32:[(25.38,'Take a look'),(100.4,'In step one'),(156.01,'To get around')],33:[(36.06,'It says,'),(66.1,'To avoid')],34:[(33.4925,'In the AI era'),(90.23,'Spiking emotions'),(110.13,'First, the source'),(135.08,'You go back')]}
# All times on the donor clock are audio seconds. The source clock maps
# the new speech back to the existing graphics at each numbered heading.
donors={
 33:dict(path="Prompts/Support-Trap-Narration.mp4",sha256="ae4416a822d097612245eadd19d62c54a236f5506fec7b1b46dc33cbf6307c58",
  anchors=[(16.93,66.1),(22.43,75.87)],gain=10**(1.5/20),
  cues=[(17.17,20.12,"So when can AI help, and when do you need a person?"),
        (20.51,22.25,"Let’s look at three different situations.")])
}
def insert_speech(spec,clock,a,keep,meta):
 source=R/spec['path']
 assert sha(source)==spec['sha256']
 audio=np.frombuffer(sp.check_output([ff,'-v','error','-i',source,'-vn','-ar','48000','-ac','2','-f','f32le','-']),np.float32).reshape(-1,2)
 times,original=map(np.array,zip(*spec['anchors']))
 lo,hi=map(int,np.searchsorted(clock,np.rint(original[[0,-1]]*30)))
 frames=round((times[-1]-times[0])*30)
 start=round(times[0]*48000)
 if 'trimSilence' in spec:
  j=round(48000*spec['trimSilence'])
  assert np.max(abs(audio[j:j+1600]))<.004
  audio=np.concatenate((audio[:j],audio[j+1600:]))
 speech=audio[start:start+frames*1600]*spec['gain']
 if 'leadIn' in spec:
  # Replace only the opening words. The caption spans the entire sentence.
  lead=spec['leadIn']
  src_file=src(lead['lesson'])
  assert sha(src_file)==lead['sha256']
  prefix=np.frombuffer(sp.check_output([ff,'-v','error','-i',src_file,'-vn','-ar','48000','-ac','2','-f','f32le','-']),np.float32).reshape(-1,2)
  head=prefix[round(lead['start']*48000):round(lead['end']*48000)]*lead['gain']
  cut=round((lead['resume']-times[0])*48000)
  assert len(head)<=cut<len(speech)
  quiet=round(lead['quiet']*48000)
  assert abs(head[:quiet]).max()<.005
  head[:quiet]=0
  head[quiet:quiet+720]*=np.linspace(0,1,720)[:,None]
  head[-720:]*=np.linspace(1,0,720)[:,None]
  speech[:len(head)]=head
  speech[len(head):cut]=0
  speech[cut:cut+720]*=np.linspace(0,1,720)[:,None]
 assert np.max(abs(speech))<.99
 fade=np.linspace(0,1,720)[:,None]
 speech[:720]*=fade;speech[-720:]*=1-fade
 a=np.concatenate((a[:lo*1600],speech,a[hi*1600:]))
 mapped=np.rint(30*np.interp(times[0]+np.arange(frames)/30,times,original)).astype(np.int32)
 clock=np.concatenate((clock[:lo],mapped,clock[hi:]))
 assert len(a)==1600*len(clock) and (np.diff(clock)>=0).all()
 delta=lo+frames-hi
 rr=[x for x in keep if x[1]<=lo/30+.025]
 rr.extend([lo/30+s-times[0],lo/30+b-times[0],txt] for s,b,txt in spec['cues'])
 rr.extend([s+delta/30,b+delta/30,txt] for s,b,txt in keep if s>=hi/30-.025)
 assert all(x[1]<=y[0]+.001 for x,y in zip(rr,rr[1:]))
 meta['donor']=dict(spec,outputStart=lo/30,outputEnd=(lo+frames)/30,frameDelta=delta)
 meta['joins']=[([j+delta,h] if j>=hi else [j,h]) for j,h in meta['joins'] if j<=lo or j>=hi]
 for j in (lo,lo+frames):
  if not j:continue
  if not any(abs(j-k)<=1 for k,_ in meta['joins']):meta['joins'].append([j,0])
 meta['joins'].sort()
 return clock,a,rr
def caption_lines(txt):
 # Split the tip captions at phrase boundaries to avoid isolated last words.
 for first,second in [
  ('If someone may be in danger,','get help now.'),
  ('In the U.S., call or text 988','for crisis support'),
  ('and call 911 if someone','is in immediate danger.'),
  ('Her mother described the AI interface','as a black box.'),
  ('But in danger, leave the chat','and bring in someone who can act.'),
  ('How much should you trust AI when you’re','the one making a high-stakes decision?'),
  ('It has no stake in','which school you choose.'),
  ('Once at the dinner table','and once in a chat window.'),
  ("Let's test this by asking","the exact same question twice."),
  ('The trust trap is giving','a human-sounding answer'),
  ('the trust you would give','someone who knows you.'),
  ('Here are four tips','for working with long documents.'),
  ('Use the document’s own','headings and keywords.'),
  ('Give the search one clear','question to answer.'),
  ('Paste the exact passage or upload','only the relevant section.'),
  ('A lease, an employment contract,','or a financial aid letter'),
  ('can contain a condition','that changes the answer.'),
  ('Check the original before','you rely on the answer.')]:
  if txt==first+' '+second:return first+'\n'+second
 if txt=="you don't get a flashing red light or an error code.":
  return txt.replace(' or an','\nor an')
 if txt=="Your goal is to spot them before you get pulled in.":
  return txt.replace(' before you','\nbefore you')
 if txt=="you are swimming in water that has its own hidden rip currents.":
  return txt.replace(' that has','\nthat has')
 if txt=='So when can AI help, and when do you need a person?':
  return txt.replace(', and',',\nand')
 return textwrap.fill(txt,42,break_long_words=False,break_on_hyphens=False)
def edit(i):
 if i==34:
  from fake_focus import edit_fake
  return edit_fake()
 if i==32:
  from flattery import edit_flattery
  return edit_flattery()
 if i==29:
  from bias import edit_bias
  return edit_bias()
 w=work(i);w.mkdir(exist_ok=True,parents=True)
 p=src(i);assert sha(p)==prior[i-27]['source']
 with av.open(str(p)) as f:n=f.streams.video[0].frames-99
 assert n==json.loads((O/names[i]/'timeline.json').read_text())['frames'] or i==32
 a=np.frombuffer(sp.check_output([ff,'-v','error','-i',str(p),'-vn','-ar','48000','-ac','2','-f','f32le','-']),np.float32).reshape(-1,2)[:n*1600].copy()
 edits=sorted([(t,b,0) for t,b in cuts[i]]+[(t,t,round(d*30)) for t,d in holds[i]])
 clock=np.arange(n,dtype=np.int32)
 for t,b,h in reversed(edits):
  j=round(t*48000);k=j+round((b-t)*30)*1600
  assert abs(k/48000-b)<.018
  a[max(0,j-384):j]*=np.linspace(1,0,min(384,j))[:,None];a[k:k+384]*=np.linspace(0,1,384)[:,None]
  a=np.concatenate((a[:j],np.zeros((h*1600,2),np.float32),a[k:]))
  clock=np.concatenate((clock[:round(t*30)],np.full(h,round(t*30),dtype=np.int32),clock[round(t*30)+round((b-t)*30):]))
 assert len(a)==1600*len(clock)
 def at(t,end=False):
  return t+sum((h-round((b-u)*30))/30 for u,b,h in edits if (b<=t+.00001 and b>u) or (b==u and (u<t-.00001 or (not end and u<=t+.00001))))
 rr=list(rows(p.with_suffix('.en.vtt')))
 if i==28:
  for j,(s,b,txt) in enumerate(rr):
   if txt.startswith('Want me to help'):rr[j]=(s,24.55,txt)
   if txt=='The study does not exist.':rr[j]=(25.71,b,txt)
 if i==31:
  for j,(s,b,txt) in enumerate(rr):
   if txt.startswith('Once at the dinner table'):
    rr[j]=(s,b,txt.rstrip(',')+'.')
   if txt.startswith('It has no stake'):
    rr[j:j+1]=[(52.68,54.79,'It has no stake in which school you choose.'),
               (55.05,56.16,'Which one would you trust?')]
    break
 if i==33:
  # Keep the end of a quotation with its speaker. Each new point starts a new cue.
  for phrase,finish,begin in [
    ('The third category is danger.',103.37,104.05),
    ('Third, tell anyway.',209.79,210.10),
    ('Safety always outranks secrecy.',218.17,218.62)]:
   j=next(j for j,(_,_,txt) in enumerate(rr) if txt.endswith(phrase))
   s,b,txt=rr[j]
   rr[j:j+1]=[(s,finish,txt[:-len(phrase)].strip()),(begin,b,phrase)]
 for t,phrase in split[i]:
  j=next(j for j,(s,b,txt) in enumerate(rr) if phrase in txt and s-1<t<b+1)
  s,b,txt=rr[j];l,r=txt.split(phrase,1)
  rr[j:j+1]=([(s,t,l.strip())] if l.strip() else [])+[(t,b,phrase+r)]
 keep=[]
 for s,b,txt in rr:
  if any(u-.04<=(s+b)/2<v for u,v in cuts[i]):continue
  for u,v in cuts[i]:
   if s<u<b:b=u
   if u<s<v:s=v
  for t,d in holds[i]:
   if s<t<b:
    if t-s<b-t:s=t
    else:b=t
  if txt.startswith(('your mom says','think about','you tell your')):txt=txt[0].upper()+txt[1:]
  if i==27:txt=txt.replace('authoritative tone,','authoritative tone.')
  if i==31 and 'should I choose' in txt:txt=txt.replace('should I choose','Should I choose')
  if i==33:txt=txt.replace('response on the left.', 'response.').replace('response on the right.', 'response.')
  s,b=max(0,at(s)),at(b,True)
  assert b-s>.14,(i,s,b,txt)
  if keep and s<keep[-1][1] and keep[-1][1]-s<.05:s=keep[-1][1]
  if keep:assert keep[-1][1]<s+.002,(i,keep[-1],s,b,txt)
  keep.append([s,b,txt])
 assert keep[-1][1]<len(clock)/30

 data=dict(id=i,slug=names[i],title=titles[i],source=sha(p),frames=len(clock)+99,seconds=(len(clock)+99)/30,cues=len(keep),cuts=sorted(cuts[i]),pauses=holds[i],joins=[[round(at(t,True)*30),h] for t,b,h in edits if t>0])
 if i==27:
  from opener import opening,bridge
  # Work from complete sentences. Keep the underlying production time codes
  # for the counterexample, the beach and the final three questions.
  data['joins'].append([round(at(43.29)*30),0])
  clock,a,keep=insert_speech(opening,clock,a,keep,data)
  data['opening']=data.pop('donor')
  donors[27]=bridge
 if i in (28,30,31):
  if i==28:from hallucination import passages
  elif i==30:from document_tips import passages
  else:from trust_college import passages
  data['passages']=[]
  for part in passages:
   clock,a,keep=insert_speech(part,clock,a,keep,data)
   data['passages'].append(data.pop('donor'))
  data.update(frames=len(clock)+99,seconds=(len(clock)+99)/30,cues=len(keep))
 if i in donors:
  clock,a,keep=insert_speech(donors[i],clock,a,keep,data)
  if i==27:
   goal=next(j for j,r in enumerate(keep) if r[2].startswith('Your goal'))
   pause=keep[goal][1]
   assert abs(keep[goal+1][0]-pause-1)<.001
   data['bridgePause']=[pause,pause+1]
   data['joins'].append([round(30*pause),30])
   data['joins'].sort()
  data.update(frames=len(clock)+99,seconds=(len(clock)+99)/30,cues=len(keep))
 if i==33:add_pickup(R,ff,a,clock,keep,data)
 a.tofile(w/'audio.raw');clock.tofile(w/'clock.bin')
 vtt(i).write_text('WEBVTT\n\n'+'\n\n'.join(stamp(s)+' --> '+stamp(b)+'\n'+caption_lines(txt) for s,b,txt in keep)+'\n')
 (w/'edit.json').write_text(json.dumps(data,indent=2))
 print(i,len(clock),len(keep),flush=True)
def prepare(i):
 w=work(i);d=O/names[i]
 foot=B/(names[i]+'-footer.png')
 if not foot.exists():
  env=dict(os.environ,NODE_PATH=str(Path.home()/'.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules'))
  sp.run(['node',str(V/'render_title_bar.cjs'),'--footer',titles[i],str(foot)],check=True,cwd=R,env=env)
 assert Image.open(foot).size==(2560,112)
 shutil.copyfile(foot,w/'footer.png')
 def write(f,a):
  s=(O/f).read_text()
  for before,after in a:
   assert before in s,before
   s=s.replace(before,after)
  (w/f).write_text(s)
 if i==27:
  surf=(d/'lesson.h').read_text().replace('if(T>37.4)ring(638,382,141,145,37.68,butter);','if(T>41.8)ring(638,382,141,145,41.95,butter);')
  surf=surf.replace('if(T<43.5){tile','if(T>=65.2)return;\n if(T<43.5){tile')
  (w/'lesson.h').write_text(surf)
 write('film.cpp',[('#include "stage.h"','#include "numbered_heading.h"\n#include "common.h"\n#include "v%d.h"\n#include "stage.h"'%i)])
 write('studio.h',[('checks(649,36,ink,c==dark?grape:0x433a65);',''),('clip(x-w*.5-2,y-z,w*ramp(t,dur)+5,z*2);','')])
 write('render.h',[('"bar.png"','"footer.png"'),('push(0,80);','push(0,720);'),('1280,80),bar','1280,56),bar'),('j=w*(h/9);j<w*h','j=0;j<w*(h*664/720)'),('push();scene();end();','push(0,-56);scene();end();'),('int frames=','int clock[24000];auto f=fopen("clock.bin","rb");int total=fread(clock,4,24000,f);fclose(f);int frames='),('T=atof(argv[2])+i/fps;', 'T=clock[min(total-1,(int)round((atof(argv[2])+i/fps)*30))]/30.;')])
 if i==33:
  # Keep the opening texture. Use a subtle, signed grain for the navy sequence.
  renderFile=w/'render.h'
  renderFile.write_text(renderFile.read_text().replace('grain(w*h);','grain(w*h),soft(w*h);').replace('grain[i]=','soft[i]=(int((r>>24)+(r>>16&255))-255)*.036;grain[i]=').replace('int n=grain[j];','int n=T>=103.66?soft[j]:grain[j];'))
 write('stage.h',[('push();draw(k,t);end();','push();if(!revise(k,t))draw(k,t);end();'),('for(double z:wipes)','for(double z:transitions)')])
 sp.run(['clang++','-O3','-std=c++17','-ffast-math',*['-I'+str(x) for x in [w,B,d,O,V]],'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation','film.cpp','-o','draw'],cwd=w,check=True)
def render(i):
 edit(i);prepare(i);w=work(i);n=(w/'clock.bin').stat().st_size//4
 args=course_outro.ffmpeg_args(n,1920,1080,captions=vtt(i))
 print('drawing',i,time.ctime(),flush=True)
 with sp.Popen(['./draw','1920','0',str(n),'30'],stdout=sp.PIPE,cwd=w) as draw:
  sp.run([ff,'-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080','-r','30','-i','pipe:0','-f','f32le','-ar','48000','-ac','2','-i',w/'audio.raw','-filter_complex_threads','3',*args,'-c:v','libx264','-crf','17','-preset','veryfast','-threads','4','-c:a','aac','-b:a','224k','-disposition:s:0','0','-metadata:s:a:0','language=eng','-metadata:s:s:0','language=eng','-metadata:s:s:0','handler_name=English','-metadata','title='+titles[i]+' | Be Smarter Than the Tool','-movflags','+faststart',w/'master.mp4'],stdin=draw.stdout,check=True)
  assert draw.wait()==0
 sp.run([ff,'-v','error','-y','-i',w/'master.mp4','-map','0','-c:a','copy','-c:s','copy','-vf','scale=1280:720:flags=lanczos','-c:v','libx264','-crf','18','-preset','veryfast','-threads','4','-movflags','+faststart',w/'ready.mp4'],check=True)
 (w/'master.mp4').replace(master(i));(w/'ready.mp4').replace(out(i));print('ready',i,time.ctime(),flush=True)
def preview(i):
 prepare(i);w=work(i)
 lines=(O/names[i]/'lesson.h').read_text().split('starts={')[1].split('}')[0]
 times=list(map(float,lines.split(',')))
 clock=np.fromfile(w/'clock.bin',np.int32)/30
 tt=[]
 for a,b in zip(times,times[1:]+[clock[-1]]):
  v=np.flatnonzero((clock>=a)&(clock<b))
  if len(v)>12:tt.append(v[int(len(v)*.74)])
 sheet=Image.new('RGB',(4*320,((len(tt)+3)//4)*180))
 for j,k in enumerate(tt):
  raw=sp.check_output(['./draw','640',str(k/30),'1','30'],cwd=w)
  pic=Image.frombytes('RGB',(640,360),raw,'raw','BGRX').resize((320,180));ImageDraw.Draw(pic).text((2,1),str(round(clock[k],1)),fill='white',stroke_width=1,stroke_fill='black')
  sheet.paste(pic,((j%4)*320,(j//4)*180))
 sheet.save(w/'preview.jpg',quality=92)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(2) as pool:list(pool.map(globals()[sys.argv[1]],list(map(int,sys.argv[2:])) or names))
