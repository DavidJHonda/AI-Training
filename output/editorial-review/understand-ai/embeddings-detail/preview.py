from build import *
prepare()
ts=[1,84,90.5,96.9,103,114,118,125,133,135.7,141,145.5,149.3,154,162,176,179,182]
im=Image.new('RGB',(1200,6*225))
for i,t in enumerate(ts):
 raw=sp.check_output(['./detail','800',str(round(30*t)),'1','30'],cwd=scratch)
 im.paste(Image.frombytes('RGB',(800,450),raw,'raw','BGRX').resize((400,225)),(i%3*400,i//3*225))
im.save(W/'p21.jpg',quality=93)
