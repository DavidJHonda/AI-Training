from film import *
p=R/'course-assets/manifest.json'
data=p.read_text()
edits=[]
for board in (root/'graphics/course-assets/your-home-base').glob('*.jpg'):
 rel=str(board.relative_to(root/'graphics'));dest=R/rel
 old=dest.read_bytes();fresh=board.read_bytes()
 before=hashlib.sha256(old).hexdigest();after=hashlib.sha256(fresh).hexdigest()
 item=f'"new": "{rel}",\n      "sha256": "{before}",\n      "bytes": {len(old)}'
 assert data.count(item)==2
 data=data.replace(item,item.replace(before,after).replace(str(len(old)),str(len(fresh))))
 edits.append((board,dest))
for board,dest in edits:
 shutil.copyfile(dest,root/('old-'+dest.name));shutil.copyfile(board,dest)
p.write_text(data)
