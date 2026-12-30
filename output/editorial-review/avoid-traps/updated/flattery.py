"""Flattery Trap. The edited fourth read, then the reviewed three moves and close."""
from build import *
sources={
 'take4':(R/'Prompts/flattery-trap-4.mp4','d85e196221d92a0dae3b12aa86055ee2a0b9df5b822bfb3ba8c3fdd386036c10'),
 'moves':(B/'flattery-trap-before-take4.mp4','bff5de43f418d836a25de90579cc64517f99ba6b162ecb301350fed175306bee')}
# Preserve the audition's pauses and levels. End the question in the quiet
# interval before "After you've worked hard" and pick up on "Human reviewers".
seq=[
 ('opening','take4',0,30.30,.41),
 ('assignment','take4',30.30,37.35,0),
 ('draft','take4',39.42,79.31,.20),
 ('sycophancy','take4',79.31,102.55,0),
 ('why','take4',110.89,114.55,0),
 ('reviewers','take4',129.26,147.04,0),
 ('bridge','take4',159.11,162.62,0),
 ('moves','moves',130.64,185.55,0)]
# Passage, in and out on the recording, then the two caption lines.
captions="""opening 0.22 3.52 Chatbots like ChatGPT and Claude|are designed by default
opening 3.55 7.05 to be friendly, encouraging,|and agreeable.
opening 7.59 11.66 That positive tone is incredibly helpful|during the early phases of a project
opening 11.68 15.24 when you are just brainstorming and need|a safe space to bounce around ideas.
opening 15.75 18.41 But that same cheerful encouragement|gets in the way
opening 18.41 20.98 when you need rigorous, honest criticism|on your work.
opening 21.54 24.37 Treating an AI’s enthusiastic approval|as an objective evaluation
opening 24.37 27.94 of your writing or coding|is a common mistake.
opening 28.22 30.10 We call this the Flattery Trap.
assignment 30.68 32.13 Let’s look at a concrete example.
assignment 32.54 35.1 Say you ask an AI to evaluate|a very basic introduction
assignment 35.10 37.23 for an essay on The Great Gatsby.
draft 39.76 43.28 “The American Dream is something that many|people have thought about over the years.
draft 43.50 45.31 Some people achieve it and some don’t.
draft 45.70 48.56 In The Great Gatsby,|Fitzgerald explores this idea.”
draft 49.12 51.15 The AI responds, “Great start!
draft 51.25 53.28 You’ve clearly identified|the central theme.
draft 53.36 54.98 This is a strong foundation.”
draft 55.39 57.76 That praise is entirely empty.
draft 58.15 60.14 It could fit almost any Gatsby essay.
draft 60.58 62.83 The AI evaluates your writing|without pointing to
draft 62.83 65.41 a single line that actually|earned the compliment.
draft 66.21 67.72 Now look at the useful feedback.
draft 68.16 70.89 Here, the AI correctly points out|that you named the topic
draft 71.03 72.94 but failed to state a position on it.
draft 73.34 75.60 It directly challenges you|to clarify your stance
draft 75.60 79.03 and prompts you to form a specific thesis|about the American Dream.
sycophancy 79.83 83.72 This default behavior can reach an|extreme level known as sycophancy.
sycophancy 84.18 87.86 In April 2025, a user tested ChatGPT
sycophancy 87.86 91.83 by pitching an absurd gag product,|poop on a stick.
sycophancy 92.29 95.97 The model generated glowing,|over-the-top praise, saying,
sycophancy 96.15 99.12 “Honestly, this is absolutely brilliant.|It’s genius.”
sycophancy 99.55 102.20 It even called the ridiculous gift|“performance art.”
why 111.36 114.16 Why does AI lean so heavily|toward flattery?
reviewers 129.38 132.79 Human reviewers read and compare|different AI-generated answers.
reviewers 133.12 136.99 Positive, agreeable answers tend to win|because they feel better to read,
reviewers 137.17 139.62 even when harsh criticism|would be more useful.
reviewers 140.24 143.12 Over time, the mathematical training|pushes the model
reviewers 143.12 146.88 toward the conversational patterns|that consistently earned human approval.
bridge 159.34 162.40 Here are three concrete ways|to fight the Flattery Trap.
moves 130.991 133.671 Move one is to share your opinion last.
moves 134.811 138.291 A weak prompt says,|“I think this plan is good. Thoughts?”
moves 139.271 143.631 The better prompt asks, “Evaluate this|plan before I tell you what I think.”
moves 144.371 146.42 Move two is to ask for the gaps.
moves 146.93 151.31 A broad request like “Is my essay good?”|is just asking for approval.
moves 151.54 154.20 The better prompt specifically asks|for weaknesses,
moves 154.30 156.55 missing pieces, and counterarguments.
moves 156.69 159.89 By specifically requesting those|missing pieces and objections,
moves 159.89 162.10 you turn a vague request|for a pat on the back
moves 162.10 164.36 into a targeted request for improvement.
moves 164.931 166.97 Move three is to use a rubric.
moves 167.38 169.851 Instead of a generic “Grade this” command,
moves 170.131 174.171 the better prompt demands that the AI|use a specific rubric,
moves 174.291 178.691 quote evidence from the text, and show|exactly how to move up one level.
moves 179.931 184.931 Ask AI to improve the work|rather than asking it to approve of you."""
def edit_flattery():
 w=work(32);tracks={};parts=[];edits=[];n=0;joins=[];cueStart={}
 for name,(p,digest) in sources.items():
  assert sha(p)==digest
  tracks[name]=np.frombuffer(sp.check_output([ff,'-v','error','-i',p,'-vn','-ar','48000','-ac','2','-f','f32le','-']),np.float32).reshape(-1,2)
 for name,source,l,r,pad in seq:
  gain=1.15 if source=='take4' else .92
  a=tracks[source][round(l*48000):round(r*48000)].copy()*gain
  fade=np.linspace(0,1,450)[:,None];a[:450]*=fade;a[-450:]*=1-fade
  if n:joins.append([round(n/1600),0])
  edits.append(dict(label=name,recording=source,start=l,end=r,gain=gain,output=n/48000,pause=pad))
  cueStart[name]=n/48000-l
  silence=round(pad*48000)
  parts.extend([a,np.zeros((silence,2),np.float32)])
  n+=len(a)+silence
 audio=np.concatenate(parts);frames=(n+1599)//1600
 assert abs(audio).max()<.99 and sha(src(32))==prior[5]['source']
 for lo,hi in [(30.12,31.08),(77.39,78.36)]:
  # Remove a tiny mouth click between the thesis and sycophancy.
  j,k=round(lo*48000),round(hi*48000)
  audio[j:j+240]*=np.linspace(1,0,240)[:,None];audio[j+240:k-240]=0
  audio[k-240:k]*=np.linspace(0,1,240)[:,None]
  assert abs(audio[round(lo*48000):round(hi*48000)]).max()<.012
 cues=[]
 for line in captions.splitlines():
  name,l,h,s=line.split(' ',3)
  cues.append((float(l)+cueStart[name],float(h)+cueStart[name],s.replace('|','\n')))
 for l,h,s in cues:
  assert len(s.splitlines())<=2 and max(map(len,s.splitlines()))<=42,s
 assert all(l<h<=r for (l,h,_),(r,_,_) in zip(cues,cues[1:]))
 assert cues[-1][1]<frames/30
 # Keep the existing art clock. Cue each reveal to the corresponding words.
 # The three moves run at their original speed from the same recording.
 key=[(0,0),(7.46,6.08),(15.54,10.46),(21.40,15.9),(28.06,23.23),
      (30.81,26.47),(37.79,33.42),(46.74,42.95),(47.34,43.47),
      (53.79,50.23),(64.22,58.52),(68.44,62.3),(69.62,63.68),
      (77.86,72.93),(82.50,76.5),(90.50,83.5),(93.90,85.82),
      (96.72,91.50),(99.40,93.68),(101.07,95.93),(104.70,99.46),
      (104.733333333,112.73),(108.46,115.04),(110.37,116.29),(115.40,119.11),
      # Jump over the rubric slide under the wipe into the three moves.
      (122.23,123.8),(122.26,127.37),(122.51,127.62),(edits[-1]['output'],130.64),
      (n/48000,185.55)]
 x,y=zip(*key)
 clock=np.rint(np.interp(np.arange(frames)/30,x,y)*30).astype(np.int32)
 assert (np.diff(clock)>=0).all()
 np.pad(audio,((0,frames*1600-len(audio)),(0,0))).tofile(w/'audio.raw')
 clock.tofile(w/'clock.bin')
 vtt(32).write_text('WEBVTT\n\n'+'\n\n'.join(stamp(l)+' --> '+stamp(h)+'\n'+s for l,h,s in cues)+'\n')
 data=dict(id=32,slug=names[32],title=titles[32],source=sha(src(32)),frames=frames+99,seconds=(frames+99)/30,cues=len(cues),cuts=[],pauses=[[30.10,1],[77.37,1]],joins=joins,sources={k:[str(p.relative_to(R)),digest] for k,(p,digest) in sources.items()},voiceEdits=edits)
 (w/'edit.json').write_text(json.dumps(data,indent=2))
 print('Flattery Trap',frames,len(cues),data['seconds'],flush=True)
