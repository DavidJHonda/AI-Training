from pathlib import Path
import sys,subprocess,math
from PIL import Image
import json
out=Path('tmp/understand-numbers/vary-strips')
times=[524/30,554/30,18.56,1058/30,1088/30,36.466666,40.33333,43.63333,58.32333,65.37333,69.16333,72.66666,123.22333,123.33333,126.31333,129.43333,134.23333]
args=[sys.executable,'scripts/video/transition_guard.py',str(Path(__file__).with_name('why-answers-vary.mp4')),'--outdir',str(out)]
for t in times:args+=['--boundary',f'{math.ceil(t*30-1e-5)}:scene-{t}']
subprocess.run(args)
d=json.loads((out/'transition-guard.json').read_text())
assert d['decoded_frames']==5533
for k in range(0,len(times),9):
 sheet=Image.new('RGB',(25*59,9*34))
 for y,row in enumerate(d['boundaries'][k:k+9]):
  if not row['pass']:print(row['frame'],row['spike_frames'])
  im=Image.open(out/row['strip'])
  for j in range(25):
   x=j%8*320;v=j//8*180
   sheet.paste(im.crop((x,v+25,x+320,v+180)).resize((58,32)),(59*j,34*y))
 sheet.save(out/f'check{k}.jpg',quality=92)
