"""Female narration from the course, original three-checks pickup and full rerolls 2 & 3."""
from build import *

def wrap(t):
 if len(t)<=42:return t
 # Prefer complete phrases, with no stranded words in the second line.
 options=[(abs(len(t)-2*j)-(7 if t[j-1] in ',.?!' else 0),j) for j,c in enumerate(t) if c==' ' and j<=42 and len(t)-j-1<=42]
 _,j=min(options)
 return t[:j]+'\n'+t[j+1:]

def edit_fake():
 i=34
 w=work(i)
 paths=[src(i),R/'Prompts/fake-trap-3.mp4',R/'Prompts/fake-trap-2.mp4',B/'fake-three-checks.f32']
 hashes=['067c1e92e22d6482af565a2676a57f6d4df73a0a588f2045332e369646360752', 'dd6f986d4f8127025b5c86c5a4d04bd59e43b5bf5bca4234f540d5cb3b4177b7', '6f21f8d20f2d90db4520a9f324e5a199cb2945c5418ceb534420ee84abfb2e4b', '90d43fa3ed7c993532a8082b3f0c700eb085651aadd0ac6dbf03358d02ef30cc']
 assert [sha(p) for p in paths]==hashes
 takes=[np.frombuffer(sp.check_output([ff,'-v','error','-i',p,'-vn','-ar','48000','-ac','2','-f','f32le','-']),np.float32).reshape(-1,2) for p in paths[:3]]
 # Archived pre-mix at 43.1 seconds (review 7f6a52ae1a77). No second AAC pass.
 takes.append(np.fromfile(paths[3],np.float32).reshape(-1,2))
 old=list(rows(paths[0].with_suffix('.en.vtt')))
 keep=[];clocks=[];samples=[];joins=[];parts=[]
 def add(label,record,l,r,start,end,cues,gap=0,gain=1):
  at=sum(map(len,clocks))
  a=takes[record][round(48000*l):round(48000*r)].copy() if record!=None else np.zeros((round(r*48000),2),np.float32)
  if record in (0,1,2):
   a*=gain
   a[:300]*=np.linspace(0,1,300)[:,None];a[-300:]*=np.linspace(1,0,300)[:,None]
  assert abs(a).max()<1
  n=(len(a)+1599)//1600;hold=round(30*gap)
  samples.append(np.pad(a,((0,(n+hold)*1600-len(a)),(0,0))))
  clock=np.clip(np.rint(np.linspace(start*30,end*30,n,endpoint=False)),np.ceil(start*30),np.ceil(end*30)-1)
  clocks.append(np.pad(clock,(0,hold),mode='edge').astype(np.int32))
  if at:joins.append([at,0])
  parts.append(dict(label=label,output=round(at/30,3),duration=round((n+hold)/30,3),recording=paths[record].name if record!=None else 'reading pause',start=l,end=r,gain=gain))
  for cue in cues:
   s,h,t=old[cue] if isinstance(cue,int) else cue
   s=max(l,s);h=min(h,r);u=at/30-l
   assert s<h and (not keep or s+u>=keep[-1][1]-.0001),t
   assert len(wrap(t).splitlines())<=2,t
   keep.append((s+u,h+u,t))
 add('Opening',0,0,4.30,0,4.26,[0],.5)
 add('After screenshot',0,4.30,14.51,4.26,14.51,[1,2,3])
 add('Both sides of the trap',0,47.32,55.22,47.32,55.15,[
  (47.55,50.05,'The Fake Trap is believing it because it looks real.'),
  (50.59,52.18,'There is an inverse trap as well,'),
  (52.27,55.09,'dismissing the actual truth because it could be a fake.')])
 add('Suspect a fake?',None,0,1.2,55.15,90.23,[])
 add('Emotions and detectors',0,90.23,106.79,90.23,106.56,[
  (90.53,93.58,'Spiking emotions, outrage, fear,'),
  (93.58,96.16,'excitement, or hope is your warning sign.'),24,25,26],14/30)
 add('Three ways',3,0,1.774,106.56,110.1,[(.004,1.464,'Three ways to check a clip.')],.33)
 add('Source, context and corroboration',0,110.12,128.91,110.1,129.18,[
  (110.28,111.39,'First, the source.'),28,(115.08,117.6,'The next step is establishing context.'),
  (118,120.25,'You need to find out when was this recorded?'),
  (120.53,123.16,'What did the speaker say before and after this part?'),
  (123.57,125.15,'Finally, corroboration.'),31])
 add('Group chat challenge',1,122.57,132.73,129.18,135.28,[
  (122.86,124.23,'Let’s put this into practice.'),
  (124.68,126.98,'Imagine a friend drops a clip into your group chat.'),
  (127.31,130.33,'It’s your principal saying that school is closed next week.'),
  (130.64,132.51,'Everyone wants a definitive answer.')],.94)
 add('Compare the dates',0,136.78,140.98,135.28,140.1,[(137,138.88,'Look for the full announcement on the school website'),(138.88,140.88,'and check which dates it covers.')])
 add('Student finds the mismatch',2,146.46,153.41,140.1,141.09,[
  (146.73,148.68,'In this case, the official announcement'),
  (148.68,150.41,'covers a different week entirely.'),
  (150.98,153.24,'The video of the principal could be entirely real.')],.4,gain=.96)
 add('Contact the office independently',0,140.98,153.96,141.09,154,[(141.09,142.15,'If the dates are unclear,'),36,37,38])
 add('A fake about you?',None,0,1.3,154,154.37,[])
 add('Tell an adult',0,154.39,160.35,154.37,160.25,[(154.63,158.76,old[39][2]),(158.79,160.18,'tell an adult you trust.')])
 add('Ask for help in your own words',1,186.93,191.05,160.25,160.50,[
  (187.18,189.26,'“Someone is pretending to be me online.'),
  (189.7,190.78,'Can you help me report it?”')],gain=1.07)
 add('Reporting and takeaway',0,160.38,197.65,160.50,197.65,[(160.51,163.86,'If it’s safe, manually write down the username,'),41,
  (167.4,169.35,'There is a strict rule for dealing with'),
  (169.35,173.3,'fake nude or sexually explicit images of anyone under 18.'),*range(44,49),
  (191.92,194.01,'Seeing or hearing isn’t proof anymore.'),(194.1,196.32,'Check the source, not the pixels.')])
 clock=np.concatenate(clocks);audio=np.concatenate(samples)
 assert (np.diff(clock)>=0).all() and len(audio)==len(clock)*1600
 audio.tofile(w/'audio.raw');clock.tofile(w/'clock.bin')
 vtt(i).write_text('WEBVTT\n\n'+'\n\n'.join(stamp(s)+' --> '+stamp(h)+'\n'+wrap(txt) for s,h,txt in keep)+'\n')
 data=dict(id=i,slug=names[i],title=titles[i],source=hashes[0],recordings=dict(zip([f.name for f in paths],hashes)),frames=len(clock)+99,seconds=(len(clock)+99)/30,cues=len(keep),cuts=[],pauses=[(4.30,.5),(106.79,14/30),(135.28,28/30),(141.09,.4)],joins=joins,voiceEdits=parts)
 (w/'edit.json').write_text(json.dumps(data,indent=2))
 print(data['seconds'],len(keep),[(x['output'],x['label']) for x in parts])
