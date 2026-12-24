from film import *
times=[4,12.7,18,27,32,37,45,49,60,67,71,78,91,109,127,142,151,156,160,164.9,166.42,167.72,169.98,175]
grid=Image.new('RGB',(4*256,6*144))
for i,t in enumerate(times):
 rgb=sp.check_output(['./draw','1024',str(t),'1','30'])
 grid.paste(Image.frombytes("RGB",(1024,576),rgb,'raw','BGRX').resize((256,144),Image.Resampling.LANCZOS),(i%4*256,i//4*144))
grid.save('proof.jpg',quality=93)
