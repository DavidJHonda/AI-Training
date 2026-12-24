from film import *
src=R/'Prompts/narration-beyond.mp4'
old=W/'beyond-closing'
def extract():
 return np.frombuffer(sp.check_output([F,'-v','error','-ss','230','-i',str(src),'-vn','-ac','1','-ar','48000','-f','f32le','-']),np.float32)
if __name__=='__main__':
 for a,t in [(extract(),230),(sf.read(old/'narration.wav',start=48000*180)[0][:,0],180)]:
  db=20*np.log10(1e-8+np.mean(a[:len(a)//480*480].reshape(-1,480)**2,axis=1)**.5)
  hi=db>-44
  cuts=np.where(np.diff(np.r_[False,hi,False]))[0].reshape(-1,2);groups=[]
  for l,h in cuts:
   if groups and l-groups[-1][1]<10:groups[-1][1]=h
   else:groups.append([l,h])
  for l,h in groups:
   y=a[l*480:h*480]
   print(t+l/100,t+h/100,'RMS %.2f peak %.2f'%(10*np.log10(np.mean(y*y)),20*np.log10(np.abs(y).max())))
