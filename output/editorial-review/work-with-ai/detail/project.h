void questions(){
 if(T<116.8){
 top("1. Open-minded");
 if(T<105.1){
 lt("What do I actually need to know?",66,250,51,navy,HEAVY);
 lt("My first thought",68,363,31,grey);
 lt("Homework doesn’t help us learn.",69,451,46,navy,BOOK);
 if(T>101){show(101);strike(466,451,821,101.4,warn);end();}
 return;}
 bool rev=T>=112.04;
 say(true,194,{"",""},104.9);
 if(!rev){lines({"Homework doesn’t help students learn.","Can you help me prove it?"},84,270,1040,34);strike(308,313,466,110.85,warn);}
 else{inkIn("What does the research actually say",84,270,1040,35,112.06,.7);inkIn("about homework and learning?",84,314,1040,35,112.76,.61);}
 say(false,392,rev?Lines{"Let’s compare the evidence. When does","homework help, and when might it fall short?"}:Lines{"Here are arguments against homework."},rev?113.78:108.31);
return;}
 if(T<148.57){
 top("2. Specific","BASKETBALL   /   FILM ROOM",navy,0x123d40);
 rect(0,184,523,536,0xffc27c);
 push();clip(0,184,523,536);
 for(int k=0;k<22;k++){rect(0,157+26*k,523,2,0xe7a565);line(k%2?117:322,158+26*k,k%2?117:322,180+26*k,0xe7a565,2);}
 dot(261,175,330,0xffc27c,white,6);rr(261,219,213,202,0,0xc65e42,white,5);dot(261,321,105,0xc65e42,white,5);
 line(211,205,311,205,white,9);dot(261,236,28,0xc65e42,white,6);
 double p=e(126,4),dx=e(135,2);
 double x=166+108*p+145*dx,y=634-166*p-64*dx;
 for(int j=0;j<2;j++){double u=67+j*376+(j?-108:133)*p;dot(u,320+95*p,34,0x963336,white,5);cross(u,320+95*p,.8,white);}
 dot(x,y,43,navy,white,5);txt("PG",x,y,25,white,HEAVY);
 dot(x+50,y+16+13*sin(T*9),17,gold,ink,4);end();
 if(T<122.34){lines({"Give enough detail to get","an answer that fits."},575,340,640,43,white,HEAVY);return;}lt("How do I get better at sports?",575,245,37,white,BOLD,656);
 strike(858,245,578,125.86,peach);
 show(126.43);lt("I play basketball as a point guard.",575,351,36,white,HEAVY,652);end();
 show(129.57);lt("Sometimes I lose the ball against",575,410,35,white,BOLD,652);end();
 show(131.68);lt("pressure. What drills fix that?",575,469,36,butter,HEAVY,652);end();
 return;}
 if(T<170.04){
 top("3. On target","",navy,0xf0ebff);
 if(T<155.53){lines({"Ask about the problem","you actually need to solve."},178,326,950,61,navy,HEAVY);return;}if(T<160.75){rr(640,380,1164,202,24,sheet);glass(143,393,.55);
 lines({"What energy drinks work best for","staying awake in class?"},234,350,940,46,navy,HEAVY);strike(503,351,382,159.48,warn);}
 else{rr(640,390,1164,351,24,sheet);
 lines({"I keep falling asleep in first period,","even when the class is interesting."},111,290,1060,44,navy,BOLD);
 show(166.4);lines({"What could be making me so tired","and what can I change?"},111,439,1060,45,jade,HEAVY);end();}
 return;}
 top("4. Open-ended","",navy,0xfff3dc);
 if(T<176.95){txt("Invite an explanation.",640,355,60,navy,HEAVY);if(T>174){show(174);txt("Leave room for an answer you didn’t expect.",640,464,39,jade,BOLD);end();}return;}
 rr(640,388,1150,325,24,sheet);
 lt("Should I join the debate team?",119,297,46,navy,HEAVY);
 if(T>180.72)strike(469,297,725,180.72,warn);
 show(181.3);lines({"What would joining debate add to my week","and what would I have to give up for it?"},119,403,1049,43,jade,HEAVY);end();
}
void homework(bool final){
 top(final?"Build the prompt":"2. Give it the material");
 double t=final?176.5:92;
 int k=!final?(T>96.3?1:0):T<180.49?0:T<182.7?1:T<185.7?2:3;
 small("YOUR PROMPT",56,204,penblue);
 rr(394,415,701,351,23,pale);
 Lines steps={"For my class debate, what do our","quiz scores tell us about homework?","Use my notes. Scores rose from 6/10","to 8/10 after practice homework.","Give one claim and one limitation.","Then stop and wait for my feedback."};
 int n=k==0?2:k==1?4:k==2?5:6;
 for(int j=0;j<n;j++){
  int ix=max(0,j<2?0:j<4?1:j-2);double y=285+j*52;
  if(ix==k)wash(65,y,653,ix==0?t:ix==1?(final?180.5:96.3):ix==2?182.7:185.7,mark,46);
  lt(steps[j],78,y,32,navy,BOLD,624);
 }
 small("AI",795,204,jade,420);
 show(k==0?t+.57:k==1?(final?180.8:96.9):k==2?183.05:186.13);
 rr(995,415,443,351,19,sheet,0xd5d9d1,2);
 if(k==0)lines({"Which quiz scores","should I compare?"},800,304,396,33);
 if(k>=1)lines({"Scores rose by","two points."},800,294,382,33,navy,HEAVY);
 if(k>=2)lines({"We can’t tell what","caused the gain."},800,401,392,32);
 if(k>=3)pill("Waiting for you",994,527,366,jade);end();

}
void prompts(){
 if(T<110){
 bool two=T>=63.9;top(two?"2. Give it the material":"1. Share your situation","ESSAY CHAT");
 if(!two){
 say(true,192,T<53.9?Lines{"What should my essay opening do?"}:Lines{"I’m a high school senior writing my Common App essay about","how fixing cars with my dad taught me patience. What should","the opening help the reader understand about me?"},T<53.9?47.46:53.92);
 say(false,T<53.9?345:423,T<53.9?Lines{"Hook your reader and introduce your topic."}:Lines{"Show a moment when you wanted to rush.","What made you slow down?"},T<53.9?50.98:58.76);
return;}
 if(T<76.78){
 frame("2. Give it the material","ESSAY CHAT");
 small("MY OPENING",50,214);lines({"“Working with Dad taught","me a valuable lesson I’ll","never forget.”"},52,326,530,36,navy,BOOK,1.55);
 if(T>68){show(68);small("ESSAY QUESTION",50,544);lt("When did you learn patience?",50,612,35,navy,HEAVY,541);end();}
 for(int j:{0,1}){double a=67.2+4.1*j;show(a);rr(938,308+124*j,520,87,14,jade2);lt(j?"Essay question":"Opening paragraph",711,308+124*j,34);tick(1143,308+124*j,ramp(a+.58));end();}
 if(T>73)pill("Attached to chat",937,584,391,penblue);return;}
 bool better=T>81.04;
 say(true,183,better?Lines{"Here is my opening paragraph. Here is the essay question","I’m answering. What is unclear or generic?"}:Lines{"Help me improve my essay intro."},better?81.04:76.66);
 if(better){show(81.17);small("OPENING PARAGRAPH",80,382);small("ESSAY QUESTION",799,382);
 lines({"“Working with Dad taught me a valuable","lesson I’ll never forget.”"},79,426,678,30,navy,BOOK);
 lines({"When did you learn","patience?"},798,426,410,30,navy,BOOK);end();}
 say(false,better?503:355,better?Lines{"“A valuable lesson” is vague. What did you learn to do?"}:Lines{"Try starting with a vivid detail."},better?86.08:78.66);
 return;}
 
 if(T<148.57){
 top("3. Describe the answer you want","TEAM PHOTO   /   LACROSSE",navy,0x152d49);
 // Stadium, turf, net and crossed lacrosse sticks
 push();clip(0,184,476,536);rect(0,157,476,560,0x6595d1);
 for(int j=0;j<3;j++){rect(0,305+j*49,476,49,0x233968+0x0f0f0f*j);for(int k=0;k<43;k++)dot(k*12,328+j*49+7*sin(k),4,k%3?butter:cream);}
 rect(0,450,476,280,0x208662);line(0,600,473,507,white,7);
 for(int k:{-1,1}){push(240,494,1,k*29);line(0,289,0,-92,ink,24);line(0,289,0,-92,ice,13);path(0,-75);Q(-85,-172,-69,-244);Q(0,-262,69,-244);Q(85,-172,0,-75);paint(0xb8daef,ink,7);
 for(int j=-2;j<=2;j++)line(25*j,-236,10*j,-118,white,5);
 for(int j=0;j<4;j++)line(-59+8*j,-222+27*j,59-8*j,-222+27*j,white,5);end();}
 pill("STATE CHAMPS",235,575,320,butter,navy,32);end();
 small("YOU",519,209,mint);
 if(T<128.8)lines({"Write a caption for our lacrosse","championship photo."},519,264,705,35,white);
 else{lines({"Write a caption for our team’s photo after the","lacrosse State Championship. One sentence.","No hashtags, no emojis, nothing corporate.","Sound like a senior wrote it, not the school account."},519,248,708,29,white);}
 show(124.38);rr(875,526,712,251,16,sheet);small("AI",550,441);
 if(T<136.24){lines({"Celebrating excellence on the field!","#Winning   #Teamwork"},551,517,656,33);strike(739,561,391,133.37,warn);strike(857,516,619,134.8,warn);}
 else{lines({"Four years of 6 a.m. practices","for this one photo."},550,516,637,37,navy,BOOK);tick(1170,441,ramp(137));}end();return;}
 if(T<172.4){
 top("4. One job at a time","HISTORY CHAT");
 say(true,189,{"Help me shape a strong thesis for a five-page paper on","how the Space Race reflected Cold War tensions.","Let’s work on the thesis first."},160.58,58,1164,36);
 wash(85,359,552,166.99,mark,51);if(T>166.99)lt("Let’s work on the thesis first.",86,359,36,navy,BOLD,1108);
 show(164);for(int k=0;k<3;k++)pill(Lines{"Thesis","Outline","Draft"}[k],423+303*k,495,267,k?fog:jade,k?grey:white,29);end();
 return;}
 if(T<176.5){top("How much detail?","QUICK QUESTION");say(true,213,{"What is 7 × 8?"},172.3);say(false,381,{"56"},173.52);return;}
 homework(true);
}
