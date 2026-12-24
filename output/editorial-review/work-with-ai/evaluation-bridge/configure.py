from pathlib import Path
p=Path('update.py')
s=p.read_text()
s=s[:s.index("home=j")] + '''row=j['films'][13]
assert row['i']==14 and row['src']=='work-with-ai/evaluation-original/'+outfile.name
old=row['src'];new='work-with-ai/evaluation-bridge/'+outfile.name
assert (E/row['previous']).read_bytes()==live.read_bytes()
priorLength=row['length']
note='At 0:34, the original narrator connects the two questions to the three steps. Listen for a full second after “Let’s focus on the quick review process.” At 2:05, the scale leads straight from “How much is riding on it?” into the checks. The earlier review cut keeps both recap lines for comparison.'
rec=json.loads((root/'manifest.json').read_text())[0]
assert hashlib.sha256(outfile.read_bytes()).hexdigest()==rec['sha256']
def shift(t):
 return round(t+(3.30 if t>=34.53 else 0)+(.657 if t>=56.34 else 0)-(6.167 if t>=128 else 0),2)
jumps=[[shift(t),name] for t,name in row['jumps']]
jumps.extend([[32.10,'Hear the bridge'],[57.45,'Pause before Step 1'],[123.01,'How much is riding on it?']])
row.update(src=new,priorReview=old,reviewKey='evaluationBridgeDone',length=hm(round(rec['seconds'])),revised=note,vtt=vtt.read_text(),editLog=edits14(),jumps=sorted(jumps))
''' +s[s.index('items=[]'):]
s=s.replace('118.51,33.81,188.62','122.46,36.50,186.41')
s=s[:s.index('def totals')] + '''md=md.replace('('+old+') | '+priorLength+' |','('+new+') | '+row['length']+' |').replace('('+old[:-4]+'.en.vtt)','('+new[:-4]+'.en.vtt)')
assert new in md
txt=txt[:txt.index('## [Evaluation Matters]')]+f'## [Evaluation Matters](evaluation-bridge/{outfile.name}) · {row["length"]}\\n\\n'+note+'\\n\\n'+txt[txt.index('## [Beyond the First Answer]'):]
''' +s[s.index("assert row['length']"):]
s=s.replace("=='3:29'", "=='3:27'").replace('==[12,13]','==[13]')
p.write_text(s)
p=Path('check.cjs')
s=p.read_text().replace("includes('work-with-ai/evaluation-original/')","includes('work-with-ai/evaluation-bridge/')").replace("includes('detail/evaluation-matters.mp4')","includes('evaluation-original/evaluation-matters.mp4')").replace("count(),22","count(),25").replace("54.29,'Quick review'","57.59,'Quick review'").replace("82.28,'Missing prices'","86.24,'Missing prices'").replace("172.2,","169.99,").replace("181.89,","179.68,").replace("189.11,","186.9,").replace("30.8,'Two questions'","30.8,'Two questions'],[32.1,'Hear the bridge'],[57.45,'Pause before Step 1'],[123.01,'How much is riding on it[?]'").replace("jump').nth(4)","jump').nth(4)").replace("52.8,73.75,85.45,117.66,153.8,180.96,183.45,188.65,194.7","36.45,38.85,53.55,59.92,61.65,86.6,123.89,126.66,186.45")
p.write_text(s)
