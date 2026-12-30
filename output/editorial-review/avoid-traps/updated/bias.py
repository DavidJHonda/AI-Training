"""Training Bias review. Use original takes, with the teacher sites before the definition."""
from build import *
from functools import lru_cache
b='bridges-3'
seq=[(5,0,24.6),('live',26.55,31.63),(5,46.94,52.91),(4,45.32,52.415,.28),(4,55.07,56.89),(b,63.13,65.63),
(4,78.48,82.8),(5,56.69,62.15),(4,92.18,96.6),('live',75.55,87.24),
(4,117.32,121.19),(b,137.34,141.105),(5,92.79,97.69,.28),(b,118.15,120.53),(b,159.39,163.66),(b,188.96,192.48),
(4,159.91,161.59),(4,163.85,168.55),(4,169.73,183.2),(4,184.71,187.85,.35),(4,194.51,204.22)]

sources={4:'a131a627e3a5b7a2644432f6063614f1859136b02af40fffaf313d384a92024e',
 5:'803cc4bbf58f87f90bd25fbf443d3757c8b15c3839a747a025fe59063ad0be67',
 b:'8da5a11e1e5adfddfe73b5288110d38265fa6e668dc9bf57a89b4674da7392c2',
 'live':'f52eb85e661197d0450039ecb18e1991356cb4d550141472d6ab95e06b4dd5c0'}
@lru_cache(None)
def recording(i):
 p=src(29) if i=='live' else R/f'Prompts/training-bias-{i}.mp4'
 assert sha(p)==sources[i]
 return np.frombuffer(sp.check_output([ff,'-v','error','-i',p,'-vn','-ar','48000','-ac','2','-f','f32le','-']),np.float32).reshape(-1,2).mean(axis=1)
def mix():
 parts=[];length=0;joins=[];edits=[]
 for i,l,h,*pad in seq:
  clip=recording(i)[round(l*48000):round(h*48000)].copy()
  y=clip[:len(clip)//480*480].reshape(-1,480)
  vol=np.percentile(np.sqrt((y*y).mean(axis=1)),79)
  gain=min(.85/np.max(abs(clip)),.115/vol)
  clip*=gain
  r=np.linspace(0,1,560);clip[:560]*=r;clip[-560:]*=r[::-1]
  silence=round(48000*sum(pad))
  if length:joins.append([round(length/1600),0])
  edits.append(dict(take=i,start=l,end=h,output=length/48000,gain=float(gain),pad=sum(pad)))
  parts.extend((clip,np.zeros(silence,np.float32)));length+=len(clip)+silence
 return np.concatenate(parts),joins,edits

# Times on the edited track. Line breaks fall between phrases.
lines="""0.30 3.39 If you ask three people,|“How much should I study for my exam?”
3.90 6.32 you will likely get|three very different answers.
6.85 9.26 Your science teacher says|to study for three hours.
9.63 13.05 Your mom says thirty minutes,|since you have a shift at work tonight.
13.42 16.52 And your best friend tells you|studying is entirely overrated.
17.22 20.32 You trust all three of them,|but they give conflicting advice
20.32 24.47 because each person relies on|their own specific life experience.
24.86 26.35 You heard three perspectives.
26.83 29.29 Imagine an AI learned from only one.
30.10 32.36 Let’s say our AI got all of its|study advice
32.36 35.35 exclusively from websites|written by science teachers.
36.06 38.94 When an AI learns from|a narrow slice of the real world,
39.31 42.72 it tends to give advice that fits|a very specific type of person.
43.31 44.53 That is training bias.
45.16 47.04 Here are two ways|training bias can show up.
47.73 51.39 The first is when a specific piece|of information shows up too often.
51.95 54.44 During training, the AI sees|the “three hours” recommendation
54.44 56.66 so often it becomes the default.
57.52 61.21 The second problem happens when|an experience gets left out entirely.
61.84 63.54 Students who have to work evening shifts
63.54 65.55 usually aren’t the focus|of those teacher websites.
66.37 68.83 Because they are missing|from the training data,
69.31 72.99 the AI has almost no examples|of their specific study habits.
73.71 76.70 How do you actually spot this happening|when you’re using these tools?
77.43 80.82 Often, your first clue is that an AI|answer just doesn’t feel right.
81.28 85.30 Try asking an AI for a list of ten|highly successful entrepreneurs.
86.30 88.10 Wait, why are all ten in tech?
88.71 92.42 You asked for successful entrepreneurs,|but you got only one industry.
93.17 96.15 If you suspect training bias,|here are three moves you can try.
96.51 99.39 Move one is to ask,|“What’s missing from this answer?”
99.87 102.23 Move two is to ask for exceptions.
102.72 105.71 “Show me examples that don’t fit|the pattern you just gave.”
106.35 109.10 If we use that on the entrepreneur list,|you might say,
109.53 112.37 “Who else would make the list|if we looked outside tech?”
113.31 115.73 Move three is to remove the famous.
116.28 118.83 “Answer again, leaving out|the most famous examples.”
119.79 122.72 Even then, you have to be the one|to look at the whole picture
122.72 124.13 and decide if it makes sense.
124.87 126.43 AI learns from its training data.
126.88 128.68 Bias in the data can shape the answer."""
def edit_bias():
 w=work(29)
 track,joins,edits=mix()
 n=(len(track)+1599)//1600
 track=np.pad(track,(0,n*1600-len(track)))
 assert abs(track[round(85.32*48000):round(86.28*48000)]).max()<.025
 np.repeat(track[:,None],2,axis=1).tofile(w/'audio.raw')
 np.arange(n,dtype=np.int32).tofile(w/'clock.bin')
 cues=[]
 for x in lines.splitlines():
  l,h,s=x.split(' ',2)
  assert all(len(line)<=42 for line in s.split('|')),s
  cues.append(stamp(float(l))+' --> '+stamp(float(h))+'\n'+s.replace('|','\n'))
 vtt(29).write_text('WEBVTT\n\n'+'\n\n'.join(cues)+'\n')
 data=dict(id=29,slug=names[29],title=titles[29],source=sha(src(29)),frames=n+99,seconds=(n+99)/30,cues=len(cues),cuts=[],pauses=[],joins=joins,sources=sources,voiceEdits=edits)
 (w/'edit.json').write_text(json.dumps(data,indent=2))
 print(29,n,len(cues),flush=True)
