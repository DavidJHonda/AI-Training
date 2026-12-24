from pathlib import Path
import numpy as np,subprocess as sp,json,imageio_ffmpeg as ff
S=Path(__file__).resolve().parent
cues={8:[18.98,21.4],10:[68.28,71.34],11:[92.7,98.7,142.15,148.6],12:[36.55,39.68,101.5,109,192.5,198.4],13:[101.63,116.51],14:[33.95,39.7],15:[57.3,58.8,152,153.56],16:[46.23,47.9,78.34,79.82]}
for f in json.loads((S/'tracker-original.html').read_text().split('cuts}=',1)[1].splitlines()[0].rstrip(';'))['films'][7:16]:
 i=f['i']
 if i not in cues:continue
 file=(S.parent.parent/f['src']).resolve()
 x=np.frombuffer(sp.check_output([ff.get_ffmpeg_exe(),'-v','error','-i',str(file),'-vn','-f','f32le','-ar','48000','-ac','1','-']),np.float32)
 np.save(S/f'a{i}.npy',x)
 rms=np.sqrt(np.mean(x[:len(x)//1600*1600].reshape(-1,1600)**2,1))
 for t in cues[i]:
  j=round(t*30)
  print(i,t,' '.join(str(k) for k in range(j-22,j+26) if rms[k]<.003 and rms[k]<min(rms[k-1],rms[k+1])), ' / ', ' '.join(str(k) for k in range(j-16,j+18) if rms[k]<.006))
