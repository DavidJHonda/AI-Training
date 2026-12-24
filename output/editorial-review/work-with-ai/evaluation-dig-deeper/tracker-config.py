from pathlib import Path
p=Path('update.py')
s=p.read_text().replace('evaluation-numbered/','evaluation-dig-deeper/').replace('evaluation-stages/','evaluation-numbered/').replace('evaluationNumberedDone','evaluationDigDeeperDone').replace("'3:27'","'3:28'").replace('77.15,104.1,185.39','116.15,149.72,164.91')
s=s[:s.index("note='")]+"""note='Listen for one full second between “three-step process” and “Step 1.” The green 2 and Dig Deeper stay at the top until Make your move. Match the check to the task is now a subtitle.'
"""+s[s.index('rec=json'):]
s=s[:s.index('jumps=')]+'''jumps=[[round(t+24906/48000,2) if t>37.75 else t,label.replace('Dig deeper if needed','Dig Deeper')] for t,label in row['jumps']]
jumps.extend([[35.83,'Pause before step 1'],[108.92,'Match the check to the task']])
''' +s[s.index('row.update'):]
p.write_text(s)
p=Path('check.cjs')
s=p.read_text().replace('work-with-ai/evaluation-numbered/','work-with-ai/evaluation-dig-deeper/').replace('evaluation-stages/evaluation-matters.mp4','evaluation-numbered/evaluation-matters.mp4').replace("count(),24","count(),26").replace('evaluationStagesDone:true','evaluationStagesDone:true,evaluationNumberedDone:true')
s=s[:s.index('25.33,')]+'''36.82,38.16,39.85,60.6,97.6,106.6,109.6,116.1,120.5,124.5,131.4,137.7,143.5,150.4,157.35,164.99,168.8,172.1'''+s[s.index(']){',s.index('25.33,')):]
s=s.replace("57.75,'1 · Quick review'","35.83,'Pause before step 1'],[58.27,'1 · Quick review'").replace("102,'2 · Dig deeper if needed'","102.52,'2 · Dig Deeper'],[108.92,'Match the check to the task'").replace('123.31,','123.83,').replace('86.54,','87.06,').replace("170.29,'3 · Make your move'","170.81,'3 · Make your move'").replace('179.98,','180.5,').replace('187.2,','187.72,')
p.write_text(s)
p=Path('check_numbers.py')
s=p.read_text().replace('58.05,101.42','58.56,101.94').replace('102.02,108.2,327,214','102.48,170.31,462,155').replace('170.40,194.36','170.91,194.87').replace('if i!=1:', 'if i in (0,1,2):')
s=s.replace('    err=np.mean', '''    if i==1:
     mask=f[115:198,519:891,0]>210
     if cnt[i]==0: initial=mask.copy()
     assert (mask & initial).sum()/initial.sum()>.96,(frame.time,'title')
    err=np.mean''')
p.write_text(s)
