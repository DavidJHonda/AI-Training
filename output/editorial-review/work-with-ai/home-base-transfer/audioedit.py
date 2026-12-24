from film import *
# Frame boundaries on the 3:03 review clock, with a sample-level sibilant cut.
cuts=[(1826,2040),(2712,2733),(4503,4701),(5144,5234)]
def retime(t):
 return t-sum((b-a)/30 for a,b in cuts if t>=b/30)
def stamp(t):
 n=round(t*1000)
 return f'00:{n//60000:02}:{n//1000%60:02}.{n%1000:03}'
def audio():
 y,sr=sf.read(W/'home-base/narration.wav',dtype='float32')
 assert sr==48000 and len(y)==5383*1600
 start=0;out=[]
 for i,(a,b) in enumerate(cuts):
  shift=288 if i==1 else 0
  a=a*1600+shift;b=b*1600+shift
  n=384 if i==1 else 640
  y[a-n:a]*=np.linspace(1,0,n)[:,None]
  y[b:b+n]*=np.linspace(0,1,n)[:,None]
  out.append(y[start:a]);start=b
 out.append(y[start:])
 sf.write(wav,np.concatenate(out),sr,subtype='PCM_24')
if __name__=='__main__':
 audio()
 for j,row in enumerate((W/'home-base'/side.name).read_text().strip().split('\n\n')[1:]):
  tm,s=row.split('\n',1);print(j,tm[3:12],s.replace('\n',' ')[:39])
def captions():
 parts=['WEBVTT']
 for j,row in enumerate((W/'home-base'/side.name).read_text().strip().split('\n\n')[1:]):
  if j in (16,17,39,40):continue
  tm,txt=row.split('\n',1)
  a,b=map(clock,tm.split(' --> '))
  if j==23:txt='Claude acts as the thinking partner.\nIt functions as'
  if j==45:txt='that does not guarantee they are right.';b=171.17
  if j==46:a=174.74
  parts.append(stamp(retime(a))+' --> '+stamp(retime(b))+'\n'+txt)
 side.write_text('\n\n'.join(parts)+'\n')
