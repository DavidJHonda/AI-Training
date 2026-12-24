void balance(){
 bg(fog,2,muted);
 double s=e(18,2.7),p=e(31.6,3.5);
 double x=458+255*e(.1,6)+95*e(14,6)-166*e(21,5);
 double y=520-70*p;line(0,y,1280,y,teal,7);
 if(T<22){push(x,518,1-s,5*sin(3*T)*(1-e(2,3)));for(int j:{-1,1}){
 push(j*153,-104,1,0-T*51);dot(0,0,99,cream,navy,12);for(int k=0;k<16;k++){push(0,0,1,22.5*k);line(0,0,98,0,muted,3);end();}dot(0,0,11,navy);end();}
 path(-153,-104);L(-60,-251);L(-9,-104);L(-153,-104);L(-9,-104);L(96,-240);L(-60,-251);stroke(blue,14);
 line(153,-104,75,-291,navy,12);line(-60,-251,-77,-298,navy,10);rr(-82,-300,94,17,7,navy);
 line(61,-293,123,-293,navy,14);dot(-9,-104,28,butter,navy,5);push(-9,-104,1,92*T);line(0,-34,0,34,navy,8);end();end();}
 if(T>18&&T<36){push(x,520,mix(.002,1,s)*(1-p));path(-172,-269);L(-47,-269);Q(-51,-165,46,-143);Q(194,-133,165,-69);L(-165,-69);paint(white,navy,8);
 for(int i=0;i<5;i++)line(-80+i*i*4,-222+i*19,-39+i*i*4,-222+i*19,blue,7);
 for(int i:{-1,1})line(100*i,-70,100*i,-17,grey,23);path(-189,-15);L(147,-15);Q(204,-15,210,-53);stroke(navy,15);end();}
 mid(T<18?"The bike changes.":T<33?"You bring your balance with you.":"What carries over to an essay?",139,42);
 if(T>33){show(33.25);cap("HISTORY ESSAY    /    DRAFT",150,244,600);
 lt("The invention helped everyone.",150,315,51,grey,BOOK);
 if(T>48.65){underMark(693,351,257,48.7,coral);show(49.3);lt("Everyone? What do my sources show?",150,561,37,jade,BOLD);end();}
 inkIn("The new press cut the cost of printing books.",150,411,1037,44,52.2,3,navy,BOOK);end();}
 ribbon(T<15?"What did you actually learn to do?":T<33?"You keep the skill, even when the equipment changes.":"You still decide what the evidence supports.");}
void study(){
 if(T<36){doc("THE HEADLINES   /   2015","TRACE THE SOURCE");Lines l={"Slim by Chocolate","Has the World Gone Coco?","Why You Must Eat Chocolate Daily"};
 for(int k=0;k<3;k++){double t=11.6+4*k;enter(220+k*420,260,t);rr(0,0,393,107,7,white,grey,2);txt(l[k],0,0,32,navy,BOOK,361);end();sweep(220+420*k,316,640,437,24.3+k*.5,teal,5,1);}
 show(25.8);rr(640,487,751,100,17,navy);mid("Institute of Diet and Health",487,38,white);end();
 show(30.35);ribbon("Could eating dark chocolate help people lose weight faster?",butter,ink);end();return;}
 doc("FOLLOW THE EVIDENCE","CHOCOLATE STUDY   /   2015");mid("“Slim by Chocolate”",235,55,navy,BOOK);
 if(T<84.3){mid("One source behind the headlines",333,37,jade);
 rr(640,455,918,143,12,white,grey,2);mid("Institute of Diet and Health",431,41,navy);mid("Research   /   Publications   /   About us",490,22,grey,MONO);
 show(69.4);ribbon("John Bohannon set up the study to test how news spreads.");end();if(T>79){push(825,444,ramp(79),-9);rr(0,0,508,75,7,warn);txt("INVENTED FOR THE STING",0,0,30,white,MONO);end();}return;}
 lt("15",118,379,102,blue,HEAVY);lt("people",118,465,40);lt("18 measurements per person",431,307,32,jade);
 for(int j=0;j<18;j++)for(int k=0;k<15;k++){C c=(T>92.65&&j==12)?gold:((k+j*5)%6==0?sky:teal);double s=e(84.35+.085*j+k*.068,.3);rr(436+j*40,355+k*15,30*s,11*s,2,c);}
 if(T>=92.35){rr(916,460,42,238,5,0x00000000,navy,3);for(int k=0;k<15;k++)rr(916,355+k*15,30,11,3,butter);}
 ribbon(T<92.32?"One row per person. One column per measurement.": "Test enough things and one result can stand out by chance.",navy,white,32);}
