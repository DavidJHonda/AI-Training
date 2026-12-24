from film import *
from qa import audiohash
import base64,io
E=W.parent
page=E/'index.html';board=E/'work-with-ai-visuals.html';readme=W/'REVIEW.md';md=E/'Review-cuts.md'
s=page.read_text();raw=s.split('cuts}=',1)[1].splitlines()[0][:-1];j=json.loads(raw)
r=j['films'][15]
assert r['i']==16 and r['title']=='Thinking & Research'
old=r['src']
assert old=='work-with-ai/thinking-research/'+movie.name and (E/old).read_bytes()==live.read_bytes()
assert r['vtt']==side.read_text()==live.with_suffix('.en.vtt').read_text()
rec=json.loads((root/'manifest.json').read_text())[0]
assert hashlib.sha256(movie.read_bytes()).hexdigest()==rec['sha256']
assert rec['frames']==4259 and rec['seconds']==141.967 and rec['captions']==46
master=root/'thinking-and-research-master-1080p.mp4'
assert audiohash(movie)==audiohash(master)==audiohash(live)==audiohash(original/master.name)
new='work-with-ai/thinking-phrases/'+movie.name
prev=r['previous']
r['installedRelease']=r.pop('localRelease')
note='At 0:57 the group project prompt appears one sentence at a time. At 1:34 the full opening sentence names both schools. Each comparison phrase appears as it is spoken. Earlier lines stay visible. The narration, captions and timing are unchanged.'
r.update(src=new,previous=r['installed'],priorReview=prev,reviewKey='thinkingPhrasesDone',oldLength=r['length'],revised=note,snapshotTime=62.96)
r['jumps']=[[56.7,'Group project prompt'],[93.34,'College comparison prompt']]+[a for a in r['jumps'] if a[0] not in [55.03,93.34]]
def hm(t):return f'{int(t)//60}:{int(t)%60:02d}'
items=[]
with av.open(str(movie)) as c:
 v=c.streams.video[0];v.thread_count=3
 for k,t in enumerate([62.96,71.76,105.27]):
  c.seek(int(t/v.time_base),stream=v)
  frame=next(fr for fr in c.decode(v) if fr.time>=t-.001).to_image()
  b=io.BytesIO();frame.resize((896,504),Image.Resampling.LANCZOS).save(b,'JPEG',quality=90)
  pic='data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
  if not k:r.update(pic=pic,poster=pic)
  items.append(f'<a target="_blank" rel="noopener" href="{new}#t={t}" aria-label="Play video 16 from {hm(t)} in a new tab"><div><img src="{pic}" alt=""></div>▶ &nbsp;{hm(t)}</a>')
sheet=board.read_text();a=sheet.index('<section><h2><b>16')
sheet=sheet[:a]+'<section><h2><b>16</b><span>Thinking &amp; Research</span></h2><div class="grid">'+''.join(items)+'</div></section>'+sheet[sheet.index('</section>',a)+len('</section>'):]
s=s.replace(raw,json.dumps(j,ensure_ascii=False).replace('</','<\\/'),1)
s=s.replace('d.reviewKey?m.beyondClosingDone','d.reviewKey?m.thinkingResearchDone||m.beyondClosingDone')
s=s.replace("d.i===16?'Compare with When You Need More ↗'", "d.i===16?'Compare with the installed version ↗'").replace("el('a','Open the earlier review cut ↗')","el('a',d.i===16?'Open When You Need More ↗':'Open the earlier review cut ↗')")
s=s.replace('9 shipped locally · 37 review cuts','8 shipped locally · 38 review cuts').replace('Work With AI · Shipped locally','Work With AI · Prompt revision in review')
s=s.replace('Where AI Works Best is the visual reference for the rest of this section.', 'Thinking & Research has a newer review copy with two revised prompts. The installed version remains available for comparison.')
assert json.loads(s.split('cuts}=',1)[1].splitlines()[0][:-1])==j
text=readme.read_text().replace('lesson=15&revision=notebook','lesson=16&revision=phrases').replace('The opener and seven lessons','The opener and eight lessons')
text=text[:text.index('## [Thinking & Research]')]+f'## [Thinking & Research](thinking-phrases/{movie.name}) · 2:22 · Review copy\n\n'+note+f'\n\n[Compare with the installed version]({r["installed"].replace("../../","../../../")})\n'
review=md.read_text().replace(old,new).replace(old[:-4]+'.en.vtt',new[:-4]+'.en.vtt').replace('2,495 English cues','2,502 English cues').replace('The remaining videos are local review copies.', 'Thinking & Research now has a new review copy for the two prompt changes. The remaining videos are local review copies.')
assert new in review
for dest,data in [(readme,text),(md,review),(board,sheet),(page,s)]:
 shutil.copy2(dest,root/('before-'+dest.name))
 f=root/('after-'+dest.name);f.write_text(data);f.replace(dest)
print('Review copy in tracker. Original audio and VTT identical.')
