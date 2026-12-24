from info import *
import soundfile as sf
for i,points in {9:[21.04,21.5,46.55,50.25,121.75,124.4,140.27,148.65,164.9,166.84],10:[165.87,169.95],11:[62.8,82.16],12:[88.5,98.18],13:[80.63,82.41,83.84,84.09],14:[24.88,55.66,56.64],15:[31,45.3,111.35,113.05,128.54,132.18,198.64,199.89]}.items():
 x,s=sf.read(str(i)+'.wav')
 for p in points:
  b=round(p*100)-20
  levels=np.max(abs(x[b*480:(b+50)*480].reshape(50,-1)),axis=1)
  print(i,'%.2f'%(b*.01),' '.join(''.join(' .-:•#XW'[int(np.clip(np.floor((20*np.log10(v+.00001)+51)/6),0,7))] for v in part) for part in np.split(levels,5)))
