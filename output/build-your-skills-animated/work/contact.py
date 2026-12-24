from project import *
import cv2
for i in map(int,sys.argv[1:]):
 f=cv2.imread(str(audit_dir(i)/"film.jpg"))
 cv2.imwrite('work/vis%d.jpg'%i,cv2.resize(f,(888,round(f.shape[0]*888/f.shape[1])),interpolation=3),[1,94])
