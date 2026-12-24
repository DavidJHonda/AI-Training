from pathlib import Path
import html,re,shutil,base64
def link(t):
 m,s=t.split(':')
 return str(60*int(m)+int(s))
rows=[]
for row in Path('Transcript.md').read_text().splitlines()[2:]:
 if row.startswith('## '):
  t,title=row[3:].split(' · ')
  rows.append(f'<h2><button data-time="{link(t)}">{t} &nbsp; {html.escape(title)}</button></h2>')
 elif row.strip():rows.append('<p>'+html.escape(row)+'</p>')
page="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Thinking &amp; Research · Narration</title><style>
body{margin:0 auto;padding:0 5% 8vh;max-width:700px;font:18px/1.55 system-ui;color:#13263f;background:#fafafa}
header{padding:24px 0 12px}small{color:#20508b;font-weight:650}h1{margin:0;font-size:clamp(27px,5vw,42px);letter-spacing:-.035em}
aside{position:sticky;top:0;background:#fafafa;padding:10px 0 14px;border-bottom:1px solid #d2dfec}audio{display:block;width:100%}
button{border:0;padding:5px 10px;background:#e5efff;color:#0c3982;cursor:pointer;border-radius:5px;font:650 16px/1.45 system-ui;text-align:left}button:hover,button[aria-current=true]{color:white;background:#123a85}
h2{margin:18px 0 5px}p{margin:5px 0 14px}a{color:#123a85}
</style><header><small>WORK WITH AI &nbsp; / &nbsp; NARRATION REVIEW</small><h1>Thinking &amp; Research</h1>2:23 · Select a time to listen from that point.</header><aside><audio controls preload="metadata" src="Thinking-and-Research.mp3"></audio></aside>"""+'\n'.join(rows)+"""
<p><a href="Thinking-and-Research.wav" download>Download WAV</a> · <a href="Thinking-and-Research.mp3" download>Download MP3</a> · <a href="Thinking-and-Research.en.vtt" download>Captions</a></p>
<script>const a=document.querySelector('audio'),b=[...document.querySelectorAll('button')];b.forEach(el=>el.onclick=()=>{a.currentTime=Number(el.dataset.time);a.play()});a.ontimeupdate=()=>b.forEach((el,i)=>el.setAttribute('aria-current',a.currentTime>=Number(el.dataset.time)&&(!b[i+1]||a.currentTime<Number(b[i+1].dataset.time))))</script></html>"""
Path('index.html').write_text(page)
p=Path('../../editorial-review/index.html')
s=p.read_text()
dest=p.parent/'work-with-ai/thinking-narration'
dest.mkdir(parents=True,exist_ok=True)
for file in [Path('Thinking-and-Research.wav'),Path('Thinking-and-Research.en.vtt')]:shutil.copy2(file,dest/file.name)
mp3=base64.b64encode(Path('Thinking-and-Research.mp3').read_bytes()).decode()
screen=page.replace('<a href="Thinking-and-Research.mp3" download>Download MP3</a> · ','').replace('src="Thinking-and-Research.mp3"', 'src="data:audio/mpeg;base64,'+mp3+'"').replace('="Thinking-and-Research.','="work-with-ai/thinking-narration/Thinking-and-Research.')
(p.parent/'thinking-and-research-visuals.html').write_text(screen)
if 'work-with-ai/thinking-narration/index.html' in s:
 p.write_text(s.replace('work-with-ai/thinking-narration/index.html','thinking-and-research-visuals.html'))
if 'Thinking & Research is awaiting a fresh NotebookLM recording.' in s:
 Path('tracker-before.html').write_text(s)
 s=s.replace("  pane.prepend(el('p','Previous lesson only. Thinking & Research is awaiting a fresh NotebookLM recording.'));","""  const voice=el('p');
  const audition=el('a','Listen to Thinking & Research · 2:23 ↗');
  audition.href='thinking-and-research-visuals.html';
  audition.target='_blank';audition.rel='noopener';
  voice.append(audition,' · Narration and transcript only. The video above is the previous lesson.');pane.prepend(voice);""").replace('The last slot still holds the previous video while Thinking & Research awaits a new recording.', 'Open When You Need More for a separate Thinking & Research narration preview. The previous video is still in place.')
 p.write_text(s)
