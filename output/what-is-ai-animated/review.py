import cv2,numpy as np
cap=cv2.VideoCapture('What-Is-AI-v1-720p.mp4')
tiles=[]
bar=cv2.resize(cv2.imread('bar.png'),(1280,80),interpolation=cv2.INTER_AREA)
errors=[]
for i in range(4653):
 ok,fr=cap.read()
 assert ok
 if i<4554:errors.append(cv2.absdiff(fr[:80],bar).mean())
 if i==4652 or i==4507:cv2.imwrite('work/review%d.jpg'%i,fr)
 if i%30==11:tiles.append(cv2.resize(fr,(228,128),interpolation=cv2.INTER_AREA))
 if len(tiles)==40 or i==4652:
  while len(tiles)%5:tiles.append(tiles[-1])
  cv2.imwrite(f'work/page{(i//1200)}.jpg',np.vstack([np.hstack(tiles[j:j+5]) for j in range(0,len(tiles),5)]),[1,94])
  tiles=[]
print(max(errors),np.argmax(errors))
