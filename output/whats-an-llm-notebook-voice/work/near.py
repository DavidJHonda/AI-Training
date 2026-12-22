from cut import *
large=[(1,20.35,21.201,0,.96),.055,('a',52.413,53.9,2,.939),.02,('t',95.744,96.476,-1.75,.961),(2,39.476,39.955,6,.957)]
language=[(3,31.603,33.524,0.05,1.057),.127,(3,33.891,37.55,0.05,1.085)]
model=[(1,29.35,30.042,-.65,.97),.192,('b',212.662,213.445,1.9,.96),('h',24.68,25.134,1.25,.92),.015,('w',82.933,84.208,-1.65,.968),.013,('a',226.469,227.024,1.3),('b',310.656,311.66,3.45,.932)]
def render():
 track,rate=sf.read(base/'work/cues-only.wav',dtype='float32')
 assert rate==S
 out=gap(15.92)
 for start,seq in [(20.562,large),(25.262,language),(30.72,model)]:
  pos=round((start-20.38)*S)
  for item in seq:
   if isinstance(item,tuple):
    x=clip(*item)
    if item[1]==52.413:
     x*=10**(np.interp(np.arange(len(x))/S,[0,0.73,1.2,1.63],[0,0,2,3.9])/20)
    print(round(pos/S+20.38,3),item,round(db(x),2),round(np.max(np.abs(x)),2))
   else:x=gap(item)
   assert np.all(out[pos:pos+len(x)]==0)
   out[pos:pos+len(x)]=x
   pos+=len(x)
  print('end',round(20.38+pos/S,3))
 track[round(S*20.38):round(S*36.3)]=out[:,None]
 sf.write('work/test.wav',track[14*S:41*S],S,subtype='PCM_24')
 return track,out
if __name__=='__main__':render()
