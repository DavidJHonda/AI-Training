// A crowded planner, two study paths and one algebra problem.
vector<double> starts={0,8.12,15.16,22.21,29.4,33.29,37.98,40.89,44.82,48,52.54,63.41,67.25,70.59,78.35,83.51,90.39,95.81,98.62,105.66,109,113.83,122.03,130.75,139.74,149.32,152,157.82,166.34,171.05,179.92,182.46,186.5,190.52,195.88,198.58,203.66,206.25,208.02,212.23,221.32,224.81};
vector<double> wipes={15.16,33.29,48,67.25,98.62,105.66,139.74,157.82,166.34,179.92,190.52,212.23};
void alarm(double x,double y,double s,double a,double hour){
 push(x,y,s,a);
 for(int j:{-1,1}){line(72*j,91,102*j,158,ink,16);push(j*98,-98,1,42*j);rr(0,0,121,64,24,coral,ink,7);end();}
 rr(0,-142,48,48,9,lav,ink,6);dot(0,0,151,butter,ink,8);dot(0,0,128,white,ink,6);
 for(int j=0;j<12;j++){push(0,0,1,30*j);line(0,-113,0,-99,ink,6);end();}
 push(0,0,1,hour*30);line(0,0,0,-70,ink,14);end();push(0,0,1,hour*360);line(0,0,0,-97,blue,9);end();dot(0,0,13,coral,ink);end();
}
void planner(){
 bg(sea,2);alarm(307,375,1.15,-8,6.25+.16*T);tag("TODAY",324,591,28,butter);
 push(888,384,1,3);notebook(0,0,561,467);txt("To do",0,-158,49,ink,HEAVY);
 string jobs[]={"History quiz tomorrow","Essay due Friday","Algebra homework","Sports and clubs","Family time"};double at[]={1.5,3.62,5.49,8.4,10.33};
 for(int j=0;j<5;j++){double y=-80+j*62;line(-236,y+25,236,y+25,0xc5cfdf,2);if(T<at[j])continue;rr(-210,y,31,31,5,accents[j],ink,3);
 push();clip(-177,y-25,428*ramp(at[j],.72),51);txt(jobs[j],-171,y,33,ink,BOLD,408,0);end();}
 end();if(T>11.73)reveal("Time to study?",327,234,474,11.87,mint,-4,43);
}
void boardchat(double t,int k){
 bg(grape,1);window(638,376,980,467,"Study session");
 if(k==7||k==8){balloon(837,275,498,k==7?"Can we go over it again?":"I’m still stuck.",blue,31);
 if(T>t+.63){enter(459,394,t+.63);balloon(0,0,519,k==7?"Sure. Which step?":"Let’s draw it.",mint,33);end();}
 if(k==7)reveal("Third time? Still fine.",666,537,611,42.57,butter,-1,41);
 if(k==8){for(int j=0;j<3;j++){double p=pop(45.37+.41*j);if(p>0){push(411+148*j,519,p);rr(0,0,128,69,8,butter,ink);txt("x",0,0,38,ink,SERIF);end();}}if(T>46.8)txt("+ 6",839,515,42,ink,HEAVY);}
 }else{
 string a[]={"I’m solving 3x + 6 = 21.","I’m solving 3x + 6 = 21.","I’m solving 3x + 6 = 21.","Can you show it another way?"};
 balloon(795,278,573,a[k-35],blue,32);
 if(k==35){if(T>200.21)reveal("I’m stuck on the first step.",679,439,721,200.21,mint,0,41);}
 else if(k<=37){balloon(488,399,600,"What could you undo first?",mint,32);if(k==36)reveal("Your turn",737,522,331,203.86,butter);
 if(k==37)reveal("Hint — look at the +6.",658,514,658,206.53,butter,0,40);}
 else{
 for(int j=0;j<3;j++){double p=pop(208.27+j*.34);if(p>0){push(372+105*j,415,p);rr(0,0,91,88,7,lav,ink);txt("x",0,0,48,ink,SERIF);end();}}
 if(T>209.15){txt("+ 6 = 21",807,412,52,ink,HEAVY);if(T>210.12){line(657,457,777,457,coral,7);line(857,457,947,457,coral,7);txt("−6",721,506,40,russet,HEAVY);txt("−6",908,506,40,russet,HEAVY);}}}
 }
}
void studyBook(double x,double y,double s){
 push(x,y,s);bound(-30,-4,1.06,mint,"History",-7);pencil(91,122,1.04,21);end();
}
void sign(double x,double y,double s){
 push(x,y,s);label(-18,-36,265,118,27,butter);txt("?",-18,-35,80,ink,HEAVY);label(65,63,174,86,22,sky);for(int j=-1;j<=1;j++)dot(65+j*32,63,10,ink);end();
}
void paths(int k){
 bg(dark,2);head(k==10?"Tools built for studying":"What do you need?",170);
 for(int j=0;j<2;j++){double a=(k==10?52.84:63.48)+j*1.11;if(T<a)continue;enter(345+j*587,414,a,j?2:-2);
 label(0,0,516,333,17,j?lav:cream);
 if(j)sign(0,-52,.68);else studyBook(0,-52,.53);
 pointLabel(j+1,startPoints::paths[j],0,70,474,42);txt(j?"Work through a problem":"Review class materials",0,123,29,ink,BOLD);end();}
}
void stack(double x,double y,double s,double t){
 push(x,y,s);for(int j=0;j<3;j++){
 double p=pop(t+j*.64);if(!p)continue;push(-155+j*155,0,p,(j-1)*12);page(0,0,1.31,accents[j]);tag(vector<string>{"NOTES","SLIDES","VIDEO"}[j],0,90,21,white,0);end();
 }end();
}
void process(int k){
 bg(blue,2);head("Gemini Notebook",146,55);
 string inputs[]={"Notes","PDFs","Slide decks","Images","Websites","YouTube videos"};
 string outputs[]={"Quizzes","Flashcards","Study guides","Audio overviews","Video overviews","Mind maps"};
 double when[][6]={{124.87,125.91,126.41,127.27,128.23,129.16},{132.05,133.99,135.27,136.27,136.77,137.74}};
 for(int j=0;j<2;j++){
 double x=281+712*j;label(x,405,422,404,16,white);txt(j?"Study aids":"Your sources",x,248,36,ink,HEAVY);line(x-178,284,x+178,284,ink,4);
 for(int i=0;i<6;i++){double p=ramp(when[j][i],.43);if(!p)continue;double y=317+49*i;
 rr(x,y,362*p,43,7,j?mint:lav);push();alpha(p);txt(j?outputs[i]:inputs[i],x,y,29,ink,BOLD);end();}
 }
 cog(639,393,.91,butter,42*T);
 for(int j=0;j<2;j++){double p=fmod(T*.58+.50*j,1.);if(T<(j?130.9:123))continue;page((j?701:483)+127*p,391,.34,j?mint:cream,-4);}
}
void moveTitle(int n,string name){tag("MOVE "+to_string(n),184,156,25,mint);title(name,691,172,55,white,HEAVY,811);}
void draw(int k,double t){
 if(k<=1)planner();
 else if(k==2||k==3){
 bg(grape,2);lead("Four more","hours?",326,329,525,82);double p=e(15.53,2.64)-e(19.09,1.89);
 alarm(896,373,1.18,0,8+p*4);reveal(T<19.9?"24 + 4 = 28":"Still 24 hours",321,507,456,16.04,butter,0,41);
 if(T>=18.57&&T<19.9)strike(316,503,322,18.57);if(k==3)reveal("What can AI do?",883,585,518,22.24,mint);}
 else if(k==4||k==5){bg(sea,1);lead(k==4?"Get through":"A patient",k==4?"the work.":"tutor.",316,310);studyBook(908,362,1.35);if(k==4)reveal("Understand it, too.",325,511,524,30.87,butter);else if(T>=34)reveal("One more question?",843,586,604,34.15,mint);}
 else if(k==6){bg(dark,2);alarm(896,371,1.18,0,1);lead("A quiz at","1 a.m.?",324,331,528,91);reveal("Ready when you are.",337,522,520,39.23,mint);}
 else if(k==7||k==8||k>=35&&k<=38)boardchat(t,k);
 else if(k==9){bg(blue,2);head("Start with a chat");sign(645,363,1);reveal("Gemini",398,555,353,49.52,mint);reveal("ChatGPT",893,555,386,50.68,butter);}
 else if(k<=11)paths(k);
 else if(k<=14){bg(sea,2);numberedHeading(1,startPoints::paths[0],173,313,510);lead("Gemini","Notebook",313,353,495,74);
 if(k==12)studyBook(906,361,1.32);
 if(k==13){stack(902,307,.91,70.78);if(T>73)arrow(902,447,0,63,butter);reveal("Exam practice",891,583,514,74.37,mint);}
 if(k==14){notebook(909,389,437,392);txt("On the test",909,304,41,ink,HEAVY);for(int j=0;j<3;j++){double y=385+63*j;txt(vector<string>{"Notes","Slides","Readings"}[j],872,y,36,ink,BOLD);if(T>78.87+j*.84)tick(1040,y,pop(78.87+j*.84));}}
 }else if(k<=17){
 bg(grape,1);numberedHeading(2,startPoints::paths[1],153);if(k==15){sign(653,331,1.03);reveal("ChatGPT Study mode",353,526,531,86.49,mint,-2,37);reveal("Gemini Guided Learning",938,526,543,88.46,butter,2,37);}
 else{for(int i=0;i<3;i++){double p=pop(90.59+i*1.35);if(p){push(272+i*365,424-i*44,p);label(0,0,321,124,19,accents[i]);txt(vector<string>{"Question","Hint","Your answer"}[i],0,0,40,ink,HEAVY,282);end();}}
 if(k==17)reveal("You do the thinking.",640,573,651,96.02,mint);}}
 else if(k==18){bg(blue,2);lead("Always","verify.",311,320,521,77);page(885,371,1.83,cream,6);glass(816+128*e(99.6,3.8),320+82*e(100,3),1.05);reveal("Check your materials.",322,491,560,101.61,mint,-1,40);reveal("Ask your teacher.",337,593,505,103.25,butter,2,39);}
 else if(k<=21){bg(sea,1);lead("Studying for","a test?",319,338,536,70);if(k<21)studyBook(887,352,1.35);else stack(889,346,1.04,113.86);reveal("Start with your class materials.",675,586,817,110.27,mint);}
 else if(k<=23)process(k);
 else if(k==24)wipeText("Your class materials.","Your study tools.",t);
 else if(k==25||k==26){bg(blue,2);moveTitle(1,"One subject per notebook");studyBook(337,417,.99);
 bound(932,420,1.04,butter,"Math",7);
 if(k==26){balloon(637,404,393,"History quiz",cream,38);if(T>154.99){balloon(648,511,317,"3x + 6 = 21",rose,36);strike(644,510,287,155.94,russet);}}
 }else if(k==27){bg(sea,2);moveTitle(2,"Give it the full picture");stack(400,392,1.13,158.58);routeLine(741,390,94,0,161.36,.67);studyBook(1025,392,.97);reveal("Include all the relevant sources.",640,599,811,162.73,butter,-1,41);}
 else if(k==28){bg(grape,2);moveTitle(3,"Quiz yourself blind");push(639,389,1,-3);label(0,0,736,229,15,cream);txt("What sped up copying",0,-38,48,ink,HEAVY);txt("in the 1450s?",0,38,52,ink,HEAVY);end();reveal("Answer first.",634,580,423,169.06,mint);}
 else if(k==29){bg(grape,2);window(638,370,1050,454,"Your quiz prompt");
 string s[]={"Generate a 10-question quiz","from these sources only.","Don’t show the answers yet.","Wait for mine, then grade me."};double z[]={172.06,174.85,176.59,178.03};
 for(int j=0;j<4;j++){if(T<z[j])continue;enter(640,277+j*80,z[j]);if(j==2)rr(0,0,812,66,11,butter);txt(s[j],0,0,47,ink,HEAVY,948);end();}}
 else if(k<=32){
 bg(sea,2);moveTitle(4,"Trace it back");window(640,390,1019,324,k==32?"Class notes":"Check the source");
 if(k!=32){txt("The printing press",574,379,54,ink,HEAVY);label(940,379,96,66,9,butter);txt("[1]",940,379,37,ink,MONO);cursor(1091-147*e(182.8,2.59),504-128*e(182.8,2.59),1-.19*beat(185.4));}
 else{rr(640,367,688*e(186.68,.94)+1,71,8,butter);txt("Printing press   •   1450s",640,365,45,ink,HEAVY);for(int j=0;j<3;j++)line(291,437+30*j,948-144*(j==2),437+30*j,ink,7);reveal("Check the original.",637,593,552,188.41,mint,-2,39);}
 }else if(k<=34){bg(blue,1);lead(k==33?"Still":"Try a learning",k==33?"stuck?":"coach.",311,342,526,72);if(k==33){notebook(910,398,494,394);txt("3x + 6 = 21",909,341,48,ink,MONO);txt("Where do I start?",901,453,45,blue,HAND,430);pencil(1077,542,.74);}else sign(918,363,1.39);}
 else if(k==39){bg(dark,2);head("Who does the thinking?",210,65);if(T>214.83)title("You do.",641,360,119,butter,SERIF);reveal("AI helps you find the next step.",645,531,913,216.47,mint);}
 else {bg(sea,2);title("Use AI to learn,",640,222,74);title("not to skip the learning.",640,333,74,butter,SERIF,1080);
 string s[]={"Practice.","Ask questions.","Explain it yourself."};double at[]={224.96,225.85,227.05};for(int j=0;j<3;j++)reveal(s[j],221+418*j,510,384,at[j],accents[j],j*2-2,35);}
}
