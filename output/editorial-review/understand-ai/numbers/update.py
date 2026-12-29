"""Register verified review copies and generate paired previews at matching teaching moments."""
import json
from html import escape
from make import H,K,E,r,source,installed,shots
from tracker import clock,pic

guide={
 17:('Three animated question marks lead into the same numbered cards as the Work With AI opener. Each question appears as the narrator asks it and stays visible with the others.',
     [(55,'Three questions'),(58.5,'1 · Knowledge'),(60.77,'2 · Understanding'),(63.88,'3 · Answers')],[56,59.3,62,65]),
 19:('After the training data examples, a one-second pause leads into the three phases. The overview goes directly to pretraining. A second pause gives students time to read “AI can sound right and still be wrong.” before the math example appears.',
     [(0,'Opening'),(9,'Basketball'),(20.6,'The training loop'),(26,'Peanut butter and…'),(40.1,'Adjust the weights'),(55,'Model and training data'),(69,'Pause before the phases'),(73.5,'Straight to phase one'),(86.9,'1 · Pretraining'),(90.3,'The prediction revisited'),(111.9,'2 · Instruction tuning'),(131.9,'3 · Preference tuning'),(150.4,'Pause before the warning'),(152.3,'A confident mistake'),(158.9,'During a normal chat'),(168.1,'Takeaway')],[16.5,39.3,46,60,70.8,86.0,93.8,119.5,145.8,153.2,157.8,166.4,174.0]),
 20:('“When You Hit Send” previews the three steps. The question and reply now show just the tokens and their IDs. The earlier space example stays in place. “When AI Responds” follows the lookup directly and stays through the completed reply.',
     [(128,'When You Hit Send'),(132.3,'1 · Start with text'),(136.3,'2 · Split into tokens'),(143,'3 · Look up token IDs'),(147.8,'Listen across the cut'),(149.6,'When AI Responds'),(155,'Match words to IDs'),(158.4,'The reply'),(159.8,'Closing message')],[130,134,137.5,146,150.5,155,158.5]),
 22:('At 2:53, compare both word orders. At 3:04, only “dog bites man” stays on screen. Each position appears as the narrator counts. A running summary can lose track of “cat.” Compare that with the direct link in the Transformer.',
     [(0,'Opening'),(20.04,'Context'),(30.16,'Two meanings of light'),(38,'Pronouns'),(42.4,'Cat or milk?'),(58.44,'A running summary'),(65.9,'Trace the sentence'),(71.93,'What fell asleep?'),(79.66,'When details fade'),(84.65,'The 2017 paper'),(99.63,'All the words together'),(107.79,'A direct link'),(113.12,'Inside the Transformer'),(116.24,'1 · Attention'),(128.87,'2 · Transformation'),(138.81,'Return to the examples'),(147.4,'Who was thirsty?'),(154,'Sarcasm'),(161.74,'Why order matters'),(173.12,'Compare both sentences'),(184.11,'Positional encoding'),(188.76,'Count the three positions'),(196.45,'Closing message')],[191.54,24.97,37.6,52.58,64.9,70.88,83.97,98.58,112.13,115.7,127.89,133.48,146.94,153.53,176.6,187.64,202]),
 25:('The four steps use yellow circles. Positions 1 through 8 stay plain under the tokens. “Follow the last token” begins the demonstration.',
     [(20.3,'1 · Tokens'),(22.4,'2 · Positions'),(25,'3 · Starting vectors'),(30.2,'4 · Layers'),(43,'Follow the last token')],[21,24,28,36,45]),
 26:('The two labels under 3 · Token choice stay unnumbered. A new pair begins with 1 · Sampling above the dog-name example. The same yellow circles appear in “Two different jobs” and 2 · Temperature appears beside the dial. Both one-second pauses remain.',
     [(14.42,'Pause before the first point'),(18.66,'1 · Model'),(22.94,'2 · Input'),(27.34,'3 · Token choice'),(32.8,'Sampling and temperature labels'),(36.55,'1 · Sampling'),(66.9,'Draw one token'),(79,'Five draws'),(123.4,'Two different jobs'),(127.5,'Both numbers'),(129.55,'2 · Temperature'),(142,'Temperature settings')],[38,17,21,25,35.8,42,67,79,125,128,131.6,142])
}
def save(path,text):
 stage=path.with_suffix('.stage')
 stage.write_text(text)
 stage.replace(path)

