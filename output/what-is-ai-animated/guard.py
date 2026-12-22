import json,sys,subprocess as sp,cv2,numpy as np
from pathlib import Path
out=Path('../../video-audit/what-is-ai-animated-2026-12-21')
out.mkdir(exist_ok=True)
bounds={6.99:'question',14.28:'friend-wipe',17.50:'ask-AI',21.42:'ideas',35.96:'definition-wipe',40.28:'tasks',46:'limits',48.68:'choose',51.94:'write',57.43:'two-wipe',62.56:'rank',68.30:'options',73.61:'applications',79.48:'generate-wipe',84.6:'prompt',88.53:'outputs',95.49:'recap',99.4:'apps-wipe',104.88:'media',112.5:'navigation',119.03:'face',126.01:'voice',132.49:'chat',139.4:'takeaway-wipe',143.29:'focus',146.43:'close-wipe',151.8:'dissolve'}
for a in (21.81,22.98,24.24,25.45,26.7,28.20,29.81,31.31,32.95,34.44):bounds[a]='topic'
args=[]
for t,label in sorted(bounds.items()):args+=['--boundary',f'{int(np.ceil(t*30-0.00001))}:{label}']
sp.run([sys.executable,'../../scripts/video/transition_guard.py','What-Is-AI-v1-720p.mp4',*args,'--outdir',str(out)])
data=json.loads((out/'transition-guard.json').read_text())
rows=[]
for r in data['boundaries']:
 im=cv2.imread(str(out/r['strip']))
 tiles=[im[180*(j//8):180*(j//8+1),320*(j%8):320*(j%8+1)] for j in range(25)]
 rows.append(cv2.resize(np.hstack(tiles),(1600,36),interpolation=cv2.INTER_AREA))
 if not r['pass']:print(r['frame'],r['label'],r['spike_frames'])
cv2.imwrite('work/cuts.jpg',np.vstack(rows),[1,96])
