import av, numpy as np, hashlib,json
from pathlib import Path
from PIL import Image
A=Path(__file__).resolve().parent
R=A.parents[1]
X=R/'output/editorial-review/work-with-ai/opener-connection'
f=X/'work-with-ai-opener.mp4'
assert hashlib.sha256(f.read_bytes()).hexdigest()==json.loads((X/'manifest.json').read_text())[0]['sha256']
for name in [f,X/'work-with-ai-opener-1080p.mp4']:
 with av.open(str(name)) as c:
  v=c.streams.video[0];v.thread_count=4
  print(v.width,v.height,v.frames,v.average_rate)
  assert v.frames==2600 and v.average_rate==30
  if name!=f:continue
  grid=Image.new("RGB",(6*208,15*117))
  for n,fr in enumerate(c.decode(v)):
   if n%30==15:
    j=n//30;grid.paste(fr.to_image().resize((208,117)),((j%6)*208,(j//6)*117))
  grid.save(A/'full.jpg',quality=91)
paths=sorted(A.glob('boundary-*.jpg'))
for i,which in enumerate(([p for p in paths if 'wipe' in p.name],[p for p in paths if 'wipe' not in p.name])):
 w=840 if i==0 else 376
 cols=1 if i==0 else 3
 m=Image.open(which[0]);h=round(w*m.height/m.width)
 grid=Image.new('RGB',(w*cols,h*((len(which)+cols-1)//cols)))
 for j,p in enumerate(which):
  m=Image.open(p);grid.paste(m.resize((w,h)),((j%cols)*w,(j//cols)*h))
 grid.save(A/f'cuts{i}.jpg',quality=92)
 print(grid.size)
