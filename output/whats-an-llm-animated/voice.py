import numpy as np, soundfile as sf, json, pathlib, subprocess, imageio_ffmpeg as ff
S=48000
A={i:np.fromfile('work/source%d.f32'%i,'float32') for i in range(1,4)}
A['Definitions.wav'],rate=sf.read('Definitions.wav',dtype='float32')
assert rate==S and len(A['Definitions.wav'])==round(15.92*S)
seq=[
 ('guess',3,69.90,72.26,1.70),
 ('jelly',3,72.34,74.87,0),
 ('you',2,55.66,59.48,.10),
 ('app',1,2.29,5.42,0),
 ('engine',3,20.72,24.55,0),
 ('llm',1,17.29,20.20,0),
 ('large','Definitions.wav',0,15.92,0),
 ('before',2,35.91,40.25,0),
 ('phrases',2,59.51,67.64,.04),
 ('never',1,89.30,91.61,0),
 ('beyond',1,91.76,106.89,.1),
 ('predict',2,79.50,89.90,.08),
 ('banana',1,132.43,146.57,0),
 ('phone',1,146.61,159.26,0),
 ('loop',1,161.90,187.15,.14),
 ('branch',2,137.44,142.40,1.0),
 ('close',2,142.41,149.05,2.18)]
parts=[];timing={};meta=[]
for name,n,a,b,gap in seq:
 x=A[n][round(a*S):round(b*S)].copy()*10**({1:0,2:0,3:-.42,'Definitions.wav':0}[n]/20)
 x[:750]*=np.linspace(0,1,750);x[-750:]*=np.linspace(1,0,750)
 pos=sum(map(len,parts))/S
 print(name,round(pos,3),round(pos+b-a,3))
 timing[name]=round(pos,4);meta.append(dict(scene=name,source=n,inpoint=a,outpoint=b,start=round(pos,4),gap=gap))
 parts.extend([x,np.zeros(round(gap*S),'float32')])
out=np.concatenate(parts);timing['end']=len(out)/S
json.dump(meta,open('work/edits.json','w'),indent=1)
json.dump(timing,open('work/timing.json','w'),indent=1)
open('work/timing.h','w').write('namespace cue { constexpr double '+', '.join(k+'='+str(v) for k,v in timing.items())+'; }')
sf.write('work/voice.wav',out,S,subtype='PCM_24')
print('End',len(out)/S)
