from PIL import Image
from pathlib import Path
for glob,name,w in [('transitions/*.jpg','wipes',433),('check*.png','phone',345)]:
 a=sorted(Path('.').glob(glob))
 if not a:continue
 src=Image.open(a[0]);h=round(w*src.height/src.width)
 out=Image.new('RGB',(2*w,(len(a)+1)//2*h))
 for i,f in enumerate(a):out.paste(Image.open(f).resize((w,h),Image.Resampling.LANCZOS),(i%2*w,i//2*h))
 out.save(name+'.jpg',quality=94)
