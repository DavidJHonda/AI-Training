// Recurring marks for time spent working and sources compared.
void glint(double x,double y,double size,C c=butter){
 push(x,y,size*(1+.13*sin(4*T+x)));path(0,-25);Q(3,-3,19,0);Q(3,3,0,25);Q(-3,3,-19,0);Q(-3,-3,0,-25);paint(c);end();
}
void timerMark(double x,double y,double z,double a){
 push(x,y,z,-8);
 rr(0,-107,23,35,5,white,ink,5);rr(0,-126,50,17,6,coral,ink,5);
 push(73,-80,1,42);rr(0,0,32,22,4,cream,ink,5);end();
 dot(4,6,102,ink);dot(0,0,102,butter,ink,6);dot(0,0,85,cream,ink,5);
 path(0,0);for(int j=0;j<=70;j++){double t=j*a*pi/12600;L(79*sin(t),-79*cos(t));}paint(mint);
 for(int i=0;i<12;i++){push(0,0,1,30*i);line(0,-73,0,-63,ink,i%3?3:6);end();}
 push(0,0,1,a);line(0,13,0,-62,coral,7);dot(0,0,9,coral,ink,4);end();end();
}
void lensMark(double x,double y,double z){
 push(x,y,z);page(0,0,1.16,white,-6);glass(12+14*cos(T*2),-6+19*sin(T*1.8),.89);end();
}
void bubbleAt(double x,double y,double w,double h,C c){
 label(x,y,w,h,32,c,5,9);
 path(x-w*.5+45,y+h*.5-4);L(x-w*.5+33,y+h*.5+36);L(x-w*.5+100,y+h*.5-4);paint(c,ink,5);
 rect(x-w*.5+43,y+h*.5-11,59,9,c);
}
void clap(double x,double y,double z,double t){
 push(x,y,z,4);label(0,5,250,170,14,ink);
 rr(0,31,226,94,7,lav);path(-19,1);L(30,31);L(-19,61);paint(ink);
 for(int k=0;k<2;k++){push(-125,-58,1,k?0:-25*(1-e(t,.4))-14*beat(t+.37,.35));
 rr(125,k?0:-33,250,33,3,cream,ink,5);
 for(int i=0;i<5;i++){push(24+50*i,k?0:-33);line(-6,k?9:-9,6,k?-9:9,ink,12);end();}end();}
 dot(-111,-58,7,coral);end();
}
void opening(){
 if(T<6.13){
  desk(indigo);lead("Most days,","just ask.",332,352,550,90);
  double p=e(2.55,.6);phone(927-60*p,375+6*sin(2*T),1.14,"?","New chat",1.25);
  if(T>2.93){enter(1000,322,2.93,4);bubbleAt(0,0,366,94,mint);txt("Where do I start?",0,0,34,ink,HEAVY,327);end();}
  if(T>4.25){enter(849,482,4.25,-4);bubbleAt(0,0,384,89,butter);txt("Can you explain?",0,0,35,ink,HEAVY,350);end();}
 }else if(T<9.07){
  desk(berry,1);lead("A heavier","lift",295,339,493,93);
  double p=e(6.54,1.4),y=495-173*p+6*sin(T*9);
  oval(901,579,235-93*p,17,ink);push(906,y,1,-7*p);rr(0,0,578,34,14,white,ink,6);
  for(int k:{-1,1}){label(k*230,0,47,165,18,peach,6);label(k*173,0,68,239,18,butter,6);for(int j=-1;j<2;j++)line(k*187,j*28,k*161,j*28,ink,7);}
  end();if(T>7.7){glint(1023,155,1.15);glint(666,187,.8,mint);}
 }else if(T<12.97){
  desk(ocean);clap(295,403,1.52,9.75);
  const char* a[]={"Plan the shoot","Film the scenes","Edit the video"};
  for(int k=0;k<3;k++){double t=9.16+k*.96; double y=244+k*131;
   if(k&&T>t-.32)arrow(665,y-79,0,28,white,5);
   enter(886,y,t);label(0,0,575,92,19,accents[k]);dot(-221,0,30,ink);txt(to_string(k+1),-221,0,35,white,HEAVY);txt(a[k],-161,0,44,ink,HEAVY,404,0);end();}
 }else if(T<19.6){
  desk(pine);head("When’s the deadline?",188,68);
  for(int k=0;k<2;k++){enter(363+555*k,410,13.25+k*1.78,k?4:-4);label(0,0,472,256,9,cream,5,11);
   txt(k?"Class website":"Assignment sheet",0,-71,39,ink,HEAVY,401);line(-189,-23,189,-23,ink,3);
   txt(k?"Friday":"Thursday",0,47,68,k?russet:sea,BOOK);ring(0,47,188,57,16.82+.55*k,coral,.58);end();}
  if(T>18.12){enter(640,407,18.12,-8);dot(0,0,60,butter,ink,6);txt("?",0,0,80,ink,HEAVY);end();}
 }else{
  desk(indigo);head("Options vary by app and plan",165,54);
  enter(369,366,20.39);timerMark(0,0,1.12,45+46*(T-20));end();
  enter(912,352,21.1);lensMark(0,0,1.19);end();
  reveal("Thinking",369,552,371,22.36,butter,-3,54);reveal("Research",912,552,371,23.38,mint,3,54);
 }
}
void think(){
 if(T<29.53){
  desk(indigo);double p=e(25,3.94);timerMark(934,388,1.69,12+299*p);
  lead("Thinking", "More time",347,304,567,82);
  writeIn("to work through a problem",348,469,39,555,26.76,1.13,white);
 }else{
  bool high=T>=42.5;double t=high?42.71:29.77,p=e(t,.95);
  desk(high?plum:teal,1);head(high?"More Thinking":"Less Thinking",188,79);
  double h=high?.18+.66*p:.84-.66*p;
  label(639,363,949,32,16,cream,5,6);rr(175+466*h,363,932*h,23,11,butter);
  timerMark(175+932*h,365,.76,25+302*h);
  if(high){
   const char* a[]={"Work through steps","Weigh options","Check the answer"};
   for(int i=0;i<3;i++){double t2=(double[]){44.33,46.34,47.5}[i];enter(238+401*i,542,t2,-2+2*i);txt(a[i],0,0,40,accents[i],HEAVY,370);end();}
  }else{
   if(T<34.02)writeIn("Less time before a reply",640,531,50,900,30.88,.95,cream,BOLD);
   else {enter(640,531,34.03);title("For routine tasks",0,0,65,butter,SERIF);end();}
  }
 }
}
void checklist(){
 desk(ocean);push(330,372,1,-3);notebook(0,0,490,389);txt("Group meeting",0,-106,44,ink,HEAVY);
 for(int j=0;j<3;j++){double y=-25+j*75,p=e(40.1+.41*j,.54);
  line(-185,y+26,190,y+26,lav,2);rr(-173,y,15+p*25,15+p*25,7, p>.18?mint:ink,ink,4);
  if(p>.6)tick(-173,y,p,ink);
  line(-137+12*p,y,167-j*33,y+(1-p)*(j-1)*9,ink,9);
 }end();
 enter(911,373,37.57,2);bubbleAt(0,0,552,311,butter);
 txt("Turn these notes",0,-89,45,ink,HEAVY);txt("from our group",0,-30,45,ink,HEAVY);
 txt("meeting into a",0,28,45,ink,HEAVY);txt("clear checklist.",0,92,47,ink,SERIF);end();
}
void skillsScene(){
 desk(pine);head("When the steps matter",174,68);
 for(int j=0;j<3;j++){
  double t=49.41+.82*j;enter(238+402*j,364,t,-6+6*j);
  if(j==0){label(0,0,256,165,11,ink,5);txt("</>",0,0,80,mint,MONO);rr(0,91,302,25,10,cream,ink);}
  if(j==1){notebook(0,0,216,172);for(int k=0;k<3;k++){tick(-66,-31+42*k,.66);line(-32,-31+42*k,74-18*k,-31+42*k,ink,9);}}
  if(j==2){for(int k=0;k<3;k++){double h=57+56*k*e(t+.21*k,.6);label(-82+82*k,86-h*.5,74,h,7,accents[k]);}}
  end();const char* a[]={"Coding","Planning","Solving problems"};writeIn(a[j],238+402*j,533,44,362,51.68+.78*j,.5,cream,HEAVY);
 }
}
