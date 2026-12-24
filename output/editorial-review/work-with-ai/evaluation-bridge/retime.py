from film import *
from textwrap import fill
r=48000
def tm(t):
 n=round(1000*t);return f'00:{n//60000:02}:{n//1000%60:02}.{n%1000:03}'
def blend(x,y,n):
 w=np.linspace(0,1,n)[:,None]
 return np.concatenate((x[:-n],x[-n:]*(1-w)+y[:n]*w,y[n:]))
def revise():
 p=W/'evaluation-original'
 b,sr=sf.read(p/'narration.wav',always_2d=True)
 a,ar=sf.read(A/'voice.wav')
 assert ar==sr==r
 def cut(x,y):return np.repeat(a[round(x*r):round(y*r),None],2,axis=1)
 # Use / a / three-step process to answer those questions.
 ins=blend(blend(cut(202.27,202.537),cut(53.827,53.863),120),cut(54.850,57.248),110)
 def room(n):
  src=b[round(56.24*r):round(56.47*r)]
  return np.tile(np.concatenate((src,src[::-1])),(5,1))[:n].copy()
 f=960
 ins=blend(ins,room(round(3.30*r)-len(ins)+3*f),f)
 j=round(34.52*r)
 k=round(56.34*r)
 l=round(121.87*r)
 rest=blend(b[k:l],b[l+185*1600-f:],f)
 rest=blend(room(31533+2*f),rest,f)
 out=blend(blend(b[:j],ins,f),blend(b[j:k],rest,f),f)
 out=np.vstack((out,np.zeros((len(path14())*1600-len(out),2))))
 sf.write(wav,out,r,subtype='PCM_24')
 cues=['WEBVTT']
 def cue(x,y,body):cues.append(f'{tm(x)} --> {tm(y)}\n{fill(body,42)}')
 for block in (p/side.name).read_text().strip().split('\n\n')[1:]:
  t,body=block.split('\n',1);x,y=map(clock,t.split(' --> '));body=' '.join(body.split())
  if x==34.582:cue(34.52,37.28,'Use a three-step process to answer those questions.')
  if x==122.146:continue
  if x==124.926:x=128.62;body=body[body.index('When an answer'):]
  dt=(3.3 if x>34.5 else 0)+(31533/r if x>56.34 else 0)-(185/30 if x>122 else 0)
  cue(x+dt,y+dt,body)
 side.write_text(('\n\n'.join(cues)+'\n').replace('process to answer those\nquestions.', 'process\nto answer those questions.'))
if __name__=='__main__':revise()
