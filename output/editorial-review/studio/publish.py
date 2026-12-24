from build import *
from guide import guide
import base64,html
def pic(img):
 b=io.BytesIO();img.resize((848,477)).save(b,'JPEG',quality=87,optimize=True)
 return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def hm(t):return '%d:%02d'%divmod(int(t),60)
def rendergroup(nums,data):
 key=group(nums[0]);sheet=E/(key+'-visuals.html');out=E/key
 if not (S/sheet.name).exists():shutil.copy2(sheet,S/sheet.name)
 base=(S/sheet.name).read_text()
 cards=[];log=[];ma=[]
 for i in nums:
  f=data['films'][i-1];info=json.loads((S/f'qa{i}.json').read_text());ma.append(info)
  assert dst(i).exists() and sha(dst(i))==info['sha256'] and vtt(i)==dst(i).with_suffix('.en.vtt').read_text()
  desc,points,snaps=guide[i]
  f.update(previous=f['src'],src=str(dst(i).relative_to(E)),vtt=vtt(i),length=hm(round(info['seconds'])),revised=desc,
    jumps=[[int(mapped(i,t)),msg] for t,msg in points],timeline=[[a/48000,b/48000,d/48000] for a,b,d in changes(i)],round2=True)
  items=[]
  for j,t in enumerate(snaps):
   t=round(mapped(i,t),2)
   im=grab(dst(i),t);srcpic=pic(im)
   if j==0:f['poster']=srcpic
   if j==1:f["pic"]=srcpic;f["snapshotTime"]=int(t)
   items.append(f'<a target="_blank" rel="noopener" href="{f["src"]}#t={t}" aria-label="Play video {i} from {hm(t)} in a new tab"><div><img src="{srcpic}" alt=""></div>▶ &nbsp;{hm(t)}</a>')
  cards.append(f'<section><h2><b>{i:02}</b><span>{html.escape(f["title"])}</span></h2><div class="grid">{"".join(items)}</div></section>')
  log.append('### ['+f['title']+']('+dst(i).name+') · '+f['length']+'\n\n'+desc+'\n\n'+' · '.join(hm(t)+' '+name for t,name in f['jumps'])+'\n\n[English captions]('+dst(i).with_suffix('.en.vtt').name+')')
 base=base[:base.index('<section>')]+''.join(cards)+base[base.index('</main>'):]
 base=re.sub('<nav><strong>.*?</strong>',f'<nav><strong>{len(nums)} review cuts · {len(nums)*3} frames</strong>',base).replace('play the original scene','play the revised scene')
 sheet.write_text(base)
 (out/'manifest.json').write_text(json.dumps(ma,indent=2,ensure_ascii=False))
 (out/'REVIEW.md').write_text('# '+f['g']+' · Review cuts\n\n[Open tracker](../index.html) · [Compare frames](../'+sheet.name+') · [Edit and verification records](manifest.json)\n\nLocal review copies. The published course is unchanged. These checks cover file decoding, synchronized English captions, audio alignment, selected scenes and transitions. A continuous editorial watch-through remains. Timing in personal notes may refer to the previous cuts.\n\n'+'\n\n'.join(log)+'\n')
 print(key,len(ma),sum(a['cues'] for a in ma),flush=True)
