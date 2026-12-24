from render import *
i=int(sys.argv[1]);slug,d,src,stem=project(i)
s=(d/'lesson.h').read_text()
a=[float(j) for j in re.search('starts=\\{(.*?)\\}',s)[1].split(',')]+[json.loads((d/'timeline.json').read_text())['frames']/30]
times=[round(t-.47,2) for t in a[1:]]
preview(i,times,4,int(sys.argv[2]))
Path('work/sheet.jpg').replace(f'work/view{i}.jpg')
