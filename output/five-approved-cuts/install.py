from build import *
p=Path('index.html');h=p.read_text();m=Path('course-assets/manifest.json');raw=m.read_text();manifest=json.loads(raw)
assert json.dumps(manifest,indent=2,ensure_ascii=False)==raw.rstrip()
board=Path('course-assets/where-will-ai-land/where-will-ai-land-plans.jpg')
for row in manifest['assets']+manifest['generated_assets']:
 if row['new']==str(board):
  row.update(sha256=sha(board),bytes=board.stat().st_size,width=1600,height=1017,content_upgrade='Three unexpected results: Text Messaging, GPS, and Wider Highways.')
pairs=[]
for i,(s,parts) in cases.items():
 data=json.loads((D/(s+'.json')).read_text())
 web=Path(data['output']);v=Path('course-assets')/s/(s+'.mp4');oldv=Path(str(web).replace('-v2-','-v1-'))
 [row]=[x for x in manifest['video_assets'] if x['new']==str(v)]
 assert sha(oldv)==data['original_web']==row['sha256']==sha(v)
 assert sha(web)==data['sha'] and sha(web.with_suffix('.en.vtt'))==data['vtt']
 assert oldv.with_suffix('.en.vtt').read_bytes()==v.with_suffix('.en.vtt').read_bytes()
 n=data['frames'];dur='%d:%02d'%divmod(round(n/30),60)
 if 'version' in row: row['version']='v2'
 if 'duration_seconds' in row:row['duration_seconds']=n/30
 row.update(sha256=data['sha'],bytes=web.stat().st_size,approved_candidate_version=2,approved='2026-12-22',source_candidate=str(web))
 h,k=re.subn(re.escape(str(v))+r'\?v=[^"]+", duration: "[0-9:]+',str(v)+'?v=20261222cut2", duration: "'+dur,h);assert k==1
 print(s,dur)
 pairs.extend([(web,v),(web.with_suffix('.en.vtt'),v.with_suffix('.en.vtt'))])
for a,b in pairs:shutil.copyfile(a,b);assert sha(a)==sha(b)
p.write_text(h);m.write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
