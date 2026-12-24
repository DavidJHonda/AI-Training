from locate import *
from qa import audiohash,check
from itertools import takewhile
rate=48000
def samp(t):return round(t*rate)
def packets(f,kind):
 with av.open(str(f)) as v:
  for p in v.demux(getattr(v.streams,kind)[0]):
   if p.size:yield (p.pts*p.time_base,p.duration*p.time_base,hashlib.sha256(bytes(p)).digest())
def splice():
 assert hashlib.sha256((old/movie.name).read_bytes()).hexdigest()==json.loads((old/'manifest.json').read_text())[0]['sha256']
 y,sr=sf.read(old/wav.name);assert sr==rate and len(y)==5931*1600
 y[samp(187.60):]=0
 x=extract()[samp(6.46):samp(14.56)].copy()
 # Keep the natural pauses within this continuous read. Fades touch only the handles.
 x[:1440]*=np.linspace(0,1,1440);x[-2400:]*=np.linspace(1,0,2400)
 start=samp(188.17)
 y[start:start+len(x)]=x[:,None]
 sf.write(wav,y,sr,subtype='PCM_24')
 cues=(old/side.name).read_text().strip().split('\n\n')
 for j,(l,h) in enumerate([('08.460','11.220'),('11.880','14.300'),('14.570','16.260')],-3):
  cues[j]='00:03:'+l+' --> 00:03:'+h+'\n'+cues[j].split('\n',1)[1]
 side.write_text('\n\n'.join(cues)+'\n')
 assert sf.read(wav,frames=samp(187.6))[0].tobytes()==sf.read(old/wav.name,frames=samp(187.6))[0].tobytes()
 for file in [movie,root/(movie.stem+'-master-1080p.mp4')]:
  original=old/file.name
  sp.run([F,'-v','error','-y','-i',str(original),'-i',str(wav),'-i',str(side),'-map','0:v:0','-map','1:a:0','-map','2:s:0','-c:v','copy','-af','asetpts=PTS-STARTPTS,atrim=end=197.7,apad,atrim=end=201','-c:a','aac','-b:a','224k','-c:s','mov_text','-metadata:s:a:0','language=eng','-metadata:s:s:0','language=eng','-disposition:s:0','0','-movflags','+faststart',str(file)],check=True)
  assert list(packets(original,'video'))==list(packets(file,'video'))
  ref=list(takewhile(lambda a:a[0]<187.5,packets(original,'audio')))
  new=list(takewhile(lambda a:a[0]<187.5,packets(file,'audio')))
  assert ref==new
  print(file.name,'all video packets identical, earlier AAC identical through',float(ref[-1][0]),flush=True)
 assert audiohash(movie)==audiohash(file)
 row=check(15)
 row['donor']={'file':str(src.relative_to(R)),'sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'start':236.46,'end':244.56,'inserted_at':188.17}
 (root/'manifest.json').write_text(json.dumps([row],indent=1))
if __name__=='__main__':splice()
