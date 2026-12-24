import av,json,pathlib
from PIL import Image,ImageDraw
p=pathlib.Path(__file__).resolve().parent
fs=json.loads((p/'tracker-original.html').read_text().split('cuts}=',1)[1].splitlines()[0].rstrip(';'))['films'][:7]
times=[[10,20,26,56,73,84,89,92,96,103],[17,52,60,67,72,76,80,85,92,110],[84,92,96,100,111,146,177,196,207,215],[21,34,74,78,81,84,86,89,96,111],[36,46,60,68,78,90,96,101,114,123],[35,45,53,56,62,68,76,82,94,126],[66,97,110,139,150,155,160,164,169,173]]
for f,ts in zip(fs,times):
 file=(p.parent.parent/f['src']).resolve()
 a=av.open(str(file));v=a.streams.video[0];v.thread_type='AUTO'; out=Image.new('RGB',(1600,360))
 for j,t in enumerate(ts):
  a.seek(int(t/v.time_base),stream=v)
  frame=next(i for i in a.decode(v) if i.time>=t-.001); im=frame.to_image()
  if not j:im.crop((0,0,1280,80)).save(p/(str(f['i'])+'.png'))
  out.paste(im.resize((320,180)),(j%5*320,j//5*180))
 out.save(p.parent/'checks'/('was%d.jpg'%f['i']),quality=90)
