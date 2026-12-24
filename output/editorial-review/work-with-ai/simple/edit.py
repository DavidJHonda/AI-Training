from pathlib import Path
def orig(name):
 return Path('../source/'+name+'.h').read_text()
def save(n,s): Path(n+'.h').write_text(s)
def block(s,a,b,new):
 i=s.index(a); j=s.index(b,i);return s[:i]+new+s[j:]
a=orig('artwork')
a=block(a,'void top','void pill','''void heading(string s,C c=navy){
 if(s.empty())return;
 txt(s,640,145,44,c,HEAVY,1160);}
void top(string title,string unused="",C c=navy,C back=fog){
 bg(back);
 if(title=="Trip chat" || title=="Study chat" || title=="Summer business" || title=="Thinking about college")return;
 heading(title,(back==0x123d40||back==0x152d49||back==0x162b42)?white:navy);}
void frame(string label,string sub){
 bg(fog);heading(label);rr(316,420,592,484,25,sheet);}
''')
a=block(a,'void opener()', 'void ticket()', '''void opener(){
 if(T<40){
 bg(fog);
 bool reveal=T>=20;
 if(reveal)heading("Same tool, different results");
 else heading("How do you work with AI?");
 for(int k:{0,1}){
  double x=42+613*k;
  double y=236+62*(1-e(6.7,.65));
  small(k?"STUDENT B":"STUDENT A",x+10,y-34);
  say(true,y,k?Lines{"Quiz me on mitosis.","Ask one question at a time."}:Lines{"Help me study.",""},6.35+k*.82,x,578,33);
  if(T>=20) say(false,428,k?Lines{"In which stage do chromosomes","line up in the middle of the cell?"}:Lines{"Review your notes, make","flashcards and test yourself."},21.06+.21*k,x,578,30);
  else if(T>8.4){for(int n=0;n<3;n++)dot(x+40+24*n,474,6+2*sin(T*5-n),jade);}
 }
 return;}
 bg(fog);
 say(true,196,{"Quiz me on mitosis. Ask one question at a time."},64.48);
 guide(640,270,1138,56,66.1,penblue);
 say(false,349,{"In which stage do chromosomes line up in the middle of the cell?"},68.16);
 if(T<74){inkIn("Metaphase",96,548,700,37,71.5,.9,jade,HEAVY);}
 else{show(74);rr(640,563,1168,146,20,0xfff3ce);small("CHECK YOUR CLASS NOTES",84,528);wash(78,583,1058,76.28);
 lt("In metaphase, chromosomes line up at the cell’s equator.",87,583,36,navy,BOOK,1037);if(T>77.15)tick(1167,583,ramp(77.15));end();}}
''')
a=a.replace('bar("The nicknames describe a use for each app. All three can do more.",navy,white,32);','txt("Each app can do more than its nickname suggests.",640,548,36,jade,BOLD,1120);')
a=block(a,' bar(T<165?', '\n}', ''' if(T>170.85&&T<173.63)txt("Saturday costs $52. App A gave Friday’s fare.",640,582,37,jade,HEAVY);
 if(T>=176.27)txt("Two apps can agree and still be wrong.",640,582,39,warn,HEAVY);''')