void snapshot(){
 if(T>210){bg(deep,2,sky);mid("Own what you submit.",280,73,white);show(220.7);mid("Check what you type and upload.",429,60,aqua);end();return;}
 bg(navy);mid(T<171.8?"What else will you send?":T<173.1?"The whole photo became the prompt.":"Crop first. Send only the problem.",131,39,white);
 rr(640,434,1164,493,49,ink,muted,4);push();clip(88,205,1104,458);
 double p=e(173.1,.96);push(640,434,p*1.4+1);push(-640,-434);
 rect(0,50,1400,720,0xbd8660);for(int j=0;j<92;j++)line(jitter(j)*400,j*8,1300,j*8+8*jitter(j),j%4?0xb37d54:0xc18f68,2);
 rr(647,448,482,475,2,0x8c5840);rr(640,439,478,475,2,white);
 for(int j=0;j<15;j++)line(402,254+30*j,876,254+30*j,muted,1.1);
 lines({"Alex Rivera","Cedar Hill High   /   Algebra II"},423,266,440,26,navy,BOLD,1.56);
 txt("Solve for x",640,405,26,jade);txt("3x + 7 = 28",640,464,44,navy,BOOK);
 pencil(733,580,.94,67);
 push(239,290,1,-8);rr(4,6,233,98,3,0x936443);rr(0,0,232,98,3,mark);txt("Locker",0,-23,25,navy);txt("26 – 14 – 32",0,21,29,ink,HAND);end();
 push(1016,298,1,9);rr(0,0,152,140,27,0xc1641e);rr(0,-63,164,35,8,white);rr(0,12,152,75,6,white);txt("Rx",0,-5,23,warn);txt("A. Rivera",0,27,22,navy);end();
 push(241,532,1,5);rr(0,0,316,231,5,0x99704c);rr(0,0,242,147,7,white);lines({"A. Rivera","10 Sample St.","Maple, OR"},-105,-51,214,24);for(int j=0;j<41;j++)line(-98+5*j,39,-98+j*5,60,ink,1+3*jitter(j));end();
 push(1040,558,1,-6);phoneFrame(0,0,230,275,deep2);rr(0,-45,206,108,13,fog);lines({"Jo   /   now","Can we talk","in private?"},-92,-77,180,22,ink,BOLD,1.4);end();
 if(T<173.1){for(auto r:vector<vector<double>>{{159.56,638,286,453,105},{163.4,239,290,274,143},{165,1017,290,210,169},{167.22,242,532,278,199},{169.5,1037,514,242,155}}){
 if(T>r[0]){push();alpha(e(r[0],.32));pen(butter,8);CGContextStrokeRect(g,CGRectMake(r[1]-r[3]/2,r[2]-r[4]/2,r[3],r[4]));end();}}}
 if(T>173.1){rect(81,193,1114,163,navy);rect(70,513,1130,200,navy);rect(80,355,374,159,navy);rect(826,355,374,159,navy);line(454,355,826,355,mint,5);line(454,513,826,513,mint,5);}
 end();end();end();}

void limits(){
 bool real=T>96.18;
 doc(real?"THE NEW YORK TIMES   /   REPORTING":"THOUGHT EXPERIMENTS","DRAFTKINGS");
 mid(real?"What happened to the two systems?":"Same betting history. Two possible goals.",236,44);
 for(int j=0;j<2;j++){
 double x=339+j*601;show(real?96.23+j*.48:65+j*14.9);
 rr(x,384,561,213,21,white,j?teal:berry,3);
 txt(j?"Offer support":"Offer a bonus",x,327,35,j?jade:berry,HEAVY);
 centerLines(j?(real?Lines{"A tool to flag early signs of harm","was developed but not put into use."}:Lines{"Could we spot signs of harm","and offer help instead?"}):(real?Lines{"The company used a tool to predict","who would lose more after offers."}:Lines{"Who might lose more money","if we send a promotion?"}),x,395,511,29);end();}
 if(real){show(97);rr(640,596,1162,161,13,navy);lt("DRAFTKINGS’ RESPONSE",89,549,22,mint,MONO);
 lines({"It disputes targeting people based on losses. It says it already monitors risk","and saw insufficient evidence that the proposed protection tool would work."},89,592,1102,27,white);end();}
 else{show(90);ribbon("Who could be hurt? When would you stop sending offers?");end();}}
