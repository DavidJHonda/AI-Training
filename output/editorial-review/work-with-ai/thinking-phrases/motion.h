void team(){
 desk(indigo);
 if(T<64.91){
  double f=e(55.58,.98);clap(245+526*(1-f),420-11*(1-f),1.08+.39*(1-f),55.31);
  reveal("More Thinking",232,188,373,55.1,butter,-3,42);
  enter(830,370,56.74,1);bubbleAt(0,0,769,424,cream);end();
  const char* s[]={"Help us divide this project","among four people.","We have one week, different","schedules, and only two people","know how to edit video."};
  // Reveal both lines of the request together, then the full constraints sentence.
  for(int j=0;j<5;j++){
   if(T<(j<2?57.60:60.40))continue;
   txt(s[j],832,232+65*j+15*(j>=2),44,ink,j<2?HEAVY:BOLD,690);
  }
 }else{
  // Moving blocks test availability without proposing a solution.
  double p=e(65.03,.64);
  reveal("More Thinking",232+406*p,188-20*p,373,60,butter,-3+3*p,42);
  push(634,424+475*(1-p));label(0,0,1098,337,21,cream,5,10);
  const char* d[]={"Mon","Tue","Wed","Thu","Fri","Sat","Sun"};
  const char* names[]={"Jules","Sam","Kai","Alex"};
  int free[]={0b1010111,0b0111011,0b1111010,0b1100110};
  for(int i=0;i<7;i++)txt(d[i],-248+118*i,-120,32,ink,HEAVY);
  for(int j=0;j<4;j++){double y=-55+59*j;txt(names[j],-499,y,32,ink,HEAVY,104,0);
   bool editor=j==1||j==3;
   if(editor){enter(-361,y,67.48+.19*j);rr(0,0,104,40,8,ink);txt("Editor",0,0,26,butter,BOLD);end();}
   for(int i=0;i<7;i++){
    bool open=free[j]&(1<<i);double x=-248+i*118;double k=e(65.5+.1*i+.16*j,.34);
    rr(x,y,110,49,8,0xe2ded6);
    if(k>0){push(x,y,k);if(open)rr(0,0,110,49,8,mint);else cross(0,0,.63,smoke);end();}
   }
  }
  double sx=224+118*e(69.49,.93);
  if(T>=68.5){
   for(int j:{1,3}){enter(sx,-55+59*j,68.5+.23*j);if(j==3&&T<69.89){cross(0,0,1.1,russet);end();continue;}label(0,0,103,45,7,butter,3,3);txt("Edit?",0,0,28,ink,HEAVY);end();}
   if(T>=70.68)ring(342,64,71,112,70.68,sea,.79);
  }
  end();
 }
}
void atom(double x,double y,double z){
 push(x,y,z,8*T);dot(0,0,21,butter,ink,5);
 for(int k=0;k<3;k++){push(0,0,1,k*60);
  double a=T*1.9+k*2.2;
  CGContextAddEllipseInRect(g,CGRectMake(-108,-46,216,92));stroke(white,4);
  dot(108*cos(a),46*sin(a),11,accents[k],ink,4);end();}
 end();
}
void researchIntro(){
 if(T<79.27){
  desk(pine);lead("Research","Compare sources",352,364,632,76);
  for(int k=0;k<3;k++){
   double p=e(74.61+.46*k,.68);
   push(967+118*(k-1)*p,355+30*abs(k-1)+596*(1-p),1,18*(k-1));page(0,0,1.71,accents[(k+4)%6],0,p);end();
  }
  double p=e(76.16,.54);glass(1109-252*e(76.64,1.62),366+45*sin(T*3)+617*(1-p),1.48,-40);
 }else{
  desk(ocean,1);lead("Quick fact?","Regular chat",372,349,648,82);
  phone(956,371+6*cos(T*3),1.12,"?","Ask",79.86,butter);
 }
}
void pin(double x,double y,C col,double s){
 push(x,y,s);path(0,0);Q(-33,-34,-33,-55);B(-33,-98,33,-98,33,-55);Q(33,-34,0,0);paint(col,ink,5);dot(0,-55,13,white,ink,4);end();
}
void roads(int side,double p){
 auto road=[&](double v){
  return pair<double,double>(873+side*(118*v+47*sin(1.56*v)+19*sin(7*v)),222+(side==1?203:281)*v);
 };
 for(int k=0;k<3;k++){
  auto [a,b]=road(0);path(a,b);for(int j=1;j<=72;j++){auto [x,y]=road((double)j/72*(k==2?p:1));L(x,y);}
  stroke(k==0?ink:k==1?cream:side>0?butter:mint,k==0?29:k==1?19:12);
 }
 if(p<=0)return;
 auto [x,y]=road(p);auto [a,b]=road(p+.01);
 if(p<1){
  push(x,y,1,atan2(b-y,a-x)*180/pi);
  for(int k:{-1,1})for(int j:{-1,1})rr(k*19,j*19,17,10,4,ink);
  rr(0,0,68,36,10,coral,ink,4);rr(-3,0,42,29,6,sky,ink,3);rr(-3,0,23,28,4,cream,ink,3);end();
 }else{
  pin(x,y,side==1?butter:mint,pop(side==1?85.97:87.63));
  if(side==1){label(x+29,y+59,325,105,18,butter);txt("Texas A&M",x+29,y+40,37,ink,HEAVY);txt("College Station",x+29,y+82,32,ink,BOLD);}
  else tag("UT Austin",x,y+50,35,mint,1);
 }
}
void mapScene(){
 desk(pine);
 push();alpha(.105);for(int k=-9;k<=14;k++){line(500+k*103,720,1170+k*103,0,sky,12);line(500+k*137,0,980+k*137,720,sky,6);}end();
 roads(1,e(84.51,1.46));roads(-1,e(86.24,1.39));
 dot(873,222,13,white,ink,6);tag("Dallas",874,159,38,cream,-2);
 double shift=e(89.62,.56);
 if(shift<1){
  push(287-601*shift,366,1,-3);bubbleAt(0,0,471,408,cream);
  const char* a[]={"I live in Dallas.","How long would it","take me to drive","to Texas A&M in","College Station","versus UT Austin?"};
  double t[]={82.81,84.1,84.47,84.85,85.78,87.1};
  for(int i=0;i<6;i++)writeIn(a[i],0,-148+59*i,42,421,t[i],.54,i==0?teal:ink,i==0?HEAVY:BOLD);end();
 }
 if(shift>0){push(302,681*(1-shift));atom(0,258,.92);lead("Where should I","study physics?",0,472,527,61);end();}
}
void comparison(){
 desk(indigo);double a=e(94,1.15);
 atom(1126-16*a,240,.86);
 push(520,369,1,-1.5);notebook(0,0,923,463,cream);
 const char* s[]={"I want to study physics and am","considering Texas A&M and UT Austin.","Compare their physics programs,","undergraduate research opportunities,","admissions requirements, and costs.","Show your sources."};
 // The opening sentence spans two lines. Each comparison criterion then
 // arrives as a complete phrase and stays put through the sources request.
 const double times[]={94.0,94.0,98.13,99.76,101.90,104.17};
 for(int j=0;j<6;j++){
  if(T<times[j])continue;
  double y=-135+57*j+(j>=2?14:0)+(j==5?14:0);
  if(j==5)rect(-416,y-24,478,51,butter);
  txt(s[j],-397,y,42,ink,j==5?HEAVY:BOLD,816,0);
 }end();
 if(T>97.6){double p=e(97.61,.63);pencil(1156-62*p,461+34*sin(3*T)+360*(1-p),1.4,26);}
}
void reportSheet(double x,double y,double z,double rot,double t){
 push(x,y,z,rot);label(0,0,367,408,7,cream,5,9);
 txt("Physics programs",0,-151,37,ink,HEAVY,321);line(-151,-110,151,-110,ink,5);
 for(int i=0;i<2;i++){
  double x=-79+158*i;
  rr(x,-68,141,53,6,i?mint:butter);txt(i?"UT Austin":"Texas A&M",x,-68,24,ink,HEAVY,124);
  for(int j=0;j<6;j++){double y=-12+23*j;double p=e(t+.13*j+.08*i,.45);if(p>0)line(x-61,y,x-61+(78+43*jitter(i*33+j))*p,y,ink,6);}
 }
 if(T>t+.85){push(0,155,pop(t+.85));txt("Sources",0,0,32,blue,HEAVY);line(-69,20,69,20,blue,3);end();}
 end();
}
void resources(){
 if(T<115.68){
  desk(teal);head("Deep Research",161,66);
  double p=e(110.45,2.25);
  globe(245+400*p,391+15*p,1.24-1.23*p);
  for(int i=0;i<3;i++){
   double k=e(106.58+i*.77,1.4);double h=e(110.26+i*.54,1.48);
   if(h<1)page(mix(247+530*k+139*i,644,h),mix(394+62*(i-1)-81*sin(k*pi),385,h),1.32*k*(1-h*.56),i==1?mint:cream,(i-1)*15-16*sin(k*pi),k);
  }
  if(T>110.71){push(640,415,1.16*pop(110.71,.94),4-6*e(110.71,1));reportSheet(0,0,.93,0,111.58);end();}
  double k=e(111.4,1.7);if(T<114.89)glass(608+292*sin((T-107)*1.2)*(1-k)+224*k,414+70*sin(T*2)+617*(1-e(108.01,.64))+510*e(114.29,.6),1.12);
 }else if(T<122.37){
  desk(berry,1);double p=e(115.67,.81);
  reportSheet(640-310*p,386,1.16,-2-4*p,111.58);
  glint(565,218,1.3*p);glint(99,481,.88*p,mint);
  if(T<118.31){enter(903,349,116.08);lead("Looks","convincing.",0,0,583,77);end();}
  else {enter(918,356,118.34);lead("What would","you check?",0,0,574,79);end();}
 }else{
  desk(ocean);
  double h=e(125.48,.48);
  if(h<1){
   reportSheet(331-650*h,374,1.15,-5,111.58);
   lead("Ask AI to","show its sources.",901+810*h,360,608,74);
   cursor(566-187*e(123.55,1.33),355+211*e(123.55,1.33),1.25-.31*beat(125.08,.4));
   ring(346,553,113,47,124.44,butter,.65);
  }
  if(h>0){
   push(640,370,h);CGContextTranslateCTM(g,-640,-370);label(640,375,1098,411,26,cream,6,11);
   for(int j=0;j<3;j++)dot(151+j*35,218,10,accents[j],ink,3);
   txt("University website",644,220,37,teal,HEAVY);line(97,264,1183,264,ink,5);
   const char* h1="Undergraduate research";
   if(T>126.38)rect(162,325,673*e(126.38,1.22),65,butter);
   txt(h1,170,355,51,ink,HEAVY,658,0);
   for(int j=0;j<3;j++)line(176,433+41*j,j==2?547:764,433+41*j,smoke,9);
   glass(982+42*sin(2*T)+600*e(128.47,.64),365+23*cos(1.77*T),1.1);end();
  }
  if(T>128.78){
   double z=e(128.78,.66);
   push(645,854-365*z,1,-.5);bubbleAt(0,0,975,170,mint);
   txt("Could I join a research project",0,-35,52,ink,HEAVY,893);
   txt("as an undergraduate?",0,36,54,ink,SERIF,865);end();
  }
 }
}
void last(){
 desk(indigo);
 for(int j=0;j<2;j++){
  double t=j?135.49:133.17;
  if(T<t)continue;
  enter(238,256+j*239,t,0,1);if(!j)timerMark(0,0,.85,(T-133)*48);else lensMark(0,0,.88);end();
  enter(384,256+j*239,t,0,1);txt(j?"Research":"Thinking",0,-42,71,j?mint:butter,HEAVY,771,0);
  txt(j?"helps you compare sources.":"helps you work through a problem.",0,41,46,white,BOLD,840,0);end();
 }
}
