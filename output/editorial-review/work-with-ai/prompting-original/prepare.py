from pathlib import Path
q=Path('../questions-original')
s=(q/'update.py').read_text()
for a,b in [('transcripts/11','transcripts/12'),("home=j['films'][9]","home=j['films'][10]"),("home['i']==10","home['i']==11"),('your-home-base','questions-matter'),('4ddc9acb1bac811933823d650b52298d32f98eb6','f110c4dc389e26f71a3e152fc7dce1dc9c4a35cb'),("row=j['films'][10]","row=j['films'][11]"),("row['i']==11","row['i']==12"),('questions-original','prompting-original'),('questionStyleDone','promptStyleDone'),("oldLength='3:17'","oldLength='3:29'"),('edits11','edits12'),('108.45,137.55,154.86','59.4,118.7,150.65'),('Play video 11','Play video 12'),('<b>12','<b>13'),('<b>11','<b>12'),('span>Questions Matter','span>Prompting Matters'),('==[9,10]','==[10,11]')]:s=s.replace(a,b)
s=s[:s.index("note='")]+"""note='Each move keeps its heading as the prompt changes. Look for the full Common App request beside the wrench, the draft and assignment together, the lacrosse caption instructions and the stopping point for the Space Race paper. The recap after the essay example is gone. Two faint repeated sounds in the pauses have been softened.'
"""+s[s.index('rec=json'):]
s=s[:s.index('jumps=')]+"""jumps=[[0,'Opening'],[13.74,'What AI knows'],[24.15,'Prompting'],[36.7,'Share your situation'],[46.6,'Essay opening'],[51.04,'Common App'],[61.21,'Give it the material'],[78.55,'Draft and assignment'],[86.23,'Unclear or generic?'],[88.87,'Describe the answer'],[100.77,'Lacrosse photo'],[108.47,'Full caption request'],[120.57,'One job at a time'],[141.27,'Space Race'],[149.27,'Thesis first'],[152.52,'Quick fact'],[172.49,'Briefing']])
""" +s[s.index('items=[]'):]
s=s[:s.index("data=data.replace('The opener")]+"""def totals(s):
 return s.replace('Where AI Works Best and Your Home Base','Where AI Works Best, Your Home Base and Questions Matter').replace('Five lessons remain in review','Four lessons remain in review').replace('3 shipped locally · 43 review cuts','4 shipped locally · 42 review cuts').replace('2,481 English cues',f"{sum(x['vtt'].count('-->') for x in j['films']):,} English cues")
data=totals(data)
""" +s[s.index("md=md.replace('('+old"):]
s=s[:s.index("md=md.replace('The Work")]+r"""md=totals(md)
txt=totals(txt).replace('?lesson=11','?lesson=12')
txt=txt[:txt.index('## [Prompting Matters]')]+f'Local release `f110c4dc` is queued for batch deployment. [Shipping checks](../../../video-audit/questions-matter-detail-2026-12-23/REVIEW.md)\n\n## [Prompting Matters](prompting-original/{outfile.name}) · {row["length"]}\n\n'+note+'\n\n'+txt[txt.index('## [Context Matters]'):]
assert row['length']=='3:02' and len(lines)==51
""" +s[s.index('outputs={'):]
Path('update.py').write_text(s)
s=(q/'check.cjs').read_text()
for a,b in [('lesson=11','lesson=12'),("inputValue(),'11'","inputValue(),'12'"),('{11:{','{12:{'),('[11].','[12].'),('f.captions,47','f.captions,50'),('137.66','118.56'),('26,85.9,91,104.8,108.6,127,137.8,155.1','17.6,45.6,59.8,77.7,87.4,94.8,99.5,111,118.3,129,140.3,151.1'),('questions-original','prompting-original'),('questions-matter','prompting-matters'),('count(),14','count(),17'),('62.94','46.6'),("selectOption('10')","selectOption('11')"),('home-base-transfer/','questions-original/')]:s=s.replace(a,b)
s=s[:s.index(" of [[0,")]+""" of [[0,'Opening'],[36.7,'Share your situation'],[61.21,'Give it the material'],[88.87,'Describe the answer'],[120.57,'One job at a time'],[149.27,'Thesis first']]){
""" + s[s.index("  await l('#updates .jump')"):]
s=s.replace("const local=n=>url.pathToFileURL(path.resolve(__dirname,'../..',n)).href;","const local=n=>'http://127.0.0.1:18974/output/editorial-review/'+n;")
Path('check.cjs').write_text(s)