void teams(){
 bg(fog);rr(640,388,1188,557,22,white);lt("Group chat   /   History project",86,153,32,navy,HEAVY);rule(86,192,1105);
 auto say=[](double t,double y,bool own,string who,string s,C c=jade){show(t);double x=own?364:92;
 lt(who,x,y,22,c,MONO);rr(x+404,y+61,816,77,19,own?pale:jade2);lt(s,x+19,y+61,31,navy,BOLD,780);end();};
 if(T<32.6){
 say(2.2,235,false,"MAYA","I think example three needs a different source because…");
 say(8.41,367,true,"JORDAN","We’re done. No more suggestions.",berry);
 if(T<24){show(13.55);lt("Maya stopped typing.",94,531,27,grey);end();show(20.85);mid("What would you say or do next?",610,40);end();}
 else say(24.25,516,true,"YOU","Maya, we missed the rest. Do you want to finish?",blue);}
 else if(T<50){
 say(32.63,226,false,"MAYA","…we used a summary. We need a primary source.");
 show(34.1);cap("ASSIGNMENT",98,379);lt("Use a primary source for each example.",98,433,36,navy,BOOK);
 cap("EXAMPLE THREE",98,506,320,warn);lt("A textbook summary of a soldier’s letter",98,555,36,navy,BOOK);end();
 show(41);mid("What if we quote the letter itself?",625,32,jade);end();}
 else{
 say(111.5,232,false,"MAYA","The instructions ask for a primary source.");
 say(115,367,true,"YOU","Could we use the soldier’s letter for example three?",blue);
 if(T<127){show(121.6);lt("The team replaces the summary with the letter.",95,531,29,grey);end();show(124);mid("How would you give Maya credit?",610,40);end();}
 else say(127.07,516,true,"JORDAN","Maya caught the mismatch. Thanks for speaking up!",blue);}}
void posterScene(){
 if(T<134.96){bg(0xb9c8bc);for(int k=0;k<9;k++){int x=116*k;
 rect(x,99,108,621,0x648b8e);for(int m=0;m<5;m++)line(x+25,139+13*m,x+81,139+13*m,deep2,4);
 rr(x+80,426,16,85,7,deep2);dot(x+81,411,15,muted,deep2,4);}
 rect(960,80,333,650,navy);push(603,335,1,-3);rr(0,0,292,338,3,white);rr(0,-168,85,20,2,mark);txt("SCHOOL PLAY",0,-103,22,navy,MONO);centerLines({"Midnight","Mystery"},0,-31,266,40,navy,BOOK);txt("Friday at 7",0,102,24,berry);end();
 for(int k=0;k<4;k++){double x=fmod((T-103.7)*286+k*541,2090.)-375;push(x,428+sin(T*7+k)*6,1);dot(0,-154,66,deep2);rr(-11,81,197,386,83,deep2);rr(-90,36,108,222,39,k%2?blue:teal,navy,6);rr(-99,60,92,98,32,k%2?navy:jade,ink,2);end();}
 lines({"How do you","reach people","rushing to","class?"},989,218,264,40,white,HEAVY);
 ribbon(T<112.55?"Drama club put up a poster.":"Would you stop to read it?",butter,ink);return;}
 if(T<174.98){
 doc("DRAMA CLUB   /   MIDNIGHT MYSTERY","FRIDAY   •   7 PM");
 if(T<143.45){mid("How else could you reach classmates?",269,47);
 if(T>139.62){show(139.62);mid("Bigger posters?   More posters?",440,41,jade);end();}
 ribbon("List a few ideas before you choose one.");return;}
 if(T<153.72){mid("What if nobody had to stop and read?",261,46);
 for(int k=0;k<29;k++){double h=10+90*abs(sin(T*2.8-k/3.4))*(1-abs(k-14)/18.);rr(192+32*k,437,16,h*2,8,k%2?blue:teal);}
 ribbon("What could they hear on their way to class?");return;}
 mid("School radio   +   A mystery play",264,50);
 rr(640,419,890,170,24,navy);for(int k=0;k<21;k++)line(249+20*k,383,249+20*k,456,muted,6);
 dot(978,419,60,white);dot(978,419,47,deep);push(978,419,1,60*e(159,2));line(0,-9,0,-35,white,6);end();
 txt("FM",791,419,54,butter,MONO);
 ribbon(T<165?"Borrow a movie trailer’s sense of mystery.":"Take a break. Come back and listen.");return;}
 bg(deep,2,muted);mid("SCHOOL RADIO    /    ON AIR",174,31,peach,MONO);mid("Midnight Mystery",305,76,white,BOOK);
 mid("Friday at 7     •     School auditorium",422,39,aqua);
 for(int j=0;j<67;j++)rr(146+15*j,527,7,16+72*jitter(j+12),4,sky);
 if(T>176.08)ribbon("Would you catch this on your way to class?",butter,ink);}

