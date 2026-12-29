"""Build the revised Transformer review directly from the approved narration."""
from pathlib import Path
import json,subprocess as sp,shutil
import av
import numpy as np
import soundfile as sf
import rebuild as r
here=Path(__file__).resolve().parent
voice=r.R/'output/transformer-animated/narration/Transformer.wav'
frames=6120
def revised_voice():
 raw,rate=sf.read(voice,dtype='float32')
 assert rate==48000 and len(raw)==9791520
 return raw
def prepare(w):
 np.arange(frames,dtype=np.int32).tofile(w/'frames.bin')
 shutil.copyfile(here/'context_story.h',w/'layout22.h')
 stage=w/'stage.h'
 s=stage.read_text().replace('for(double z:wipes)','for(double z:{20.04,58.44,84.65,138.81,161.74})')
 stage.write_text(s)
 return frames
subtitles="""0.24 2.36 Have you ever wondered|what actually happens
2.36 5.15 behind the scenes when you type|a message into a chatbot?
5.55 9.79 Underneath, AI splits your text|into small pieces called tokens.
10.24 12.83 Each token has an embedding,|a row of numbers
12.83 14.94 that represents its starting meaning.
15.26 16.79 AI works mathematically,
16.80 20.06 but to make the connections easier to see,|we will use whole words.
20.20 22.40 The surrounding text, the context,
22.47 26.66 shapes and determines what a specific|word actually means in practice.
26.99 30.18 The same word can mean something|different in each sentence.
30.42 31.76 Please turn on the light.
31.80 33.77 Here, “light” means brightness.
33.93 37.78 But in “The empty suitcase felt light,”|it means not heavy.
38.10 40.72 A single pronoun can point|to entirely different things
40.72 42.45 depending on the sentence.
42.57 45.44 The cat was thirsty,|so it drank the milk.
45.57 47.43 Here, “it” means the cat.
47.66 50.76 But in “The milk was fresh,|so the cat drank it,”
50.83 53.03 “it” suddenly refers to the milk.
53.23 55.32 How does the AI know which one you mean?
55.36 58.23 The surrounding words help AI|figure out the meaning.
58.66 61.65 Many earlier AI models read|one word at a time.
61.81 65.78 With each new word, they updated|a short summary of what came before.
66.05 67.32 Trace this sentence.
67.42 70.43 The tired cat sat on the mat|during the May rainstorm.
70.51 71.91 It soon fell asleep.
72.14 73.44 What fell asleep?
73.54 75.45 The cat. Easy for you.
75.63 79.48 But as the model updated its summary,|details could fade.
79.71 81.55 By the time it reached “it,”
81.59 84.17 the model could miss|that “it” meant the cat.
84.94 87.92 In 2017, a team of eight researchers|at Google
87.92 90.96 published a paper called|Attention Is All You Need.
91.22 93.37 It introduced the|Transformer architecture,
93.37 95.72 which is the T in ChatGPT.
95.90 99.46 That design became the foundation|for modern language models.
99.87 102.20 Here’s how a Transformer|reads that sentence.
102.40 104.24 Instead of going word by word,
104.28 107.54 it looks at all the words together|at the exact same time.
107.89 110.97 The Transformer can connect “it”|directly to “cat,”
111.04 112.98 even with eight words in between.
113.33 116.04 Let’s look at two steps in the design|from that paper.
116.48 120.34 First, attention weighs information|from relevant words
120.40 122.37 and blends it into the token’s numbers.
122.71 125.54 It identifies “cat”|as the primary context,
125.60 128.47 mixing that data directly|into the numbers for “it.”
129.13 130.79 Second, transformation.
130.94 134.44 The model refines those newly mixed|numbers using learned patterns.
134.74 138.44 The surrounding words help AI update|each token’s numbers.
139.00 140.81 Let’s return to our examples.
141.20 144.26 “Turn on” tells the system|“light” means brightness.
144.44 147.29 “Empty” establishes “light” as not heavy.
147.61 150.47 For pronouns, the model asks,|who was thirsty?
150.54 151.62 The cat.
151.64 153.85 What did it drink? The fresh milk.
154.17 156.60 When interpreting sarcasm or idioms,
156.70 159.11 the AI maps how those specific|words interact
159.11 161.49 to arrive at the intended meaning.
161.91 163.60 But there’s a catch.
164.01 167.34 If the model reads everything|at the exact same time,
167.50 169.80 how does it know what order|the words were in?
170.07 173.06 The words alone aren’t enough.|Their order matters too.
173.39 176.45 Dog bites man and man bites dog.
176.88 178.75 Without positional information,
178.75 181.85 these identical tokens|and starting embeddings
181.86 183.74 are completely ambiguous.
184.17 186.86 Positional encoding applies|numerical position stamps
186.86 188.70 to preserve the order.
188.87 191.83 One for dog, two for bites, three for man.
192.09 196.29 Positional encoding tells the Transformer|where every token belongs.
196.66 198.39 Attention is all you need.
198.79 203.10 AI uses relationships between words|to help interpret your message."""
def captions(src=None):
 def stamp(t):
  m,s=divmod(round(float(t)*1000),60000)
  return f'00:{m:02}:{s//1000:02}.{s%1000:03}'
 text='WEBVTT\n'
 for line in subtitles.splitlines():
  a,b,words=line.split(' ',2)
  text+='\n'+stamp(a)+' --> '+stamp(b)+'\n'+words.replace('|','\n')+'\n'
 return text

def tracks(src,w):
 media=w/'transformer.mp4'
 vtt=media.with_suffix('.en.vtt')
 vtt.write_text(captions())
 revised=w/'revised.wav'
 sf.write(revised,revised_voice(),48000,subtype='PCM_24')
 # Identical narration samples on both channels, then silence for the URL.
 sp.run([r.F,'-v','error','-y','-i',str(revised),'-i',str(vtt),'-map','0:a','-map','1:s','-af',f'pan=stereo|c0=c0|c1=c0,apad=whole_len={(frames+99)*1600}','-c:a','aac','-b:a','192k','-c:s','mov_text','-metadata:s:s:0','language=eng','-disposition:s:0','0',str(media)],check=True)
 return media

def check(src,output,verify):
 movie=output/src.name
 master=output/'transformer-master-1080p.mp4'
 cap=movie.with_suffix('.en.vtt')
 assert cap.read_text()==captions()
 cues=list(r.rows(cap.read_text()))
 text=' '.join(t.split('** ')[1].strip() for t in voice.with_name('Transcript.md').read_text().splitlines() if t.startswith('**'))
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
  verify.verify_footer(file,n,src.with_name('transformer-footer.png'))
  for t in [.5,2.9]:
   a,b=[np.asarray(r.grab(p,d-t).resize((320,180)),float) for p,d in [(src,259.10),(file,n/30)]]
   assert np.abs(a-b).mean()<3
 assert verify.packets(movie,'audio')==verify.packets(master,'audio')
 print('Approved audio',corr,'and',len(cues),'cues match both exports')
 return dict(id=22,frames=n,seconds=n/30,cues=len(cues),prior=r.sha(src),sha256=r.sha(movie),
             master=r.sha(master),captions=r.sha(cap),priorCaptions=r.sha(src.with_suffix('.en.vtt')),
             audioAndCaptionsMatchPrior=False,approvedNarration=r.sha(voice),pauseSeconds=[83.94,84.94],verifiedNewNarrationAndCaptions=True)
