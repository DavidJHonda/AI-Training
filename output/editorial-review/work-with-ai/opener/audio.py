from pathlib import Path
import sys
X=Path(__file__).resolve().parent
sys.path.insert(0,str(X.parent/'simple'))
from render import *
import soundfile as sf
raw=R/'Prompts/understand-ai-opener-v17.mp4'
orig,s=sf.read(D/'opening.wav',dtype='float32')
clip=np.frombuffer(sp.check_output([F,'-v','error','-ss','33.5','-t','2.5','-i',str(raw),'-ar','48000','-ac','2','-f','f32le','-']),np.float32).reshape(-1,2)
if __name__=='__main__':
 for x,t,sec in [(orig,48.8,.6),(clip,.25,1.95),(orig,64.1,.6)]:
  y=x[round(s*t):round(s*(t+sec))]
  print(t,[(round(t+n*.05,2),round(10*np.log10(1e-10+np.mean(w**2))))for n,w in enumerate(y.reshape(-1,2400,2))])
 for y in [orig[46*s:49*s],clip,orig[round(64.55*s):round(67.55*s)]]:
  print(10*np.log10(np.mean(y**2)),np.max(abs(y)))
 print('frames',len(orig)//1600,len(plan(8)))
