// Preserve existing IDs for in-progress feedback, including personal edits and deletions.
for(const d of films){
 if(d.pending){
  const pending=d.pending,previous=priorItems.get(d.i);
  const idx=previous.findIndex(o=>o.label===pending.label);
  const [o]=previous.splice(idx,1);
  Object.assign(o,{at:pending.time,time:clock(pending.time),text:pending.copy,frame:pending.pic,narration:![18,51].includes(d.i)});
  d.items.unshift(o);
 }
 for(const o of d.items){
  if(o.id==='34-narration-23'){
   o.call='Recommended change';
   o.text='The phone is now on the left. The narrator still points there to introduce an earlier way of thinking. Start with “Before AI, you study the pixels” so the words match the scene.';
  }
  if(o.id==='7-Try a trim'){
   o.at=100;o.time='1:40–1:45';
   o.text='If the recap feels long, try going from “Let’s focus on the study tool track” to “That means pulling together the actual notes.” Keep the one-second pause before the upload and the citation check.';
  }
  if(o.id==='37-Try a trim')o.text='Try removing the spoken repeat beginning “Let’s slow down and read that third concept again.” Keep the existing pause before the question about human direction.';
  if(o.id==='18-Try a trim')o.text='Test going from likelihood straight to the two coins. The history of Pascal and Fermat could move to optional reading. Keep both predictions after the dog prompt.';
 }
}
function courseEdits(){
 return courseNotes.filter(o=>!choices[o.id]?.removed&&choices[o.id]?.text?.trim()).map(o=>o.label+' · '+(choices[o.id].accepted?'Accepted':'Edited')+'\n'+choices[o.id].text);
}
function standards(){
 const block=el('details');block.className='standards';
 block.append(el('summary','Production guidelines'));
 for(const rule of courseNotes){
  const p=el('p');p.append(el('strong',rule.label+'  '),document.createElement('br'),rule.text);block.append(p);
 }
 const edits=courseEdits();
 if(edits.length)block.append(el('h3','Your earlier course notes'),...edits.map(s=>el('p',s)));
 return block;
}
function showEdits(d,pane){
 const block=el('details');block.className='timing';
 block.append(el('summary','Edit history · '+d.oldLength+' → '+d.length));
 block.append(el('p',d.editLog.length?'Select a time to hear the edit in context. The previous video opens at the corresponding original scene.':'The visuals changed. The runtime stayed the same.'));
 for(const [now,old,label,sec] of d.editLog){
  const row=el('div');row.className='edit-entry';
  const jump=button(clock(now),'listen',()=>seek(Math.max(0,now-1.5)));
  jump.title='Listen from '+clock(Math.max(0,now-1.5));jump.setAttribute('aria-label',label+' at '+clock(now)+'. '+jump.title);
  const original=el('a','Old '+clock(old)+' ↗');
  original.href=d.previous+'#t='+Math.max(0,old-1).toFixed(2);original.target='_blank';original.rel='noopener';
  row.append(jump,el('span',label+' · '+Number(sec.toFixed(2))+' s'),original);block.append(row);
 }
 pane.append(block);
}
