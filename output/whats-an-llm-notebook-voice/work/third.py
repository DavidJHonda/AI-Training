from cut import *
large=[(1,20.35,21.201,0,.96),.058,('a',52.413,53.898,2,.945),.027,('t',95.743,96.476,-1,.912),('a',155.552,155.95,6.5,.90)]
language=[(3,31.603,33.524,0.05,1.057),.127,(3,33.891,37.55,0.05,1.085)]
model=[(1,29.35,30.039,-.6,.97),.174,('b',212.664,213.445,1.9,.96),('b',266.521,266.937,.25,.975),.02,('b',44.67,44.812,.8),(2,81.69,82.08,.2),(2,82.284,83.072,.4),.012,('a',226.462,227.025,1.25),('b',310.66,311.66,3,.96)]
def render():
 track,rate=sf.read(base/'work/cues-only.wav',dtype='float32')
 assert rate==S
 out=gap(15.92)
 for start,seq in [(20.562,large),(25.262,language),(30.72,model)]:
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
