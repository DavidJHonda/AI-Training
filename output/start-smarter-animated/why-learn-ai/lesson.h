// A school print shop, from the scribe's desk to a digital gig poster.
vector<double> starts={0,11,19.94,30.29,39.55,46.75,50.32,54.83,61.83,69.96,76.66,80.94,87.58,97.1,105.9,114.72,118.92,135.57,141.15,152.25,159.91};
vector<double> wipes={11,39.55,54.83,80.94,118.92,159.91};
void scroll(double x,double y,double s,double p){
 push(x,y,s,-4);label(0,0,330,363,3,cream,6,11);
 for(int i:{-1,1}){rr(0,i*182,374,37,15,peach,ink);oval(-175,i*182,14,17,gold,ink,4);}
 txt("By royal decree",0,-112,33,berry,BOOK,273);
 for(int j=0;j<6;j++){double f=sat(6*p-j);if(f>0){path(-123,-62+j*28);for(int k=0;k<60*f;k++)L(-123+4*k,-62+j*28+sin(k*3.4)*3);stroke(ink,4);}}
 if(p>.94){dot(92,116,37,coral,ink);dot(92,116,25,berry);path(77,121);L(74,104);L(83,113);L(92,100);L(102,113);L(109,104);L(106,121);paint(butter);}
 end();
}
void quill(double x,double y,double s){
 push(x,y,s,34);path(0,-17);B(-44,-76,-65,-193,3,-259);Q(47,-211,38,-144);L(16,-117);L(35,-122);Q(29,-57,0,-17);paint(white,ink,5);
 line(0,0,0,-208,ink,5);for(int i=0;i<4;i++)line(0,-60-30*i,-25,-93-30*i,ink,3);end();
}
void press(double x,double y,double s,double z,bool run){
 push(x,y,s);double p=run?.5-.5*cos(4.4*z):0;
 rr(0,173,432,44,6,0x994633,ink,7);
 for(int i:{-1,1}){rr(i*161,0,45,397,5,0xc25e38,ink,6);line(i*161-10,-180,i*161-10,146,peach,6);rr(i*161,175,74,58,6,gold,ink,6);}
 rr(0,-136,434,55,4,0x9b452f,ink,7);
 push(0,53*p);rr(0,-88,47,221,5,butter,ink,6);for(int i=-5;i<=4;i++)line(-19,i*17-88,19,i*17-102,ink,5);
 push(0,-48,1,-11+18*p);line(-202,0,202,0,ink,17);dot(190,0,17,coral,ink);dot(-190,0,17,coral,ink);end();
 rr(0,32,250,33,4,peach,ink,6);rr(0,59,201,21,2,dark,ink,6);end();
 rr(0,142,260,24,3,peach,ink,6);rr(0,124,239,12,1,cream,ink,4);end();
}
void poster(double x,double y,double s,double a,double p){
 push(x,y,s,a);label(0,0,246,304,5,cream);
 rr(0,-7,220,257,2,blue);
 dot(0,-9,77*p,butter);
 if(p>.3){path(-110,67);L(-44,0);L(12,48);L(54,19);L(110,57);L(110,123);L(-110,123);paint(mint,ink,4);}
 if(p>.65){title("LIVE",0,-82,65,white,HEAVY);txt("FRIDAY",0,89,36,ink,HEAVY);}
 end();
}
void mac(double x,double y,double s,double p){
 push(x,y,s);label(0,0,381,387,26,cream,6,11);rr(0,-30,332,267,21,dark,ink);rr(0,-30,304,241,13,teal);
 rr(91,148,113,11,4,ink);dot(-135,144,11,coral,ink,4);rr(0,201,326,24,5,peach,ink);
 if(p>0)poster(0,-27,.68,0,p);cursor(65+34*p,-62+71*p,.7);end();
}
void skill(double x,double y,double s,int j,double p){
 push(x,y,s);if(!j){bound(-37,0,.93,mint,"School",-7);pencil(79,122,1.34);}
 if(j==1){poster(-30,-4,.9,-9,1);push(91,42,.95,8);label(0,0,144,111,20,butter);tick(0,0,2);end();}
 if(j==2){page(-13,0,1.74,white,-7);glass(-48+85*p,-47+75*p,.88);}
 end();
}
void machine(int i,double t){
 if(!i){
 for(int k:{-1,1}){dot(k*72,64,61,dark,ink,7);dot(k*72,64,46,coral,ink);
 push(k*72,64,1,(T-t)*110);for(int j=0;j<4;j++){push(0,0,1,45*j);line(-44,0,44,0,ink,6);end();}dot(0,0,10,butter,ink,3);end();}
 rr(-34,-31,195,84,31,mint,ink,7);rr(77,-61,93,145,6,peach,ink);rr(77,-92,52,47,5,sky,ink);rr(77,-136,124,16,3,butter,ink);rr(-86,-115,36,87,5,grape,ink);rr(-86,-152,57,18,3,ink);rr(0,11,305,21,3,ink);
 double a=(T-t)*2;line(-72+28*cos(a),64+28*sin(a),72+28*cos(a),64+28*sin(a),cream,10);
 }else if(i==1){rr(-81,-21,42,163,3,peach,ink);path(-133,96);L(-133,-8);L(-34,-60);L(-34,-8);L(49,-60);L(49,-8);L(134,-8);L(134,96);paint(lav,ink);
 for(int j=0;j<4;j++)rr(-93+61*j,48,36,44,2,beat(t+j*.33,1.6)>.22?butter:cream,ink,4);
 path(33,-171);L(87,-171);L(51,-118);L(93,-118);L(14,-39);L(39,-96);L(0,-96);paint(butter,ink,4);
 }else {globe(0,0,1.17);push(0,0,1,-21);path(-107,-42);B(-298,19,204,121,129,-12);stroke(cream,7);dot(121*cos(2*(T-t)),49*sin(2*(T-t)),15,butter,ink);end();}
}
void draw(int k,double t){
 double age=T-t;
 if(k==0){
 bg(sea,3);rect(0,584,1280,136,0xbd633e);line(0,584,1280,584,ink,7);
 lead("You’re a","scribe.",300,326,473,89);if(T>1.84)reveal("THE 1450s",289,491,289,1.84,butter,3,34);
 double u=sat((T-3.18)/5.6);scroll(872,394,1.14,u);
 quill(731+260*(6*u-floor(6*u))+358*e(8.65,.7),323+32*floor(6*u)+5*sin(T*29),.91);
 if(T>8.5)reveal("Steady work.",848,574,350,8.5,mint,2,36);
 }else if(k==1){
 bg(grape,2);lead("A printing","press.",313,302,497,74);tag("MAINZ",300,473,34,mint);press(898,373,1.08,age,T>14);
 if(T>15.8){for(int j=0;j<6;j++){double p=e(15.8+j*.32,.72);if(p>0)page(892-215*p+22*j,515+27*p,.62*p,white,-14+4*j);}reveal("1,000× faster",322,582,452,16.68,butter,1,44);}
 }else if(k==2){
 bg(dark,2);head("What would you do?");push(343,371,.71,-3);scroll(0,0,1,1);end();reveal("Ignore it",343,567,361,21.4,lav);
 if(T>23.85){enter(904,380,23.85);press(0,0,.72,age,true);end();reveal("Learn to run it",904,567,412,24.19,mint);}
 }else if(k==3||k==20){
 bg(sea,1);press(904,364,.94,age,true);
 lead("AI is today’s","printing press.",336,318,574,65);
 if(k==3){if(T>=32.67){double p=e(32.67,1);page(920,526,.84*p,white,8);tag("AI",904,515,31,mint);}reveal("Run it, or someone else will.",339,505,558,36.85,butter,-2,35);}
 else reveal("Learn to run it.",329,515,505,162.02,butter,-3,54);
 }else if(k==4||k==5){
 bg(blue,2);lead("You can","start now.",311,318,511);
 if(k==4){lineUp(907,241,583,41.2,"Find its strengths.",1,mint);lineUp(907,370,583,42.8,"Notice the gaps.",2,peach);lineUp(907,499,583,44.1,"Try your own project.",3,butter);}
 else{for(int j=0;j<3;j++){double p=pop(t+.75*j);if(p>0)poster(792+102*j,374+abs(1-j)*36,.91*p,-13+13*j,1);}reveal("One project at a time",801,574,557,48.25,butter);}
 }else if(k==6||k==9||k==10){
 bg(dark,2);double p=k==6?0:k==10?1:e(72.34,3.2);
 head(k==6?"From idea to finished work":k==9?"Skill still matters.":"Make things while you learn.",182);
 page(204+260*p,404,1.39,white,-6);poster(1061-251*p,405,1.05,6,1);
 arrow(344+243*p,398,(572-485*p)*(.22+.78*e(t,.99)),0,butter,10);
 txt("Idea",204+260*p,590,36,white,HEAVY);txt("Poster",1061-251*p,590,36,white,HEAVY);
 }else if(k==7){
 bg(0x184d90,2);lead("Before","desktop design",310,334,552,60);
 push(890,389,.91,3);label(0,0,481,412,5,white);for(int j=0;j<7;j++){double p=e(55.3+.75*j,.61);line(-180,-147+j*45,-180+359*p,-147+j*45,blue,3);}
 double u=sat((T-55.3)/.75);double j=min(6.,max(0.,floor((T-55.3)/.75)));rr(0,-125+j*45,432,42,4,butter,ink);for(int k=-20;k<=20;k++)line(10*k,-144+45*j,10*k,-144+45*j+(k%5?9:20),ink,2);pencil(-180+359*e(55.3+j*.75,.61),-147+j*45,.73,35);end();
 }else if(k==8){
 bg(berry,1);lead("Desktop","publishing",312,310,525,73);mac(915,373,1.04,e(63,2.6));
 if(T>66.13)for(int j=0;j<3;j++){double p=pop(66.13+j*.74);if(p>0)poster(465+128*j,514,.52*p,-12+j*8,1);}
 }else if(k==11){
 bg(sea,2);head("Why start now?");for(int j=0;j<3;j++){double a=81.4+j*.91;if(T<a)continue;enter(241+398*j,398,a,j*3-3);label(0,0,356,304,22,accents[j]);skill(0,-30,.64,j,e(a,1.3));txt(vector<string>{"Time to try","Faster feedback","Good habits"}[j],0,102,33,ink,HEAVY,316);end();}
 }else if(k>=12&&k<=14){
 int j=k-12;bg(j==0?blue:j==1?grape:sea,1);tag("0"+to_string(j+1),135,171,32,accents[j]);title(vector<string>{"Your time","Move faster","Good habits"}[j],348,260,66,white,HEAVY,594);
 string a[][3]={{"Try something new.","Ask questions.","Learn from the result."},{"Try an idea.","Get feedback.","Build a first draft."},{"Ask good questions.","Check answers.","Make your own call."}};
 double tt[][3]={{90,93.45,95.16},{99,100.57,102.3},{108.7,111.1,112.28}};
 for(int m=0;m<3;m++)lineUp(347,361+100*m,562,tt[j][m],a[j][m],m+1,accents[j],33);
 skill(948,373,1.34,j,e(t+2,4));
 }else if(k==15){wipeText("Start now.","Take those skills with you.",t);}
 else if(k==16){
 bg(blue,2);head("Tools change how we work",165);string a[]={"Steam engine","Electricity","Internet"},b[]={"Physical work","Factories","Information"};
 for(int j=0;j<3;j++){double z=121.7+4.25*j;if(T<z)continue;enter(235+j*403,381,z);push(0,0,.86);machine(j,z);end();txt(a[j],0,145,41,white,HEAVY);if(T>z+1.3)txt(b[j],0,205,35,butter,SERIF);end();}
 if(T<121.71){press(446,414,.72,age,true);mac(815,402,.66,1);}
 }else if(k==17){wipeText("AI could change","almost everything.",t,grape);}
 else if(k==18){bg(sea,2);tag("JULY 2025",300,235,35,butter);title("The White House",315,359,61,white,HEAVY,550);enter(921,371,t+.36,4);label(0,0,437,449,9,white);txt("Winning the Race",0,-122,41,ink,BOOK,374);line(-183,-69,183,-69,coral,6);txt("America’s AI",0,-14,42,blue,HEAVY);txt("Action Plan",0,47,45,blue,HEAVY);for(int j=0;j<4;j++)line(-151,113+17*j,-151+299*e(144+j*.58),113+17*j,ink,4);end();}
 else{bg(dark,2);string a[]={"“An industrial revolution,","an information revolution,","and a renaissance, all at once.","This is the potential that AI presents.”"};
 for(int i=0;i<4;i++){double z=vector<double>{152.24,153.63,155.18,157.52}[i];if(T>=z){enter(640,212+102*i,z);txt(a[i],0,0,54,i==2?butter:white,i==2?SERIF:BOOK,1154);end();}}
 txt("America’s AI Action Plan   /   July 2025",640,614,25,mint,HEAVY);}
}
