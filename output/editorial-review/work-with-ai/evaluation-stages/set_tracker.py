from pathlib import Path
p=Path('update.py')
s=p.read_text().replace('evaluation-bridge/','evaluation-stages/').replace('evaluation-original/','evaluation-bridge/').replace('evaluationBridgeDone','evaluationStagesDone').replace("'3:27'","'3:25'").replace('122.46,36.50,186.41','54.14,101.6,170.95')
s=s[:s.index("note='")]+"""note='Listen at 0:34 for “To answer those questions, step one is doing a quick review.” Each stage opens with the same number and color as the overview. The number clears before Read, Understand and Validate begin. Step 2 is conditional. Dig deeper if needed.'
"""+s[s.index('rec=json'):]
s=s[:s.index('def shift')]+'''names={'Quick review pause':'1 · Quick review','A closer look':'2 · Dig deeper if needed','Make your move':'3 · Make your move'}
jumps=[[round(t-1.60,2) if t>34.5 else t,names.get(label,label)] for t,label in row['jumps']]
''' +s[s.index('row.update'):]
p.write_text(s)
p=Path('check.cjs')
s=p.read_text().replace('work-with-ai/evaluation-bridge/','work-with-ai/evaluation-stages/').replace('evaluation-original/evaluation-matters.mp4','evaluation-bridge/evaluation-matters.mp4').replace('36.45,38.85,53.55,59.92,61.65,86.6,123.89,126.66,186.45','35.55,37.05,54.1,57.08,60.7,85,102.5,122.05,170.21,185.12').replace("57.45,'Quick review pause'","55.85,'1 · Quick review'],[100.1,'2 · Dig deeper if needed'").replace('123.01,','121.41,').replace('86.24,','84.64,').replace("169.99,'Make your move'","168.39,'3 · Make your move'").replace('179.68,','178.08,').replace('186.9,','185.3,').replace('workReviewDone:true','workReviewDone:true,evaluationBridgeDone:true')
s=s.replace(" const t=188.48;", """ assert.match(await l('#spoken').textContent(),/To answer those questions,/);
 assert.ok(!((await l('#spoken').textContent()).includes('Use a three-step')));
 const t=170.77;""")
p.write_text(s)
