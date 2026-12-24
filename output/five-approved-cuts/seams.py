from pathlib import Path
import cv2,numpy as np
rows=[]
for slug,t in [('evaluation-matters',753),('questions-matter',2557),('why-learn-ai',3465),('where-will-ai-land',2833),('where-will-ai-land',4601)]:
 c=cv2.VideoCapture(str(next(Path('output').glob('*-animated/'+slug+'/*-v2-720p.mp4'))));c.set(1,t-2)
 rows.append(np.hstack([cv2.resize(c.read()[1],(155,87),interpolation=3) for k in range(8)]))
cv2.imwrite("output/five-approved-cuts/seams.jpg",np.vstack(rows))
