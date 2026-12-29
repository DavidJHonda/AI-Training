"""How AI Learns. Assemble review media on the approved narration clock."""
from pathlib import Path
import json,subprocess as sp,shutil
import av
import numpy as np
import soundfile as sf
import rebuild as r
here=Path(__file__).resolve().parent
voice=r.R/'output/how-ai-learns-animated/narration/How-AI-Learns.wav'
# Cut and insert in source frames, at quiet boundaries of the approved PCM.
fps=30
first=2135  # 1:11.167, before the color wipe
start,stop=2238,2424  # "Across all three phases ... and adjust."
second=4722  # 2:37.400, after preference tuning
frames=5361+2*fps-(stop-start)
def shifted(t):
 assert not start<=t*fps<stop
 return round(t+(t*fps>=first)+(t*fps>=second)-(stop-start)/fps*(t*fps>=stop),3)

def revised_voice():
 raw,rate=sf.read(voice,dtype='float32')
 assert rate==48000 and len(raw)==8544960
 f,a,b,g=[i*1600 for i in (first,start,stop,second)]
 silence=np.zeros(rate,dtype=raw.dtype)
 # The four source edges are in room tone. Fade only the last 8 ms.
 fade=np.linspace(0,1,384)
 for edge in (f,a,b,g):
  raw[edge-384:edge]*=fade[::-1]
  raw[edge:edge+384]*=fade
 return np.concatenate([raw[:f],silence,raw[f:a],raw[b:g],silence,raw[g:]])

def prepare(w):
 # Give the second pause to the warning so students can read it first.
 clock=np.arange(5361,dtype=np.int32)
 plan=np.concatenate([clock[:first],np.full(fps,first,dtype=np.int32),
                      clock[first:start],clock[stop:],np.arange(5361,5361+fps,dtype=np.int32)])
 assert len(plan)==frames
 plan.tofile(w/'frames.bin')
 shutil.copyfile(here/'learn_stage.h',w/'stage.h')
 return frames

# Whole phrases from the approved mix. Times below use the original 3:02 review clock.
subtitles="""0.00 3.24 Modern AI can explain complex chemistry,
3.28 6.21 write functional code, and help you|improve an essay.
6.58 8.55 How did it learn to do those things?
8.85 11.09 Think about learning to shoot|a basketball.
11.10 14.71 When your first shot hits the front|of the rim, you observe what happened.
14.72 16.48 You give the next shot more power.
16.65 20.10 You try, check the result,|and adjust your mechanics.
20.48 23.20 An AI system learns through|a very similar loop.
23.61 25.70 Guess, check, and adjust.
26.10 29.08 Given the phrase|“peanut butter and blank,”
29.09 30.52 the model makes a guess.
30.53 32.81 In this instance, it guesses “cloud.”
33.16 34.55 Next is the check.
34.58 36.97 The actual training example says “jelly.”
37.02 39.86 So the system compares its guess|with that correct word.
40.18 42.10 Finally, the adjust phase.
42.13 44.36 The system tweaks its internal numbers
44.37 47.39 to make “jelly” more likely|in this specific situation.
47.55 50.05 Then the loop runs again|on the next example.
50.40 54.41 Those adjustments change the model’s|internal numbers, called weights.
54.79 58.93 For that loop to work, AI needs a model|with internal numbers it can adjust
59.01 60.92 and examples it can learn from.
61.26 65.14 Engineers design the model and give|its internal numbers starting values.
65.44 69.10 Teams collect books, websites,|conversations, code,
69.12 71.28 images, audio, and video.
71.52 74.43 Training builds different abilities|in three main phases.
74.78 78.31 Across all three phases,|training follows a basic loop.
78.52 80.84 Guess, check, and adjust.
81.23 84.01 Phase one is pretraining.|Learn patterns.
84.13 87.40 Phase two is instruction tuning.|Learn to follow instructions.
87.55 90.99 Phase three is preference tuning.|Improve responses through feedback.
91.86 95.05 Now, let’s look at the first phase|of training called pretraining.
95.60 98.05 That peanut butter prediction|is a micro-example
98.06 100.42 of what happens during|this initial stage.
100.84 103.16 In pretraining, the model learns|from more text
103.17 105.64 than you could read|in a thousand lifetimes.
105.95 108.57 Across vast amounts of text and code,
108.58 111.66 it learns broad patterns|in language and information.
111.70 113.54 The model can produce fluent text,
113.55 116.53 but it doesn’t reliably follow|your instructions yet.
116.94 119.66 This brings us to phase two,|instruction tuning.
119.86 123.64 Now people provide questions paired|with helpful example answers.
123.73 127.12 The model practices answering those|questions, adjusting its weights
127.13 130.34 so its answers become more|like those human examples.
130.83 133.17 The model can follow a request,
133.18 136.46 but its answer may still be unclear,|incomplete, or unhelpful.
136.85 140.00 Next, the model learns from feedback|about which answers
140.01 142.90 people find more helpful.|That’s preference tuning.
143.25 146.38 In phase three, the model produces|several answers to a question.
146.49 149.72 People compare those answers|and select the best one
149.74 152.27 based on clear, useful,|and accurate information.
152.30 154.36 Training adjusts the model’s weights
154.37 157.21 to make answers like the selected one|more likely.
157.62 159.69 Feedback helps improve the answers,
159.70 162.45 but AI can still give a wrong answer|that sounds right.
162.75 165.46 When training ends,|the model is ready to use.
165.74 169.04 During a normal chat, it can work|with new information you give it,
169.05 171.64 but your conversation does not|change those weights.
172.02 174.38 AI learns from examples and feedback.
174.46 178.02 Guess. Check. Adjust. Repeat."""
def captions():
 def stamp(t):
  m,s=divmod(round(float(t)*1000),60000)
  return f'00:{m:02}:{s//1000:02}.{s%1000:03}'
 text='WEBVTT\n'
 for line in subtitles.splitlines():
  a,b,words=line.split(' ',2)
  if start<=float(a)*fps<stop:continue
  a=shifted(float(a))
  b=min(float(b),first/fps) if a<first/fps else shifted(float(b))
  text+='\n'+stamp(a)+' --> '+stamp(b)+'\n'+words.replace('|','\n')+'\n'
 return text

