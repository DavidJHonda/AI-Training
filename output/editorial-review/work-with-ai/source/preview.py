from build import *
ts={8:[26,70,78],9:[29,35,43,70,85,105,123,129],10:[169,172,177],11:[110,116,132,139,169],12:[62,89,100,134,139,170,181,191],13:[32,50,62,99,189,206,215],14:[32,58,69,81,87,92,98,185,194,201],15:[69,81,161,168,200,214,219,224],16:[52,60,91,115,139,146,160]}
from PIL import ImageDraw
idx=list(map(int,sys.argv[1:]));l=[(i,t) for i in idx for t in ts[i]]
m=Image.new('RGB',(1248,234*((len(l)+2)//3)))
for j,(i,t) in enumerate(l):
 im=preview(i,t).resize((416,234));ImageDraw.Draw(im).text((5,6),str(t),fill='yellow',stroke_width=2,stroke_fill='black')
 m.paste(im,(j%3*416,j//3*234))
m.save(W/'checks'/f'preview{idx[0]}.jpg',quality=94)