a=a.replace('640,219,41','640,185,45').replace('rr(x,398','rr(x,398')
save('artwork',a)
s=orig('strengths')
s=block(s,' bar(T<24?', 'return;}', '')
s=s.replace('bar(T<65?"Change the format. Keep the meaning.":"Check the guide against your notes.");','if(T>64.3){line(392,308,551,308,jade,4);line(680,409,762,409,jade,4);}')
s=s.replace('392,308,551,308','392,308,506,308')
s=block(s,' bar(T<81.5?', 'return;}', ''' if(T>82){show(82);rr(639,457,1140,274,19,white);small("MY CHOICE",92,376);lt("Who could afford a book?",92,439,43,navy,HEAVY);if(T>84.3){show(84.3);lt("How did book prices change?",92,523,39,penblue);end();}end();}''')
s=s.replace('bar("Turn a recording into a checklist.");','').replace('bar("Can both claims be true?");','txt("Can both claims be true?",640,550,36,jade,HEAVY);').replace('APPLICATION    /    PAGE 2','SAMPLE APPLICATION   /   PAGE 2')
s=block(s,' bar(T<99.4?', 'return;}', '')
s=block(s,' bar(T<117.7?', '\n}', ''' if(T>125.3){show(125.3);lt("I’ll take the train home tonight.",74,606,35,jade,HEAVY);end();}''')
s=s.replace('small("AI   /   NEW FORMAT"','small(memo?"CHECKLIST":"STUDY GUIDE"').replace('MY NOTES   /   HISTORY','MY NOTES')
save('strengths',s)
s=orig('context')
s=block(s,' if(T<33.6)', ' return;}', '')
s=s.replace('top("Two chats, one question",T<52?"AFTER GRADUATION":"CHECK THE CHAT HISTORY");','top("Two chats, one question");').replace('640,221','640,247').replace('x+292,434,570,300','x+292,458,570,321').replace('x+31,318','x+31,342').replace(',374,',',398,').replace(',373,',',397,').replace(')),496,k', ')),519,k').replace('x+303,465','x+303,490').replace('x+303,515','x+303,540')
s=block(s,' rr(969,362',' return;}', ''' rr(969,395,489,321,22,navy);
 lines({"The model can use","only so much at once."},763,314,417,36,white,HEAVY);
 if(T>90.4){line(763,404,1176,404,grey,2);
 lines(T<95?Lines{"Older messages can be","shortened or left out."}:Lines{"What’s included depends","on the app and your settings."},763,451,416,28,mint);}
''').replace('y=211+76*j','y=244+83*j')
s=s.replace('assignment("WHAT’S MISSING?");','top("What’s missing?");').replace('small("OPEN ON MY LAPTOP"','small("ON MY LAPTOP"')
s=block(s,' if(T<209.3)bar(', 'rr(640,639', ' if(T>=209.3){').replace('640,639','640,606').replace(',638,',',606,').replace('Available to the model now','Available to the model now')
save('context',s)
s=orig('project')
s=s[s.index('void questions'):]
s=s.replace('assignment("01   OPEN-MINDED");','top("1. Open-minded");').replace('bar("Have I already decided what the answer will be?",navy,butter);','').replace('02    Specific','2. Specific')
s=block(s,' bar(rev?', 'return;}', '')
s=s.replace('small("MY QUESTION",575,225,mint);','').replace('How do I get better at sports?",575,301','How do I get better at sports?",575,245').replace('858,303','858,245').replace('I’m a point guard.",575,396,40','I play basketball as a point guard.",575,351,36').replace('I lose the ball under pressure.",575,454,38','Sometimes I lose the ball against",575,410,35').replace('What drills could help?",575,517,40','pressure. What drills fix that?",575,469,36')
s=block(s,' show(134);','void homework', ''' return;}
 if(T<170.04){
 top("3. On target","",navy,0xf0ebff);
 if(T<160.75){rr(640,380,1164,202,24,sheet);glass(143,393,.55);
 lines({"What energy drinks work best for","staying awake in class?"},234,350,940,46,navy,HEAVY);strike(503,351,382,159.48,warn);}
 else{rr(640,390,1164,351,24,sheet);
 lines({"I keep falling asleep in first period,","even when the class is interesting."},111,290,1060,44,navy,BOLD);
 show(166.4);lines({"What could be making me so tired","and what can I change?"},111,439,1060,45,jade,HEAVY);end();}
 return;}
 top("4. Open-ended","",navy,0xfff3dc);
 if(T<180.44){txt("Invite an explanation.",640,355,60,navy,HEAVY);if(T>174){show(174);txt("Leave room for an answer you didn’t expect.",640,464,39,jade,BOLD);end();}return;}
 rr(640,388,1150,325,24,sheet);
 lt("Should I join the debate team?",119,297,46,navy,HEAVY);
 if(T>180.72)strike(469,297,725,180.72,warn);
 show(181.3);lines({"What would joining debate add to my week","and what would I have to give up for it?"},119,403,1049,43,jade,HEAVY);end();
}
''')
s=s.replace('if(T<180.44)','if(T<176.95)').replace('assignment(final?"BUILD THE PROMPT":"ADD THE EVIDENCE");','top(final?"Build the prompt":"2. Give it the material");')
s=block(s,' bar(Lines','\n}', '')
s=block(s,' bar(T<53.9?', 'return;}', '')
s=s.replace('if(!better)bar("What can it say without the paragraph?");','').replace('bar("Keep control of the next step.");','').replace('bar("For a quick fact, just ask.");','')
for j in range(1,5):s=s.replace(str(j)+'    ',str(j)+'. ')
s=s.replace('I’m a senior writing my Common App essay about how fixing","cars with my dad taught me patience. What should the opening","help the reader understand about me?', 'I’m a high school senior writing my Common App essay about","how fixing cars with my dad taught me patience. What should","the opening help the reader understand about me?')
s=s.replace('Here are my opening paragraph and the essay question.","What is unclear or generic?', 'Here is my opening paragraph. Here is the essay question","I’m answering. What is unclear or generic?')
s=s.replace('Caption our state lacrosse photo.","One sentence. No hashtags or emojis.","Sound like a senior, not the school."},519,259,709,34','Write a caption for our team’s photo after the","lacrosse State Championship. One sentence.","No hashtags, no emojis, nothing corporate.","Sound like a senior wrote it, not the school account."},519,248,708,29')
s=s.replace('rr(236,663,443,74,9,navy);txt("My note  •  4 years of 6 a.m. practices",236,663,26,white,BOLD,417);','')
s=s.replace('Help me shape a thesis for a five-page paper on how","the Space Race reflected Cold War tensions.","Stop after the thesis and wait for my feedback.', 'Help me shape a strong thesis for a five-page paper on","how the Space Race reflected Cold War tensions.","Let’s work on the thesis first.').replace('Stop after the thesis and wait for my feedback.','Let’s work on the thesis first.').replace('85,359,873','85,359,552')
s=s.replace('small("WORK ORDER",74,497);','')
save('project',s)
s=orig('evaluate')
s=block(s,' for(int k=0;k<2;k++){','return;}', ''' if(T<30.33){show(25.52);txt("Read the answer.",640,348,56,navy,HEAVY);txt("Then ask yourself…",640,445,44,jade,BOLD);end();}
 else{for(int k=0;k<2;k++){
  show(30.33+1.03*k);int y=300+169*k;
  dot(107,y,36,k?jade:penblue);txt(to_string(k+1),107,y,35,white,HEAVY);
  lt(k?"Is it good enough for what I need?":"Is it right?",186,y,54,navy,HEAVY,1030);end();}}
 ''')
