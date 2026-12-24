from project import *
import cv2,zipfile
films=[]
files=[Path('Avoid-Traps-Preview.mp4'),Path('Avoid-Traps-Preview.en.vtt')]
for i,time in enumerate([49.31,48.38,18.02,42.7,44.34,65.86,32.75,20.77]):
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
with zipfile.ZipFile('Avoid-Traps-Review.zip','w') as z:
 for p in [html]+files:z.write(p,'Avoid Traps/'+str(p))
with zipfile.ZipFile('Avoid-Traps-Review.zip') as z: assert not z.testzip()
