from render import *
i=int(sys.argv[1]);slug,d,src,stem=project(i)
a=[float(t) for t in re.search('starts=\\{([^}]+)',(d/'lesson.h').read_text())[1].split(',')]+[json.loads((d/'timeline.json').read_text())['frames']/30]
times=[round(b-.38,2) for x,b in zip(a,a[1:])]
preview(i,times,4,240)
Path('work/sheet.jpg').rename(f'work/test{i}.jpg')