s=s.replace('bar("Match the checks to the task.");','').replace('assignment(T<194.97?"YOUR MOVE":"IF THE FIX FAILS");','top(T<194.97?"Make your move":"If the fix fails");')
s=s.replace('bar("Try another approach or ask someone who knows the subject.");','').replace('YOU   /   MY REQUEST','YOU').replace('AI   /   SAMPLE REPLY','AI')
s=block(s,' bar(T<183.15?', '\n}', '')
s=s.replace('if(T>92.92){pill(fix?"Recheck all three":"Fix it",796,653,419,jade);if(T>95.32&&!fix)cursor(1010-91*e(95.32),690-41*e(95.32),.72);}\n else lt("What’s missing?",379,649,31,jade,HEAVY);','if(T>92.92)pill(fix?"Recheck all three":"Fix it",161,594,291,jade);')
save('evaluate',s)
s=orig('more').split('void mapview')[0]
s=s.replace('bar("What would you tell it about yourself?");','').replace('say(true,182','say(true,208',1).replace('say(false,376','say(false,407').replace('What are you already good at? What problems do people','What are you already good at? And what problems do people')
s=block(s,' say(true,193',' if(T<180)', ''' say(true,153,{"I’m good with dogs and teaching younger kids math."},70.27);
 Lines response={"That gives us three realistic directions."};
 if(T>=77.92)response.push_back("Pet care, math tutoring, and a neighborhood errand service.");
 if(T>=81.30)response.push_back("Which sounds most interesting to you?");
 if(T>=82.84)response.push_back("And which would be easiest to start?");
 say(false,323,response,74.42);
 return;}
''')
s=s.replace('bar("Ask for a starting point.");','').replace('top("Summer business","EARLY ROUND");','top("Early round");').replace('top("Summer business","LATER ROUND   /   LAWN CARE");','top("Later round");')
s=block(s,' bar(T<194?', 'return;}', '')
s=s.replace('640,611','640,579')
save('more',s)
a=Path('artwork.h')
a.write_text(a.read_text().replace('case 16:tools();break;', ''))
s=Path('project.h').read_text().replace('if(T<120){','if(T<116.8){').replace('if(T<150){','if(T<148.57){')
s=s.replace('lt("How do I get better at sports?",575,245','if(T<122.34){lines({"Give enough detail to get","an answer that fits."},575,340,640,43,white,HEAVY);return;}lt("How do I get better at sports?",575,245')
s=s.replace('if(T<160.75){rr','if(T<155.53){lines({"Ask about the problem","you actually need to solve."},178,326,950,61,navy,HEAVY);return;}if(T<160.75){rr')
Path('project.h').write_text(s)
def fix(n,*pairs):
 p=Path(n+'.h');s=p.read_text()
 for a,b in pairs:
  assert a in s,a
  s=s.replace(a,b)
 p.write_text(s)
fix('artwork',('if(T>=20) say(false','if(T>=8.72) say(false'),('21.06+.21*k','8.72+.26*k'),('Review your notes, make","flashcards and test yourself.', 'Try flashcards. Review","your notes.'),('if(T>8.4)','if(T>7.68)'),('guide(640,270,1138,56','guide(640,274,1138,43'))
fix('strengths',('for(int k=0;k<3;k++){double y=358+k*91;', 'if(T<=82)for(int k=0;k<3;k++){double y=358+k*91;'),('show(82);rr(639,457','show(82);rr(639,457'),('line(392,308,506,308','line(382,304,512,304'))
fix('context',('arrow(1148,653','arrow(1148,621'),('rr(969,395,489,321','rr(969,395,489,359'),('line(556,y,700,y','line(556,y,700,y'))
fix('project',('rect(0,157,523,563','rect(0,184,523,536'),('clip(0,157,523,563','clip(0,184,523,536'),('clip(0,157,476,563','clip(0,184,476,536'),('if(T<91.9){','if(T<110){'),('if(T<110){homework(false);return;}',''),('AI   /   SAMPLE REPLY','AI'),('AI   /   DRAFT','AI'),('MY OPENING   /   DRAFT','MY OPENING'),('ESSAY QUESTION   /   EXAMPLE','ESSAY QUESTION'),('show(131.68)','show(131.68)'))
