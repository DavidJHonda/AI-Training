from film import *
times=[38.2,105.8,112.9,116.4,120.5,124.9,131.4,137.7,143.55,150.6,157.35,164.99,168.8,171.99,181.45]
im=Image.new('RGB',(3*400,5*225))
for i,t in enumerate(times):
 buf=sp.check_output(['./draw','800',str(t),'1','30'])
 im.paste(Image.frombytes('RGB',(800,450),buf,'raw','BGRX').resize((400,225)),(400*(i%3),225*(i//3)))
im.save('samples.jpg',quality=88)
