from film import *
import re
with av.open(str(movie)) as v:
 assert v.streams.video[0].frames==6226
for f in [movie,root/'evaluation-matters-master-1080p.mp4']:
 msg=sp.run([F,'-i',str(f),'-af','silencedetect=n=-35dB:d=0.2','-f','null','-'],capture_output=True,text=True,check=True).stderr
 for t in [25.915,38.741,61.301]:
  values=[(float(a),float(b)) for a,b in re.findall(r'silence_end: ([.\d]+) \| silence_duration: ([.\d]+)',msg) if abs(float(a)-t)<.002]
  print(f.name,values);assert len(values)==1 and abs(values[0][1]-1)<.001
def plain(p):
 return ' '.join(x for x in p.read_text().splitlines() if x and '-->' not in x)
orig=plain(W/'evaluation-original'/side.name)
expect=orig.replace('Step 1 is doing','To answer those questions, follow a three-step process. Step 1 is doing').replace('Match your verification effort to the level of risk. Give the answer the attention it deserves. ','')
assert expect==plain(side)
print('Caption change verified')