def tracks(w):
 media=w/'how-ai-learns.mp4'
 vtt=media.with_suffix('.en.vtt')
 vtt.write_text(captions())
 revised=w/'revised.wav'
 sf.write(revised,revised_voice(),48000,subtype='PCM_24')
 # Identical narration samples on both channels, then silence for the URL.
 sp.run([r.F,'-v','error','-y','-i',str(revised),'-i',str(vtt),'-map','0:a','-map','1:s','-af',f'pan=stereo|c0=c0|c1=c0,apad=whole_len={(frames+99)*1600}','-c:a','aac','-b:a','192k','-c:s','mov_text','-metadata:s:s:0','language=eng','-disposition:s:0','0',str(media)],check=True)
 return media

def check(src,output,verify):
 movie=output/src.name
 master=output/'how-ai-learns-master-1080p.mp4'
 cap=movie.with_suffix('.en.vtt')
 assert cap.read_text()==captions()
 cues=list(r.rows(cap.read_text()))
 text=' '.join(t.split('** ')[1] for t in voice.with_name('Transcript.md').read_text().splitlines() if t.startswith('**'))
 text=text.replace('Across all three phases, training follows a basic loop. Guess, check, and adjust. ','')
 assert text==' '.join(' '.join(s.split()) for a,b,s in cues)
 assert all(a<b and (i==0 or a>=cues[i-1][1]) and max(map(len,s.splitlines()))<=42 for i,(a,b,s) in enumerate(cues))
 n=frames+99
 ref=revised_voice()
 for file,width in [(movie,1280),(master,1920)]:
  with av.open(str(file)) as f:
   v=f.streams.video[0]
   assert v.frames==n and v.average_rate==30 and v.width==width and v.height==width*9//16
   assert f.streams.subtitles[0].metadata['language']=='eng'
   a=f.streams.audio[0]
   assert abs(float(a.duration*a.time_base)-n/30)<.01
  audio=np.frombuffer(sp.check_output([r.F,'-v','error','-i',str(file),'-map','0:a','-af','pan=mono|c0=c0','-f','f32le','-']),'<f')
  corr=float(np.corrcoef(audio[:len(ref)],ref)[0,1])
  assert corr>.995 and max(abs(audio[frames*1600:]))<.0001 and max(abs(audio))<1,corr
  raw=sp.check_output([r.F,'-loglevel','error','-i',str(file),'-map','0:s','-f','srt','-']).decode()
  raw='WEBVTT\n\n'+'\n\n'.join(c.split('\n',1)[1].replace(',', '.',2) for c in raw.strip().split('\n\n'))
  def norm(rows):return [(round(a*1000),round(b*1000),' '.join(s.split())) for a,b,s in rows]
  assert norm(r.rows(raw))==norm(cues)
  verify.verify_footer(file,n,src.with_name('how-ai-learns-footer.png'))
  for t in [.5,2.9]:
   a,b=[np.asarray(r.grab(p,d-t).resize((320,180)),float) for p,d in [(src,198.93),(file,n/30)]]
   assert np.abs(a-b).mean()<3
 assert verify.packets(movie,'audio')==verify.packets(master,'audio')
 print('Approved audio',corr,'and',len(cues),'cues match both exports')
 return dict(id=19,frames=n,seconds=n/30,cues=len(cues),prior=r.sha(src),sha256=r.sha(movie),
             master=r.sha(master),captions=r.sha(cap),priorCaptions=r.sha(src.with_suffix('.en.vtt')),
             audioAndCaptionsMatchPrior=False,approvedNarration=r.sha(voice),pauseFrames=[first,second],cutFrames=[start,stop],verifiedNewNarrationAndCaptions=True)
