from pathlib import Path
p=Path('retime.py');s=p.read_text().replace("questions, follow a\\nthree-step process.","questions, follow a three-\\nstep process.")
p.write_text(s)
p=Path('evaluation-matters.en.vtt')
p.write_text(p.read_text().replace('questions, follow a three-\nstep process.', 'questions,\nfollow a three-step process.'))
p=Path('update.py')
s=p.read_text().replace('evaluation-stages/','evaluation-numbered/').replace('evaluation-bridge/','evaluation-stages/').replace('evaluationStagesDone','evaluationNumberedDone').replace("'3:25'","'3:27'").replace('54.14,101.6,170.95','77.15,104.1,185.39')
s=s[:s.index("note='")]+"""note='At 0:34, listen for “To answer those questions, follow a three-step process.” Each number now stays beside its title for the full time that title is on screen, including the examples under Quick review and Make your move. The checklist within Quick review stays unnumbered.'
"""+s[s.index('rec=json'):]
s=s[:s.index('names={')]+'''jumps=[[round(t+1.90,2) if t>34.5 else t,label] for t,label in row['jumps']]
''' +s[s.index('row.update'):]
p.write_text(s)
p=Path('check.cjs')
s=p.read_text().replace('work-with-ai/evaluation-stages/','work-with-ai/evaluation-numbered/').replace('evaluation-bridge/evaluation-matters.mp4','evaluation-stages/evaluation-matters.mp4').replace('35.55,37.05,54.1,57.08,60.7,85,102.5,122.05,170.21,185.12','36.89,38.85,54.52,58.33,64.5,74.9,86.42,98.7,104.2,107.85,171.8,179.5,186.39,192.6').replace("55.85,'1 · Quick review'","57.75,'1 · Quick review'").replace("100.1,'2 · Dig deeper if needed'","102,'2 · Dig deeper if needed'").replace('121.41,','123.31,').replace('84.64,','86.54,').replace("168.39,'3 · Make your move'","170.29,'3 · Make your move'").replace('178.08,','179.98,').replace('185.3,','187.2,').replace('evaluationBridgeDone:true','evaluationBridgeDone:true,evaluationStagesDone:true').replace('/To answer those questions,/','/To answer those questions,\\s+follow a three-step process/')
p.write_text(s)
