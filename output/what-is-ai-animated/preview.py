import subprocess as sp,numpy as np,cv2,sys,concurrent.futures as cf
def frame(t):
 w=800;h=w*9//16
 f=np.frombuffer(sp.check_output(['work/draw',str(w),str(t),'1','30']),np.uint8).reshape(h,w,4)
 cv2.imwrite(f'work/frame-{t}.jpg',f,[1,96])
 return cv2.resize(f[:,:,:3],(480,270),interpolation=cv2.INTER_AREA)
with cf.ThreadPoolExecutor(5) as ex:
 a=list(ex.map(frame,sys.argv[1:]))
 if len(a)%2:a.append(a[-1])
 cv2.imwrite('work/sheet.jpg',np.vstack([np.hstack(a[i:i+2]) for i in range(0,len(a),2)]),[1,93])
