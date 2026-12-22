from repair import here, root, jobs, hashlib
import json,shutil
manifest=root/'course-assets/manifest.json'
html=root/'index.html'
raw=manifest.read_text()
page=html.read_text()
copies=[]
def dump(row):return json.dumps(row,ensure_ascii=False,indent=2).replace('\n','\n    ')
for slug,src,*_ in jobs:
 orig=here.parent/(src+'-720p.mp4')
 new=here/orig.name
 dest=root/'course-assets'/slug/(slug+'.mp4')
 row,=[v for v in json.loads(raw)['video_assets'] if v['new']==str(dest.relative_to(root))]
 assert orig.read_bytes()==dest.read_bytes() and hashlib.sha256(dest.read_bytes()).hexdigest()==row['sha256']
 assert (here.parent/(src+'.en.vtt')).read_text().strip()==dest.with_suffix('.en.vtt').read_text().strip()
 old=dump(row)
 assert raw.count(old)==1
 row.update(bytes=new.stat().st_size,sha256=hashlib.sha256(new.read_bytes()).hexdigest(),source_candidate=str(new.relative_to(root)))
 raw=raw.replace(old,dump(row))
 previous=row['new']+'?v=20261221animated2'
 assert page.count(previous)==1
 page=page.replace(previous,row['new']+'?v=20261221captions1')
 copies.extend([(new,dest),(new.with_suffix('.en.vtt'),dest.with_suffix('.en.vtt'))])
for a,b in copies:shutil.copyfile(a,b)
manifest.write_text(raw)
html.write_text(page)
