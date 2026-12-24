import sys,json,av,numpy as np
from pathlib import Path
from PIL import Image,ImageDraw
S=Path(__file__).resolve().parent
for f in json.loads((S/'tracker-original.html').read_text().split('cuts}=',1)[1].splitlines()[0].rstrip(';'))['films'][7:16]:
 i=f['i'];file=(S.parent.parent/f['src']).resolve();c=av.open(str(file));v=c.streams.video[0];v.thread_count=5
 print(i,v.frames,v.width,v.average_rate,file.with_suffix('.en.vtt').read_text().strip()==f['vtt'].strip(),flush=True)
 cuts=[0];old=None
 m=Image.new('RGB',(1050,118*((v.frames//150+5)//5)))
 for j,frame in enumerate(c.decode(v)):
  x=frame.to_ndarray(format='yuv420p')[80:720:16,::16].astype('int16')
  if old is not None and np.abs(x-old).mean()>17:cuts.append(j)
  old=x
  if not j%150:
   img=frame.to_image().resize((210,118));ImageDraw.Draw(img).text((0,0),str(j//30),fill='yellow',stroke_width=1,stroke_fill='black');m.paste(img,(j//150%5*210,j//750*118))
 m.save(S.parent/'checks'/f'was{i}.jpg',quality=88)
 (S/f'cuts{i}.txt').write_text(' '.join(f'{j/30:.2f}' for j in cuts));c.close()
