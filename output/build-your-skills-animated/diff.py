from project import *
import difflib
for i,s in enumerate(slugs):
 d=Path(s)
 if not (d/'words.json').exists():continue
 a=' '.join(s for _,_,s in cues(d/'source.vtt'))
 b=''.join(w[-1] for w in json.loads((d/'words.json').read_text()))
 sub=lambda s:re.sub("[^a-z0-9 ]","",s.lower()).split()
 A=sub(a);B=sub(b)
 print(i,' '.join([' '.join(A[q:r])+'>'+' '.join(B[u:v]) for k,q,r,u,v in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes() if k!='equal']))
