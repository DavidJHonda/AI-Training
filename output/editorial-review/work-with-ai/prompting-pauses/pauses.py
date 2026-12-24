from film import *
import re
prior=W/'prompting-original'
# Original speech edges, short room-tone insert positions and sample counts.
pauses=[(60.23725,61.124958,60.76,5390),(88.269021,88.711271,88.57,26772),(119.911854,120.713771,120.48,9508)]
def shift(t):return t+sum(n for l,h,p,n in pauses if t>=p)/48000
def voice():
 a,r=sf.read(prior/'narration.wav')
 assert r==48000
 for l,h,p,n in reversed(pauses):
  k=round(p*r);f=960
  # Soft equal-power blends from the quiet tail of the same recorded pause.
  start=round((h-.056)*r)
  ambient=a[round((h-.15)*r):start]
  if p==88.57:ambient=a[round(60.46*r):round(61.06*r)]
  elif p==120.48:ambient=a[round(120.24*r):round(120.60*r)]
  else:ambient=a[round(60.54*r):round(60.91*r)]
  b=ambient[:n+2*f].copy()
  ramp=np.linspace(0,np.pi/2,f)[:,None]
  b[:f]=a[k-f:k]*np.cos(ramp)+b[:f]*np.sin(ramp)
  b[-f:]=a[k:k+f]*np.sin(ramp)+b[-f:]*np.cos(ramp)
  a=np.concatenate([a[:k-f],b,a[k+f:]])
 assert 0<=len(a)-5392*1600<400
 sf.write(wav,a[:5392*1600],r,subtype='PCM_24')
def stamp(t):
 t=round(t*1000);return f'00:{t//60000:02}:{t//1000%60:02}.{t%1000:03}'
def captions():
 blocks=(prior/side.name).read_text().strip().split('\n\n');out=[blocks[0]]
 for block in blocks[1:]:
  ts,words=block.split('\n',1)
  a,b=map(clock,ts.split(' --> '))
  for l,h,p,n in pauses:
   if abs(a-h)<.42:a=h
   if abs(b-l)<.28:b=h-.048
  out.append(f'{stamp(shift(a))} --> {stamp(shift(b))}\n{words}')
 side.write_text('\n\n'.join(out)+'\n')
def measure(path):
 for l,h,p,n in pauses:
  at=shift(l)-.45
  log=sp.run([F,'-v','info','-i',str(path),'-af',f'atrim=start={at}:end={at+2},asetpts=PTS-STARTPTS,silencedetect=n=-35dB:d=0.35','-vn','-sn','-f','null','-'],capture_output=True,check=True).stderr.decode()
  a,b,d=[float(x) for x in re.findall(r'silence_(?:start|end|duration): ([.0-9]+)',log)]
  print(f'{at+a:.5f} {at+b:.5f} duration {d:.6f} s')
if __name__=='__main__':
 voice();captions()
 sp.run([F,'-loglevel','error','-y','-i',str(wav),'-c:a','aac','-b:a','224k','test.m4a'],check=True)
 measure('test.m4a')
