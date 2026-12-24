from film import *
times=[34.1,34.8,35.6,36.6,37.5,38,38.4,45.1,53,59.85,60.7,125.45,125.58,125.76,126.7]
im=Image.new('RGB',(3*400,5*225))
for i,t in enumerate(times):
 buf=sp.check_output(['./draw','800',str(t),'1','30'])
 im.paste(Image.frombytes('RGB',(800,450),buf,'raw','BGRX').resize((400,225)),(400*(i%3),225*(i//3)))
im.save('samples.jpg',quality=88)
