from project import *
import cv2
for n in sys.argv[1:]:
 ids=list(map(int,n))
 out=[]
 for i in ids:
  d=audit_dir(i)
  guard=json.loads((d/'transition-guard.json').read_text())
  im=cv2.imread(str(d/'cuts.jpg'))
  assert im.shape[0]==len(guard['boundaries'])*27
  for j,row in enumerate(guard['boundaries']):
   ex=im[j*27:(j+1)*27]
   out.append(cv2.resize(ex,(800,18),interpolation=cv2.INTER_AREA))
  out.append(np.full((6,800,3),255,np.uint8))
 cv2.imwrite('work/cuts'+n+'.jpg',np.vstack(out),[1,94])

