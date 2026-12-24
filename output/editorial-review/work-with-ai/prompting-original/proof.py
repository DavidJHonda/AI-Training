from film import *
times=[3,12,17.8,22,29,35.6,39,45,48.5,56,60,63,68,73,76.7,82.2,85,87.8,91,96,99.8,105,111,115,119.8,123,127,130,133,139.8,147,151,154,159,164,170,174,177,55,116.98]
grid=Image.new('RGB',(4*256,10*144))
for i,t in enumerate(times):
 rgb=sp.check_output(['./draw','1024',str(t),'1','30'])
 grid.paste(Image.frombytes("RGB",(1024,576),rgb,'raw','BGRX').resize((256,144),Image.Resampling.LANCZOS),(i%4*256,i//4*144))
grid.save('proof.jpg',quality=93)
