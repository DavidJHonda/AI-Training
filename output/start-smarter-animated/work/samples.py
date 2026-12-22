from project import *
import cv2
for i in range(5):
 slug,d,src,stem=project(i)
 c=cv2.VideoCapture(str(stem)+'-720p.mp4')
 a=[];k=0
 while c.grab():
  if k%30==14:
   a.append(cv2.resize(c.retrieve()[1],(160,90),interpolation=3))
  k+=1
 c.release()
 while len(a)%10:a.append(a[-1])
 cv2.imwrite('work/sec%d.jpg'%i,np.vstack([np.hstack(a[q:q+10]) for q in range(0,len(a),10)]),[1,88])
 print(i,flush=True)
