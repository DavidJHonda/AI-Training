from film import *
times=[34.1,34.9,35.6,36.55,54.3,56.9,58.21,61,99.25,100.9,105.6,109.6,169.71,172.45,174.45]
im=Image.new('RGB',(3*400,5*225))
for i,t in enumerate(times):
 buf=sp.check_output(['./draw','800',str(t),'1','30'])
 im.paste(Image.frombytes('RGB',(800,450),buf,'raw','BGRX').resize((400,225)),(400*(i%3),225*(i//3)))
im.save('samples.jpg',quality=88)
