from film import *
im=Image.new("RGB",(630,140*6))
with av.open(str(movie)) as c:
 v=c.streams.video[0];v.thread_count=3
 for j,t in enumerate([103,108.967,126.5,146.08,160.92,168.6]):
  c.seek(int(t/v.time_base),stream=v)
  m=next(fr for fr in c.decode(v) if fr.time>=t-.001).to_image()
  im.paste(m.crop((310,90,940,230)),(0,j*140))
im.save('title-frame.png')
