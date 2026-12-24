from render import *
all=[]
for i,ts in [(0,[34,79.48]),(2,[155,165]),(4,[109.53,124.44]),(8,[7.23,138.82])]:
 preview(i,ts,2,465)
 all.append(cv2.imread('work/sheet.jpg'))
cv2.imwrite("work/fixes.jpg",np.vstack(all),[1,95])
