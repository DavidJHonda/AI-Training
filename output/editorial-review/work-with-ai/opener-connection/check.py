from build_opener import *
import hashlib
def test():
 with av.open(str(outfile)) as c:
  v=c.streams.video[0];a=c.streams.audio[0];sub=c.streams.subtitles[0]
  assert v.frames==len(timeline())+99 and v.average_rate==30 and (v.width,v.height)==(1280,720)
  assert abs(v.frames/30-a.duration*a.time_base)<.04
  assert sub.codec_context.name=='mov_text' and sub.metadata.get('language')=='eng'
  inside=sp.check_output([F,'-v','error','-i',str(outfile),'-map','0:s','-f','webvtt','-']).decode()
  def words(txt):return ' '.join(line.strip() for line in txt.splitlines() if line.strip() and '-->' not in line and not line.startswith('WEBVTT'))
  assert words(vtt.read_text())==words(inside)
  assert vtt.read_text().count('-->')==inside.count('-->')==file(8).with_suffix('.en.vtt').read_text().count('-->')+1
  end=0
  for line in vtt.read_text().strip().split('\n\n')[1:]:
   begin,stop=map(clock,line.splitlines()[0].split(' --> '))
   assert end<=begin<stop<=(v.frames-99)/30
   end=stop
  times=[48.9,49.5,51.25,51.95,53.5,54.7,56.47,57.8,60.56,62.67,74.4,80.9]
  grid=Image.new('RGB',(1200,900))
  frames=[round(t*30) for t in times]
  v.thread_count=3
  for j,fr in enumerate(c.decode(v)):
   assert abs(fr.time-j/30)<.0001
   if j in frames:
    r=frames.index(j)
    grid.paste(fr.to_image().resize((400,225),Image.Resampling.LANCZOS),(r%3*400,r//3*225))
  assert j+1==v.frames
  grid.save('frames.jpg',quality=92)
  audio=np.frombuffer(sp.check_output([F,'-v','error','-i',str(outfile),'-vn','-f','f32le','-ar','48000','-ac','1','-']),np.float32)
  assert np.max(abs(audio[-144000:]))<.002
  y=sf.read(X/'cut.wav',dtype='float32')[0].mean(axis=1)
  assert np.corrcoef(audio[:len(y)],y)[0,1]>.99
  row=dict(id=8,name=outfile.name,frames=v.frames,seconds=round(v.frames/30,3),captions=inside.count('-->'),sha256=hashlib.sha256(outfile.read_bytes()).hexdigest(),source=['opener-goal/cut.wav','Prompts/work-with-ai-opener-5.mp4','Prompts/work-with-ai-opener-v17.mp4'],added=added/30)
  print(row)
  (X/'manifest.json').write_text(json.dumps([row],indent=2))
if __name__=='__main__':test()
