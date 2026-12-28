"""Scene-level changes for the longer examples and recaps."""
def revise(i,change,section):
 if i==9:
  def lesson(old,new):change('lesson',old,new)
  lesson('tiles(929,375,1.18,t);','''{
   const string strengths[]={"Reshape your material","Explore possibilities","Find what matters","Work through problems"};
   for(int j=0;j<4;j++){
    if(T<t+.42*j)continue;
    enter(660,209+117*j,t+.42*j);
    pointNumber(j+1,0,0);
    txt(strengths[j],62,0,39,cream,HEAVY,525,0);end();
   }}''')
  lesson('tag("01",127,163,32);head("Reshape your material",172,57);','numberedHeading(1,"Reshape your material",154);')
  lesson('desk(ocean);if(k==9){','desk(ocean);numberedHeading(1,"Reshape your material",154);push(0,64);if(k==9){')
  lesson('109,35,70.15);}break;', '109,35,70.15);}end();break;')
  lesson('tag("02",149,165,32,mint);head("Explore possibilities",167,58);','numberedHeading(2,"Explore possibilities",154);')
  lesson('tag("03",150,159,32,lav);head("Find what matters",163);','numberedHeading(3,"Find what matters",154);')
  lesson('head("Work through problems",174,64);tag("04",122,171,36,peach);','numberedHeading(4,"Work through problems",154);')
  lesson('steps("Break it down",{"Steps","Options","Compare"},{117.5,119.3,120},t,teal);','''{
  desk(teal);numberedHeading(4,"Work through problems",154);
  const double at[]={117.5,119.3,120};
  for(int j=0;j<3;j++){
   if(T<at[j])continue;
   if(j)routeLine(402+407*(j-1),416,67,0,at[j]-.12,.34);
   enter(233+j*407,416,at[j],2*j-2);
   label(0,0,310,144,15,accents[j]);
   txt(vector<string>{"Steps","Options","Compare"}[j],0,0,48,ink,HEAVY,271);
   end();
  }}''')
  lesson('desk(teal);split("Trip on"','desk(teal);numberedHeading(4,"Work through problems",154);push(0,65);split("Trip on"')
  lesson('158,36,126.62);break;', '158,36,126.62);end();break;')
  lesson('steps("Your judgment",{"Check facts","Check context","Decide"},{157.2,160.5,162.4},t);','''{
  desk(grape);head("Your judgment",157,58);
  for(int j=0;j<3;j++){
   double at=vector<double>{157.2,160.5,162.4}[j];
   if(T<at)continue;
   enter(640,295+j*119,at);
   tick(-236,0,e(at,.32)*1.42,mint);
   txt(vector<string>{"Check facts","Check context","Decide"}[j],-165,0,54,cream,HEAVY,610,0);
   end();
  }}''')
 if i==12:
  section('stage','void heading(','// A prompt','void heading(int n,string word){numberedHeading(n,word,151);}')
  change('stage','desk(pine);split(big?', 'desk(pine);push(6,45,.9);split(big?')
  change('stage','big?164.7:156.4);','big?164.7:156.4);end();')
  # Translate the example after its background and restore before the fixed heading.
  # Move stamps, checks, and callouts with their examples throughout the reveals.
  change('lesson','347+579*j,373,5.32','347+579*j,430,5.32')
  change('lesson','925:345,405,173','925:345,462,173')
  change('stage','desk(ocean);\n if(T<46.18){','if(T<46.18){\n  desk(ocean);push(0,39);')
  change('stage','desk(indigo);\n  bool improved','desk(indigo);push(0,42);\n  bool improved')
  change('stage','desk(brick);push(0,61);','desk(brick);push(0,36);push(0,61);')
  change('stage','folder(925,482','folder(925,452')
  change('stage','desk(grape);\n  for','desk(grape);push(0,44);\n  for')
  change('stage','desk(pine);monitor','desk(pine);push(0,40);monitor')
  change('stage','desk(ocean);enter(317','desk(ocean);push(0,42);enter(317')
  change('stage','desk(grape);\n  if','desk(grape);push(0,40);\n  if')
  change('stage','desk(indigo);\n  bool better','desk(indigo);push(0,39);\n  bool better')
  change('stage','desk(teal);\n  for','desk(teal);push(0,48);\n  for')
  change('stage','desk(brick);\n  for','desk(brick);push(0,42);\n  for')
  change('stage','desk(ocean,1);','desk(ocean,1);push(0,38);')
  for move in range(1,5):
   change('stage',f' heading({move},',f' end();heading({move},')
  section('stage','  paper(903,376,"Your prompt"',' }else ending(','''  const double at[]={158.19,160.83,162.35,166.49};
  const string names[]={"Share your situation","Give it the material","Describe the answer you want","One job at a time"};
  for(int j=0;j<4;j++){
   if(T<at[j])continue;
   enter(612,203+124*j,at[j]);
   pointNumber(j+1,0,0);
   txt(names[j],63,0,38,j==3?butter:cream,HEAVY,566,0);
   end();
  }''')
 if i==13:
  # The first two sources belong to the chat. Only the three optional tools
  # form the numbered set in the voice track.
  change('context','head("Personalization",157,62);','numberedHeading(1,"Personalization",154);')
  section('lesson',' case 20:',' case 26:', ''' case 20:desk(ocean);numberedHeading(1,"Personalization",154);
  push(0,65);split("Set your","preferences.","",t);
  paper(920,375,"About you",{"My interests","My experience","Answer format"},{117.4,119.9,121.4},530);end();break;
 case 22:desk(teal);numberedHeading(2,"Saved memory",154);
  push(0,65);split("For future","chats","",t);end();
  folder(912,467,1.08,"Useful details",133.7,mint);break;
 case 23:desk(pine);numberedHeading(2,"Saved memory",154);
  note(304,411,"I love","pickup trucks.",butter,-6,459);routeLine(589,405,91,0,142.85,.67);
  if(T>143.15){enter(941,425,143.15);car(0,0,1,true,e(143.15,.76));end();}break;
 case 24:case 25:desk(grape);numberedHeading(3,"Projects",154);
  folder(313,466,1.03,k==24?"One project":"Summer job",t);
  paper(921,438,k==24?"Keep together":"Job search",k==24?vector<string>{"Instructions","Files","Related chats"}:vector<string>{"Résumé","Applications","Interview practice"},{t+.66,t+2.4,t+3.77},522);break;''')
  change('lesson','case 26:wipeText("Pick up","where you left off.",t);break;', '''case 26:desk(grape);numberedHeading(3,"Projects",154);
  push(640,426,1+.035*e(t,3),-2);
  title("Pick up",0,-58,79,cream,HEAVY);
  title("where you left off.",0,46,89,butter,SERIF,1120);end();break;''')
