from sources import *
import json,soundfile as sf
S=48000
A={n:source(n) for n in ('5','v19')}
# name, take, in, out, space to next clip
edits=[
 ('desk','5',0,11.20,.40),
 ('friend','5',11.26,20.98,2.79),
 ('definition','5',47.75,74.55,.08),
 ('rank','5',78.28,100.16,.03),
 ('prompt','5',104.15,114.99,.4),
 ('recap','5',115.33,118.66,.6),
 ('places','v19',103.89,143.69,.04),
 ('everyday','v19',147.32,151,.21),
 ('focus','5',118.65,121.42,.40),
 ('tool','v19',151.94,154.731,0),
 ('can','v19',153.407,153.539,0),
 ('you','v19',154.881,155.91,1.25)]
parts=[];meta=[]
for name,n,a,b,gap in edits:
 x=A[n][round(a*S):round(b*S)].copy()*10**((-1.6 if n=='5' else -1.25)/20)
 k=180 if name in ('tool','can','you') else 720
 x[:k]*=np.linspace(0,1,k);x[-k:]*=np.linspace(1,0,k)
 pos=sum(map(len,parts))/S
 print(name,round(pos,3),round(pos+b-a,3))
 meta.append(dict(scene=name,source=n,inpoint=a,outpoint=b,start=round(pos,4),gap=gap))
 parts.extend([x,np.zeros(round(gap*S),'float32')])
out=np.concatenate(parts)
Path('work/edits.json').write_text(json.dumps(meta,indent=1))
sf.write('work/voice.wav',out,S,subtype='PCM_24')
print('End',len(out)/S)
