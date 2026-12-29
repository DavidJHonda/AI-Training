"""Hold the overview and the completed sampling/temperature example before each next scene."""
import av, subprocess as sp
import numpy as np
import soundfile as sf
import rebuild as r
pauses=[524,1028] # Original 30 fps review clock
frames=5374+30*len(pauses)
def prepare(w):
 path=w/'frames.bin'
 clock=np.fromfile(path,dtype=np.int32)
 assert len(clock)==5374
 for p in reversed(pauses):
  assert clock[p]==p
  clock=np.insert(clock,p,[clock[p]]*30)
 clock.tofile(path)
 return frames

def shifted(t):
 return round(t+sum(p/30<=t for p in pauses),3)

def captions(src):
 def stamp(t):
  s,ms=divmod(round(shifted(t)*1000),1000)
  return f'00:{s//60:02}:{s%60:02}.{ms:03}'
 cues=list(r.rows(src.with_suffix('.en.vtt').read_text()))
 assert all(not a<=p/30<=b for a,b,_ in cues for p in pauses)
 return 'WEBVTT\n\n'+'\n\n'.join(f'{stamp(a)} --> {stamp(b)}\n{s}' for a,b,s in cues)+'\n'

def revised_voice(src):
 pcm=np.frombuffer(sp.check_output([r.F,'-v','error','-i',str(src),'-map','0:a','-ar','48000','-ac','2','-f','f32le','-']),'<f').reshape(-1,2)[:5473*1600].copy()
 fade=np.linspace(1,0,240)[:,None]
 for p in reversed(pauses):
  pos=p*1600
  assert np.max(abs(pcm[pos-240:pos+240]))<.012
  pcm[pos-240:pos]*=fade
  pcm[pos:pos+240]*=1-fade
  pcm=np.concatenate([pcm[:pos],np.zeros((48000,2),np.float32),pcm[pos:]])
 return pcm

def tracks(src,w):
 media=w/src.name
 vtt=media.with_suffix('.en.vtt')
 vtt.write_text(captions(src))
 revised=w/'revised.wav'
 sf.write(revised,revised_voice(src),48000,subtype='PCM_24')
 sp.run([r.F,'-v','error','-y','-i',str(revised),'-i',str(vtt),'-map','0:a','-map','1:s','-c:a','aac','-b:a','192k','-c:s','mov_text','-metadata:s:s:0','language=eng','-disposition:s:0','0',str(media)],check=True)
 return media
def check(src,output,verify):
 movie=output/src.name
 master=output/'why-answers-vary-master-1080p.mp4'
 cap=movie.with_suffix('.en.vtt')
 assert cap.read_text()==captions(src)
 cues=list(r.rows(cap.read_text()))
 assert len(cues)==42
 for (a,b,s),(c,d,z) in zip(r.rows(src.with_suffix('.en.vtt').read_text()),cues):
  assert a<b and s==z
  assert (round(c,3),round(d,3))==(shifted(a),shifted(b))
 n=frames+99
 ref=revised_voice(src)[:,0]
 for file,width in [(movie,1280),(master,1920)]:
  with av.open(str(file)) as f:
   v=f.streams.video[0]
   assert v.frames==n and v.average_rate==30 and v.width==width and v.height==width*9//16
   assert f.streams.subtitles[0].metadata['language']=='eng'
   a=f.streams.audio[0]
   assert abs(float(a.duration*a.time_base)-n/30)<.01
  audio=np.frombuffer(sp.check_output([r.F,'-v','error','-i',str(file),'-map','0:a','-af','pan=mono|c0=c0','-f','f32le','-']),'<f')
  for j,p in enumerate(pauses):
   pause=p+30*j
   assert np.max(abs(audio[pause*1600+1500:(pause+30)*1600-1500]))<.0001
  corr=float(np.corrcoef(audio[:len(ref)],ref)[0,1])
  assert corr>.995 and max(abs(audio[frames*1600:]))<.0001 and max(abs(audio))<1,corr
  raw=sp.check_output([r.F,'-loglevel','error','-i',str(file),'-map','0:s','-f','srt','-']).decode()
  raw='WEBVTT\n\n'+'\n\n'.join(c.split('\n',1)[1].replace(',', '.',2) for c in raw.strip().split('\n\n'))
  def norm(rows):return [(round(a*1000),round(b*1000),' '.join(s.split())) for a,b,s in rows]
  assert norm(r.rows(raw))==norm(cues)
  verify.verify_footer(file,n,verify.U/'why-answers-vary-footer.png')
  for t in [.5,2.9]:
   a,b=[np.asarray(r.grab(p,d-t).resize((320,180)),float) for p,d in [(src,5473/30),(file,n/30)]]
   assert np.abs(a-b).mean()<3
 assert verify.packets(movie,'audio')==verify.packets(master,'audio')
 print('Approved audio',corr,'and',len(cues),'cues match both exports')
 return dict(id=26,frames=n,seconds=n/30,cues=len(cues),prior=r.sha(src),sha256=r.sha(movie),
             master=r.sha(master),captions=r.sha(cap),priorCaptions=r.sha(src.with_suffix('.en.vtt')),
             audioAndCaptionsMatchPrior=False,pauseFrames=pauses,verifiedPauseAndCaptions=True)
