from film import *
title='For this course, ChatGPT is your home base.'
again='Later, try asking a second app the same question. It may catch something the first app missed or suggest a different approach. Even if both agree, check the answer against the original source.'
old='A power move for later: ask the same question in a second app. It may catch something the first app missed or suggest a different approach. If they disagree, you have something to investigate. But agreement doesn’t guarantee they’re right.'
intro='For this course, ChatGPT is your hands-on home base. Learn it well: its settings, its features, its quirks. Knowing one app deeply beats dabbling in all three.'
s=(root/'page-before.html').read_text()
def one(a,b):
 global s
 assert s.count(a)==1, a[:112]
 s=s.replace(a,b)
one('pill: "Pick a home base. Learn it deeply.", sticky: "The skills transfer. The app is just where you practice them."', 'pill: "The skills transfer.", sticky: "The app is just where you practice them."')
one('  if (!reviewMode && sectionId === "studying")','  if (!reviewMode && sectionId === "modelselection") src += "?v=20261223transfer";\n  if (!reviewMode && sectionId === "studying")')
one(next(x for x in s.splitlines(True) if 'Those choices shape much of how each app differs' in x),'')
one('  /*#__PURE__*/React.createElement(BodyP, null,\n    "'+intro+'"),\n','')
one(old,again)
one('your-home-base-home-base.jpg?v=20261107center','your-home-base-home-base.jpg?v=20261223transfer')
one('Pick a Home Base. Learn It Deeply. Two students stand behind the center workstation labeled ChatGPT, with Claude on the left and Gemini on the right. The skills transfer. The app is where you practice them.',title+' Two students stand at the ChatGPT desk between Claude and Gemini.')
one('"title": "Pick a Home Base. Learn It Deeply.","width": 1600,"height": 1150','"title": "'+title+'","width": 1600,"height": 1023')
one('"takeaway": "The skills transfer. The app is where you practice them.",','')
page=R/'index.html'
assert page.read_text()==(root/'page-before.html').read_text()
page.write_text(s)
md=(root/'lesson-before.md').read_text()
md=md.replace(next(x for x in md.splitlines() if x.startswith('Those choices shape'))+'\n\n','').replace(intro+'\n\n','').replace('Pick a Home Base. Learn It Deeply.',title).replace('Pick one and learn it deeply. The skills transfer. The app is where you practice them.',title).replace(old,again).replace('Pick a home base. Learn it deeply.\n\n','')
(R/'lessons/your-home-base.md').write_text(md)
