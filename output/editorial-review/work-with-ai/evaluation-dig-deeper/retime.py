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
 # Keep the original uninterrupted phrase "to answer those questions".
 ins=cut(56.002,57.254)
 def room(n):
  src=b[round(56.24*r):round(56.47*r)]
  return np.tile(np.concatenate((src,src[::-1])),(5,1))[:n].copy()
 f=960
 ins=blend(room(round(.18*r)),ins,f)
 # "Follow a" comes from one intact phrase in the earlier take.
 donor=R/'Prompts/evaluation-matters-2-legacy-1.mp4'
 raw=sp.check_output([F,'-v','error','-ss','226','-i',str(donor),'-t','1.5','-vn','-f','f32le','-ar','48000','-ac','1','-'])
 follow=np.frombuffer(raw,np.float32)[round(.425*r):round(.873*r)]
 phrase=blend(np.repeat(follow[:,None],2,axis=1)*.93,cut(54.839,56.012),288)
 ins=blend(blend(ins,room(round(.235*r)+2*f),f),phrase,f)
 ins=blend(ins,room(round(3.60*r)+24906-len(ins)+3*f),f)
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
  if x==34.582:cue(34.66,37.80,'To answer those questions, follow a three-step process.')
  if x==122.146:continue
  if x==124.926:x=128.62;body=body[body.index('When an answer'):]
  dt=(3.6+24906/r if x>34.5 else 0)+(31533/r if x>56.34 else 0)-(185/30 if x>122 else 0)
  cue(x+dt,y+dt,body)
 side.write_text('\n\n'.join(cues).replace('questions, follow a three-\nstep process.', 'questions,\nfollow a three-step process.')+'\n')
if __name__=='__main__':revise()