def update():
 index=E/'index.html'
 html=index.read_text()
 raw=html.split('cuts}=',1)[1].splitlines()[0][:-1]
 obj=json.loads(raw)
 docs=E/'Review-cuts.md'
 md=docs.read_text()
 sheet='understand-numbers-visuals.html'
 head=(E/'work-numbers-visuals.html').read_text().split('<h1')[0].replace('Work With AI','Understand AI')
 lines=[head,'<h1 id="top">Understand AI · Numbered teaching points</h1>',
        '<p>Compare matching teaching moments. How AI Learns and Transformer use new narration, so the comparison follows the same examples at different times. Choose a revised frame to open that scene in the tracker. Tokens skips a recap after the ID lookup. The comparison follows the new reply timing.</p><nav>']
 names={i:escape(obj['films'][i-1]['title']) for i in guide}
 lines.extend(f'<a href="#lesson-{i}">{title}</a>' for i,title in names.items())
 lines.append('</nav>')
 proofs=[]
 assert set(guide)==set(shots)
 for i,(desc,points,snaps) in guide.items():
  f=obj['films'][i-1]
  old=source(i)
  movie=H/old.name
  before=str(old.relative_to(E))
  src=str(movie.relative_to(E))
  m=json.loads((K/f'proof-{i}.json').read_text())
  assert m['id']==i
  if i==19:
   import learn_cut
   assert m['verifiedNewNarrationAndCaptions'] and m['approvedNarration']==r.sha(learn_cut.voice)
  elif i==22:
   import transformer_cut
   assert m['verifiedNewNarrationAndCaptions'] and m['approvedNarration']==r.sha(transformer_cut.voice)
  elif i==26:
   import vary_pauses
   assert m['verifiedPauseAndCaptions'] and m['pauseFrames']==vary_pauses.pauses
  else:assert m.get('retainedAudioAndCaptionsVerified') if i==20 else m['audioAndCaptionsMatchPrior']
  assert r.sha(old)==m['prior']
  assert r.sha(movie)==m['sha256']
  assert r.sha(H/(old.stem+'-master-1080p.mp4'))==m['master']
  cap=movie.with_suffix('.en.vtt')
  done=f.get('numberReview') and f.get('spaceInstalled')
  assert r.sha(cap)==m['captions']
  assert r.sha(installed(i).with_suffix('.en.vtt'))==(m['captions'] if done else m.get('priorCaptions',m['captions']))
  transcript=E/'transcripts'/f'{i}.txt'
  cues=list(r.rows(cap.read_text()))
  assert len(cues)==m['cues']
  if i==19:
   assert cap.read_text()==learn_cut.captions()
   length=clock(round(m['seconds']))
   md=md.replace('[How AI Learns]('+src+') | '+f['length']+' |','[How AI Learns]('+src+') | '+length+' |')
   if not f.get('learningLoop'):
    f['previousReviewKey']=f['reviewKey']
    f['reviewKey']='learningLoopDone'
    f['beforeLearningLoop']={k:f[k] for k in ('jumps','editLog','oldLength','timeline','length','layoutVersion','revised')}
    f['oldLength']=f['length']
    f['timeline']=[]
    f['editLog']=[[11,11,'Basketball adjustment',12.4,before],[20.38,59,'Loop moves before setup',5.52,before],[26,72,'Prediction and correction',28.6,before],[54.65,23,'Model and data together',16.81,before],[95.34,101,'Prediction in pretraining',5.38,before],[116.8,129,'Go straight to instruction tuning',3.16,before]]
    f['learningLoop']=True
   if not f.get('learningPauses'):
    prior='understand-ai/numbers/learn-prior-08735758.mp4'
    assert r.sha(E/prior).startswith('08735758af6d')
    f['beforeLearningPauses']={k:f[k] for k in ('jumps','editLog','oldLength','length','layoutVersion','revised','reviewKey')}
    f.update(learningPauses=True,previousReviewKey=f['reviewKey'],reviewKey='learningPausesDone',oldLength='3:02',
             editLog=[[71.167,71.167,'Pause after the data examples',1,prior],[75.6,74.6,'Remove the repeated loop',6.2,prior],[152.2,157.4,'Pause for the warning before the math example',1,prior]])
   f.update(length=length,vtt=cap.read_text(),poster=pic(r.grab(movie,16.5)))
   title=transcript.read_text().splitlines()[0]
   save(transcript,title+'\n\n'+'\n\n'.join(clock(a)+'   '+' '.join(w.split()) for a,b,w in cues)+'\n')
  if i==26:
   assert cap.read_text()==vary_pauses.captions(old)
   length=clock(round(m['seconds']))
   md=md.replace('[Why Answers Vary]('+src+') | '+f['length']+' |','[Why Answers Vary]('+src+') | '+length+' |')
   if not f.get('varyHolds'):
    f['beforeHolds']={k:f[k] for k in ('jumps','editLog','timeline','length','layoutVersion','revised','reviewKey')}
    f.update(varyHolds=True,previousReviewKey=f['reviewKey'],reviewKey='varyHoldsDone')
    a,b=[x/30 for x in vary_pauses.pauses]
    assert b<f['timeline'][0][0]
    f['timeline']=[[a,a,1],[b,b,1]]+f['timeline']
    f['editLog']=[[a,a,'Pause before the first point',1,before],[b+1,b,'Pause after temperature',1,before]]+[[vary_pauses.shifted(t),*row] for t,*row in f['editLog']]
    for jump in f['beforeNumbers']['jumps']:jump[0]=vary_pauses.shifted(jump[0])
   if not f.get('varyPair'):
    f['beforePair']={k:f[k] for k in ('jumps','layoutVersion','revised','reviewKey')}
    f.update(varyPair=True,previousReviewKey=f['reviewKey'],reviewKey='varyPairDone')
   f.update(length=length,vtt=cap.read_text())
   title=transcript.read_text().splitlines()[0]
   save(transcript,title+'\n\n'+'\n\n'.join(clock(a)+'   '+' '.join(w.split()) for a,b,w in cues)+'\n')
  if i==22:
   assert cap.read_text()==transformer_cut.captions(old)
   length=clock(round(m['seconds']))
   md=md.replace('[Transformer]('+src+') | '+f['length']+' |','[Transformer]('+src+') | '+length+' |').replace('index.html?lesson=22&at=24','index.html?lesson=22&at=76')
   if not f.get('contextNarration'):
    f['beforeNarration']={k:f[k] for k in ('jumps','editLog','timeline','length','oldLength','layoutVersion','revised','reviewKey','beforeNumbers')}
    f['beforeNumbers']=dict(f['beforeNumbers'],jumps=[[0,'Essay exchange'],[30.16,'Light'],[42.4,'Cat or milk?'],[58.44,'One word at a time'],[99.63,'Transition to parallel reading'],[116.24,'Attention'],[128.87,'Transformation'],[138.81,'Compare light'],[147.4,'Compare pronouns'],[154,'Bus example'],[161.74,'Word order'],[184.11,'Position numbers'],[196.45,'Closing message']])
    f.update(contextStory=True,contextNarration=True,previousReviewKey=f['reviewKey'],reviewKey='contextNarrationDone',
             oldLength=clock(259),timeline=[],editLog=[[20.04,22.3,'Introducing context',6.7,before],[58.44,74.55,'Running summary',7.45,before],[84.65,98.26,'Why the paper mattered',14.98,before],[113.12,124,'Two steps from the paper',3.12,before],[138.81,154,'Return to the examples',2.23,before],[161.74,213,'Word order',11.38,before]])
   if not f.get('singlePositionExample'):
    f.update(singlePositionExample=True,previousReviewKey=f['reviewKey'],reviewKey='singlePositionExampleDone')
   md=md.replace('Resume with Transformer](index.html?lesson=22&at=76)','Review Transformer](index.html?lesson=22&at=0)')
   html=html.replace('Transformer is in narration review.', 'Transformer is ready for review with the approved narration and revised animation.')
   f.update(length=length,vtt=cap.read_text())
   title=transcript.read_text().splitlines()[0]
   save(transcript,title+'\n\n'+'\n\n'.join(clock(a)+'   '+' '.join(w.split()) for a,b,w in cues)+'\n')
  if i==20:
   from tokens_cut import captions, START, DROP
   assert cap.read_text()==captions(old)
   delta=DROP/30
   length=clock(round(m['seconds']))
   md=md.replace('[Tokens]('+src+') | '+f['length']+' |','[Tokens]('+src+') | '+length+' |')
   if not f.get('tokensOverview'):
    f['tokensOverview']=True
    f['previousReviewKey']=f['reviewKey']
    f['reviewKey']='tokensOverviewDone'
    f['editLog'].append([START/30,START/30,'Skip the tokenization recap',delta,before])
    for jump in f['beforeNumbers']['jumps']:
     if jump[0]>=START/30:jump[0]=round(jump[0]-delta,3)
     if jump[1]=='Send the question':jump[0]=132.3
    offset=sum(b-a-gap for a,b,gap in f['timeline'])
    f['timeline'].append([START/30+offset,START/30+offset+delta,0])
   if f.get('reviewKey')=='tokensOverviewDone':
    f.update(previousReviewKey=f['reviewKey'],reviewKey='tokensResponseDone')
   f.update(length=length,vtt=cap.read_text())
   title=transcript.read_text().splitlines()[0]
   save(transcript,title+'\n\n'+'\n\n'.join(clock(a)+'   '+' '.join(w.split()) for a,b,w in cues)+'\n')
  assert cap.read_text().strip()==f['vtt'].strip()
  text=' '.join(transcript.read_text().split())
  assert all(' '.join(words.split()) in text for a,b,words in cues)
  proofs.append(m)
  done=f.get('numberReview') and f.get('spaceInstalled')
  assert f['src'] in (before,src)
  assert f['installedSha256']==r.sha(installed(i))==m['sha256' if done else 'prior']
  if not f.get('numberReview'):
   f['beforeNumbers']={k:f.get(k) for k in ('src','installedReview','previousReviewKey','layoutComparison','layoutVersion','jumps','reviewKey','revised','oldLength','snapshotTime','captionRoom','captionLines')}
  if not done:
   snap=snaps[0]
   if i not in (19,20,22,26):f.update(previousReviewKey=f['beforeNumbers']['reviewKey'],reviewKey='numberReviewDone')
   f.update(numberReview=True,spaceReview=True,spaceInstalled=False,src=src,installedReview=before,
            layoutComparison=sheet,layoutVersion=m['sha256'][:12],snapshotTime=snap,
            captionRoom=True,captionLines=[[0,m['seconds'],1]],
            pic=pic(r.grab(movie,snap)),revised=desc,jumps=points)
  lines.append(f'<section id="lesson-{i}"><h2>{names[i]}</h2><p>{escape(desc)}</p>')
  for t in sorted(snaps):
   lines.append('<div class="row">')
   priorTime=round(t+delta,3) if i==20 and t>=START/30 else t
   if i==26:
    for j,p in reversed(list(enumerate(vary_pauses.pauses))):
     priorTime-=min(1,max(0,priorTime-(p/30+j)))
   if i==22:priorTime={24.97:25,37.6:37.9,52.58:57.3,64.9:81.5,70.88:89.6,83.97:96.8,98.58:110.4,112.13:122,115.7:130,127.89:140,133.48:147,146.94:173,153.53:192,176.6:219,187.64:235.9,191.54:246,202:254}[t]
   if i==19:priorTime={16.5:14,39.3:84,46:92,60:29,70.8:42,86.0:58.5,93.8:92,119.5:137,145.8:165,153.2:174,157.8:178,166.4:187,174.0:194.7}[t]
   for path,tag,href in [(old,'Earlier' if done else 'Installed',before+f'#t={priorTime}'),(movie,'Installed' if done else 'Review',f'index.html?lesson={i}&at={t}')]:
    at=priorTime if path==old else t
    lines.append(f'<a href="{escape(href)}">{tag} · {clock(at)}<img loading="lazy" src="{pic(r.grab(path,at),640)}" alt="{tag} frame at {clock(at)}"></a>')
   lines.append('</div>')
  lines.append('<a href="#top">All six lessons ↑</a></section>')
  md=md.replace(before.removesuffix('.mp4')+'.',src.removesuffix('.mp4')+'.')
  print('Prepared',i,flush=True)
 lines.append('</html>\n')
 html=html.replace(raw,json.dumps(obj,ensure_ascii=False).replace('</','<\\/'),1)
 html=html.replace("['Understand AI','understand-layout-visuals.html#lesson-26']","['Understand AI','understand-numbers-visuals.html']")
 html=html.replace("return d.learningLoop?'New animation'", "return d.contextStory?'Story review':d.learningLoop?'New animation'")
 html=html.replace("d.spaceReview?(d.learningLoop?", "d.spaceReview?(d.contextStory?'From the cat example to the Transformer':d.learningLoop?")
 html=html.replace("return d.contextStory?", "return d.varyHolds?'Pacing review':d.contextStory?")
 html=html.replace("d.spaceReview?(d.contextStory?", "d.spaceReview?(d.varyHolds?'Two one-second pauses':d.contextStory?")
 html=html.replace("return d.varyHolds?", "return d.varyPair?'Numbering review':d.varyHolds?")
 html=html.replace("d.spaceReview?(d.varyHolds?", "d.spaceReview?(d.varyPair?'Sampling and Temperature':d.varyHolds?")
 html=html.replace('7 published · 14 shipped locally · 32 review cuts','6 published · 14 shipped locally · 33 review cuts')
 html=html.replace('Five numbering reviews','Six numbering reviews')
 html=html.replace('Review How AI Learns, Tokens, Transformer, How AI Answers and Why Answers Vary. The other five videos are unchanged.',
                   'Review the opener, How AI Learns, Tokens, Transformer, How AI Answers and Why Answers Vary. The other four videos are unchanged.')
 html=html.replace('10 published · 16 shipped locally · 27 review cuts','6 published · 14 shipped locally · 33 review cuts')
 html=html.replace('Eight published, two shipped locally','Six numbering reviews')
 html=html.replace('The opener through Vector Space are published with slim footers. How AI Answers and Why Answers Vary are queued for batch deployment.',
                   'Review the opener, How AI Learns, Tokens, Transformer, How AI Answers and Why Answers Vary. The other four videos are unchanged.')
 html=html.replace("films.filter(d=>d.g===group))over.append(choice", "films.filter(d=>d.g===group&&(group!=='Understand AI'||d.numberReview)))over.append(choice")
 md=md.replace('[View frames](understand-footer-visuals.html) · [Section notes](understand-ai/second/REVIEW.md)',
               '[Start the five numbering reviews](index.html?lesson=19&at=24) · [Compare frames](understand-numbers-visuals.html) · [Review notes](understand-ai/numbers/README.md) · [Earlier section notes](understand-ai/second/REVIEW.md)')
 md=md.replace('[Start the five numbering reviews](index.html?lesson=19&at=24)','[Start the six numbering reviews](index.html?lesson=17&at=55)')
 total=sum(f['vtt'].count('-->') for f in obj['films'])
 md=md.replace('How AI Learns awaits fresh narration.','[Review the new How AI Learns animation](index.html?lesson=19&at=0).')
 html=html.replace('How AI Learns awaits fresh narration. Review Transformer,','Review the rebuilt How AI Learns, Transformer,')
 html=html.replace("return d.numberReview?'Numbering review'", "return d.learningLoop?'New animation':d.numberReview?'Numbering review'")
 html=html.replace("d.spaceReview?(d.numberReview?'Numbered teaching points'", "d.spaceReview?(d.learningLoop?'New narration and lesson order':d.numberReview?'Numbered teaching points'")
 html=html.replace("const resolved=(d.tokensOverview", "const resolved=(d.learningLoop&&o.id==='19-Try a trim')||(d.tokensOverview")
 html=html.replace("for(const [at,name] of d.beforeNumbers.jumps)", "for(const [at,name] of (d.learningLoop?[[0,'Opening'],[65.5,'Gather data'],[20.6,'Training loop'],[23.5,'Guess, Check, Adjust'],[158,'Check the math'],[163,'Fixed weights']]:d.beforeNumbers.jumps))")
 html=html.replace("[158,'Check the math'],[163,'Fixed weights']","[154.5,'Check the math'],[158.8,'Fixed weights']")
 html=html.replace("d.learningLoop?'New narration and lesson order'","d.learningLoop?'Pacing and the final example'")
 for priorTotal in ['2,481','2,472','2,473','2,483']:
  md=md.replace(priorTotal+' English cues',f'{total:,} English cues')
  html=html.replace(priorTotal+' English cues',f'{total:,} English cues')
 html=html.replace('2,472 English cues',f'{total:,} English cues')
 html=html.replace("const resolved=(d.vectorCut", "const resolved=(d.tokensOverview&&o.id==='20-narration-157')||(d.vectorCut")
 html=html.replace('for(const [now,old,label,sec] of d.editLog)', 'for(const [now,old,label,sec,priorClip] of d.editLog)').replace('original.href=((d.probabilityDetail||d.tokensDetail||d.embeddingsDetail)?d.priorReview:d.previous)', 'original.href=(priorClip||((d.probabilityDetail||d.tokensDetail||d.embeddingsDetail)?d.priorReview:d.previous))')
 assert sheet in md and sheet in html
 save(H/'manifest.json',json.dumps(proofs,indent=2)+'\n')
 save(E/sheet,'\n'.join(lines))
 seconds=sum(int(m)*60+int(s) for m,s in [f['length'].split(':') for f in obj['films']])
 md=md.replace('2 hours 40 minutes',f'{seconds//3600} hours {round(seconds%3600/60)} minutes')
 save(docs,md)
 save(index,html)
if __name__=='__main__':update()
