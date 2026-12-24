from film import *
times=[4.7,17,21,26,30,40,48,54,62,65,71,75,80,86.9,91,97.3,100,104.4,108.4,116,121,124.7,128,134,138,142,145,148,153,155.8,157,161]
grid=Image.new('RGB',(4*256,8*144))
for i,t in enumerate(times):
 rgb=sp.check_output(['./draw','1024',str(t),'1','30'])
 grid.paste(Image.frombytes("RGB",(1024,576),rgb,'raw','BGRX').resize((256,144),Image.Resampling.LANCZOS),(i%4*256,i//4*144))
grid.save('proof.jpg',quality=93)
