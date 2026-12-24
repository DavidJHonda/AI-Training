from project import *
import cv2,re
def audit(i):
 slug,d,src,stem=project(i)
 data=json.loads((d/'timeline.json').read_text());start=data['frames'];n=data['close']['end_frame'];edl=data['source_in_out_and_position']
 def dst(t):
  for a,b,o in edl:
   if a<=t<b:return round((o+t-a)*30)
  raise ValueError(t)
 txt=(d/'lesson.h').read_text()
 def arr(name):return [float(t) for t in re.search(name+r'=\{([^}]+)\}',txt)[1].split(',')]
 starts=arr('starts');wipes=arr('wipes')
 args=[];cuts=dict()
 for t in starts[1:]:cuts[dst(t)]='wipe' if t in wipes else 'cut'
 for a,b,o in edl[1:]:
  j=round(o*30);cuts[j]=cuts.get(j,'voice')+'-splice'
 cuts[start]='outro'
 for k,v in sorted(cuts.items()):args+=['--boundary',str(k)+':'+v]
 out=audit_dir(i);out.mkdir(exist_ok=True)
 card=cv2.resize(cv2.imread(str(course_outro.CARD)),(320,180),interpolation=cv2.INTER_AREA)
 header=cv2.resize(cv2.imread(str(d/'bar.png')),(320,20),interpolation=cv2.INTER_AREA)
 if (d/'voice.wav').exists():ref=audio(d/'voice.wav')
 else:
  from visual_repair import previous
  ref=audio(previous(i)[0]/'voice.wav')
 report={}
 for w,suffix in [(1920,''),(1280,'-720p')]:
  f=Path(str(stem)+suffix+'.mp4')
  cap=cv2.VideoCapture(str(f));assert cap.get(3)==w and cap.get(4)==w*9//16 and cap.get(5)==30
  def norm(v):return re.sub(r'00:(?=\d\d:\d\d\.)','',v.strip())
  expected=Path(str(stem)+'.en.vtt').read_text()
  assert expected==f.with_suffix('.en.vtt').read_text()
  assert norm(expected)==norm(grab(f,'-map','0:s','-f','webvtt').decode())
  samples=audio(f);assert abs(len(samples)-n*1600)<1050
  k=min(len(samples),len(ref))-4800
  corr=np.corrcoef(ref[:k],samples[:k])[0,1]
  assert corr>.998 and np.max(abs(samples[start*1600:]))<.0001
  j=0;errs=[];bar=[];frames=[]
  while cap.grab():
   if j%15==0 or j>=start-1:
    ok,fr=cap.retrieve();assert ok
    sm=cv2.resize(fr,(320,180),interpolation=cv2.INTER_AREA)
    assert sm.std()>7
    if j>=start-1:errs.append(cv2.absdiff(sm,card).mean())
    if j<start:bar.append(cv2.absdiff(sm[:20],header).mean())
    if w==1280 and j%90==30:frames.append(cv2.resize(sm,(208,117),interpolation=cv2.INTER_AREA))
   j+=1
  cap.release()
  print(slug,w,j,n,max(bar),max(errs[-90:]),corr,flush=True)
  assert j==n and max(errs[-90:])<5 and max(bar)<9 and np.all(np.diff(errs[1:11])<0)
  report[f.name]=dict(bytes=f.stat().st_size,sha256=digest(f),vtt=digest(f.with_suffix('.en.vtt')),frames=j,duration=j/30,audio_correlation=corr,cues=expected.count('-->'),endcard_error=max(errs[-90:]),header_error=max(bar))
  if w==1280:
   while len(frames)%6:frames.append(frames[-1])
   sheet=np.vstack([np.hstack(frames[k:k+6]) for k in range(0,len(frames),6)])
   cv2.imwrite(str(out/'film.jpg'),sheet,[1,94])
 (out/'checks.json').write_text(json.dumps(report,indent=1))
 sp.run([sys.executable,str(root/'scripts/video/transition_guard.py'),str(stem)+'-720p.mp4',*args,'--outdir',str(out)])
 checks=json.loads((out/'transition-guard.json').read_text())
 rows=[];flags=[]
 for item in checks['boundaries']:
  im=cv2.imread(str(out/item['strip']))
  tiles=[im[180*(j//8):180*(j//8+1),320*(j%8):320*(j%8+1)] for j in range(25)]
  rows.append(cv2.resize(np.hstack(tiles),(1200,27),interpolation=cv2.INTER_AREA))
  if not item['pass']:flags.append((item['label'],min(item['spike_frames']),max(item['spike_frames'])))
 cv2.imwrite(str(out/'cuts.jpg'),np.vstack(rows),[1,96])
 print(flags,flush=True)
 (out/'flags.json').write_text(json.dumps(flags))
if __name__=='__main__':
 for j in sys.argv[1:]:audit(int(j))
