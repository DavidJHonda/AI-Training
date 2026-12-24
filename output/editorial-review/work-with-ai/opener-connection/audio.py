from pathlib import Path
import sys
X=Path(__file__).resolve().parent
sys.path.insert(0,str(X.parent/'simple'))
from render import *
import soundfile as sf
previous=X.parent/'opener-goal'
old,s=sf.read(previous/'cut.wav',dtype='float32')
assert s==48000
def rec(i,a,b,vol=1):
 raw=R/f'Prompts/work-with-ai-opener-{i}.mp4'
 x=np.frombuffer(sp.check_output([F,'-v','error','-ss',str(a),'-t',str(b-a),'-i',str(raw),'-ar','48000','-ac','2','-f','f32le','-']),np.float32).reshape(-1,2).copy()
 x*=vol
 x[:310]*=np.linspace(0,1,310)[:,None]
 x[-510:]*=np.linspace(1,0,510)[:,None]
 return x
def fit(n,*segments):
 x=np.concatenate(segments)
 assert len(x)<=1600*n
 return np.pad(x,((0,n*1600-len(x)),(0,0)))
camera=69
chat=122
added=camera+chat
def mix():
 a=fit(camera,rec(5,173.68,175.965))
 b=fit(chat,rec('v17',23.875,25.985),rec(5,15.692,17.409))
 x=np.concatenate([old[:49*s],a,old[49*s:round(50.937*s)],b,old[round(50.937*s):]])
 assert len(x)==len(old)+added*1600 and np.max(np.abs(x))<1
 sf.write(X/'cut.wav',x,s,subtype='PCM_24')
if __name__=='__main__':mix()