void replay(){
 if(T<24){bg(deep);mid(T<10.7?"Game film   /   The same play":T<19.48?"Which defender moved?":"Where is the new opening?",132,40,white);
 rr(640,406,941,442,3,0xc48e57,white,4);
 for(int i=1;i<29;i++)line(173+32*i,189,173+32*i,621,0xad7741,1.3);
 push();clip(176,189,928,434);dot(640,370,284,0xc48e57,white,4);rect(419,185,448,103,0xc48e57);
 rr(640,280,241,188,0,0xa15341,white,4);dot(640,373,75,0xa15341,white,4);end();line(585,226,695,226,white,10);dot(640,248,20,0xa15341,white,5);
 double p=e(6.9,1.7)-e(11.9,.65)+e(13.9,2);
 if(T>19.54){dot(896,445,66+6*sin(T*6),butter);arrow(687,536,166,-70,navy,7);}
 for(int j=0;j<3;j++){int x=384+j*256,y=j==1?546:449;dot(x,y,36,blue,white,4);txt(Lines{"7","4","2"}[j],x,y,31,white);
 int xx=x-(j==2?210*p:0),yy=y-106+(j==2?140*p:0);dot(xx,yy,33,warn,white,4);txt(Lines{"9","5","8"}[j],xx,yy,30,white);}
 dot(594,547,15,peach,ink,3);mid(T<19.54?"Blue has the ball. Watch the red jerseys.":"Red 8 moved to the ball. Blue 2 is free.",674,30,aqua);return;}
 doc("TEAM CHAT   /   AFTER PRACTICE","TRY A SAMPLE FILE");
 lt("Is that upload button new?",90,255,46);rr(640,478,1108,344,18,white,grey,3);
 if(T<143){lt("Ask a question",129,398,32,grey);rr(259,563,266,78,22,blue);txt("+  Upload",259,563,32,white);arrow(531,506,-126,50,teal,7);}
 else{cap("PRACTICE SCHEDULE.PDF",135,362,420);lt("Tue   /   4 pm   /   Main gym",135,442,30);lt("Thu   /   5 pm   /   East gym",135,510,30);
 line(624,335,624,615,muted,3);inkIn("Where do we meet Thursday?",683,395,448,31,143.24,1.6);
 show(145.8);lt("East gym at 5 pm.",683,493,38,jade);underMark(135,538,375,146.7);end();
 show(147.1);lt("It found the right row.",684,582,30,blue);end();}}
void ending(){
 if(T>173.2&&T<176.65){bg(deep);mid("Keep learning.",240,68,white);show(174.19);mid("Keep building.",383,68,aqua);end();show(175.25);mid("Make your move.",533,68,butter);end();return;}
 doc("A PROJECT FOR THIS WEEK","MY PLAN");rr(640,421,1049,442,10,white,muted,2);
 if(T>176.64){
 lines({"This week I’ll make __________", "for __________ and ask", "__________ for feedback."},192,316,896,52,navy,BOOK,1.72);return;}
 if(T<144.9){lt("What will you make?",190,327,55,navy,BOOK);if(sin(6*T)>0)line(189,401,189,460,blue,4);return;}
 inkIn("This week I’ll make a radio trailer",191,296,911,48,145,4,navy,BOOK);
 inkIn("for the drama club and ask",191,390,911,48,149.7,3.6,navy,BOOK);
 inkIn("the cast for feedback.",191,484,911,48,153.6,3.8,navy,BOOK);
 if(T>158){underMark(190,528,207,158);show(159);lt("I’ll bring the first cut to rehearsal on Thursday.",191,584,30,jade);end();}}
void revision(int i){switch(i){case 44:balance();break;case 45:study();break;case 46:snapshot();break;case 47:limits();break;case 48:teams();break;case 49:posterScene();break;case 50:replay();break;case 51:ending();break;}}

