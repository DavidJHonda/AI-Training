from film import *
from textwrap import fill
delta=16687/48000
def tm(t):
 n=round(1000*t);return f'00:{n//60000:02}:{n//1000%60:02}.{n%1000:03}'
def revise():
 a,r=sf.read(W/'detail/voice14.wav')
 assert r==48000
 # Retain the tails on both sides. Crossfade the quiet recording into the gap.
 i=751*1600;j=i+r;n=r-16687;f=1056
 src=a[round(24.975*r):round(25.017*r)].copy()
 room=np.tile(np.concatenate([src,src[::-1]]),(10,1))[:n+2*f].copy()
 w=np.linspace(0,1,f)[:,None]
 room[:f]=a[i-f:i]*(1-w)+room[:f]*w
 room[-f:]=a[j:j+f]*w+room[-f:]*(1-w)
 a=np.concatenate([a[:i-f],room,a[j+f:],np.zeros((687,2))])
 assert len(a)==len(path14())*1600
 sf.write(wav,a,r,subtype='PCM_24')
 original=(W/'detail'/side.name).read_text()
 cues=[]
 for block in original.strip().split('\n\n')[1:]:
  t,body=block.split('\n',1);x,y=map(clock,t.split(' --> '))
  cues.append([x,y,' '.join(body.split())])
 def edit(x,z,parts):
  i=next(k for k,c in enumerate(cues) if abs(c[0]-x)<.0001)
  old=cues[i:i+z]
  assert ' '.join(c[2] for c in old)==' '.join(c[1] for c in parts)
  cues[i:i+z]=[[a,parts[j+1][0] if j+1<len(parts) else old[-1][1],s] for j,(a,s) in enumerate(parts)]
 edit(31.507,1,[(31.507,'Is it right?'),(32.51,'And is it good enough for what I need?')])
 edit(45.527,2,[(45.527,'this is where you dig deeper to verify the facts and the logic.'),(49.36,'And step 3 is making your move,'),(51.12,'where you decide exactly how to handle the generated material.')])
 edit(62.334,1,[(62.334,'you take responsibility for what it says.'),(64.78,'Step two is to understand.')])
 edit(172.354,2,[(172.354,'After your evaluation, you must decide'),(174.60,'exactly what to do with the generated answer.'),(177.05,'You can use it.')])
 edit(186.874,1,[(186.874,'Then check the revised answer before you use it.'),(189.51,'Or walk away.')])
 edit(194.554,1,[(194.554,'or consult someone who knows the subject.'),(196.91,'The tool answers. You evaluate.')])
 out=['WEBVTT']
 for x,y,body in cues:
  if x==22.36:y=24.98
  if x>25:x-=delta;y-=delta
  out.append(f'{tm(x)} --> {tm(y)}\n{fill(body,42)}')
 side.write_text('\n\n'.join(out)+'\n')
if __name__=='__main__':revise()
