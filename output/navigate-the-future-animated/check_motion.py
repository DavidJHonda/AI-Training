from project import *
import cv2
def report(i):
 slug,d,src,stem=project(i)
 out=audit_dir(i)
 f=Path(str(stem)+'-720p.mp4')
 cap=cv2.VideoCapture(str(f));prev=None;quiet=0;holds=[];j=0; frames=[]
 while cap.grab():
  if j%10==0:
   ok,frame=cap.retrieve()
   sm=cv2.resize(frame,(160,90),interpolation=cv2.INTER_AREA)
   if prev is not None:
    err=np.abs(sm.astype(float)-prev).max(2)
    if (err>15).sum()>24:
     if j-quiet>177:holds.append((round(quiet/30,1),round(j/30,1)))
     quiet=j
   prev=sm
   if j%240==60:frames.append(sm)
  j+=1
 cap.release()
 print(i,j,holds,flush=True)
 while len(frames)%6:frames.append(frames[-1])
 cv2.imwrite('work/spots%d.jpg'%i,np.vstack([np.hstack(frames[k:k+6])for k in range(0,len(frames),6)]))
 (out/'motion.json').write_text(json.dumps(dict(sample_hz=3,low_motion_over_6s=holds)))
for i in map(int,sys.argv[1:]):report(i)
