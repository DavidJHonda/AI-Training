from project import *
for i in map(int,sys.argv[1:]):
 d=Path(slugs[i]);print(names[i])
 print(' '.join(str(round(a,1))+' '+s for a,b,s in cues(d/'source.vtt')))
