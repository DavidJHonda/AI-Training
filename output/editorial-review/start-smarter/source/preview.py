from build import *
from PIL import ImageDraw
times={2:[49,53,57,59.8,64.4,69.88,71.11,72.8,75.5,77.4],3:[85.7,89,92,94.6,191.8,200.5,202.1,203.9,206.6,210],4:[82.5,83.64,84.8,86,89.6],5:[73.92,79,90,93.6,95.2,97,99.7,103,108,115],6:[47,51.9,54.5,57.4,63,67.5,69.88,73,77,79,81.9,84.35,90,95,103],7:[93,96.5,133.5,137,142.6,146,149.7,152,155.8,160,163,164.6,166.1,168.3,170,171.8,173.2,175]}
for i in map(int,sys.argv[1:]):
 ts=times[i];out=Image.new('RGB',(1600,225*((len(ts)+3)//4)))
 for j,t in enumerate(ts):
  im=preview(i,t).resize((400,225));ImageDraw.Draw(im).text((2,209),str(t),fill='white',stroke_width=1,stroke_fill='black'); out.paste(im,(j%4*400,j//4*225))
 out.save(W/'checks'/f'new{i}.jpg',quality=93)
