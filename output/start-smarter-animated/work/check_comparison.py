from project import *
import re,cv2
slug,d,src,stem=project(1)
out=audit_dir(1)
f=Path(str(stem)+'-720p.mp4')
vtt=f.with_suffix('.en.vtt')
old=d.parent/'AI-is-Different-v1-720p.en.vtt'
def words(p):
 return ' '.join(line for line in p.read_text().splitlines() if '-->' not in line and line and line!='WEBVTT')
a,b=words(old),words(vtt)
removed=a[a.index('This graphic shows a side-by-side'):a.index('Notice that the song')]
assert a.replace(removed,'')==b
print(removed)
prev,_=sf.read(d.parent/'voice.wav')
curr,_=sf.read(d/'voice.wav')
j=round(171.21*S)
assert np.array_equal(prev[:j-480],curr[:j-480])
assert np.array_equal(prev[j+round(32.6*S)+480:],curr[j+480:])
print('PCM retained')
det=sp.run([F,'-hide_banner','-i',str(f),'-vn','-af','silencedetect=n=-45dB:d=0.10','-f','null','-'],text=True,capture_output=True,check=True).stderr
gap=[line.split('] ')[-1] for line in det.splitlines() if re.search('silence_(?:start|end): 17[01]',line)]
print(gap)
(out/'dialogue-cut.txt').write_text(removed+'\n\n'+'\n'.join(gap)+'\n')
cap=cv2.VideoCapture(str(f))
rows=[]
for t in [142,146,148,150,152,153,154,156,161,163,165,167,169,170,171,172,174,176,180,183,185,187,189,190,192,195,197,200,204,207,209,210,212,215,218,222]:
 cap.set(1,t*30)
 ok,img=cap.read();assert ok
 if t in [171,174,204,212]:cv2.imwrite(f'work/v2-{t}.jpg',img,[1,95])
 rows.append(cv2.resize(img,(288,162),interpolation=cv2.INTER_AREA))
cap.release()
cv2.imwrite('work/comp.jpg',np.vstack([np.hstack(rows[k:k+4]) for k in range(0,36,4)]),[1,92])
(out/'comparison.jpg').write_bytes(Path('work/comp.jpg').read_bytes())
