from sounds import *
def clip(n,a,b,g=0,s=1,fade=.005):
 x=A[n][round(a*S):round(b*S)].copy()*10**(g/20)
 if s!=1:
  x=np.frombuffer(sp.check_output([F,'-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af',f'atempo={s}','-f','f32le','-'],input=x.astype('float32').tobytes()),'float32').copy()
 k=round(fade*S)
 x[:k]*=np.linspace(0,1,k)
 x[-k:]*=np.linspace(1,0,k)
 return x
def gap(t):return np.zeros(round(S*t),'float32')
def audition(items):
 parts=[]
 for z in items:
  c=clip(*z);print(z,round(db(c),1));parts.extend([c,gap(.42)])
 sf.write('work/test.wav',np.concatenate(parts),S,subtype='PCM_24')
if __name__=='__main__':
 audition([(1,20.38,21.23),('a',52.403,54),('t',95.66,96.91),(3,31.6,33.52),(3,33.82,37.55),(1,29.3,30.04),('b',212.4,214),('t',94.6,95.26),(2,82.09,82.9),('a',226.46,227.02),('b',310.48,311.63),('t',96.91,97.46)])
