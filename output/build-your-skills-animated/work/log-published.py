from pathlib import Path
import json
folder=Path(__file__).resolve().parents[1]
root=folder.parents[1]
report=json.loads((folder/'work'/'published.json').read_text())
assert len(report['files'])==18
for name,item in report['files'].items():
 if not name.endswith('.mp4'):continue
 slug=Path(name).stem
 cc=report['files'][name.replace('.mp4','.en.vtt')]
 p=root/'video-audit'/(slug+'-animated-2026-12-22')/'REVIEW.md'
 s=p.read_text()
 assert item['sha256'] in s and cc['sha256'] in s
 s=s.replace('Queued for batch deployment.', 'Published and verified.').replace('Public deployment and verification are pending.', 'Public deployment verified below.')
 if '## Public release' not in s:
  s+=f"""
## Public release

Pushed `{report['commit']}` to origin/main. At {report['verified']} the [course]({report['course']}) served the approved lesson reference. The complete [video]({item['url']}) and [English captions]({cc['url']}) matched the SHA-256 values in the local release record.
"""
  p.write_text(s)
 print('Verified',slug)
p=folder/'README.md'
s=p.read_text().replace('**Shipped locally**','**Published and verified**').replace('Queued for batch deployment.', 'Verified all nine movies and English caption files on the [public course]('+report['course']+') on '+report['verified'][:10]+'.')
p.write_text(s)
