from film import *
# Compare the numeral in every frame under each full title, excluding the wipes.
groups=[(58.05,101.42,418,155),(102.02,108.2,327,214),(170.40,194.36,360,155)]
with av.open(str(movie)) as inp:
 v=inp.streams.video[0];v.thread_count=4
 refs={};last={};cnt={}
 for frame in inp.decode(v):
  for i,(a,b,x,y) in enumerate(groups):
   if a<=frame.time<=b:
    f=frame.to_ndarray(format='rgb24')
    if i not in refs:
     if i!=1:
      q=f[y,120:640].astype(int)
      colors=[(255,203,66),(131,226,194),(190,176,255)]
      idx=np.flatnonzero(np.max(abs(q-np.array(colors[i])),axis=1)<32)
      x=120+round((idx[0]+idx[-1])/2)
      groups[i]=(a,b,x,y)
     refs[i]=f[y-35:y+35,x-35:x+35].astype(float)
     cnt[i]=0;last[i]=0
    err=np.mean(abs(refs[i]-f[y-35:y+35,x-35:x+35]))
    last[i]=max(err,last[i]);cnt[i]+=1
 print(groups,cnt,last)
 assert len(cnt)==3 and max(last.values())<9
