from film import *
import sys
times=[3,8,9.63,12.9,15,18.54,19.54,22,29.9,41.1,53.7,60.33,68,71,82.9,87.84,93,98.5,105.88,111.49,121.94,129.61,138.71,145.36,149.2,156.66,162.98,167.45,177.56,181.24,189.53,194.98,200]
w=400;h=225
if len(sys.argv)>1: times=list(map(float,sys.argv[1:]))
im=Image.new('RGB',(3*w,(len(times)+2)//3*h))
for i,t in enumerate(times):
 buf=sp.check_output(['./draw','800',str(t),'1','30'])
 im.paste(Image.frombytes('RGB',(800,450),buf,'raw','BGRX').resize((w,h)),(w*(i%3),h*(i//3)))
im.save('samples.jpg',quality=92)
