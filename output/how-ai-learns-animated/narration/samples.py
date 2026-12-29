from pathlib import Path
import av
from PIL import Image,ImageDraw
root=Path('../../..')
canvas=Image.new('RGB',(4*244,8*157),'white')
draw=ImageDraw.Draw(canvas)
for j,(name,p,times) in enumerate([('Live',root/'course-assets/how-ai-learns/how-ai-learns.mp4',[12,30,46,78,90,113,147,163]),('4',root/'Prompts/how-ai-learns-4.mp4',[15,23,39,58,77,118,150,196]),('5',root/'Prompts/how-ai-learns-5.mp4',[20,48,68,85,120,141,181,210])]):
 with av.open(str(p)) as c:
  s=c.streams.video[0];s.thread_type='AUTO'
  for k,t in enumerate(times):
   c.seek(int(t/s.time_base),stream=s)
   f=next(f for f in c.decode(s) if f.time>=t-.01)
   im=f.to_image();im.thumbnail((242,137));x=k%4*244;y=(2*j+k//4)*157;canvas.paste(im,(x,y));draw.text((x,y+138),f'{name} {t}s',fill='black')
for k,p in enumerate(sorted((root/'gemini-notebook/how-ai-learns/upload').glob('*.jpg'))):
 im=Image.open(p);im.thumbnail((242,137));x=k%4*244;y=(6+k//4)*157;canvas.paste(im,(x,y));draw.text((x,y+138),p.stem,fill='black')
canvas.save('samples.jpg',quality=88)
