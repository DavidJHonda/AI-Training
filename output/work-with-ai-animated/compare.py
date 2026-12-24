from project import *
import difflib
for i,slug in enumerate(slugs):
 d=Path(slug)
 if not (d/'words.json').exists():continue
 w=json.loads((d/'words.json').read_text())
 words=' '.join(s for a,b,s in cues(d/'source.vtt')).split()
 def norm(s):return re.sub('[^a-z0-9]','',s.lower())
 m=difflib.SequenceMatcher(None,list(map(norm,words)),[norm(t[-1]) for t in w],autojunk=False)
 print(i,[(round(w[min(c,len(w)-1)][0],1),' '.join(words[a:b]),''.join(t[-1] for t in w[c:e]))for tag,a,b,c,e in m.get_opcodes() if tag!='equal'][:25])
