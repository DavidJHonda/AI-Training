from pathlib import Path
import sys,shutil
O=Path(__file__).resolve().parent;B=O.parent;sys.path.insert(0,str(B))
import finish as old,cut,build,check
from cut import R,ff,S,V,sha,stamp,np,rows,sp,json,slug
src=old.movie
m0=json.loads((B/'manifest.json').read_text())
assert sha(src)==m0['sha256']=='2ceeb089401310d1060d5c80954f3b26ec257163eee7c6962f0777c96917b46f'
assert sha(old.vtt)==m0['captions']
w=old.w/'decision';w.mkdir(exist_ok=True,parents=True)
movie=O/src.name;master=O/old.master.name;vtt=O/old.vtt.name
def compile_scene():
 cut.O=O;cut.w=w
 shutil.copyfile(old.w/'bar.png',w/'bar.png')
 cut.compile_scene()
 cut.preview([15,18,402.5,411,94,424,428,132,318])
if __name__=='__main__' and 'compile' in sys.argv:compile_scene()
def assemble(takes=None):
 assert sha(old.w/'clock.bin')=='80d35dd12bcabeba198a7d9a534993440f19ea0b3c8428d68205b4a85884f334'
 assert sha(old.w/'audio.raw')=='fcf96a8d2c5b21978bd35fdd9d3f57da2d5626316871ab136be6c4a068e249bf'
 a=np.fromfile(old.w/'audio.raw',np.float32).reshape(-1,2)
 c=np.fromfile(old.w/'clock.bin',np.int32)
 cues=list(rows(old.vtt))
 cues[4:6]=[(13.07,15.20,"There's a word for this. Ethics."),(15.39,17.80,"It means thinking through what you should do"),(17.82,20.16,"and how your decisions affect other people.")]
 assert cues[22][2].startswith("When should")
 cues[21]=(cues[21][0],80.68,cues[21][2])
 cues[22:24]=[(81.71,84.38,"When should DraftKings stop encouraging a customer"),(84.38,86.46,"to play if continued gambling could harm them?")]
 lines=(O/'PICKUP.txt').read_text().strip().split('\n\n')
 script=[[lines[0]],[lines[1]],['According to The New York Times,','DraftKings developed both systems.','But it put only one of them into use,','the one for targeted promotions.']]
 assert ' '.join(script[-1])==lines[-1]
 out=[];cl=[];caps=[];ed=[];n=0
 def keep(i,j):
  nonlocal n
  x=a[i*1600:j*1600].copy()
  if i:x[:192]*=np.linspace(0,1,192)[:,None]
  x[-192:]*=np.linspace(1,0,192)[:,None]
  ed.append(dict(scene='keep',frame=n,source=i,frames=j-i))
  for l,h,s in cues:
   if i<=(l+h)*15<j:caps.append((max(n/30,l+(n-i)/30),min((n+j-i)/30,h+(n-i)/30),s))
  out.append(x);cl.append(c[i:j]);n+=j-i
 def speech(k):
  nonlocal n
  dur=[3.60,2.50,10.10][k];t=[[.18],[.09],[.2,2.55,5.11,7.47]][k]
  if takes is None:x=np.zeros((round(dur*30)*1600,2),np.float32)
  else:x,t=takes[k]
  size=len(x)//1600;assert len(x)==1600*size
  targets=[[400.18],[410.09],[420.2,422.55,425.11,427.47]][k]
  anchors=[(0,400+10*k)]+list(zip(t,targets))+[(size/30,400+10*k+dur-.04)]
  clock=np.rint(np.interp(np.arange(size)/30,*zip(*anchors))*30).astype('int32')
  ed.append(dict(scene=['Case transition','Question lead','Reporting'][k],frame=n,frames=size,anchors=anchors))
  for b,h,s in zip(t,t[1:]+[size/30-.09],script[k]):caps.append((n/30+b,n/30+h-.045,s))
  out.append(x);cl.append(clock);n+=size
 keep(0,609);speech(0)
 keep(609,2429);speech(1)
 keep(2431,2648);speech(2)
 keep(3664,len(c))
 def wrap(s):
  if len(s)<=42:return s
  a=s.split();opts=[(' '.join(a[:i]),' '.join(a[i:])) for i in range(1,len(a))]
  return '\n'.join(min((p for p in opts if max(map(len,p))<=42),key=lambda p:abs(len(p[0])-len(p[1]))+(12 if p[0].split()[-1] in ('the','a','and','to','in','or','of','an') else 0)))
 assert all(0<=l<r and (not k or caps[k-1][1]<=l+.0001) for k,(l,r,s) in enumerate(caps))
 assert ' '.join(s for l,r,s in caps if l>=15.39 and l<20.3)=='It means thinking through what you should do and how your decisions affect other people.'
 sub=vtt if takes is not None else O/'preview.en.vtt'
 sub.write_text('WEBVTT\n\n'+'\n\n'.join(stamp(l)+' --> '+stamp(r)+'\n'+wrap(s) for l,r,s in caps)+'\n')
 np.vstack(out).tofile(w/'audio.raw');np.concatenate(cl).tofile(w/'clock.bin')
 m=dict(id=47,source=sha(src),sourcePath=str(src.relative_to(R)),frames=n+99,seconds=(n+99)/30,edits=ed,joins=[[e['frame'],0] for e in ed[1:]],cues=len(caps),pending=takes is None)
 (w/'edit.json').write_text(json.dumps(m,indent=2));print([(e['scene'],e['frame']/30)for e in ed],m['seconds'],m['cues'],flush=True)
 return n,sub
def draft():
 n,sub=assemble()
 with sp.Popen(['./draw','1280','0',str(n),'30'],stdout=sp.PIPE,cwd=w) as draw:
  sp.run([ff,'-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s','1280x720','-r','30','-i','pipe:0','-f','f32le','-ar','48000','-ac','2','-i',w/'audio.raw','-filter_complex_threads','3',*build.course_outro.ffmpeg_args(n,1280,720,captions=sub),'-c:v','libx264','-crf','17','-preset','veryfast','-threads','5','-c:a','aac','-b:a','192k','-metadata:s:s:0','language=eng','-metadata','title=Where’s the Line? · Preview · Three lines pending','-movflags','+faststart',w/'preview.mp4'],stdin=draw.stdout,check=True)
  assert draw.wait()==0
 (w/'preview.mp4').replace(O/'preview.mp4')
if __name__=='__main__' and 'draft' in sys.argv:draft()
