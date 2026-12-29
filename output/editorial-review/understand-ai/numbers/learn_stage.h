// New voice clock, seconds. The project draws in 1280 x 720 coordinates
// with the visible teaching area from y=56 to 720.
void court(){
 desk(ocean);
 const bool again=T>=14.75;
 head(T<12.15?"Try a shot":again?"Give it more power":"Just short",139,58);
 line(80,620,1200,620,white,7);
 rr(1105,415,22,404,4,cream,ink);rr(1066,275,31,216,7,white,ink);
 line(1084,315,1107,315,ink,14);
 double p=sat((T-(again?15.15:9.80))/(again?2.05:2.36));
 // The first ball clips the leading edge. Its rebound loses height.
 double x=201+658*p, y=508-710*p+469*p*p;
 double spin=p*310;
 if(!again && T>12.16){
  double u=T-12.16;
  x-=124*min(u,1.93);spin+=min(u,1.93)*174;
  y=267-95*u+263*u*u;
  if(u>1.28){u-=1.28;y=576-142*u+220*u*u;if(u>.65)y=576;}

 }
 if(again){
  x=201+754*p;y=508-856*p+636*p*p;
  if(T>17.2){double u=T-17.2; x+=20*min(u,1.68);y=288+211*u+216*u*u;
   if(u>.76){u-=.76;y=576-196*u+213*u*u;if(u>.92)y=576;}
   spin+=min(T-17.2,1.68)*120;
  }
 }
 for(int j=0;j<=22;j++){
  double v=j/22.;
  if(again||v<p)dot(201+658*v,508-710*v+469*v*v,again?3:5,again?sky:white);
  if(again&&v<p)dot(201+754*v,508-856*v+636*v*v,5,butter);
 }
 if(!again && T>=12.17){
  push(853,313,1+beat(12.16,.45)*.28);
  for(double a:{1.85,2.37,2.94})line(23*cos(a),23*sin(a),48*cos(a),48*sin(a),butter,7);
  end();
 }
 oval(x,612,52-26*sat((575-y)/350),6,ink);
 push(x,y,1,spin);dot(0,0,42,peach,ink,5);line(0,-41,0,41);line(-41,0,41,0);
 for(int h:{-1,1}){path(h*27,-31);Q(0,0,h*27,31);stroke();}end();
 double swish=again?beat(17.22,.76):0;
 for(int j=-2;j<=2;j++)line(954+38*j,320,954+27*j+swish*16,410+swish*26,cream,4);
 for(int j=1;j<=2;j++)line(954-38*2+j*8,320+30*j+swish*9*j,954+38*2-j*8+swish*9*j,320+30*j+swish*9*j,cream,3);
 rr(954,316,192,16,6,coral,ink);
 if(again&&T>=17.68)tick(1175,218,2,mint);
 if(T>=17.12)reveal("Try",211,424,163,17.12,butter,-3);
 if(T>=17.74)reveal("Check",435,424,221,17.74,cream,1);
 if(T>=18.5)reveal("Adjust",689,424,221,18.5,mint,-2);
}
void loopArt(double a,double b,double c,double y=398){
 double when[]={a,b,c};
 for(int j=0;j<3;j++){
  double x=244+396*j,at=when[j];
  if(T<at)continue;
  if(j){double p=ramp(at,.27);if(p>.01)arrow(x-241,y,84*p,0,cream,7*p);}
  enter(x,y,at);tile(0,0,Words{"Guess","Check","Adjust"}[j],275,accents[j],125,55);end();
 }
 double p=e(c+.25,.54);
 if(p>0){
  path(1036,y+85);
  for(int i=1;i<=48;i++){double u=i*p/48;L(1036-792*u,y+85+u*(1-u)*395);}
  stroke(mint,7);
  if(p>.93)arrow(277,y+101,-33,-16,mint,7);
 }
}
void compareGuess(){
 desk(indigo);
 double lift=e(29.35,.59);
 title("Peanut butter and ___",640,349-133*lift,81-12*lift,cream,HEAVY,1130);
 if(T<29.9){push();alpha(1-lift);word("What would you guess?",640,488,45,mint);end();}
 if(T>=29.93){
  word("Guess",344,353,43,cream);
  if(T<31.45){for(int j=0;j<3;j++)dot(314+j*30,478,8+2*sin(T*6-j),cream);}
  else {enter(344,478,31.45);tile(0,0,"cloud",424,peach,134,64);end();}
 }
 if(T>33.39){
  word("Training example",930,353,43,cream);
  if(T<36.18){for(int j=0;j<3;j++)dot(900+j*30,478,8+2*sin(T*6-j),cream);}
  else {enter(930,478,36.18);tile(0,0,"jelly",424,mint,134,64);end();}
 }
 strike(344,478,225,37.24,russet);
 if(T>38.18)tick(1082,478,1.3);
}
void modelAndData(){
 desk(pine);
 double shift=e(56.62,.8);
 head("What AI needs to learn",148,60);
 double x=640-309*shift;
 if(T<60.94)net(x,389,.87,54.6);
 else {weights(x,413,.94,62.45,true);}
 word("A model",x,609,49,mint);
 if(T>=57.4){
  enter(943,395,57.4);
  if(T<65.44){
   push(0,0,1,-3);label(0,0,497,184,13,cream);
   txt("Peanut butter and",0,-32,45,ink,BOOK,449);txt("jelly",0,36,66,teal,SERIF);end();
  }else{
   const char *data[]={"Books & websites","Conversations & code","Images, audio & video"};
   double at[]={65.38,67.15,69.14};
   for(int j=0;j<3;j++)reveal(data[j],0,-109+j*109,505,at[j],accents[j],0,39);
  }
  end();
  word("Training data",943,609,49,butter);
 }
 if(T>=61.55)word("Starting values",329,243,33,white,BOLD);
}
void phaseCards(){
 const double beats[]={81.18,84.15,87.52};
 const double purpose[]={83.00,85.95,89.53};
 desk(grape,1);head("Three training phases",175);
 for(int j=0;j<3;j++){
  double x=240+400*j;
  enter(x,420,beats[j]);
  label(0,0,363,283,17,white);
  pointNumber(j+1,0,-137,42);
  txt(Words{"Pretraining","Instruction tuning","Preference tuning"}[j],0,-34,44,ink,HEAVY,323);
  if(T>=purpose[j]){
   line(-132,16,132,16,teal,4);
   txt(Words{"Learn patterns","Follow requests","Improve answers"}[j],0,73,37,teal,BOLD,322);
  }
  end();
 }
}
void highlightedExample(){
 desk(indigo);numberedHeading(1,"Pretraining",154);
 label(640,363,1106,165,23,white);
 txt("Peanut butter and",509,365,65,ink,BOOK,666);
 if(T<96.78)line(878,393,1095,393,ink,5);
 else{enter(987,365,96.78);rr(0,0,244,98,13,mint);txt("jelly",0,0,69,ink,BOOK);end();}
 band("Learn to predict the next word",97.53,butter,566);
}
void soundsRight(){
 desk(brick,1);
 // Lead with the warning, then make room for the question and correction.
 double lift=e(159.13,.53);
 head("AI can sound right and still be wrong.",380-207*lift,63-6*lift);
 if(T>=159.63){
  enter(640,337,159.63);balloon(0,0,640,"What is 7 × 8?",blue,63);end();
 }
 if(T>=160.56){
  double x=640-306*e(161.19,.48);
  enter(x,518,160.56);balloon(0,0,556,"The answer is 54.",cream,53);end();
  strike(x+193,518,84,161.68,russet);
 }
 if(T>=161.96){enter(941,518,161.96,-2);tile(0,0,"7 × 8 = 56",535,mint,118,70);end();}
}
void learnedChat(){
 desk(pine);head("Trained weights stay fixed",170,59);
 sliders19(324,397,.9,true);word("Two example weights",325,587,37,cream,BOLD);
 if(T>=165.86){enter(944,329,165.86);balloon(0,0,563,"My dog’s name is Spot.",blue,43);end();}
 if(T>=167.8){enter(929,474,167.8);balloon(0,0,561,"How old is Spot?",mint,43);end();}
 marker(1065,528,109,169.22);
}
void finalWords(){
 desk(indigo);
 title("AI learns from examples",640,211,71,cream,HEAVY,1100);
 title("and feedback.",640,311,82,butter,SERIF);
 double at[]={174.54,175.28,175.89,176.84};
 for(int j=0;j<4;j++){double x=217+282*j;
  enter(x,501,at[j],j%2?-2:2);tile(0,0,Words{"Guess.","Check.","Adjust.","Repeat."}[j],250,accents[j],111,49);end();}
}
void scene(){
 const double now=T;
 // Reuse the course animation primitives and reset their local clocks to
 // the matched source beat. The audio itself always runs at normal speed.
 auto phase=[](int k,double time){T=time;trainingExample(k,starts[k]);};
 push();
 if(T<3.1)draw(0,0);
 else if(T<9)draw(1,3.1);
 else if(T<20.38)court();
 else if(T<25.9){
  desk(indigo);double d=e(22.43,.78);head("The training loop",369-161*d,78-11*d);
  loopArt(23.44,24.12,24.75);
 }
 else if(T<40.02)compareGuess();
 else if(T<47.55){
  T+=45.91;edited(13,86.6);
 }
 else if(T<54.65){
  desk(grape);head("Try the next example",188);loopArt(47.39,48.08,48.78,323);
  band("Weights are the model’s internal numbers.",50.66,butter,593);
 }
 else if(T<71.46)modelAndData();
 else if(T<81.04){
  desk(grape,1);head("Three training phases",175);
  net(640,426,1.08,T>=80.8?77.66:71.46);
 }
 else if(T<91.68)phaseCards();
 else if(T<95.34)phase(15,T+9.51);
 else if(T<100.72)highlightedExample();
 else if(T<105.94)phase(15,T+3.67);
 else if(T<112.26)phase(16,T+3.67);
 else if(T<116.8)phase(17,T+3.67);
 else if(T<119.96)phase(19,T+12.33);
 else if(T<125.46)phase(20,T+12.33);
 else if(T<130.82)phase(21,T+12.33);
 else if(T<136.77)phase(22,T+12.33);
 else if(T<143.13)phase(23,T+14.49);
 else if(T<152.64)phase(24,T+14.49);
 else if(T<157.40)phase(25,T+14.49);
 else if(T<163.71)soundsRight();
 else {T-=1; if(T<171.91)learnedChat();else finalWords();}
 end();T=now;
 for(double z:{20.38,54.65,71.46,91.68,116.8,136.77,172.91})if(abs(T-z)<.26){
  push(-1160+3590*q((T-z+.26)/.52),360,1,12);
  rect(-918,-760,1818,1520,mint);rect(-804,-760,1623,1520,butter);rect(-770,-760,99,1520,coral);end();
 }
}
