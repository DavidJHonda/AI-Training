from pathlib import Path
import re
def update(p,*pairs):
 p=Path(p);s=p.read_text()
 for a,b in pairs:
  assert s.count(a)==1,(p,a[:80],s.count(a))
  s=s.replace(a,b)
 p.write_text(s)
def trim(p,a,b,sub=''):
 s=Path(p).read_text()
 i=s.index(a);j=s.index(b,i)
 update(p,(s[i:j],sub))
def md(s):return 'lessons/'+s+'.md'
ref=('In Questions Matter you learned what makes a question good, and that the skill is older than computers. When Socrates asked his famous questions, he aimed every one of them at a person.', 'In Questions Matter, you learned how to ask a better question. What changes when you ask AI instead of a person?')
update(md('prompting-matters'),ref)
trim(md('evaluation-matters'),'One option is to ignore AI.', 'When you evaluate an answer')
trim(md('questions-matter'),'Asking good questions is one of humanity', 'So what separates')
trim(md('why-learn-ai'),'## THIS HAS HAPPENED BEFORE','In July 2025','## HOW BIG COULD THE CHANGE BE?\n\n')
count=('In these four stories, compare','In these three stories, compare')
update(md('where-will-ai-land'),count)
trim(md('where-will-ai-land'),'Cane Toads.','Wider Highways.')
update('scripts/video/render_where_will_ai_land_board.py',('four-scenario','three-scenario'),('BLUE, TEAL, render_card_board','BLUE, render_card_board'),("'GPS', 'Cane Toads',","'GPS',"),('BLUE, TEAL, AMBER','BLUE, AMBER'),("'gps.png', 'cane-toads.png',","'gps.png',"))
h='index.html'
trim(h,'    /*#__PURE__*/E(SectionKicker, null, "THIS HAS HAPPENED BEFORE"),','    /*#__PURE__*/E(BodyP, null,\n      "In July 2025','    /*#__PURE__*/E(SectionKicker, null, "HOW BIG COULD THE CHANGE BE?"),\n')
trim(h,'    E(BodyP, null,\n      "One option is to ignore AI.', '    E(BodyP, null,\n      "When you evaluate an answer')
trim(h,'    /*#__PURE__*/React.createElement(BodyP, null,\n      "Asking good questions is one of humanity', '    /*#__PURE__*/React.createElement(BodyP, null,\n      "So what separates')
trim(h,'    {"title": "Cane Toads",','    {"title": "Wider Highways",')
trim(h,' Cane Toads. Australia imported cane toads',' Wider Highways. Houston spent')
trim(h,'      E("p", null, E("strong", null, "Cane Toads. "', '      E("p", null, E("strong", null, "Wider Highways. "')
update(h,count,ref,('where-will-ai-land-plans.jpg?v=20261117highwaycost','where-will-ai-land-plans.jpg?v=20261222three'))
update('scripts/test_phone_reading_wave_ten.cjs',("'GPS','Cane Toads','Wider Highways'","'GPS','Wider Highways'"),("'Australia imported cane toads to eat beetles destroying sugarcane.','They barely controlled the pests, poisoned native animals, and spread across the country.'","'GPS was built to help the military pinpoint locations and navigate around the world.','Houston spent $2.8 billion widening the Katy Freeway to ease congestion.'"),("plans.getByText('Unexpected Result',{exact:true}).count(),4","plans.getByText('Unexpected Result',{exact:true}).count(),3"))
