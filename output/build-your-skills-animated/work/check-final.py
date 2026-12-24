from project import *
import cv2
frames=[];total=0;captions=0
for i in range(9):
 slug,d,src,stem=project(i)
 f=Path(str(stem)+'-720p.mp4');out=audit_dir(i)
 rec=json.load(open(out/'checks.json'))[f.name]
 assert digest(f)==rec['sha256']
 assert digest(f.with_suffix('.en.vtt'))==rec['vtt']
 captions+=rec['cues'];total+=rec['frames']
 if i in [0,2,4,8]:
  assert Path('work/audio%d.sha'%i).read_text()==hashlib.sha256(audio(f).tobytes()).hexdigest()
  v=cv2.VideoCapture(str(f))
  for t in {0:[34,79.5],2:[155,165],4:[109.54,124.62],8:[7.28,138.69]}[i]:
   v.set(1,round(t*30));_,fr=v.read();frames.append(cv2.resize(fr,(432,243),interpolation=3))
  v.release()
 stats=sp.run([F,'-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],text=True,capture_output=True,check=True).stderr.split('Summary:')[-1]
 (out/'levels.txt').write_text(stats)
 vals=[float(re.search(k+r':\s+(-?[\d.]+)',stats)[1]) for k in ('I','Peak')]
 print(i,vals,rec['cues'],rec['frames']/30,flush=True)
print('total',total/30,captions)
cv2.imwrite('work/rechecked.jpg',np.vstack([np.hstack(frames[i:i+2]) for i in range(0,len(frames),2)]),[1,94])
