from safety import *
from PIL import Image,ImageDraw
times=[3.8,7,12.6,17,22,27.5,29.6,36,42.7,49.4,52,57.4,60.5,62.8,69.9,75.6,83.8,91.6,94.2,98.67,102,109,111.77,114.16,118.44,125.91,129.5,137.2,141.5,144.5,148,160.87,165,166.43,170,177,182.71,188.88,192.61,195.89,200.78,204.6,210.73,215.51,222,225.82,228.3,237.94,241.67,244.8]
def preview(ts):
 np.arange(8000,dtype=np.int32).tofile(w/'preview.bin')
 out=Image.new('RGB',(4*352,((len(ts)+3)//4)*198))
 for j,t in enumerate(ts):
  raw=sp.check_output(['./draw','704',str(t),'1','30','preview'],cwd=w)
  p=Image.frombytes('RGB',(704,396),raw,'raw','BGRX').resize((352,198))
  ImageDraw.Draw(p).text((3,1),str(t),fill="white",stroke_width=1,stroke_fill="black")
  out.paste(p,(j%4*352,j//4*198))
 out.save(w/'review.jpg',quality=93)
if __name__=='__main__':preview(list(map(float,sys.argv[1:])) or times)
