from project import *
import cv2
m=json.loads((root/'course-assets/manifest.json').read_text())['video_assets']
card=cv2.resize(cv2.imread(str(course_outro.CARD)),(320,180),interpolation=3)
for i,s in enumerate(slugs):
 _,d,src,stem=project(i)
 path=Path('course-assets')/s/(s+'.mp4')
 web=Path(str(stem)+'-720p.mp4')
 [r]=[a for a in m if a['new']==str(path)]
 for f in [web,web.with_suffix('.en.vtt')]:
  g=path if f.suffix=='.mp4' else path.with_suffix('.en.vtt')
  assert digest(root/g)==digest(root/'course-dist'/g)==digest(f)
 assert digest(web)==r['sha256'] and web.stat().st_size==r['bytes'] and r['source_candidate']==str(web.resolve().relative_to(root))
 assert cv2.absdiff(cv2.imread(f'work/close{i}.png'),card).mean()<5
 v=cv2.VideoCapture(str(root/'course-dist'/path))
 assert abs(v.get(5)-30)<.001
 v.set(1,v.get(7)-90)
 cards=[]
 while True:
  ok,f=v.read()
  if not ok:break
  cards.append(cv2.absdiff(cv2.resize(f,(320,180),interpolation=3),card).mean())
 assert len(cards)==90 and max(cards)<5
 print(s,round(max(cards),2))
files=set(Path('work/course-files').read_text().splitlines())
changes=set(sp.check_output(['git','diff','--name-only'],cwd=root,text=True).splitlines())
assert len(changes)==20 and changes<=files and all(f.endswith('.vtt') for f in files-changes)
assert not sp.check_output(['git','diff','--cached','--name-only'],cwd=root)
assert (root/'index.html').read_bytes()==(root/'course-dist/index.html').read_bytes()
