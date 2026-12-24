from build import *
from PIL import ImageDraw
times=[]
for i in edit:
 a,d=edit[i]
 if i==1:times.extend([(1,2642),(1,2712)])
 for k in scenes[i]:
  for f in k:times.append((i,f))
out=Image.new('RGB',(200*6,113*len(times)))
for j,(i,n) in enumerate(times):
 ip=av.open(str(dest(i)));v=ip.streams.video[0];v.thread_count=4;ip.seek(int((n-9)/30/v.time_base),stream=v)
 for frame in ip.decode(v):
  f=round(frame.time*30)
  if f>n+7:break
  l=[n-8,n-2,n-1,n,n+2,n+7]
  if f not in l:continue
  m=frame.to_image().resize((200,113));ImageDraw.Draw(m).text((1,95),str(i)+' '+str(f),fill='white',stroke_width=1,stroke_fill='black');out.paste(m,(200*l.index(f),113*j))
 ip.close()
out.save(W/'checks'/'seams.jpg',quality=90)
