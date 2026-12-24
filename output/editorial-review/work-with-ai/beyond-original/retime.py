from film import *
from textwrap import fill
def stamp(t):
 n=round(t*1000);return f'00:{n//60000:02}:{n//1000%60:02}.{n%1000:03}'
def revise():
 # Apply the approved editorial decisions directly on the v1 voice master.
 a,r=sf.read(A/'voice.wav')
 assert r==48000 and len(a)==6815*1600
 out=[]
 for start,end in spans:
  y=a[start*1600:end*1600].copy()
  if end==3367:
   k=round(112.159*r)-start*1600
   y[k-864:k]*=np.linspace(1,0,864);y[k:]=0
  if start:y[:400]*=np.linspace(0,1,400)
  y[-400:]*=np.linspace(1,0,400)
  out.append(y)
 audio=np.concatenate(out)
 assert len(audio)==len(path15())*1600
 sf.write(wav,np.repeat(audio[:,None],2,axis=1),r,subtype='PCM_24')
 # Restore full cue boundaries at speaker changes. No changes to the approved words.
 inp=(W/'detail'/side.name).read_text()
 blocks=[]
 for x in inp.strip().split('\n\n')[1:]:
  t,body=x.split('\n',1);l,h=map(clock,t.split(' --> '));body=' '.join(body.split())
  if l>=196.25:l-=1/3;h-=1/3
  blocks.append((l,h,body))
 def split(start,word,at):
  n=next(i for i,z in enumerate(blocks) if abs(z[0]-start)<.01)
  l,h,body=blocks[n];p=body.index(word)
  blocks[n:n+1]=[(l,at,body[:p].strip()),(at,h,body[p:])]
 split(8.78,'Think back',10.26)
 split(46.786,'AI answers',48.88)
 split(146.774,'Iterate with AI.',150.49)
 split(166.254,'You say',168.18)
 cues=['WEBVTT']
 for l,h,body in blocks:
  body=fill(body,42,break_on_hyphens=False)
  assert body.count('\n')<=1 and h-l>=.99,(l,h,body)
  cues.append(stamp(l)+' --> '+stamp(h)+'\n'+body)
 side.write_text('\n\n'.join(cues)+'\n')
if __name__=='__main__':revise()
