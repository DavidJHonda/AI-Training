from pathlib import Path
import sys,subprocess,math
from PIL import Image
import json
out=Path('tmp/understand-numbers/transformer-strips')
times=[5.36,10,15.01,20.04,30.16,37.96,42.39,53.19,58.44,65.89,71.93,75.54,79.66,84.65,91.04,99.63,107.79,113.12,116.24,128.87,134.61,138.81,147.4,153.98,161.74,173.12,176.77,184.11,196.45,204]
args=[sys.executable,'scripts/video/transition_guard.py',str(Path(__file__).with_name('transformer.mp4')),'--outdir',str(out)]
for t in times:args+=['--boundary',f'{math.ceil(t*30-1e-5)}:scene-{t}']
subprocess.run(args)
d=json.loads((out/'transition-guard.json').read_text())
assert d['decoded_frames']==6219
for k in range(0,len(times),9):
 sheet=Image.new('RGB',(25*59,9*34))
 for y,row in enumerate(d['boundaries'][k:k+9]):
  if not row['pass']:print(row['frame'],row['spike_frames'])
  im=Image.open(out/row['strip'])
  for j in range(25):
   x=j%8*320;v=j//8*180
   sheet.paste(im.crop((x,v+25,x+320,v+180)).resize((58,32)),(59*j,34*y))
 sheet.save(out/f'check{k}.jpg',quality=92)
