from pathlib import Path
p=Path('film.py');s=p.read_text();s=s[:s.index('def path15')]+'''spans=[(0,933),(1364,1719),(1757,3367),(3431,3893),(4002,4564),(4611,6038),(6082,6815)]
def path15():return range(sum(b-a for a,b in spans))
def edits15():
 labels=['Introduce each move in context','Go directly to the first conversation','Keep the speaker cue before the profit example','End the calculation on the formula','Go straight to the college prompt','Show the later round as the student starts talking']
 return [[round(sum(v-u for u,v in spans[:i+1])/30,3),round(b/30,3),labels[i],round((spans[i+1][0]-b)/30,3)] for i,(a,b) in enumerate(spans[:-1])]
'''+s[s.index('def render'):]
p.write_text(s)
p=Path('studio.h');p.write_text(p.read_text().replace('checks(649,36,ink,c==dark?grape:0x433a65);',''))
p=Path('lesson.h');s=p.read_text().replace('531,1280,118','531,1280,195').replace('101.45,11.72','101.45,8.68')
s=s[:s.index('void draw(')]+s[s.index('void draw('):].replace('void draw(', 'void published(')
p.write_text(s)
