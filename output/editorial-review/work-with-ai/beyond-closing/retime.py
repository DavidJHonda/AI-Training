from film import *
from textwrap import fill
def stamp(t):
 n=round(t*1000);return f'00:{n//60000:02}:{n//1000%60:02}.{n%1000:03}'
def revise():
 r=48000
 old=W/'beyond-original'
 x=sf.read(old/'narration.wav')[0][:,0]
 a=sf.read(A/'voice.wav')[0]
 b=sf.read('audition.wav')[0][:10*r].copy()
 # Match the nearby teaching voice level with gentle compression of the peaks.
 def section(x,l,h):
  y=x[l*1600:h*1600].copy()
  y[:480]*=np.linspace(0,1,480);y[-480:]*=np.linspace(1,0,480)
  return y
 b[:int(.24*r)]=0;b[int(.24*r):int(.32*r)]*=np.linspace(0,1,int(.08*r))
 b[int(9.38*r):]*=np.linspace(1,0,len(b)-int(9.38*r))
 b=np.tanh(np.interp(np.arange(len(b))/r,[0,3.55,3.9,10],[4.05,4.05,5.25,5.25])*b)
 audio=np.concatenate([section(x,0,933),section(a,933,1029),section(x,933,3246),
  section(x,3360,4509),np.zeros(6*1600),section(a,1277,1348),np.zeros(6*1600),section(x,4568,4720),
  section(x,4981,5871),np.zeros(15*1600),b])
 assert len(audio)==len(path15())*1600
 sf.write(wav,np.repeat(audio[:,None],2,axis=1),r,subtype='PCM_24')
 blocks=[(31.64,33.98,'There are four distinct moves to this process.'),
 (150.17,152.18,'And fourth, iterate with AI.'),
 (188.46,191.66,'Those are four ways to go beyond the first answer.'),
 (192.09,195.35,'The next time you work with AI, ask yourself,'),
 (195.64,197.65,'“What’s my next question?”')]
 for x in (old/side.name).read_text().strip().split('\n\n')[1:]:
  t,body=x.split('\n',1);l,h=map(clock,t.split(' --> '));body=' '.join(body.split())
  if 108.2<=l<112 or 150.48<=l<152.3 or 157.32<=l<166 or l>195.7:continue
  if l==146.774:h=149.94
  d=0 if l<31.1 else 3.2 if l<108.2 else -.6 if l<150.48 else .2 if l<157.32 else -8.5
  blocks.append((l+d,h+d,body))
 cues=['WEBVTT']
 for l,h,body in sorted(blocks):
  body=fill(body,42,break_on_hyphens=False)
  if l==188.46:body="Those are four ways to go\nbeyond the first answer."
  if l==192.09:body="The next time you work with AI,\nask yourself,"
  if l==31.64:body="There are four distinct moves\nto this process."
  assert body.count('\n')<=1 and h-l>=.99,(l,h,body)
  cues.append(stamp(l)+' --> '+stamp(h)+'\n'+body)
 side.write_text('\n\n'.join(cues)+'\n')
if __name__=='__main__':revise()
