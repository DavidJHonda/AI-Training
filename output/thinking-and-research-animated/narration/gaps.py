import soundfile as sf,numpy as np
def gaps(a,s,e,r=48000):
 a=a[round(r*s):round(r*e)];a=a[:len(a)//480*480].reshape(-1,480)
 voice=20*np.log10(np.mean(a*a,axis=1)**.5+1e-9)>-45
 bound=np.flatnonzero(np.diff(np.r_[0,(~voice).astype(int),0])).reshape(-1,2)
 return ' '.join(f'{s+l/100:.2f}-{s+h/100:.2f}' for l,h in bound if h-l>=12)
if __name__=='__main__':
 for i in (1,2,3):
  a,r=sf.read(f'raw{i}.wav')
  print(i,round(np.sqrt(np.mean(a*a)),4),round(max(abs(a)),3))
  print(gaps(a,0,155 if i==3 else 122 if i==1 else 20))
