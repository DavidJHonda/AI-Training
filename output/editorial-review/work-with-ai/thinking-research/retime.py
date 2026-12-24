from film import *
def ts(n):
 m,s=divmod(round(n*1000),60000)
 return f'00:{m:02d}:{s//1000:02d}.{s%1000:03d}'
def revise():
 a,sr=sf.read(A/'audition/two-cuts.wav')
 assert sr==48000 and a.ndim==1 and 0<=4160*1600-len(a)<1600
 sf.write(wav,np.repeat(np.pad(a,(0,4160*1600-len(a)))[:,None],2,axis=1),sr,subtype='PCM_24')
 cues=['WEBVTT']
 for block in (A/'Thinking-and-Research.en.vtt').read_text().strip().split('\n\n')[1:]:
  times,text=block.split('\n',1)
  x,y=map(clock,times.split(' --> '))
  if x in (29.62,75.67):continue
  offset=4.13 if x>=78.1 else 1.99 if x>=31.41 else 0
  cues.append(ts(x-offset)+' --> '+ts(y-offset)+'\n'+text)
 assert len(cues)==47
 side.write_text('\n\n'.join(cues)+'\n')
if __name__=='__main__':revise()
