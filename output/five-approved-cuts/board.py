import sys,base64,json,zlib,hashlib
from pathlib import Path
sys.path.insert(0,'scripts/video')
import render_where_will_ai_land_board as board
import course_credit as credit
path=credit.POLICY_PATH
src=board.OUTPUT.relative_to(board.ROOT).as_posix()
def render(im,p,**opts):
 spec=credit.policy()[src];before=json.dumps(spec,indent=2).replace('\n','\n    ')
 spec.update(size=[1600,1017],clear_box=[1288,977,1568,1017])
 spec['background_rgb_zlib']=base64.b64encode(zlib.compress(im.convert('RGB').crop(spec['clear_box']).tobytes(),9)).decode()
 credit.save_course_image(im,p,**opts)
 spec['approved_sha256']=hashlib.sha256(p.read_bytes()).hexdigest()
 after=json.dumps(spec,indent=2).replace('\n','\n    ')
 assert path.read_text().count(before)==1
 path.write_text(path.read_text().replace(before,after))
board.save_course_image=render
board.main()
p=Path('index.html');s=p.read_text()
a=s.index('  unexpectedPlans:{');b=s.index('  ]}',a)
s=s[:a]+s[a:b].replace('height:1703','height:1017').replace('[40, 127, 744, 339]','[40, 127, 485, 273]').replace('[816, 127, 744, 339]','[557, 127, 486, 273]').replace('[816, 911, 744, 339]','[1075, 127, 485, 273]')+s[b:];p.write_text(s)
