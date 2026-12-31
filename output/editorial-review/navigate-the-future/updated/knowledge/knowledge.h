// The retained scenes use their original clock. The new ending starts at 300 on the recording clock.
namespace assignment {
const C violet=0x392575,pine=0x07574e,ocean=0x16365e,red=0xa02e37;
void star(double x,double y,double r,C c){
 push(x,y,r);path(0,-1);for(int j=1;j<10;j++){double a=j*pi/5,d=j%2?.46:1.;L(d*sin(a),-d*cos(a));}paint(c,ink,.08);end();
}
void pencil(double x,double y,double s,double a){
 push(x,y,s,a);
 path(0,0);L(43,-16);L(43,16);paint(cream,ink,4);
 path(0,0);L(16,-6);L(16,6);paint(ink);
 rr(144,0,202,32,4,butter,ink,4);line(46,3,230,3,gold,7);
 rr(245,0,35,32,6,pink,ink,4);rr(221,0,24,34,3,muted,ink,4);end();
}
void paperSlip(double x,double y,double s,int i,double angle=0){
 push(x,y,s,angle);label(0,0,206,120,5,white,4,5);
 for(int j=0;j<5;j++)star(-72+j*32,-32,13,j<(i<0?-i:1+i%4)?gold:0xe1d6c3);
 for(int j=0;j<3;j++)line(-79,2+j*18,38+48*jitter(i+j),2+j*18,j==0?teal:muted,7);
 end();
}
void dial(double x,double y,double s,double turn,C c=cream){
 push(x,y,s);dot(6,7,91,ink);dot(0,0,90,c,ink,6);
 for(int j=0;j<12;j++){push(0,0,1,30*j);line(0,-77,0,-68,ink,4);end();}
 push(0,0,1,turn);line(0,10,0,-60,red,7);end();
 push(0,0,1,turn/12+60);line(0,7,0,-41,ink,8);end();dot(0,0,8,ink);end();
}
void tasks(int k,double x,double y,double z,double t){
 push(x,y,z);
 if(k==0){
  push(0,0,1,-7);label(0,0,206,233,6,white);txt("Quiz",0,-72,39,ink,BOOK);
  for(int i=0;i<3;i++){int yy=-20+44*i;line(-75,yy,13,yy,muted,8);
   if(T>t+i*.22){push(51,yy,ramp(t+i*.22,.23));path(-18,0);L(-5,13);L(20,-15);stroke(teal,9);end();}}
  end();pencil(63,85,.58,-53);
 }else if(k==1){
  push(0,0,1,4);label(0,0,237,220,9,cream);rr(0,-79,235,59,4,coral,ink,5);
  for(int j:{-1,1})rr(j*68,-111,15,39,6,lav,ink,4);
  for(int i=0;i<3;i++)for(int j=0;j<5;j++)rr(j*42-84,45*i-14,28,28,3,i==1&&j<3?butter:pale);
  if(T>t+.3){push(0,31,ramp(t+.3));oval(0,0,23,21,0xf5c145,warn,6);end();}end();
 }else{
  for(int j=0;j<2;j++){
   double s=ramp(t+j*.31,.44);
   push(-33+72*j,-45+85*j,.86+.14*s,j?4:-4);alpha(s);
   label(0,0,209,108,29,j?butter:cream);
   path(-59,54);L(-71,79);L(-24,54);paint(j?butter:cream,ink,4);
   txt(j?"Try this.":"Stuck!",0,0,41,ink,HEAVY);end();
  }
 }
 end();
}
void opening(){
 bg(pine,2,mint);
 double p=e(16.22,1.04);
 push(640,322-153*p,1-.31*p,-4+4*p);
 label(0,0,536,145,16,cream);
 for(int j:{-1,1})dot(237*j,0,9,ink);
 txt("Teacher",0,0,83,ink,BOOK);end();
 if(T<17.3){push();alpha(1-p);mid("Same job title",503,55,butter,HEAVY);end();}
 else if(T<22.8)mid("How does the work change?",270,44,butter,HEAVY);
 for(int j=0;j<3;j++){
  double t=16.87+.41*j,u=ramp(t,.64);
  if(u<=0)continue;
  double x=640+(j-1)*391*u;
  push(x,440+98*(1-u),.72+.28*u);alpha(u);
  tasks(j,0,0,.89,t+.22);
  txt(Lines{"Grade quizzes","Plan lessons","Help students"}[j],0,173,42,cream,HEAVY,368);end();
 }
 if(T>=22.8){
  // A teacher can spend more time helping when preparation takes less.
  double u=e(22.8,1.05),v=e(24.04,1.05);

  txt("AI helps plan. You have more time to teach.",640,274,42,butter,HEAVY,1117);
  for(int j=1;j<3;j++){
   double width=j==1?246-146*u:107+157*v;
   rr(640+(j-1)*391,664,width,14,7,j==1?lav:mint);
  }
 }
}
void incoming(){
 bg(violet,2,lav);
 if(T<37.75){
  for(int i=0;i<6;i++)paperSlip(321+11*i,400-18*i,1.5,i,10*i-26);
  tag("500 reviews",338,503,46,butter,-5);
  title("Your first",910,296,73,cream,HEAVY,555);
  title("assignment",908,415,80,mint,SERIF,575);return;
 }
 if(T<46.78){
  // The manager's message arrives as a single readable piece.
  double u=e(37.85,1.06);
  push(640,443+95*(1-u),.75+.25*u);
  label(0,0,1101,335,16,butter);path(-542,-158);L(0,66);L(542,-158);stroke(ink,6);
  if(u>0){
   push(0,108*(1-u)-82);alpha(u);
   label(0,0,1056,380,12,cream,6,8);
   txt("Your manager",0,-133,42,teal,HEAVY);
   thoughtLines({"“We’re getting bad customer feedback","on our new product. Read the last 500 reviews","and tell us what’s happening and","how we should fix it.”"},0,19,43,992,ink,BOOK);
   end();
  }
  path(-544,158);L(-544,-86);L(-257,158);paint(butter,ink,5);
  path(544,158);L(544,-86);L(257,158);paint(butter,ink,5);
  end();return;
 }
 numberedHeading(1,"Routine work",271);
 numberedHeading(2,"Judgment and decisions",475);
}
void file(int k,double x,double y,double n){
 C color=vector<C>{butter,mint,lav}[k];push(x,y);
 rr(0,0,326,120,10,color,ink,5);
 for(int j=0;j<min(7,int(n));j++)paperSlip(0,-52-j*9,.9,j,(j%3-1)*7);
 path(-178,-38);L(178,-38);L(149,72);L(-148,72);paint(color,ink,6);
 txt(Lines{"Delivery","Charging","Packaging"}[k],0,17,39,ink,HEAVY,272);end();
}
void sorting(double t,bool fast){
 double v=T-t,d=fast?.13:.98,travel=fast?.56:.91;
 int n=fast?24:6;
 for(int k=0;k<3;k++)file(k,238+402*k,543,max(0.,floor((v-k*d-travel)/(3*d))+1));
 for(int i=0;i<n;i++){
  double a=sat((v-i*d)/travel);
  if(a<=0||a>=1)continue;
  double u=q(a),x=mix(640,238+402*(i%3),u);
  paperSlip(x,mix(323,475,u)-22*sin(pi*a),.8-.33*u,i,14*sin(pi*a)*(i%3-1));
 }
 if(!fast||v<3.62)for(int i=0;i<4;i++)paperSlip(639,327-i*10,.9,i,4-i*2);
 else {push(640,312,ramp(t+3.61,.26),-5);tag("Sorted",0,0,39,mint,0);end();}
 int done=int(500*sat((v-travel)/((n-1)*d)));
 if(!fast)done=max(0,min(6,int((v+.08)/d)));
 txt(fast?"With AI":"By hand",244,267,55,cream,BOOK,360);
 txt(to_string(done)+" / 500",1041,267,53,fast?mint:butter,MONO,334);
}
void snapped(double x,double y,double s){
 push(x,y,s);
 for(int j:{-1,1}){
  push();CGContextScaleCTM(g,j,1);
  for(int a=0;a<2;a++){path(34,-12);B(110,-126,137,128,231,0);stroke(a?cream:ink,a?22:35);}
  rr(248,2,55,57,12,lav,ink,5);rr(294,2,39,35,5,white,ink,5);
  line(298,-6,298,7,ink,4);end();
 }
 for(int i=-1;i<=1;i++)line(i*16,16,i*28,42,butter,7);
 end();
}
void routine(){
 bg(violet,2,lav);numberedHeading(1,"Routine work",152);
 if(T<53.85){
  for(int i=0;i<5;i++)paperSlip(640+(i-2)*143,365+12*abs(i-2),1.23,i,8*(i-2));
  mid("What are customers saying?",569,56,cream,BOOK);return;
 }
 if(T<69.82){
  if(T<59.11)sorting(53.85,false);
  else if(T<63){
   push(293,405,1,-4);label(0,0,348,304,8,cream);
   for(int k=0;k<5;k++){line(-148,-72+k*47,144,-72+k*47,muted,3);}
   for(int k=-1;k<2;k++)line(k*92,-112,k*92,113,muted,3);
   for(int k=0;k<3;k++)rect(-116+k*91,100-(k==0?185:130-31*k),51,k==0?185:130-31*k,k?teal:coral);
   end();if(T>60.46){show(60.46);arrow(524,402,141,0,butter,7);
   thoughtLines({"You write","a summary."},930,396,55,509,cream,BOOK);end();}
   else thoughtLines({"You track","the issues."},872,399,56,590,cream,BOOK);
  }else sorting(64.65,true);return;
 }
 snapped(640,302,.81);
 txt("Customer",339,444,43,mint,HEAVY);txt("AI summary",941,444,43,peach,HEAVY);
 txt("“The cable broke.”",340,548,48,cream,BOOK,553);
 txt("“The battery failed.”",944,548,48,cream,BOOK,556);
 if(T>72.09)sweep(700,568,1176,533,72.09,coral,8,.39);
 if(T>72.59){show(72.59);txt("Broken cable",943,630,43,butter,HEAVY);end();}
}
void parcel(double x,double y,double z){
 push(x,y,z);
 path(-80,-45);L(0,-83);L(80,-45);L(80,42);L(0,83);L(-80,42);paint(0xe79648,ink,6);
 path(-80,-45);L(0,-83);L(80,-45);L(0,-7);paint(0xffd389,ink,5);
 path(0,-7);L(80,-45);L(80,42);L(0,83);paint(0xc37338,ink,5);
 path(-52,-59);L(-28,-70);L(52,-32);L(52,1);L(29,13);L(29,-21);paint(cream,ink,3);
 push(-40,16,1,26);rr(0,0,50,32,3,white);
 for(int j=-5;j<=5;j++)line(4*j,-10,4*j,9,ink,j%2?3:1);end();end();
}
void van(double x,double y,double z){
 push(x,y,z);
 label(-32,-18,245,141,10,butter);
 path(85,-57);L(145,-57);L(181,-10);L(181,47);L(85,47);paint(peach,ink,6);
 path(103,-43);L(135,-43);L(161,-9);L(103,-9);paint(ocean,ink,5);
 rr(15,45,354,22,5,ink);
 for(int j:{-101,128}){
  push(j,55,1,T*210);dot(0,0,33,ink);dot(0,0,19,cream);line(-12,0,12,0,grey,5);end();}
 parcel(-35,-14,.62);
 end();
}
void warehouse(double x,double y,double z){
 push(x,y,z);rr(0,10,250,162,4,cream,ink,5);
 path(-149,-54);L(0,-133);L(149,-54);paint(peach,ink,6);
 rr(0,39,176,103,3,navy);for(int j=-1;j<=1;j++)parcel(j*52,50,.33);end();
}
void route(double f){
 line(140,493,1158,493,ink,9);for(int j=0;j<17;j++)line(135+j*61,518,162+j*61,518,cream,4);
 warehouse(203,398,.97);van(512+263*f,410,.92);
 dial(1086,389,1,145+318*f);
}
void refund(double x,double y,double z){
 push(x,y,z,-6);label(0,0,265,135,7,mint,5,7);
 rr(0,0,232,106,9,teal);
 dot(0,0,49,cream);txt("$",0,-1,72,ink,HEAVY);
 for(int j:{-1,1})dot(j*83,0,13,cream);
 path(143,39);Q(176,-126,4,-121);stroke(butter,10);arrow(14,-121,-88,0,butter,10);end();
}
void options(bool recap){
 if(!recap&&T<85.7){
  route(e(82.1,3));mid("Did the order leave the warehouse late?",606,45,butter,BOOK);return;
 }
 double t=recap?145:90.04;
 double u=recap?1:e(t,1);
 if(T<t&&!recap){
  van(311,395,1.28);dial(954,379,1.32,127+172*e(85.7,3));
  mid("Would faster shipping help?",595,53,cream,BOOK);return;
 }
 refund(306,447,1.03);txt("Offer a refund?",306,579,46,cream,BOOK,550);
 if(u>0){
  push(0,45*(1-u));alpha(u);
  van(895+79*u,425,1.18);txt("Ship faster?",965,579,46,cream,BOOK,460);end();
 }
}
void judgment(){
 bg(pine,2,mint);numberedHeading(2,"Judgment and decisions",152);
 if(T<82.1){
  double f=e(75.48,5.4);
  route(f);
  mid(T<78.38?"Late deliveries":"What should we do about them?",608,53,butter,BOOK);
 }else if(T<98){
  if(T>=90.04)mid("AI helps compare fixes",250,42,butter,HEAVY);
  options(false);
 }else{
  parcel(297,419,1.67);
  thoughtLines({"Which fix would","you recommend?","What’s your evidence?"},854,415,53,691,cream,BOOK);
 }
}
void timeTrade(){
 bg(ocean,2,sky);title("Where does your time go?",640,162,62,cream,BOOK,1145);
 double f=e(110.68,3.45);
 push(351,437);dot(6,8,191,ink);dot(0,0,190,mint,ink,7);
 path(0,0);for(int i=0;i<=80;i++){
  double a=i/80.*(4.68-3.34*f);
  L(189*sin(a),-189*cos(a));}paint(butter,ink,5);
 for(int i=0;i<12;i++){push(0,0,1,i*30);line(0,-167,0,-150,ink,5);end();}
 dot(0,0,13,ink);end();
 dot(641,343,21,butter);lt("Routine organizing",694,343,47,cream,HEAVY,547);
 dot(641,481,21,mint);lt("Judgment and",694,481,47,cream,HEAVY,547);lt("decision-making",694,541,47,cream,HEAVY,547);
}
// Reprise the reviews and the same two possible remedies used in the assignment.
void twoTerms(){
 bg(ocean,2,sky);
 for(int k=0;k<2;k++){
  push((k?944:336)-640,0);
  numberedHeading(k+1,k?"Augment":"Automate",185);end();
 }
 double u=T-116.58;
 // Slips move from the stack into the two open folders.
 for(int j:{-1,1}){
  double x=336+j*133;
  C c=j<0?butter:mint;
  rr(x-53,482,96,51,10,c,ink,5);
  rr(x,526,214,110,10,c,ink,5);
 }
 for(int i=0;i<6;i++){
  int j=i%2?1:-1;
  double a=sat((u-.13-i*.46)/.76),p=q(a);
  if(a>0)paperSlip(336+133*j*p,324+172*p-22*sin(pi*a)-5*(i/2)*p,
     .86-.11*p,i,(-4-7*sin(pi*a))*j);
 }
 for(int i=2;i>=0;i--)paperSlip(336,322+6*i,.86,i,5-5*i);
 for(int j:{-1,1}){
  push(336+133*j,545);
  path(-119,-40);L(119,-40);L(101,57);L(-101,57);paint(j<0?butter:mint,ink,6);end();
 }
 // Weigh the choices without choosing one for the student.
 push(944,476);
 double tilt=-.21+.37*e(118.05,.95)-.16*e(119.28,.84);
 path(0,-4);L(-76,115);L(76,115);paint(lav,ink,6);
 rr(0,118,195,22,8,cream,ink,5);
 double dx=151*cos(tilt),dy=151*sin(tilt);
 line(-dx,-dy,dx,dy,ink,23);line(-dx,-dy,dx,dy,cream,12);
 for(int j:{-1,1}){
  push(j*dx,j*dy);
  rr(0,-6,228,23,10,j<0?mint:butter,ink,5);
  if(j<0)refund(-9,-77,.68);else van(-6,-71,.60);
  end();
 }
 dot(0,0,22,butter,ink,6);end();
}
void terms(){
 if(T<120.7)return twoTerms();
 if(T<133.65){
  bg(violet,2,lav);numberedHeading(1,"Automate",150);
  if(T<126.85){
   for(int j=0;j<9;j++)paperSlip(343+7*j,498-17*j,1.23,j,-9+2*j);
   thoughtLines({"AI takes over","a step."},899,384,63,575,cream,BOOK);
  }else if(T<131.14)sorting(126.87,true);
  else{paperSlip(293,409,1.6,4,-7);arrow(518,401,163,0,butter,9);thoughtLines({"AI drafts","a summary."},956,408,52,505,cream,BOOK);}return;
 }
 if(T<155.48){
  bg(pine,2,mint);numberedHeading(2,"Augment",150);
  if(T<140.85){
   dial(288,421,1.51,42+349*e(135.4,4.49));
   thoughtLines({"AI helps you explore","more options in","the same time."},848,409,52,700,cream,BOOK);
  }else if(T<144.94){
   route(e(140.9,3.7));mid("What caused the delay?",606,51,butter,BOOK);
  }else options(true);return;
 }
 bg(ocean,1,sky);
 push(323,371,1,-5);label(0,0,375,420,10,white);
 txt("Recommendation",0,-145,32,ink,HEAVY,328);
 for(int k=0;k<4;k++)line(-134,-78+39*k,119-65*(k==3),-78+39*k,muted,9);
 line(-136,146,134,146,ink,3);double p=e(156.18,1.07);
 if(p>0){push();clip(-142,78,277*p,65);txt("Your name",0,115,41,penblue,SERIF);end();}
 pencil(-138+277*p,133,.76,-41);end();
 thoughtLines({"The work still has","your name on it."},875,343,57,690,cream,BOOK);
 if(T>=157.83){show(157.83);txt("You own the outcome.",877,494,48,butter,HEAVY,686);end();}
}
void lens(double x,double y,double r){
 push(x,y,r/92.);line(57,57,139,139,ink,36);line(57,57,139,139,butter,22);
 dot(0,0,94,sky,ink,7);dot(0,0,76,cream,ink,4);end();
}
void training(){
 if(T<165){
  bg(violet,1,lav);
  title("Your first job",640,267,83,cream,HEAVY);
  title("How do you learn it?",640,446,74,butter,SERIF,1120);return;
 }
 if(T<181.8){
  bg(ocean,2,sky);
  double p=e(174.09,3.16);
  for(int j=0;j<4;j++)for(int k=0;k<7;k++){
   int i=j*7+k;double a=e(174+i*.034,1.5);
   push();alpha(1-a);
   paperSlip(mix(120+174*k,640,a),mix(196+122*j,380,a),.79-.43*a,i,4*sin(i+T*.52));end();
  }
  if(T<174){
   double x=260+683*e(165,7.73),y=300+sin(T*2)*35;
   lens(x,y,119);txt(T<169.1?"Late":T<171.2?"Broken":"Why?",x,y,43,ink,HEAVY,153);
  }else if(p>0){
   push(640,383,.66+.34*p,-6*(1-p));alpha(p);
   label(0,0,839,218,17,cream);txt("AI summary",0,-48,41,teal,HEAVY);
   txt("Delivery is a common complaint.",0,39,45,ink,BOOK,775);end();
   if(T>177.84){show(177.84);mid("What did you miss by skipping the reviews?",594,46,butter,HEAVY);end();}
  }return;
 }
 if(T<185.8){
  bg(violet,2,lav);title("AI can make you productive",640,301,67,cream,HEAVY,1158);
  title("before it makes you knowledgeable.",640,441,62,butter,SERIF,1178);return;
 }
 if(T<195.4){
  bg(pine,2,mint);
  van(316,396,1.24);
  thoughtLines({"AI suggests","faster shipping."},897,320,54,622,cream,BOOK);
  if(T>190.03){show(190.03);thoughtLines({"How do you know","if that will help?"},892,519,51,641,butter,HEAVY);end();}
  return;
 }
}
void workDay(){
 bg(pine,2,mint);
 numberedHeading(1,"Learn on the job",154);
 if(T<306.43){
  dial(302,419,1.48,11+359*e(302.63,3.49));
  thoughtLines({"Use some of the time","AI saves you to learn."},858,425,54,691,cream,BOOK);
  return;
 }
 double open=e(306.45,.65);
 for(int j:{-1,1})paperSlip(333+92*j*open,431-63*open,1.54,-(j+3),j*11*open);
 push(335,455-30*open,1,-2);
 label(0,0,525,263,12,cream);
 for(int j=0;j<5;j++)star(-138+j*69,-72,25,j<2?gold:0xd5cebf);
 thoughtLines({"“The cable broke","after two days.”"},0,30,48,470,ink,BOOK);
 if(T>308.8)sweep(-159,92,157,92,308.8,teal,7,.6);
 end();
 if(T<310.68){
  snapped(915,335,.81);
  thoughtLines({"What matters to","this customer?"},919,519,50,572,cream,HEAVY);
 }else{
  double a=e(310.76,.78);
  push(921,345,1,-4);label(0,0,349,113,4,butter);
  txt("Durability",0,0,54,ink,HEAVY,317);end();
  push(919,492);alpha(a);
  thoughtLines({"Use what you learn to","judge the options."},0,22,47,580,cream,BOOK);end();
 }
}
void textbook(int i,double x,double y,double s){
 push(x,y,s,(i-1)*2.2);
 C c=vector<C>{mint,butter,lav}[i];
 rr(4,7,449,88,16,ink);rr(0,0,449,88,16,c,ink,6);
 for(int k:{-1,1}){
  line(185*k,-39,185*k,39,ink,5);line(170*k,-39,170*k,39,ink,3);
 }
 txt(Lines{"English","Science","Math"}[i],0,0,46,ink,BOOK,303);
 end();
}
void beforeWork(){
 bg(violet,2,lav);
 numberedHeading(2,"Learn before the job",154);
 double m=e(318.49,.93);
 push(640-316*m,426,.97-.08*m);
 for(int i=0;i<3;i++){
  double p=e(315.09+i*.42,.65);
  if(p>0){
   push();alpha(p);
   textbook(i,(i==1?23:-12)+122*(1-p),121-95*i-135*(1-p),1);
   end();
  }
 }
 if(T>316.64){double a=e(316.64,.73);push();alpha(a);pencil(-137,-138-67*(1-a),1.04,2);end();}
 end();
 if(m>0){
  push(899,420,1);alpha(m);
  thoughtLines({"The more you learn","in school today,"},0,-92,51,630,cream,HEAVY);
  if(T>320.48){
   show(320.48);thoughtLines({"the better prepared you’ll","be to work with AI tomorrow."},0,100,43,640,butter,BOOK);end();
  }
  end();
 }
}
void knowledge(){
 if(T<302.58){
  bg(ocean,2,sky);
  title("So how do you build",640,316,72,cream,HEAVY);
  title("that knowledge?",640,458,82,butter,SERIF);
 }else if(T<315.05)workDay();
 else if(T<323.71)beforeWork();
 else closeLesson({"AI is changing the work you’ll do."},{"Now it’s on you to LEARN."},326.43);
}
}
void scene(){
 if(T<27.1)return assignment::opening();
 if(T<49.87)return assignment::incoming();
 if(T<74.66)return assignment::routine();
 if(T<103)return assignment::judgment();
 if(T<116.58)return assignment::timeTrade();
 if(T<160.38)return assignment::terms();
 if(T<299)return assignment::training();
 assignment::knowledge();
}
