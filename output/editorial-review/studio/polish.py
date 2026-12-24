from common import *
def polish(h):
 h=h.replace('o.label===\'Narration\'&&(o.call===\'Recommended change\'||d.i>=52)',"o.label==='Narration'&&(o.call==='Recommended change'||d.i>=52||o.id==='49-narration-125')")
 h=h.replace("films[i-1].notes[0][2],'',true","films[i-1].snapshotTime??films[i-1].notes[0][2],'',true")
 h=h.replace("The first 53 videos have review cuts.","All 53 videos have review cuts.")
 h=h.replace('Video transcript</summary><div id="spoken"', '''Video transcript</summary><div class="read-controls"><label><input id="follow" type="checkbox" role="switch" checked> Auto-scroll</label><a id="readfile" target="_blank" rel="noopener">Open text ↗</a></div><div id="spoken"''')
 h=h.replace('</style>',"""#spoken{position:relative;overscroll-behavior:contain;scrollbar-gutter:stable}#spoken button{cursor:pointer;border-radius:0}#spoken button:hover{background:#eff8f5}#spoken button:focus-visible{outline:2px solid teal;outline-offset:-3px}
 .read-controls{display:flex;align-items:center;justify-content:space-between;padding:6px 0;font-size:14px}
 .read-controls label{display:flex;align-items:center;gap:6px;cursor:pointer}
 #follow{appearance:none;display:block;position:relative;width:38px;height:22px;border-radius:18px;background:#687781;margin:0;cursor:pointer}
 #follow:checked{background:#096556}
 #follow:before{content:"";display:block;position:absolute;left:3px;top:3px;width:16px;height:16px;background:white;border-radius:50%}
 #follow:checked:before{left:19px}
 .read-controls a,#updates a{color:#075b57;font-size:14px}
 @media(forced-colors:active){#follow{appearance:auto}#follow:before{display:none}}
 </style>""")
 h=h.replace("function highlight(){","""function followCue(){
 const active=$('#spoken [aria-current=true]'),pane=$('#spoken');
 if(!active||!$('#read').open||!$('#follow').checked)return;
 pane.scrollTop=active.offsetTop-(pane.clientHeight-active.offsetHeight)/2;
}
$('#read').ontoggle=followCue;
try{$('#follow').checked=localStorage.getItem(key+'.follow')!=='off'}catch{}
$('#follow').onchange=()=>{try{localStorage.setItem(key+'.follow',$('#follow').checked?'on':'off')}catch{}followCue()};
function highlight(){""")
 h=h.replace("if(active)btn.setAttribute('aria-current','true');else","if(active){btn.setAttribute('aria-current','true');followCue()}else")
 h=h.replace("const spoken=$('#spoken');", """$('#readfile').href='transcripts/'+String(i).padStart(2,'0')+'.txt';
 const spoken=$('#spoken');""")
 h=h.replace(" if(d.i===16){", """ if(d.round2&&[36,38,43].includes(d.i)){
   const refs=el('p','Sources  ');
   const src={36:[['Amodei’s essay','https://darioamodei.com/essay/machines-of-loving-grace'],['Hinton interview','https://tech.yahoo.com/ai/articles/godfather-ai-says-very-scary-110327887.html']],38:[['OpenAI incident report','https://openai.com/index/hugging-face-incident-and-the-road-ahead/']],43:[['Berkeley Lab projections','https://bies.lbl.gov/publications/united-states-data-center-energy-2025']]};
   for(const [name,url] of src[d.i]){const link=el('a',name+' ↗');link.target='_blank';link.rel='noopener';link.href=url;refs.append(link,'   ')}
   pane.append(refs);
 }
 if(d.i===16){""")
 return h
def catalog(data):
 out=E/'transcripts';out.mkdir(exist_ok=True)
 intro=['# Be Smarter Than the Tool · Video review','[Open the review tracker](index.html) · [Original editorial audit](Review.md)','Start Smarter includes the detailed review edits already pushed. The other sections and both companions are local review copies. Use the scene buttons for the current times. Earlier personal notes may refer to the previous cuts.','Open **Video transcript** below the video. Select any line to start playback there. Turn off **Auto-scroll** to read ahead or use **Open text** to read the whole transcript separately.','The new cuts keep the existing lesson voices. The menu reader and the school radio announcer are short demonstrations. The two companion endings use on-screen prompts, included in the captions. No background music was added.','The tracker keeps existing review choices in the same browser. Export your notes before moving to another browser or clearing site data.']
 count=0;runtime=0;label='';body=[];numbers=[]
 for f in data['films']:
  i=f['i'];file=E/f['src'];vv=file.with_suffix('.en.vtt');assert vv.read_text().strip()==f['vtt'].strip()
  with av.open(str(file)) as c:dur=c.streams.video[0].duration*c.streams.video[0].time_base
  ls=list(rows(f['vtt']));runtime+=dur;count+=len(ls)
  target=out/f'{i:02}.txt'
  target.write_text('Be Smarter Than the Tool   /   '+f['g']+'   /   '+f['title']+'\n\n'+('Parody. All seven claims are false.\n\n' if i==52 else '')+'\n\n'.join('%d:%02d   '%divmod(int(t),60)+' '.join(w.split()) for t,b,w in ls)+'\n')
  if label!=f['g']:
   label=f['g'];slug=group(i);notes=slug+('/detail' if i==1 else '');body+=['## '+label,'[View frames]('+slug+'-visuals.html) · [Section notes]('+notes+'/REVIEW.md)','| # | Video | Length | Text |\n|---|---|---|---|']
   numbers.append([label,0,0,0])
  numbers[-1][1]+=1;numbers[-1][2]+=len(ls);numbers[-1][3]+=float(dur)
  body[-1]+=f"\n| {i} | [{f['title']}]({f['src']}) | {f['length']} | [Transcript](transcripts/{i:02}.txt) · [VTT]({vv.relative_to(E)}) |"
 intro+=['All 53 videos · %d hours %d minutes · %s English cues'%(int(runtime)//3600,round((runtime%3600)/60),format(count,',')),'Checks cover playback, caption timing, the transcript controls, selected audio edits and visual comparisons. A continuous editorial watch-through remains.']
 (E/'Review-cuts.md').write_text('\n\n'.join(intro+body)+'\n')
 for u in re.findall(r'\]\(([^)]+)\)',(E/'Review-cuts.md').read_text()):assert (E/u).is_file(),u
 print(numbers,float(runtime),count)

