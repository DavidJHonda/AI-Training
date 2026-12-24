from build import *
import numpy as np,cv2
panels=[]
for i,(slug,parts) in cases.items():
 data=json.loads((D/(slug+'.json')).read_text());web=Path(data['output']);vt=web.with_suffix('.en.vtt')
 for path in [web,Path(str(web).replace('-720p',''))]:
  f=av.open(str(path));v,a,s=f.streams
  assert v.frames==data['frames'] and v.average_rate==30 and a.name=='aac' and s.name=='mov_text' and s.metadata['language']=='eng'
  assert abs(v.duration*v.time_base-a.duration*a.time_base)<.04
  contents=path.read_bytes();assert contents.index(b'moov')<contents.index(b'mdat')
  embedded=sp.check_output([F,'-loglevel','error','-i',str(path),'-map','0:s:0','-f','webvtt','-']).decode()
  def norm(t):return [(sec(l),sec(r),' '.join(s.split())) for l,r,s in re.findall(r'([\d.:]+) --> ([\d.:]+)\n(.+?)(?=\n\n|$)',t.strip(),re.S)]
  assert norm(embedded)==norm(vt.read_text()),path
 assert not re.search("Socrates|scientific method|shelf|inevitable reality|will always learn|steer it|toad|four case|urban planners|steam engine|electricity followed|across almost everything",vt.read_text().replace('\n',' '),re.I)
 audio=np.frombuffer(sp.check_output([F,'-loglevel','error','-i',str(web),'-vn','-f','f32le','-ac','2','-']),np.float32)
 assert abs(audio[-96000*3:]).max()<.0005
 print(slug,v.frames,round(v.frames/30,2),len(norm(embedded)),round(float(abs(audio).max()),4),flush=True)
 times={11:[84,85.24,86,87,88],14:[24.2,25.06,25.13,26,31],2:[114,115.45,115.51,116,118],32:[236,238,238.24,239,241],40:[94,95,97,98,100,148,150,151.9,154,156.3]}[i]
 cap=cv2.VideoCapture(str(web))
 row=[]
 for t in times:
  cap.set(1,round(t*30));ok,img=cap.read();assert ok
  row.append(cv2.resize(img,(244,137),interpolation=3))
  if len(row)==5:panels.append(np.hstack(row));row=[]
 cap.release()
cv2.imwrite(str(D/'transitions.jpg'),np.vstack(panels),[1,95])
