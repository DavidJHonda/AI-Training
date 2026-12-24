from pathlib import Path
s=Path('../context-original/update.py').read_text()
for a,b in [('transcripts/13','transcripts/14'),("home=j['films'][11]","home=j['films'][12]"),("home['i']==12","home['i']==13"),('prompting-matters','context-matters'),('86b5f2171df3c3b67b74f048f59778abd769dc46','3c7063bdbcabb44af9b81d3c5e963bf4676818de'),("row=j['films'][12]","row=j['films'][13]"),("row['i']==13","row['i']==14"),('context-original','evaluation-original'),('contextStyleDone','evaluationStyleDone'),("oldLength='3:51'","oldLength='3:35'"),('edits13','edits14'),('46.85,99.69,198.46','118.51,33.81,188.62'),('Play video 13','Play video 14'),('<b>14','<b>15'),('<b>13','<b>14'),('span>Context Matters','span>Evaluation Matters'),('==[11,12]','==[12,13]')]:s=s.replace(a,b)
s=s[:s.index("note='")]+"""note='Listen for the one-second pause after the unworkable plan. Each question appears when you hear it. Quick review stays above Read, Understand and Validate. Look for the missing third outing and prices. In Make your move, the answer goes into a plan, gets corrected and checked, or gives way to a call to the box office.'
""" +s[s.index('rec=json'):]
s=s.replace('a call to the box office','a visit to the box office').replace('a visit to the box office','checking with the box office')
s=s[:s.index('jumps=')]+"""jumps=[[0,'Confident answers'],[11.52,'Right but useful?'],[18.47,'Three ways to fall short'],[22.08,'Hear the pause'],[30.8,'Two questions'],[34.83,'Three steps'],[54.29,'Quick review'],[56.58,'Read'],[64.42,'Understand'],[75.7,'Validate'],[82.28,'Missing prices'],[97.74,'A closer look'],[112.06,'Weigh the stakes'],[133.77,'Check sources'],[147.83,'Challenge the answer'],[162.58,'Check the math'],[172.2,'Make your move'],[176.7,'Use it'],[181.89,'Fix it'],[186.36,'Check the total'],[189.11,'Walk away'],[196.91,'Closing thought']])
""" +s[s.index('items=[]'):]
s=s[:s.index('def totals')]+"""def totals(s):
 return s.replace('Questions Matter and Prompting Matters','Questions Matter, Prompting Matters and Context Matters').replace('Three lessons remain in review','Two lessons remain in review').replace('5 shipped locally · 41 review cuts','6 shipped locally · 40 review cuts').replace('2,489 English cues',f"{sum(x['vtt'].count('-->') for x in j['films']):,} English cues")
data=totals(data)
""" +s[s.index("md=md.replace('('+old"):]
s=s[:s.index("txt=totals")]+r"""txt=totals(txt).replace('?lesson=13','?lesson=14')
txt=txt[:txt.index('## [Evaluation Matters]')]+f'Local release `3c7063bd` is queued for batch deployment. [Shipping checks](../../../video-audit/context-matters-detail-2026-12-23/REVIEW.md)\n\n## [Evaluation Matters](evaluation-original/{outfile.name}) · {row["length"]}\n\n'+note+'\n\n'+txt[txt.index('## [Beyond the First Answer]'):]
assert row['length']=='3:29' and len(lines)==59
""" +s[s.index('outputs={'):]
Path('update.py').write_text(s)
s=Path('../context-original/check.cjs').read_text()
for a,b in [('lesson=13','lesson=14'),("inputValue(),'13'","inputValue(),'14'"),('{13:{','{14:{'),('[13].','[14].'),('f.captions,57','f.captions,58'),('99.65','188.48'),('14.5,18.85,46.4,78.4,83.8,99.73,115.33,164.9,174.6,181.46,184.7,198.24','25.33,31.83,33.58,52.8,73.75,85.45,117.66,153.8,180.96,183.45,188.65,194.7'),('context-original','evaluation-original'),('context-matters','evaluation-matters'),('count(),21','count(),22'),('-39)<','-30.8)<'),("selectOption('12')","selectOption('13')"),('prompting-pauses/','context-original/'),('Five specific sources','Is it right?'),('c.startTime===80.7','Math.abs(c.startTime-31.159)<.02')]:s=s.replace(a,b)
s=s.replace('/Is it right?/','/Is it right[?]/')
s=s[:s.index(" of [[0,")]+""" of [[0,'Confident answers'],[22.08,'Hear the pause'],[30.8,'Two questions'],[54.29,'Quick review'],[82.28,'Missing prices'],[172.2,'Make your move'],[181.89,'Fix it'],[189.11,'Walk away']]){
""" + s[s.index("  await l('#updates .jump')"):]
Path('check.cjs').write_text(s)
