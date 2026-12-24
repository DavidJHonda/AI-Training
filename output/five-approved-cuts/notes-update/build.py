from pathlib import Path
import json,re
from recommendations import annotate
p=Path('../../editorial-review/index.html')
s=Path('before.html').read_text()
raw=s.split('cuts}=',1)[1].split(';\nconst $=',1)[0]
data=json.loads(raw)
for d in data['films']:
 d['notes']=[n for n in d['notes'] if n[0]!='Cut applied']
assert sum(len(d['notes']) for d in data['films'])==154
data['first']=[r for r in data['first'] if r[0]!=32]
data['summary'][-1][1]=data['summary'][-1][1].replace('Five approved cuts are now applied locally. The player uses the revised timings.', 'The player uses the current lesson timings.')
data['summary'][-2][1]=data['summary'][-2][1].replace('Cut windows below are audition ranges.', 'Suggested cut windows are approximate.')
annotate(data)
# The Flattery Trap wording recommendation belongs to the earlier claim.
import base64, cv2
film=data['films'][31]
film['notes'][0][1:3]=['2:41',161]
video=cv2.VideoCapture(str(p.parent/film['src']))
video.set(cv2.CAP_PROP_POS_MSEC,161000)
ok,frame=video.read();video.release();assert ok
film['pic']='data:image/jpeg;base64,'+base64.b64encode(cv2.imencode('.jpg',cv2.resize(frame,(544,306),interpolation=cv2.INTER_AREA))[1]).decode()
s=s.replace("const {films,summary,sections,groups,first,cuts}=","const {films,summary,sections,groups,first,courseCalls,sectionCalls,cuts}=")
s=s.replace(raw,json.dumps(data,ensure_ascii=False).replace('</','<\\/'))
s=s.replace('</style>',Path('style.css').read_text()+'</style>')
s=s[:s.index('<section class="side">')]+Path('notes.html').read_text()+s[s.index('</section></div>'):]
s=s.replace('.note:nth-child(2) button{color:#823f13;background:#fff0d8}', '')
s=s[:s.index('const $=')]+Path('editor.js').read_text()+'\n</script>\n</html>\n'
p.write_text(s)
