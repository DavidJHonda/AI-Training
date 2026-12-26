from build import *
prepare()
ts=[0,.4,3,6.9,108.7,110,114.8,115.7,116.8,117.6,119.5,120,120.6,121.5,124.6,125.4,129,132]
im=Image.new('RGB',(1200,6*225))
for i,t in enumerate(ts):
 raw=sp.check_output(['./rows','800',str(round(30*t)),'1','30'],cwd=scratch)
 im.paste(Image.frombytes('RGB',(800,450),raw,'raw','BGRX').resize((400,225)),(i%3*400,i//3*225))
im.save(W/'rows21.jpg',quality=93)
