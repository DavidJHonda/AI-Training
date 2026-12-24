from film import *
from PIL import ImageDraw
def sheet(ts,title='inspect',w=416,cols=3):
 h=w*9//16;im=Image.new('RGB',(w*cols,((len(ts)+cols-1)//cols)*(h+17)))
 d=ImageDraw.Draw(im)
 for j,t in enumerate(ts):
  a=sp.check_output([str(root/'reel'),str(w*2),str(t),'1','30','9'],cwd=root)
  m=Image.frombytes('RGB',(w*2,h*2),a,'raw','BGRX').resize((w,h),Image.Resampling.LANCZOS)
  x,y=j%cols*w,j//cols*(h+17)
  im.paste(m,(x,y));d.text((x+4,y+h),str(t))
 im.save(root/(title+'.jpg'),quality=91)
if __name__=='__main__':sheet(list(map(float,sys.argv[1:])))
