from build_detail import *
from PIL import ImageDraw
def shots(k,sets,w=288):
 h=w*9//16
 n=sum(len(t) for t in sets.values())
 im=Image.new('RGB',(w*4,(h+16)*((n+3)//4)));drawtext=ImageDraw.Draw(im);m=0
 for i,ts in sets.items():
  path=timeline(i)
  for t in ts:
   a,z=path[F30(t)]
   b=sp.check_output(draw(i,a,z,1,w),cwd=X if a else D)
   x,y=m%4*w,m//4*(h+16);im.paste(Image.frombytes('RGB',(w,h),b,'raw','BGRX'),(x,y));drawtext.text((x,y+h),str(i)+'  '+str(t)+'  '+str(round(z/30,2)));m+=1
 im.save(k+'.jpg',quality=92)
if __name__=='__main__':
 shots('a',{9:[8.69,10,11,42.37,42.4,57.6,133,145,147.8],10:[161,168,171.6],11:[62.86,62.95,66.1,74,114,134,154,156]})
 shots('b',{12:[37,44.4,86,89,120,121,140.5,150],13:[80.75,99.4,166,166.3,174,180,192,197],14:[25.5,26.2,32.6,56.55,177,179,184,187,191.6,194],15:[8.46,18.6,21,31.08,31.12,96.68,112.02,178.33,189.5,195,196,197.65,198,199]})
