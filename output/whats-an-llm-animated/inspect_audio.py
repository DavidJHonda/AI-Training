import numpy as np, imageio_ffmpeg as ff,subprocess
from pathlib import Path
for n in [1,2,3]:
 p=Path(f'work/source{n}.f32')
 if not p.exists():
  subprocess.run([ff.get_ffmpeg_exe(),'-v','error','-i',f'../../Prompts/whats-an-llm-{n}.mp4','-vn','-ac','1','-ar','48000','-f','f32le',str(p)],check=True)
 a=np.fromfile(p,'float32'); z=np.sqrt((a[:len(a)//480*480].reshape(-1,480)**2).mean(axis=1))
 sil=np.where(np.diff(np.r_[0,(z<0.0035).astype(int),0]))[0].reshape(-1,2)
 print(n,len(a)/48000,np.sqrt(np.mean(a**2)),np.max(abs(a)), ' '.join('%.2f–%.2f'%(a/100,b/100) for a,b in sil if b-a>9))
