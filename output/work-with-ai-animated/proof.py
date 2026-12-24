from render import *
import re
i=int(sys.argv[1]);slug,d,src,stem=project(i)
a=[float(x) for x in re.search('starts=\\{([^}]+)',(d/'lesson.h').read_text())[1].split(',')]
a+=[json.loads((d/'timeline.json').read_text())['frames']/30]
ts=[v-.54 for u,v in zip(a,a[1:])]
preview(i,ts,4,288)
Path('work/sheet.jpg').rename('work/'+slug+'.jpg')
