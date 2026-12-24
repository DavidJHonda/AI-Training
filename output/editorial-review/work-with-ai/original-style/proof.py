from PIL import Image
import subprocess as sp
times=[9.2,11.4,14.9,17.8,19.86,21.7,25.8,31.4,35.1,37.06,38.8,42.5,47.2,56.4,60.2,62.9,64.7,67.6,73.6,79.25,86.7,92.8,95.9,100,103.7,107,110.9,113.5,122,129,139.4,143.4]
out=Image.new("RGB",(4*304,171*8))
for i,t in enumerate(times):
 raw=sp.check_output(['./draw','608',str(t),'1','30'])
 out.paste(Image.frombytes('RGB',(608,342),raw,'raw','BGRX').resize((304,171),Image.Resampling.LANCZOS),(304*(i%4),171*(i//4)))
out.save('proof.jpg',quality=94)
