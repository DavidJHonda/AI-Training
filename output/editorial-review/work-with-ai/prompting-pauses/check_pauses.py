from pauses import *
from PIL import Image
frames=Image.new('RGB',(4*260,3*146))
with av.open(str(movie)) as c:
 v=c.streams.video[0]
 for i,(l,h,p,n) in enumerate(pauses):
  a=shift(l); b=shift(h)
  assert abs(b-a-1)<.0001
  c.seek(round((a-.4)/v.time_base),stream=v)
  ims=[]
  for f in c.decode(v):
   if f.time<a:continue
   if f.time<b:ims.append(f.to_image())
   elif f.time>b+.72:
    for col,im in enumerate([ims[0],ims[len(ims)//2],ims[-1],f.to_image()]):
     frames.paste(im.resize((260,146),Image.Resampling.LANCZOS),(260*col,146*i))
    break
  assert len(ims)==30
  anchor=np.array(ims[0],dtype=np.int16)
  delta=max(np.abs(np.array(im)-anchor).mean() for im in ims)
  print(len(ims),'held frames, max mean change',round(delta,3))
  assert delta<2
frames.save('pauses.jpg',quality=94)
measure(movie)
