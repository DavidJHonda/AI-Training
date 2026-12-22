import cv2, numpy as np,subprocess as sp,imageio_ffmpeg as ff,sys
from pathlib import Path
p=sys.argv[1] if len(sys.argv)>1 else "Whats-an-LLM-final.mp4"
F=ff.get_ffmpeg_exe()
cap=cv2.VideoCapture(p);n=0; blanks=[];samples=[]
while cap.grab():
 if n%30==0 or n%30==13 or n==4313:
  ok,pic=cap.retrieve();assert ok
  im=cv2.resize(pic,(288,162),interpolation=cv2.INTER_AREA)
  if np.std(im)<6:blanks.append(n)
  if n%30==13 and n//30%3==0:samples.append(im)
 n+=1
print(n,blanks,'fps',cap.get(5),Path(p).stat().st_size)
assert n==4314 and not blanks
for j in range(2):
 a=samples[j*24:j*24+24];cv2.imwrite('work/check%d.jpg'%j,np.vstack([np.hstack(a[i:i+4]) for i in range(0,len(a),4)]))
r=sp.run([F,'-hide_banner','-i',p,'-map','0:a','-af','ebur128=peak=true:framelog=verbose','-f','null','-'],stderr=sp.PIPE,check=True);print(r.stderr.decode()[:1400],r.stderr.decode()[-670:])
