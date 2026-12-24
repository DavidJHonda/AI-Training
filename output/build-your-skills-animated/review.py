from project import *
import cv2,zipfile
films=[]
files=[Path('Build-Your-Skills-Preview.mp4'),Path('Build-Your-Skills-Preview.en.vtt')]
for i,time in enumerate([63.46,24.84,94.25,170.77,129.8,31.32,14.86,21.9,91.34]):
 slug,d,src,stem=project(i)
 mp4=Path(str(stem)+'-720p.mp4')
 vtt=mp4.with_suffix('.en.vtt')
 poster=d/'poster.jpg'
 cap=cv2.VideoCapture(str(mp4)); cap.set(1,time*30); ok,frame=cap.read();assert ok
 cv2.imwrite(str(poster),frame,[1,92]);cap.release()
 checks=audit_dir(i)/'checks.json'
 row=json.loads(checks.read_text())[mp4.name]
 assert row['sha256']==digest(mp4) and row['vtt']==digest(vtt)
 films.append(dict(name=names[i],src=str(mp4),poster=str(poster),duration=row['duration'],vtt=vtt.read_text()))
 files.extend([mp4,poster,vtt])
html=Path('index.html')
html.write_text(Path('review.template').read_text().replace('FILM_JSON',json.dumps(films).replace('</','<\\/')))
with zipfile.ZipFile('Build-Your-Skills-Review.zip','w') as z:
 for p in [html]+files:z.write(p,'Build Your Skills/'+str(p))
with zipfile.ZipFile('Build-Your-Skills-Review.zip') as z: assert not z.testzip()
