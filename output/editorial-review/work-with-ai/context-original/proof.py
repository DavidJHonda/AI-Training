from film import *
times=[41,83,86,91.5,94.4,96.7,98.6,99.73,115.4,126,129,145,168,173.94,184,198.1]
grid=Image.new('RGB',(4*318,4*179))
for i,t in enumerate(times):
 rgb=sp.check_output(['./draw','1024',str(t),'1','30'])
 grid.paste(Image.frombytes("RGB",(1024,576),rgb,'raw','BGRX').resize((318,179),Image.Resampling.LANCZOS),(i%4*318,i//4*179))
grid.save('proof.jpg',quality=93)
