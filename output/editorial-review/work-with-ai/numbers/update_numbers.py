"""Refresh the Work With AI review queue without changing the installed lessons."""
from build import HERE, base, p, times
from work_review import clock,pic,grab,escape
import json
guide={
 8:('The opening monitor zooms in on “How do you work with AI?” and splits into two screens showing C and A+. The student chats appear after the camera example. The original question cards still follow the three animated question marks at 1:03.',
    [(6,'Monitor zoom'),(8,'How do you work with AI?'),(10,'Same tool'),(11.5,'C and A+'),(13.1,'Camera example'),(51,'Student comparison'),(57,'Give it a clear goal'),(59,'Check the answer'),(63,'Three questions'),(66,'Where could AI help?'),(70,'Great answers'),(74,'Better answers')],[6.7,8.3,11.6,13.4,55.5,60.6,63,74]),
 9:('The four strengths appear in order and keep their numbers through each example. In the trip example, arrows connect the supporting actions. Checkmarks identify the closing reminders.',
    [(35,'Four strengths'),(41.4,'1 · Reshape your material'),(51,'Study guide'),(59,'2 · Explore possibilities'),(72,'3 · Find what matters'),(88,'4 · Work through problems'),(96,'Steps and options'),(101,'Trip on a budget'),(127,'Your judgment')],[39,51,64,82,98.5,103,129]),
 10:('The three design choices use the same yellow circles as the other lessons. The apps remain unnumbered so the comparison does not suggest a ranking.',
     [(53.5,'1 · Training'),(57,'2 · Features'),(59,'3 · Uncertainty')],[54,60]),
 11:('Library, Search and AI label the time comparison. The yellow circles identify the four qualities of a good question and stay with each example.',
     [(51,'Time comparison'),(74,'1 · Open-minded'),(88,'Homework'),(93,'2 · Specific'),(102,'Basketball'),(118,'3 · On target'),(131,'First period'),(140,'4 · Open-ended'),(147,'Debate team')],[54,89.8,108,137,151]),
 12:('The illustrations and prompts sit lower under all four numbered headings. Check the full Cold War prompt at 2:19. The headings, narration and one-second pauses stay in place.',
     [(11,'Teacher and friend'),(37,'1 · Share your situation'),(59,'Essay prompt'),(62,'2 · Give it the material'),(87,'Draft and assignment'),(90,'3 · Describe the answer you want'),(119,'Lacrosse caption'),(122,'4 · One job at a time'),(139,'Cold War prompt'),(151,'Thesis first'),(158,'Recap'),(170,'All four moves')],[11.7,59,87,119,139,151,171]),
 13:('The diagram shows five sources of context. The narrator then introduces three tools. Their numbers start with Personalization and stay with the coding, pickup truck and summer job examples.',
     [(81,'Five sources'),(99.8,'Three optional tools'),(101,'1 · Personalization'),(114,'Coding preference'),(116.5,'2 · Saved memory'),(128,'Pickup truck'),(132,'3 · Projects'),(142,'Summer job')],[99.9,106,114,119,129,136,142,148]),
 14:('The three steps now use the same yellow circles in the overview and the examples. Read, Understand and Validate stay on the checklist under Quick review. Dig Deeper stays visible throughout step 2.',
     [(35,'Three steps'),(54,'Overview'),(59,'1 · Quick review'),(85,'Checklist'),(103,'2 · Dig Deeper'),(110,'Match the check to the task'),(146,'Challenge the answer'),(171,'3 · Make your move')],[37,54,85,110,145,178]),
 15:('The four moves use yellow circles from the introduction through the examples. The number travels with the heading when Iterate with AI moves to the top of the screen.',
     [(32,'Four moves'),(35,'1 · Thought partner'),(60,'Student follow-up'),(77,'2 · Learn with AI'),(107,'Lawn care'),(112,'3 · Find a place to start'),(150.5,'4 · Iterate with AI'),(164,'First round'),(186,'Later round')],[33.6,39,60,80,118,151,164,186])
}

def save(path,content):
 stage=path.with_suffix('.stage')
 stage.write_text(content)
 stage.replace(path)

