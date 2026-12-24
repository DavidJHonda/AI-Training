from pathlib import Path
p=Path('update.py')
s=Path('../home-base-transfer/update.py').read_text().replace('transcripts/10','transcripts/11')
s=s[:s.index("row=j")] + """home=j['films'][9]
assert home['i']==10
home.update(installed='../../course-assets/your-home-base/your-home-base.mp4',localRelease='4ddc9acb1bac811933823d650b52298d32f98eb6')
assert (E/home['installed']).read_bytes()==(E/home['src']).read_bytes()
row=j['films'][10]
assert row['i']==11 and row['src']=='work-with-ai/detail/'+outfile.name
old=row['src'];new='work-with-ai/questions-original/'+outfile.name
baseline='work-with-ai/questions-original/published.mp4'
assert (E/baseline).read_bytes()==live.read_bytes()
priorLength=row['length']
note='The library, search and AI sequence returns from the published version. The repeated explanation and two chart introductions are cut. Each quality stays in view while the first question changes into the stronger one. Watch the point guard, the first-period clock and the debate microphone for the full questions in the narrator’s words.'
""" + s[s.index("rec=json"):]
s=s.replace("homeBaseTransferDone","questionStyleDone").replace("3:10","3:17").replace('edits10()','edits11()')
s=s[:s.index('jumps=')]+"""jumps=[[0,'Opening'],[19.35,'Library'],[31.8,'Search'],[44.8,'AI'],[62.94,'Answers got cheap'],[73.55,'Open-minded'],[82.4,'Homework'],[92.45,'Specific'],[101.98,'Point guard'],[117.96,'On target'],[130.15,'First period'],[139.56,'Open-ended'],[146.63,'Debate team'],[156.6,'Closing thought']])
""" + s[s.index('items=[]'):]
s=s.replace('[27.7,141.34,160.37]','[108.45,137.55,154.86]').replace('Play video 10','Play video 11').replace('index(\'<section><h2><b>11','index(\'<section><h2><b>12').replace('<b>10','<b>11').replace('span>Your Home Base','span>Questions Matter')
s=s[:s.index('data=data.replace(\'d.reviewKey')] + """data=data.replace('The opener and Where AI Works Best shipped locally and are queued for batch deployment. Six lessons remain in review.', 'The opener, Where AI Works Best and Your Home Base shipped locally and are queued for batch deployment. Five lessons remain in review.')
""" + s[s.index("md=md.replace"):]
s=s[:s.index('txt=txt[:')] + r"""md=md.replace('The Work With AI opener and Where AI Works Best have shipped','The Work With AI opener, Where AI Works Best and Your Home Base have shipped')
txt=txt.replace('?lesson=9','?lesson=11').replace('The opener and Where AI Works Best have shipped locally.', 'The opener, Where AI Works Best and Your Home Base have shipped locally. Five lessons remain in review.')
txt=txt[:txt.index('## [Questions Matter]')]+f'Local release `4ddc9acb` is queued for batch deployment. [Shipping checks](../../../video-audit/your-home-base-detail-2026-12-23/REVIEW.md)\n\n## [Questions Matter](questions-original/{outfile.name}) · {row["length"]}\n\n'+note+'\n\n'+txt[txt.index('## [Prompting Matters]'):]
""" + s[s.index("assert row['length']"):]
s=s.replace("=='2:45'","=='2:46'").replace("==[9]","==[9,10]")
p.write_text(s)
s=Path('../home-base-transfer/check.cjs').read_text()
s=s.replace('?lesson=10','?lesson=11').replace("inputValue(),'10'","inputValue(),'11'").replace('{10:{','{11:{').replace('[10].','[11].').replace('141.4','137.66').replace('60.4,61.7,83.27,141.3,145.2,155.1,159.8','26,85.9,91,104.8,108.6,127,137.8,155.1').replace('home-base/published','questions-original/published').replace('home-base-transfer/','questions-original/').replace('count(),12','count(),14').replace('home-base/your-home-base.mp4','detail/questions-matter.mp4')
s=s[:s.index(" of [[0,")]+""" of [[0,'Opening'],[73.55,'Open-minded'],[92.45,'Specific'],[117.96,'On target'],[139.56,'Open-ended'],[146.63,'Debate team']]){
""" + s[s.index("  await l('#updates .jump')"):]
s=s.replace('-79.5','-62.94').replace("selectOption('9')","selectOption('10')").replace('direct-opening/','home-base-transfer/')
Path('check.cjs').write_text(s)
