from film import *
times=[2,6,10,16,19.4,21.9,25.4,29,31.89,33.88,38,47,52,56,61,67,73.5,78,82,85,88.6,95,102,110,114.2,118,122,129,136,141,152,158,165.8,169.8,173,176,178.3,181,184,186.1,188.5,191,194.7,202]
grid=Image.new('RGB',(4*256,11*144))
for i,t in enumerate(times):
 rgb=sp.check_output(['./draw','1024',str(t),'1','30'])
 grid.paste(Image.frombytes("RGB",(1024,576),rgb,'raw','BGRX').resize((256,144),Image.Resampling.LANCZOS),(i%4*256,i//4*144))
grid.save('proof.jpg',quality=94)
