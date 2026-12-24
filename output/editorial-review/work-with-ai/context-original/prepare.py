from pathlib import Path
s=Path('../prompting-original/update.py').read_text()
for a,b in [('transcripts/12','transcripts/13'),("home=j['films'][10]","home=j['films'][11]"),("home['i']==11","home['i']==12"),('questions-matter','prompting-matters'),('f110c4dc389e26f71a3e152fc7dce1dc9c4a35cb','86b5f2171df3c3b67b74f048f59778abd769dc46'),("row=j['films'][11]","row=j['films'][12]"),("row['i']==12","row['i']==13"),('prompting-original','context-original'),('promptStyleDone','contextStyleDone'),("oldLength='3:29'","oldLength='3:51'"),('edits12','edits13'),('59.4,118.7,150.65','46.85,99.69,198.46'),('Play video 12','Play video 13'),('<b>13','<b>14'),('<b>12','<b>13'),('span>Prompting Matters','span>Context Matters'),('==[10,11]','==[11,12]')]:s=s.replace(a,b)
s=s[:s.index("note='")]+"""note='Luke and Nate share one question on screen. The five sources light up as the narrator names them. The missing caption at 1:20 is back. Watch Nate add his pickup preference in a new chat, then see what happens when it scrolls out of view in a long conversation. The recap after the five sources is cut.'
"""+s[s.index('rec=json'):]
s=s[:s.index('jumps=')]+"""jumps=[[0,'Calculator'],[12.94,'Two chats'],[16.44,'Same question'],[26.35,'Luke’s answer'],[39,'Nate’s answer'],[53.36,'Earlier in this chat'],[70.52,'Context window'],[80.42,'Five sources'],[87.95,'Current chat'],[93.05,'Optional sources'],[100.4,'Personalization'],[107.61,'Coding example'],[116.18,'Saved memory'],[131.38,'Projects'],[158.06,'Laptop assignment'],[166.49,'Different chat'],[172.19,'Restore the preference'],[179.94,'Long conversation'],[195.62,'Type it again'],[199.77,'Fresh chat'],[204.5,'Closing thought']])
""" +s[s.index('items=[]'):]
s=s[:s.index('def totals')]+"""def totals(s):
 return s.replace('Your Home Base and Questions Matter','Your Home Base, Questions Matter and Prompting Matters').replace('Four lessons remain in review','Three lessons remain in review').replace('4 shipped locally · 42 review cuts','5 shipped locally · 41 review cuts').replace('2,485 English cues',f"{sum(x['vtt'].count('-->') for x in j['films']):,} English cues")
data=totals(data)
""" +s[s.index("md=md.replace('('+old"):]
s=s[:s.index("txt=totals")]+r"""txt=totals(txt).replace('?lesson=12','?lesson=13')
txt=txt[:txt.index('## [Context Matters]')]+f'Local release `86b5f217` is queued for batch deployment. [Shipping checks](../../../video-audit/prompting-matters-detail-2026-12-23/REVIEW.md)\n\n## [Context Matters](context-original/{outfile.name}) · {row["length"]}\n\n'+note+'\n\n'+txt[txt.index('## [Evaluation Matters]'):]
assert row['length']=='3:35' and len(lines)==58
""" +s[s.index('outputs={'):]
Path('update.py').write_text(s)
s=Path('../prompting-original/check.cjs').read_text()
for a,b in [('lesson=12','lesson=13'),("inputValue(),'12'","inputValue(),'13'"),('{12:{','{13:{'),('[12].','[13].'),('f.captions,50','f.captions,57'),('118.56','99.65'),('17.6,45.6,59.8,77.7,87.4,94.8,99.5,111,118.3,129,140.3,151.1','14.5,18.85,46.4,78.4,83.8,99.73,115.33,164.9,174.6,181.46,184.7,198.24'),('prompting-original','context-original'),('prompting-matters','context-matters'),('count(),17','count(),21'),('46.6','39'),("selectOption('11')","selectOption('12')"),('questions-original/','prompting-pauses/')]:s=s.replace(a,b)
s=s[:s.index(" of [[0,")]+""" of [[0,'Calculator'],[12.94,'Two chats'],[80.42,'Five sources'],[100.4,'Personalization'],[166.49,'Different chat'],[179.94,'Long conversation'],[195.62,'Type it again']]){
""" + s[s.index("  await l('#updates .jump')"):]
s=s.replace("assert.equal(f.captions,57);","""assert.equal(f.captions,57);
 assert.match(await l('#spoken').innerText().catch(()=>'' ) || await l('#spoken').textContent(),/Five specific sources/);
 assert.ok(await v.evaluate(x=>Array.from(x.textTracks[0].cues).some(c=>c.startTime===80.7&&c.text.includes('Five specific sources'))));""").replace("await l('#spoken').innerText().catch(()=>'' ) || ","")
Path('check.cjs').write_text(s)
