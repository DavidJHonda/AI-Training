from pathlib import Path
import sys,subprocess,math
from PIL import Image
import json
out=Path('tmp/understand-numbers/learn-strips')
times=[3.1,9,12.15,14.75,20.38,25.9,29.35,33.39,36.18,40.02,47.55,54.65,57.4,60.94,65.44,
       71.16666,72.16666,72.46,75.6,75.84,86.48,90.14,95.52,100.74,107.06,111.6,114.76,
       120.26,125.62,131.57,137.93,147.44,152.2,153.2,153.93,154.43,155.36,155.99,156.48,
       156.76,158.51,167.71,174.5]
args=[sys.executable,'scripts/video/transition_guard.py',str(Path(__file__).with_name('how-ai-learns.mp4')),'--outdir',str(out)]
for t in times:args+=['--boundary',f'{math.ceil(t*30-1e-5)}:scene-{t}']
subprocess.run(args)
d=json.loads((out/'transition-guard.json').read_text())
assert d['decoded_frames']==5334
for k in range(0,len(times),9):
 sheet=Image.new('RGB',(25*59,9*34))
 for y,row in enumerate(d['boundaries'][k:k+9]):
  if not row['pass']:print(row['frame'],row['spike_frames'])
  im=Image.open(out/row['strip'])
  for j in range(25):
   x=j%8*320;v=j//8*180
   sheet.paste(im.crop((x,v+25,x+320,v+180)).resize((58,32)),(59*j,34*y))
 sheet.save(out/f'check{k}.jpg',quality=92)
