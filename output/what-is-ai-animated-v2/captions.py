from pathlib import Path
def clock(t):
 m,s=divmod(round(t*1000),60000)
 return f'00:{m:02d}:{s//1000:02d}.{s%1000:03d}'
rows=[(float(t),s.replace('|','\n')) for t,_,s in (l.partition(' ') for l in Path('captions.txt').read_text().splitlines())]
v='WEBVTT\n\n'
for (a,s),(b,_) in zip(rows,rows[1:]):
 if not s: continue
 assert max(map(len,s.splitlines()))<=42 and b>a
 v+=f'{clock(a)} --> {clock(b)}\n{s}\n\n'
for suffix in ('','-720p'):
 Path(f'What-Is-AI-v2{suffix}.en.vtt').write_text(v)
