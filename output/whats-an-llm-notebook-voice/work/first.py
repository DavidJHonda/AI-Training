from cut import *
large=[(1,20.35,21.201,0,.96),.058,('a',52.413,54.0,2,.92),.015,('t',95.749,96.923,-.8,.94)]
language=[(3,31.603,33.524,-.42,1.057),.127,(3,33.891,37.55,-.42,1.085)]
model=[(1,29.35,30.037,0,.97),.14,('b',212.669,214.03,2,.96),.055,('t',94.686,95.268,-.7), (2,82.305,83.079,.2),.01,('t',96.91,97.449,0),('b',310.658,311.66,3,.96)]
def render():
 track,rate=sf.read(base/'work/cues-only.wav',dtype='float32')
 assert rate==S
 out=gap(15.92)
 for start,seq in [(20.505,large),(25.262,language),(30.72,model)]:
  pos=round((start-20.38)*S)
  for item in seq:
   if isinstance(item,tuple):
    x=clip(*item);print(round(pos/S+20.38,3),item,round(db(x),2),round(np.max(np.abs(x)),2))
   else:x=gap(item)
   assert np.all(out[pos:pos+len(x)]==0)
   out[pos:pos+len(x)]=x
   pos+=len(x)
  print('end',round(20.38+pos/S,3))
 track[round(S*20.38):round(S*36.3)]=out[:,None]
 sf.write('work/test.wav',track[14*S:41*S],S,subtype='PCM_24')
 return track,out
if __name__=='__main__':render()
