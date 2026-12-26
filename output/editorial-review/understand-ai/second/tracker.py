"""Point the local review player at verified second cuts. Run after rebuild.py."""
from rebuild import *
from html import escape
from copy import deepcopy
import base64,io
def clock(t):return '%d:%02d'%divmod(int(t),60)
def pic(image,width=784):
 stream=io.BytesIO();image.resize((width,width*9//16),Image.Resampling.LANCZOS).save(stream,'JPEG',quality=88,optimize=True)
 return 'data:image/jpeg;base64,'+base64.b64encode(stream.getvalue()).decode()
def replace_file(p,s):
 new=W/(p.name+'.stage')
 new.write_text(s)
 new.replace(p)
def update():
 path=E/'index.html';html=path.read_text();raw=html.split('cuts}=',1)[1].splitlines()[0][:-1];obj=json.loads(raw)
 for rule in obj['summary']:
  if rule[0]=='Visual storytelling' and 'Center and enlarge' not in rule[1]:
   rule[1]+=' Center and enlarge a single example. Move it up as new content arrives and keep the important details clear of captions and controls.'
  if rule[0]=='Pacing' and 'closing graphic' not in rule[1]:
   rule[1]+=' Match the closing graphic to the narration word for word, in order, before the silent URL outro.'
 sheet=E/'understand-ai-visuals.html';layout=sheet.read_text()
 cards=[];proof=[]
 review=['# Understand AI · Revised review cuts','[Open the tracker](../../index.html?lesson=17&revision=second) · [Compare frames](../../understand-ai-visuals.html) · [Verification](manifest.json)',
 'These local cuts start from the ten published animation projects. Probability & Prediction now skips the history passage. Tokens skips three examples and matches the spoken close. Embeddings separates drink ratings from learned values. All three cuts have updated captions and transcripts. The earlier review cuts and published videos remain available in the tracker.',
 'The section uses the original artwork, navy title bars and a single silent URL outro. The persistent second navigation strip and decorative checkerboard are gone. Ordinary examples appear as complete thoughts. Tokenization and generation still show individual pieces.',
 'Use the scene buttons for the revised visuals. Existing personal notes and decisions keep their original identifiers. Each revised video has its own review checkbox.']
 for key,(desc,points,snaps) in json.loads((B/'guide.json').read_text()).items():
  i=int(key);d,w,prior,out=files(i);f=obj['films'][i-1]
  # Keep archived comparisons from overwriting newer cuts or their transcripts.
  archived=f.get('spaceReview') or f.get('spaceInstalled')
  if archived:
   f=deepcopy(f)
   f['previous']=os.path.relpath(src(i),E)
   f['queued']=False
  master=d/'review-v2.mp4'
  record=B/(out.stem+'.json')
  if i in (18,20,21):
   prior=out
   out=B.parent/{18:'probability-detail',20:'tokens-detail',21:'embeddings-rows'}[i]/prior.name
   master=d/'review-v3.mp4'
   if i==21:prior,master=B.parent/'embeddings-detail'/prior.name,d/'review-v4.mp4'
   record=out.parent/'manifest.json'
  info=json.loads(record.read_text());proof.append(info)
  assert info['sha256']==sha(out) and info['source']==sha(src(i)) and info['master']==sha(master)
  if i==18:
   assert info['prior']==sha(prior)
   f.update(length='2:21',vtt=out.with_suffix('.en.vtt').read_text(),timeline=[[22.3,44.1,0]],editLog=[[22.3,22.3,"Skip the history passage",21.8]],probabilityDetail=True)
   f.pop('pending',None)
  if i==20:
   assert info['prior']==sha(prior)
   # Existing feedback uses the published clock. Edit history compares the last review.
   f.update(length='2:54',oldLength='3:16',vtt=out.with_suffix('.en.vtt').read_text(),tokensDetail=True,
            timeline=[[78,85.1,0],[92.2225,93.75583333333333,0],[94.5+46/30,100.8+46/30,0],[125.1+46/30,134.1+46/30,0],[135.7025,140.36916666666667,0]],
            editLog=[[78,78,'Skip basketball',7.1],[87.4,94.5,'Skip the web address',6.3],[111.7,125.1,'Skip the street address',9]])
  if i==21:
   assert info['prior']==sha(prior)
   (_,start,_),(_,_,_),(a,b,_)=info['cuts']
   earlierDrop=20932/48000
   f.update(length='3:03',oldLength='3:09',vtt=out.with_suffix('.en.vtt').read_text(),embeddingsDetail=True,embeddingsRows=True,
            captionLines=[[79.9,106,23.2],[109,120,12.2],[120,124.9,41.7],[124.9,159.5,50],[159.5,171,21.9],[171,179,12.2]],
            timeline=[[0,start,0],[44.1025,46.8025,0],[a+.2,b+.2,0]],
            editLog=[[0,0,'Start with “AI converts”',start-earlierDrop],[a-start-2.5,a-earlierDrop-2.5,'Go straight to the two rows',b-a]])
  if archived:
   f.update(vtt=out.with_suffix(".en.vtt").read_text(),length=clock(round(info["seconds"])))
  elif i in (18,20,21):
   trFile=E/'transcripts'/f'{i}.txt'
   lines=[trFile.read_text().splitlines()[0]]+[clock(int(a))+'   '+' '.join(line.split()) for a,b,line in rows(f['vtt'])]
   replace_file(trFile,'\n\n'.join(lines)+'\n')
  assert info['captions']==sha(out.with_suffix('.en.vtt')) and f['vtt'].strip()==out.with_suffix('.en.vtt').read_text().strip()
  tr=f['vtt'] if archived else (E/'transcripts'/f'{i}.txt').read_text()
  for a,b,line in rows(f['vtt']):assert ' '.join(line.split()) in ' '.join(tr.split()),(i,line)
  assert f['previous']==os.path.relpath(src(i),E)
  f.update(priorReview=str(prior.relative_to(E)),src=str(out.relative_to(E)),reviewKey='understandVisualDone',revised=desc,jumps=points,snapshotTime=int(snaps[1]))
  if i==21:f["reviewKey"]="embeddingsRowsDone"
  if i==18:f["reviewKey"]="probabilityDetailDone"
  items=[]
  for j,t in enumerate(snaps):
   img=pic(grab(out,t))
   if j==0:f['poster']=img
   if j==1:f['pic']=img
   items.append(f'<a target="_blank" rel="noopener" href="{f["src"]}#t={t}" aria-label="Play video {i} from {clock(t)}"><div><img src="{img}" alt=""></div>▶ &nbsp;{clock(t)}</a>')
  if i==20:
   f['reviewKey']='tokensDetailDone'
   f['pending']['time']=123
   f['pending']['pic']=pic(grab(out,123.6))
   f['pending']['copy']='“In this tokenizer” is visible above cat → 4719. The original narrator says “Here, the tokenizer converts the written word cat to ID 4719.” A separate voice pickup could make it explicit that another tokenizer can assign a different number.'
  cards.append(f'<section><h2><b>{i}</b><span>{escape(f["title"])}</span></h2><div class="grid">{"".join(items)}</div></section>')
  review.extend([f"### [{f['title']}]({os.path.relpath(out,B)}) · {f['length']}",desc,' · '.join(f'[{clock(t)} {name}]({os.path.relpath(out,B)}#t={t})' for t,name in points),f'[Captions]({os.path.relpath(out.with_suffix(".en.vtt"),B)}) · [Transcript](../../transcripts/{i}.txt) · [Earlier cut]({os.path.relpath(prior,B)})'])
  if f.get('queued'):
   review.append(f"Shipped locally in `{f['localRelease'][:8]}` and queued for batch deployment. Installed SHA-256 `{info['sha256']}`.")
 assert len(proof)==10
 layout=layout[:layout.index('<section>')]+''.join(cards)+layout[layout.index('</main>'):]
 html=html.replace(raw,json.dumps(obj,ensure_ascii=False).replace('</','<\\/'),1)
 # Move applied suggestions into the existing history. Keep personal edits and undecided opt-ins.
 html=html.replace('// Independent notes on the current Understand AI review cuts. Earlier decisions keep their IDs.', '// Original style notes. The second cuts retain earlier decisions and archive completed items.')
 html=html.replace(" film.items.unshift({film,at,time:clock(at),label,text,call,id:'style-understand-'+i+'-'+at});",""" const item={film,at,time:clock(at),label,text,call,id:'style-understand-'+i+'-'+at};
 if(film.reviewKey==='understandVisualDone'&&call!=='Optional change')priorItems.get(i).push(item);
 else film.items.unshift(item);""")
 if '// Resolved in the new animation' not in html:
  html=html.replace('const all=[...sectionItems',"""// Resolved in the new animation. The heads explanation and the three columns now appear on screen.
for(const i of [18,26]){
 const d=films[i-1];
 if(d.reviewKey!=='understandVisualDone')continue;
 const resolved=i===18?'18-Teaching point':'26-narration-26';
 priorItems.get(i).push(...d.items.filter(o=>o.id===resolved));
 d.items=d.items.filter(o=>o.id!==resolved);
}
const all=[...sectionItems""")
 html=html.replace("const styleCue=startParams.has('at')&&films[startLesson-1]?.items.find(o=>o.id==='style-understand-'+startLesson+'-'+startTime);","""const styleCue=startParams.has('at')&&startLesson>=17&&startLesson<=26&&(understandStyle.some(([i,t])=>i===startLesson&&t===startTime)||films[startLesson-1]?.jumps.some(([t])=>t===startTime));""").replace('openFilm(startLesson,styleCue?styleCue.at:null);','openFilm(startLesson,styleCue?startTime:null);')
 html=html.replace("understand-ai-style-visuals.html#lesson-","understand-ai-revised-visuals.html#lesson-")
 html=html.replace('Style review · Compare course, tracker and phone views ↗','Compare the earlier and revised scenes ↗')
 html=html.replace("d.detail?'What changed after your review':'What changed'", "d.detail?'What changed after your review':d.reviewKey==='understandVisualDone'?'Revised animation':'What changed'")
 html=html.replace("over.append(el('span',group+' · Review cuts'))","over.append(el('span',group+(group==='Understand AI'?' · Revised animations':' · Review cuts')))")
 if 'All 18 visual recommendations' not in html and not any(d.get('layoutVersion') for d in obj['films'][16:26]):
  pos="   for(const d of films.filter(d=>d.g===group))over.append"
  html=html.replace(pos,"   if(group==='Understand AI')over.append(el('p','All 18 visual recommendations are in the revised animations. Each scene guide links to the earlier review and the published version.'));\n"+pos)
 replace_file(B/'manifest.json',json.dumps(proof,ensure_ascii=False,indent=2)+'\n')
 replace_file(B/'REVIEW.md','\n\n'.join(review)+'\n')
 replace_file(sheet,layout)
 replace_file(path,html)
 print('Updated',len(proof),'lessons and verified',sum(i['cues'] for i in proof),'cues')
if __name__=='__main__':update()
