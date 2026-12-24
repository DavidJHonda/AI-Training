from pathlib import Path
p=Path('output/build-your-skills-animated/work/ship-test.cjs')
s=p.read_text()
s=s[:s.index(" await p.locator('select")]+""" const ids=['whydeeper','questionsvaluable','evaluating','flattery','unexpected'];
 const groups=['welcome','openerworkwith','openerworkwith','openerprotect','openerrealworld'];
 const labels=['Start Smarter','Work With AI','Work With AI','Avoid Traps','Navigate the Future'];
"""+s[s.index(' const movie='):]
s=s[:s.index('  if(j===1)')]+"""  if(j===0||groups[j]!==groups[j-1]) await p.locator('select[aria-label="Choose a course section"]').selectOption(groups[j],{force:true});
  await p.locator('select[aria-label="Choose a lesson in '+labels[j]+'"]').selectOption(id,{force:true});
"""+s[s.index('  const video='):]
s=s.replace('skills1','cut2').replace('if(j===6)','if(j===4)').replace('total,382','total,260').replace("const k=Math.floor(nrows/2);","const k=await rows.evaluateAll((rs,j)=>rs.findIndex(r=>r.innerText.includes(['In July 2025','So what separates','To evaluate an AI','Ask AI to improve','Houston officials'][j])),j);assert(k>=0,id);")
Path('output/five-approved-cuts/test.cjs').write_text(s)