def update(top):
 global h
 data=meta(h)
 assert 26<=top<=53
 for l,r in [(17,26),(27,34),(35,43),(44,51),(52,53)]:
  if r<=top:rendergroup(range(l,r+1),data)
 data['first']=[r for r in data['first'] if r[0]>top]
 data['summary'][-1][1]=f'The first {top} videos have review cuts. The scene buttons use the updated timing. Earlier personal notes retain the original times. Review includes caption checks, selected playback and visual comparisons. Student testing is still open.'
 for d in data['films'][:16]:
  assert (E/d['src']).with_suffix('.en.vtt').read_text().strip()==d['vtt'].strip()
  with av.open(str(E/d['src'])) as c:d['length']=hm(round(c.streams.video[0].frames/30))
 from refresh import prepare,inject
 if top==53:prepare(data,pic)
 h=h.replace(h.split('cuts}=',1)[1].splitlines()[0][:-1],json.dumps(data,ensure_ascii=False).replace('</','<\\/'),1)
 h=h.replace('const plan=sectionPlans.get(item.label);','if(films.some(d=>d.g===item.label&&d.round2))return [];const plan=sectionPlans.get(item.label);')
 h=h.replace('let narrationOnly=false;',"""// Store choices under their original IDs. A review cut never checks itself off.
for (const d of films.filter(d=>d.round2)){
 const retired=[],remaining=[];
 for(const o of d.items){
   const resolved=(o.id.startsWith('plan-')&&o.id!=='plan-companion-52-quiz')||
      (o.label==='Narration'&&(o.call==='Recommended change'||d.i>=52))||
      (o.label==='Trim'&&(o.call==='Recommended change'||d.i>=52))||
      ['Teaching point','Visual direction','Pacing'].includes(o.label);
   if(resolved){retired.push(o);continue}
   const newTime=t=>Math.max(0,Math.floor(t+d.timeline.reduce((u,[a,b,gap])=>u+(t<a?0:gap-Math.min(t-a,b-a)),0)+.001));
   if(o.time){o.time=o.time.replace(/(\\d+):(\\d\\d)/g,(_,m,s)=>clock(newTime(+m*60 + +s)));o.at=newTime(o.at)}
   remaining.push(o);
 }
 if(!films.some(p=>p.i<d.i&&p.g===d.g)){
   retired.push(sectionPlans.get(d.g),sectionNotes[groups.indexOf(d.g)]);
 }
 priorItems.set(d.i,retired.filter(Boolean));d.items=remaining;
}
let narrationOnly=false;""")
 h=h.replace("if(d.i===16){","""if(d.round2){
   const old=el('a','Compare with the previous video ↗');old.href=d.previous;old.target='_blank';old.rel='noopener';pane.append(old);
 }
 if(d.i===16){""")
 h=h.replace('The published course is unchanged.','The Start Smarter edits have been pushed.').replace(" if(active.length){",""" for(const group of new Set(films.filter(d=>d.round2).map(d=>d.g))){
   over.append(el('span',group+' · Review cuts'));over.lastChild.className='tag';
   for(const d of films.filter(d=>d.g===group))over.append(choice(d.i,d.jumps[0][0],d.revised));
 }
 if(active.length){""")
 h=h.replace('<p id="error"', '<details id="read"><summary>Video transcript</summary><div id="spoken" role="group" aria-label="Select a line to play from that time"></div></details><p id="error"')
 h=h.replace('</style>',"""#read{margin-bottom:12px}#read summary{font-weight:700;cursor:pointer;color:#075b57;padding:5px 0}#spoken{max-height:240px;overflow:auto;border-radius:8px;background:white}#spoken button{width:100%;display:grid;grid-template-columns:52px 1fr;text-align:left;background:none;border:none;font-size:15px;line-height:1.4;padding:10px;color:#18324a}#spoken button[aria-current=true]{background:#d3f4e7}#spoken small{font-weight:750;color:#096556}</style>""")
 h=h.replace(" box.value=mem[d.i]",r""" const spoken=$('#spoken');spoken.replaceChildren();spoken.scrollTop=0;
 for(const cue of d.vtt.trim().split(/\r?\n\r?\n/).slice(1)){
   const [times,...words]=cue.split(/\r?\n/);
   const [a,b]=times.split(' --> ').map(x=>x.split(':').reduce((v,n)=>v*60+Number(n),0));
   const btn=button('','line',()=>{v.currentTime=a;v.play().catch(()=>{})});
   btn.append(el('small',clock(a)),el('span',words.join(' ')));btn.dataset.from=a;btn.dataset.to=b;spoken.append(btn);
 }
 v.onseeking=()=>highlight();v.addEventListener('timeupdate',highlight);
 box.value=mem[d.i]""")
 h=h.replace('function openFilm(i,at=',"""function highlight(){
 const time=v.currentTime;
 for(const btn of $('#spoken').children){
   const active=+btn.dataset.from<=time&&+btn.dataset.to>time;
   if(active!==btn.hasAttribute('aria-current')){if(active)btn.setAttribute('aria-current','true');else btn.removeAttribute('aria-current')}
 }
}
function openFilm(i,at=""")
 from polish import polish,catalog
 h=polish(h)
 if top==53:
  h=inject(h)
  catalog(data)
 assert len(meta(h)['films'])==53
 original=(E/'index.html').read_bytes()
 assert hashlib.sha256(original).hexdigest() in [sha(S/'original.html'),(S/'last').read_text() if (S/'last').exists() else '']
 new=S/'ready.html';new.write_text(h);new.replace(E/'index.html');(S/'last').write_text(sha(E/'index.html'))
if __name__=='__main__':update(int(sys.argv[1]))
