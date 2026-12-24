const $=s=>document.querySelector(s), el=(name,txt='')=>{let e=document.createElement(name);e.textContent=txt;return e};
const v=$('#player'),box=$('#personal'),pick=$('#pick'),dialog=$('dialog[aria-labelledby=heading]'),fb=$('#feedback'),over=$('#overview'),done=$('#done');
const key='bsttt.localReview.24ca5019';
let current,trackURL,mem={},saved=true,cc=false;
try{mem=JSON.parse(localStorage.getItem(key)||'{}')}catch{saved=false}
const choices=mem.suggestions??={};
function clock(t){return Math.floor(t/60)+':'+String(Math.floor(t%60)).padStart(2,'0')}
function progress(){
 const n=films.filter(d=>mem[d.i]?.done).length;
 const text=n+' of '+films.length+' reviewed. '+(saved?'Saved in this browser only.':'Export before closing. Browser storage is unavailable.');
 if($('#status').textContent!==text)$('#status').textContent=text;
 const items=current.items.filter(o=>!choices[o.id]?.removed);
 const a=items.filter(o=>choices[o.id]?.accepted).length;
 $('#count').textContent=items.length?a+' accepted · '+(items.length-a)+' open':'All deleted';
}
function persist(){
 try{localStorage.setItem(key,JSON.stringify(mem));saved=true}catch{saved=false}
 progress()
}
function title(d){return (mem[d.i]?.done?'✓ ':'')+String(d.i).padStart(2,'0')+'   '+d.title}
function save(){
 const d=current;mem[d.i]={...mem[d.i],text:box.value,done:done.checked};
 pick.options[d.i-1].textContent=title(d);persist()
}
for(const g of groups){const opt=el('optgroup');opt.label=g;for(const d of films.filter(d=>d.g===g))opt.append(new Option(title(d),d.i));pick.append(opt)}
const courseNotes=summary.slice(0,-1).map(([label,text],i)=>({label,text,id:'course-'+i,call:courseCalls[i]}));
const sectionNotes=sections.map((text,i)=>({label:groups[i],text,id:'section-'+i,call:sectionCalls[i]}));
// IDs stay tied to the original labels so previous edits and decisions survive.
for(const d of films)d.items=d.notes.map(([key,time,at,text,call])=>({
 label:key==='Try a trim'?'Trim':key==='Keep'?'Pacing':key,time,at,text,call,id:d.i+'-'+key,film:d
}));
function badge(call){
 const span=el('span',call);span.className='verdict';span.dataset.kind=call.split(' ')[0].toLowerCase();return span
}
const all=[...courseNotes,...sectionNotes,...films.flatMap(d=>d.items)];
function seek(t){
 v.pause();v.currentTime=t;
 if(v.getBoundingClientRect().bottom>innerHeight||v.getBoundingClientRect().top<0)v.scrollIntoView({block:'center'})
}
function button(text,cls,action){
 const b=el('button',text);b.type='button';b.className=cls;b.onclick=action;return b
}
function note(item){
 const {id,label,time,at,film,call}=item,wrap=el('div');
 wrap.dataset.note=id;wrap.setAttribute('role','group');wrap.setAttribute('aria-label',label+' · '+call+(time?' at '+time:''));
 const state=choices[id]??={};
 function render(editing=false,focus=''){
  wrap.replaceChildren();wrap.className='note';
  if(state.removed){
   wrap.classList.add('removed');
   wrap.append(el('span',label+' deleted'),button('Undo','undo',()=>{state.removed=false;persist();render(false,'remove')}));
  }else{
   const head=el('div'),actions=el('div');head.className='row';actions.className='actions';
   const identity=el('div');identity.className='identity';identity.append(el('h3',label),badge(call));head.append(identity);wrap.append(head);
   if(time){const cue=button('↦ '+time,'cue',()=>seek(at));cue.setAttribute('aria-label','Cue '+label+' at '+time);head.append(cue)}
   const accept=button('','accept',()=>{
    state.accepted=!state.accepted;persist();render(false,'accept')
   });
   function showStatus(){accept.textContent=state.accepted?'✓ Accepted':'Accept';accept.setAttribute('aria-pressed',String(!!state.accepted));accept.title=state.accepted?'Return to undecided':'Include in my export'}
   showStatus();
   const txt=state.text??item.text;
   if(editing){
    const area=el('textarea');area.value=txt;area.setAttribute('aria-label','Edit '+label);
    area.oninput=()=>{state.text=area.value;persist();adjust()};
    function adjust(){area.style.height='auto';area.style.height=Math.min(460,area.scrollHeight+5)+'px'}
    area.onkeydown=e=>{if(e.key==='Enter'&&(e.metaKey||e.ctrlKey)){e.preventDefault();render(false,'edit')}};
    wrap.append(area,el('span',state.accepted?'Changes to this accepted note are saved as you type.':'Edits save as you type. Accept to include this note in your export.'));wrap.lastChild.className='edit-label';
    requestAnimationFrame(()=>{adjust();area.focus();area.setSelectionRange(area.value.length,area.value.length)});
    if(!state.accepted){accept.textContent='Accept edit';actions.append(accept)}
    actions.append(button(state.accepted?'Done':'Keep undecided','finish',()=>render(false,'edit')))
   }else{
    wrap.append(el('p',txt||'Empty note. Edit to add text.'));
    if(label==='Teaching point'){
     const det=el('details'),img=el('img');img.alt='Course frame at '+time+' in '+film.title;img.src=film.pic;det.append(el('summary','View frame'),img);const fig=el('figure');fig.append(det);wrap.append(fig)
    }
    actions.append(accept,button('Edit','edit',()=>render(true)))
   }
   actions.append(button('Delete','remove',()=>{state.removed=true;persist();render(false,'undo')}));
   wrap.append(actions)
  }
  if(focus)wrap.querySelector('.'+focus)?.focus({preventScroll:true})
 }
 render();return wrap
}
function shared(){
 $('#shared').replaceChildren(note(sectionNotes[groups.indexOf(current.g)]),...courseNotes.map(note))
}
function openFilm(i,at=null){
 const d=films[i-1]||films[0];current=d;pick.value=d.i;$('#title').textContent=d.title;$('#group').textContent=d.g;$('#duration').textContent=(cuts.includes(i)?'Revised · ':'')+d.length;$('#pos').textContent=d.i+' / '+films.length;$('#prev').disabled=d.i===1;$('#next').disabled=d.i===films.length;
 const warn={33:'Content note · This lesson discusses suicide.',34:'Content note · This lesson discusses harmful fake images and reporting.',52:'Quiz companion · The seven claims are deliberately false.'}[d.i];
 $('#warning').hidden=!warn;$('#warning').textContent=warn||'';$('#error').hidden=true;
 if(v.textTracks.length)cc=v.textTracks[0].mode==='showing';
 v.pause();v.replaceChildren();if(trackURL)URL.revokeObjectURL(trackURL);
 v.poster=d.poster;v.src=d.src;$('#direct').href=d.src;const track=el('track');
 track.kind='captions';track.srclang='en';track.label='English';track.src=trackURL=URL.createObjectURL(new Blob([d.vtt],{type:'text/vtt'}));v.append(track);v.load();track.track.mode=cc?'showing':'hidden';
 box.value=mem[d.i]?.text||'';done.checked=!!mem[d.i]?.done;
 fb.replaceChildren(...d.items.map(note));$('#broader').open=false;shared();progress();window.scrollTo(0,0);
 if(at!==null){if(v.readyState>=1)seek(at);else v.addEventListener('loadedmetadata',()=>{if(current===d)seek(at)},{once:true})}
}
$('#prev').onclick=()=>openFilm(current.i-1);$('#next').onclick=()=>openFilm(current.i+1);pick.onchange=()=>openFilm(+pick.value);
box.oninput=save;done.onchange=save;
v.ontimeupdate=()=>$('#stamp').textContent='+ '+clock(v.currentTime);v.onerror=()=>$('#error').hidden=false;
$('#stamp').onclick=()=>{box.value+=(box.value?'\n':'')+'['+clock(v.currentTime)+'] ';box.focus();box.setSelectionRange(box.value.length,box.value.length);box.scrollTop=box.scrollHeight;save()};
const exportDialog=$('#exportDialog');
$('#export').onclick=()=>{
 const active=all.filter(o=>!choices[o.id]?.removed);
 const a=active.filter(o=>choices[o.id]?.accepted).length;
 $('#totals').textContent=a+' accepted · '+(active.length-a)+' undecided · '+films.filter(d=>mem[d.i]?.text?.trim()).length+' videos with comments';
 $('#pending').checked=!a&&!films.some(d=>mem[d.i]?.text?.trim()||mem[d.i]?.done);exportDialog.showModal()
};
$('#cancel').onclick=()=>exportDialog.close();
function exportNotes(includePending){
 const lines=['# My course video notes'];
 function entries(items){
  const rows=[];
  for(const o of items){
   const m=choices[o.id]||{};
   if(m.removed||(!m.accepted&&!includePending))continue;
   const txt=(m.text??o.text).trim();if(!txt)continue;
   rows.push('**'+[o.label,o.time,o.call,m.accepted?'Accepted':'Undecided'].filter(Boolean).join(' · ')+'**  \n'+txt)
  }
  return rows
 }
 for(const [label,items] of [['Course',courseNotes],['Sections',sectionNotes]]){
  const rows=entries(items);if(rows.length)lines.push('## '+label,...rows)
 }
 for(const d of films){
  const m=mem[d.i]||{},rows=entries(d.items);
  if(m.done||m.text?.trim()||rows.length){
   lines.push('## '+d.g+' · '+d.title+(m.done?' ✓':''));
   if(m.text?.trim())lines.push(m.text);
   lines.push(...rows)
  }
 }
 return lines.join('\n\n')+'\n'
}
$('#download').onclick=()=>{
 const url=URL.createObjectURL(new Blob([exportNotes($('#pending').checked)],{type:'text/markdown;charset=utf-8'})),a=el('a');a.href=url;a.download='My-video-notes.md';a.click();setTimeout(()=>URL.revokeObjectURL(url),3000);exportDialog.close()
};
function choice(i,t,desc='',pic=false){
 const d=films[i-1],b=el('button',d.title+' · '+clock(t)+' ↗');
 if(pic){const im=el('img');im.src=d.pic;im.alt='Still at '+clock(t);b.append(im)}
 if(desc)b.append(el('small',desc));b.onclick=()=>{dialog.close();openFilm(i,t)};return b
}
function overview(){
 const active=first.filter(([i,t])=>films[i-1].items.some(o=>o.at===t&&!choices[o.id]?.removed));
 over.replaceChildren();
 if(active.length){
  over.append(el('span','Recommended changes to revisit first'));over.lastChild.className='tag';
  for(const item of active)over.append(choice(...item))
 }
 over.append(el('span','Course notes'));over.lastChild.className='tag';over.append(...courseNotes.map(note));
 const grid=el('div');grid.className='thumbs';
 for(const i of [7,12,21,45,46,50])if(!choices[i+'-Teaching point']?.removed)grid.append(choice(i,films[i-1].notes[0][2],'',true));
 if(grid.childElementCount)over.append(el('h3','Which frames can stand alone?'),grid);
 over.append(el('span','Section notes'));over.lastChild.className='tag';over.append(...sectionNotes.map(note),el('h3',summary.at(-1)[0]),el('p',summary.at(-1)[1]));
}
$('#showAll').onclick=()=>{v.pause();overview();dialog.showModal();dialog.scrollTop=0};$('#close').onclick=()=>dialog.close();dialog.onclose=shared;openFilm(1);
