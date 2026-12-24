from film import *
E=W.parent
page=E/'index.html'; index=E/'Review-cuts.md';trans=E/'transcripts/11.txt'
d=page.read_text();raw=d.split('cuts}=',1)[1].splitlines()[0][:-1];j=json.loads(raw)
r=j['films'][10]
assert r['src']=='work-with-ai/questions-original/questions-matter.mp4'
r['vtt']=side.read_text()
count=sum(x['vtt'].count('-->') for x in j['films'])
assert count==2481
summary='7 published Start Smarter videos · 3 shipped locally · 43 review cuts · 2,481 English cues'
d=d.replace(raw,json.dumps(j,ensure_ascii=False).replace('</','<\\/'),1).replace('7 published Start Smarter videos · 46 local review cuts · 2,500 English cues',summary)
assert summary in d
def sec(s):
 a,b=s.split(':'); return int(a)*60+int(b)
mins=round(sum(sec(x['length']) for x in j['films'])/60)
md=index.read_text().replace('2 hours 44 minutes · 2,500 English cues',f'{mins//60} hours {mins%60} minutes · {count:,} English cues')
lines=[trans.read_text().splitlines()[0]]
for cue in r['vtt'].strip().split('\n\n')[1:]:
 t,words=cue.split('\n',1);a=int(clock(t.split(' --> ')[0]));lines.append(f'{a//60}:{a%60:02d}   '+words.replace('\n',' '))
assert len(lines)==48
for p,body in [(index,md),(trans,'\n\n'.join(lines)+'\n'),(page,d)]:
 tmp=root/('new-'+p.name);tmp.write_text(body);tmp.replace(p)
print(mins,count)
