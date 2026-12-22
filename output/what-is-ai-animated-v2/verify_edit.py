from pathlib import Path
import numpy as np, cv2, soundfile as sf
base=Path('../what-is-ai-animated')
old,rate=sf.read(base/'work/voice.wav',dtype='int32')
new,r=sf.read('work/voice.wav',dtype='int32')
assert rate==r==48000
assert len(old)-len(new)==348*1600
assert np.array_equal(old[:round(21.32*r)],new[:round(21.32*r)])
assert np.array_equal(old[36*r:],new[round(24.40*r):])
assert not np.any(new[round(21.32*r):round(24.11*r)])
for a,b in [(21.28,21.32),(24.11,24.15)]:
 x=new[round(a*r):round(b*r)]/2**31
 print(a,b,'edge dBFS',round(10*np.log10(1e-12+(x*x).mean()),1))
print('PCM unchanged through 21.32 and from 24.40 to end')
original=(base/'captions.txt').read_text().splitlines()
latest=Path('captions.txt').read_text().splitlines()
assert original[:10]==latest[:10] and len(original)-len(latest)==7
for a,b in zip(original[18:],latest[11:]):
 t,_,words=a.partition(' ')
 u,_,text=b.partition(' ')
 assert words==text and abs(float(t)-float(u)-11.60)<.00001
print('Caption text and timing outside edit verified')
file='What-Is-AI-v2-720p.mp4'
oldcap=cv2.VideoCapture(str(base/'What-Is-AI-v1-720p.mp4'))
cap=cv2.VideoCapture(file)
distances=[];samples=[]
for i in range(4305):
 if i==731:
  for j in range(348):assert oldcap.grab()
 assert oldcap.grab() and cap.grab()
 if i<559 or i>=731:
  x,y=[cv2.resize(c.retrieve()[1],(160,90),interpolation=cv2.INTER_AREA) for c in (oldcap,cap)]
  distances.append((cv2.absdiff(x,y).mean(),i))
 elif i in [589]+[603+j*11 for j in range(10)]+[722]:
  samples.append(cv2.resize(cap.retrieve()[1],(320,180),interpolation=cv2.INTER_AREA))
print('Mean pixel deviation and worst frame',np.mean([d[0] for d in distances]),max(distances))
assert max(distances)[0]<3
cv2.imwrite('work/encoded.jpg',np.vstack([np.hstack(samples[j:j+3]) for j in range(0,12,3)]),[1,95])
