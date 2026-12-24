from project import *
import cv2
ims=[]
for i,t in [(2,155),(2,165),(4,109.57),(4,124.6),(5,6.3),(8,6.9),(0,76.4),(6,158.39)]:
 cap=cv2.VideoCapture(str(project(i)[3])+'-720p.mp4')
 cap.set(1,t*30);_,fr=cap.read();cap.release()
 ims.append(cv2.resize(fr,(560,315),interpolation=3))
cv2.imwrite('work/checkfocus.jpg',np.vstack([np.hstack(ims[i:i+2]) for i in range(0,len(ims),2)]))
