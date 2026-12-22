import soundfile as sf,numpy as np,subprocess as sp,imageio_ffmpeg as ff
from pathlib import Path
base=Path('../whats-an-llm-animated')
S=48000
F=ff.get_ffmpeg_exe()
if not Path('work/think.wav').exists():
 sp.run([F,'-v','error','-i','../../Prompts/does-ai-think-v15.mp4','-vn','-ac','1','-ar','48000','-c:a','pcm_s24le','work/think.wav'],check=True)
A={i:np.memmap(base/f'work/source{i}.f32','float32','r') for i in range(1,4)}
for k,name in zip('abt',['raw1','raw2','think']):
 A[k]=sf.read('work/'+name+'.wav',dtype='float32')[0]
def db(x):
 return 10*np.log10(1e-12+np.mean(x*x))
def rms(n,a,b):
 print(n,a,b,round(db(A[n][round(a*S):round(b*S)]),1))
 for j in range(round(a*100),round(b*100),50):
  v=A[n][j*480:(j+50)*480].reshape(50,480)
  power=-10*np.log10(1e-12+np.mean(v*v,axis=1))
  print('%06.2f '%(j/100)+' '.join(''.join(str(min(9,int(u//5))) if u<50 else '-' for u in power[i:i+10]) for i in range(0,50,10)))
if __name__=='__main__':
 for item in [(1,20.4,21.4),('a',52,54.3),('t',94.4,98.4),(3,31.4,38.4),(1,29,30.5),('b',212,214.5),(2,81,83),('a',226,227.5),('b',310,312.5)]: rms(*item)
if not Path('work/ai.wav').exists():
 sp.run([F,'-v','error','-i','../../Prompts/what-is-ai-3.mp4','-vn','-ac','1','-ar','48000','-c:a','pcm_s24le','work/ai.wav'],check=True)
A['w']=sf.read('work/ai.wav',dtype='float32')[0]
if not Path('work/how.wav').exists():
 sp.run([F,'-v','error','-i','../../Prompts/how-ai-learns-2.mp4','-vn','-ac','1','-ar','48000','-c:a','pcm_s24le','work/how.wav'],check=True)
A['h']=sf.read('work/how.wav',dtype='float32')[0]