def update():
 index=p.E/'index.html'
 html=index.read_text()
 raw=html.split('cuts}=',1)[1].splitlines()[0][:-1]
 obj=json.loads(raw)
 docs=p.E/'Review-cuts.md'
 md=docs.read_text()
 sheet='work-numbers-visuals.html'
 head=(p.E/'start-numbers-visuals.html').read_text().split('<h1')[0].replace('Start Smarter','Work With AI')
 lines=[head,'<h1 id="top">Work With AI · Numbered teaching points</h1>',
  '<p>Compare each scene at the same time. Select the right frame to play the installed or review cut in the tracker. The original audio and captions are unchanged.</p><nav>']
 names={i:escape(obj['films'][i-1]['title']) for i in guide}
 lines.extend(f'<a href="#lesson-{i}">{title}</a>' for i,title in names.items())
 lines.append('</nav>')
 checks={r['id']:r for r in json.loads((HERE/'manifest.json').read_text())}
 assert checks.keys()==guide.keys()==times.keys()
 for i,(desc,points,snaps) in guide.items():
  f=obj['films'][i-1]
  old=base(i);movie=HERE/old.name
  prior=str(old.relative_to(p.E));src=str(movie.relative_to(p.E))
  meta=checks[i]
  installed=f.get('numberReview') and f.get('spaceInstalled')
  assert f['src'] in (prior,src) and f['installedSha256']==meta['sha256' if installed else 'prior']
  assert p.sha(movie)==meta['sha256'] and p.sha(movie.with_suffix('.en.vtt'))==meta['captions']
  if not f.get('numberReview'):
   f['beforeNumbers']={k:f[k] for k in ('src','installedReview','previousReviewKey','layoutComparison','layoutVersion','jumps','reviewKey','revised','oldLength','snapshotTime')}
  snap={8:11.6,9:39,10:60,11:108,12:139,13:129,14:54,15:80}[i]
  if not installed:f.update(numberReview=True,spaceReview=True,spaceInstalled=False,src=src,installedReview=prior,
           previousReviewKey={8:'openerCardsDone',12:'numberReviewDone'}.get(i,f['beforeNumbers']['reviewKey']),
           reviewKey={8:'monitorIntroDone',12:'promptSpacingDone'}.get(i,'numberReviewDone'),
           layoutComparison=sheet,layoutVersion=meta['sha256'][:12],snapshotTime=snap,
           pic=pic(grab(movie,snap)),revised=desc,jumps=points)
  lines.append(f'<section id="lesson-{i}"><h2>{names[i]}</h2><p>{escape(desc)}</p>')
  for t in snaps:
   lines.append('<div class="row">')
   for path,tag,href in [(old,'Published',prior+f'#t={t}'),(movie,'Installed' if installed else 'Review',f'index.html?lesson={i}&revision=space&at={t}')]:
    lines.append(f'<a href="{escape(href)}">{tag} · {clock(t)}<img loading="lazy" src="{pic(grab(path,t),640)}" alt="{tag} frame at {clock(t)}"></a>')
   lines.append('</div>')
  lines.append('<a href="#top">All eight reviews ↑</a></section>')
  md=md.replace(prior.removesuffix('.mp4')+'.',src.removesuffix('.mp4')+'.')
  print('Prepared',i,flush=True)
 lines.append('</html>\n')
 rule=next(row for row in obj['summary'] if row[0]=='Number connected teaching points')
 note=' Standalone lists of questions, actions or sections can keep their own cards, colors and staggered reveals.'
 if note not in rule[1]:rule[1]+=note
 html=html.replace(raw,json.dumps(obj,ensure_ascii=False).replace('</','<\\/'),1)
 html=html.replace("['Work With AI','work-footer-visuals.html']","['Work With AI','work-numbers-visuals.html']")
 html=html.replace('18 published · 8 shipped locally · 27 review cuts','10 published · 8 shipped locally · 35 review cuts')
 html=html.replace('Work With AI · Published','Work With AI · Eight numbering reviews')
 html=html.replace('The opener and eight lessons are published with the slim footer. Thinking & Research includes both revised prompts. All nine videos and caption files were verified.',
 'Review the opener through Beyond the First Answer. Thinking & Research keeps its published cut because the tools are alternatives. The eight new cuts have separate checkmarks and retain your notes.')
 html=html.replace("}else if(d.workFooter&&d.spaceReview){","}else if(d.workFooter&&d.spaceReview&&!d.numberReview){").replace('if(d.localRelease&&!(d.workFooter&&d.spaceReview)){','if(d.localRelease&&!(d.workFooter&&d.spaceReview&&!d.numberReview)){')
 md=md.replace('lesson=8&revision=space&at=57','lesson=8&revision=space&at=6')
 if sheet not in md:
  md=md.replace('[View frames](work-footer-visuals.html)','[Start the eight numbering reviews](index.html?lesson=8&revision=space&at=57) · [Compare frames](work-numbers-visuals.html) · [Earlier footer comparisons](work-footer-visuals.html)')
 assert sheet in md and sheet in html
 save(p.E/sheet,'\n'.join(lines))
 save(docs,md)
 save(index,html)
if __name__=='__main__':update()
