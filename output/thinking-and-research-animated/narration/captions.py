from pathlib import Path
from gaps import *
import json,re,hashlib,subprocess as sp,imageio_ffmpeg
rows="""0.17 3.04 For many tasks, you can simply|open your AI app,
3.15 5.75 ask your question, and keep|the conversation going.
6.20 8.79 But some tasks demand a heavier lift.
9.22 12.90 You might need help working through|a complicated, multi-step plan.
13.00 16.50 Or you might need to investigate|information spread across
16.50 19.29 several different, sometimes|conflicting sources.
19.77 22.06 Depending on your app and plan,
22.06 24.61 you may see options called|Thinking and Research.
25.17 29.21 Thinking gives AI more time to work|through a problem before it answers.
29.62 31.35 AI doesn’t think the way you do.
31.71 35.91 With less thinking, AI spends less time|working through your task.
36.14 39.04 It is useful for less complicated|and routine work.
39.40 40.99 For example, ask,
41.00 43.95 “Turn these notes from our group meeting|into a clear checklist.”
44.69 48.42 With more thinking, AI spends more time|working through steps,
48.53 50.63 weighing options and checking its answer.
51.08 53.70 It is useful for tasks|that require analysis,
53.78 56.57 like coding, planning,|and problems with steps.
57.02 59.54 Imagine your group needs a plan.|You type,
59.61 62.31 “Help us divide this project|among four people.
62.42 64.43 We have one week, different schedules,
64.43 66.70 and only two people know|how to edit video.”
67.06 71.25 The AI must cross-reference schedules,|divide labor, and schedule editors,
71.30 75.23 verifying the plan fits every constraint|before generating a reply.
75.67 77.35 This is a task for Thinking.
78.16 80.91 Research is useful when you need|to gather information
80.91 83.01 from several sources|and compare what they say.
83.57 86.38 Regular chat is perfectly fine|for looking up a quick fact.
86.81 88.79 For instance, “I live in Dallas.
88.82 91.50 How long would it take me to drive|to Texas A&M in College Station
91.50 93.42 versus UT Austin?”
93.92 97.36 But suppose you are making a deeper|decision between those schools.
97.47 99.75 You prompt, “I want to study physics
99.75 102.14 and am considering Texas A&M|and UT Austin.
102.30 105.94 Compare their physics programs,|undergraduate research opportunities,
106.06 108.21 admissions requirements, and costs.
108.33 109.52 Show your sources.”
110.23 113.51 To build this report, Deep Research|works behind the scenes
113.51 115.90 to gather data from many different|university websites,
116.01 119.30 cross-referencing what they say|to build a comprehensive comparison.
120.02 122.33 If the AI provides a great-looking report,
122.45 126.10 what is the crucial final step|you must take before trusting it?
126.80 128.79 Ask AI to show its sources.
129.39 132.36 Open them and check the details|that matter to your decision.
132.70 136.99 This verification is essential because|only you know which details influence your situation.
137.74 139.60 Thinking helps you work through a problem.
139.96 141.93 Research helps you compare sources."""
rows=rows.replace('132.70 136.99 This verification is essential because|only you know which details influence your situation.', '132.70 134.55 This verification is essential because\n134.55 136.99 only you know which details|influence your situation.')
def stamp(t):
 m=round(t*1000);return f'00:{m//60000:02d}:{(m//1000)%60:02d}.{m%1000:03d}'
name='Thinking-and-Research'
vtt=['WEBVTT'];sentences=[];prev=0
for row in rows.splitlines():
 a,b,t=row.split(' ',2);a,b=float(a),float(b);assert b-a>=.99 and prev<=a and b<=142.78
 prev=b
 assert max(map(len,t.split('|')))<=42,t
 vtt.append(stamp(a)+' --> '+stamp(b)+'\n'+t.replace('|','\n'))
 sentences.append((a,t.replace('|',' ')))
Path(name+'.en.vtt').write_text('\n\n'.join(vtt)+'\n')
full=' '.join(t for a,t in sentences)
assert full.count('Thinking helps you work through a problem.')==1
for t in Path('../../../gemini-notebook/thinking-and-research/PROMPT.txt').read_text().splitlines():
 if t.startswith('“'):assert full.count(t[1:-1])==1,t
chapters=[(0,'Everyday chat'),(25,'Thinking'),(57,'The video project'),(78,'Research'),(93.8,'Comparing physics programs'),(120,'Checking the sources'),(137.7,'Takeaway'),(143,'')]
text=['# Thinking & Research','Narration preview · 2:23']
for (a,label),(b,_) in zip(chapters,chapters[1:]):
 text.extend(['## '+stamp(a)[4:8]+' · '+label, ' '.join(t for x,t in sentences if a<=x<b)])
Path('Transcript.md').write_text('\n\n'.join(text)+'\n')
a,s=sf.read(name+'.wav');assert s==48000 and len(a)==142.78*s
b=np.frombuffer(sp.check_output([imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-i',name+'.mp3','-f','f32le','-']),dtype=np.float32)
assert len(a)==len(b) and np.corrcoef(a,b)[0,1]>.99
assert max(abs(a))<.93 and max(abs(b))<1
print('Verified 8 required lines and both exports.',len(sentences),'cues,',len(full.split()),'words')
