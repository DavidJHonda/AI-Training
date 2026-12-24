from film import *
import itertools
# Compare the actual pre-encode frames around each reveal. Static text regions
# must change only when a whole sentence or phrase starts.
for start,stop,edges,box in [(57.0,64.9,[1728,1812],(486,185,1182,576)),(93.7,105.6,[2820,2944,2993,3057,3126],(85,180,962,587))]:
 l,h=round(start*30),round(stop*30)
 with sp.Popen(['./draw','640',str(l/30),str(h-l),'30'],stdout=sp.PIPE) as p:
  x,y,b,r=[j//2 for j in box]
  last=None;changes=[]
  for i in range(l,h):
   frame=np.frombuffer(p.stdout.read(640*360*4),dtype='uint8').reshape((360,640,4))
   current=frame[y:r,x:b]
   if i > l+6 and last is not None and not np.array_equal(current,last):changes.append(i)
   last=current
 print(edges,changes[:12]);assert changes==edges
