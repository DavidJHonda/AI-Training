void mountain(double x,double h,double w,C c){
 path(x-w,528);L(x-24,528-h+8);Q(x,528-h-24,x+32,528-h+24);L(x+w,528);paint(c);
 path(x-24,528-h+8);Q(x,528-h-24,x+32,528-h+24);L(x+89,528-h+74);L(x+19,528-h+53);L(x-4,528-h+78);L(x-35,528-h+49);L(x-87,528-h+66);paint(0xffca9e);}
void hotel(double x,double y,double scale){
 push(x,y,scale);label(0,-80,211,203,6,0xff9861,5,6);
 for(int i=0;i<3;i++)for(int j=0;j<2;j++){rr(-66+66*i,-138+50*j,39,35,3,(i+j)%2?butter:0x543674,ink,4);}
 rr(0,-19,54,76,3,plum,ink,4);line(0,-47,0,11,peach,3);
 rr(0,-56,145,16,6,cream,ink,5);
 label(0,-192,238,59,9,berry,5,4);txt("HOTEL",0,-192,41,white,HEAVY);end();}
void locomotive(double x,double y,double p){
 push(x,y,1);
 for(int k:{-1,0}){
  push(k*331,0);
  for(int j:{-1,1}){push(102*j,0,1,340*p);dot(0,0,29,ink);dot(0,0,17,smoke,ink);line(-13,0,13,0,white,4);end();}
  if(k==0){path(-154,-12);L(-154,-139);L(40,-139);Q(88,-139,128,-80);L(168,-19);Q(170,-9,143,-9);L(-154,-9);paint(ice,ink,6);}
  else{rr(0,-75,319,128,19,ice,ink,6);}
  if(k==0){path(41,-120);L(47,-120);Q(85,-119,114,-74);L(41,-74);paint(ink);rr(133,-36,32,16,7,butter,ink,3);}
  for(int j=0;j<(k?4:3);j++)rr(-116+60*j,-95,44,42,8,cobalt,ink,4);
  rect(-150,-53,k?300:260,15,coral);
  line(-153,-16,142,-16,ink,6);
  end();}
 end();}
void trip(){
 double a=e(102.15,1.61),p=e(117.05,2.64);
 bg(0x143055);
 // Evening light and a mountain railway.
 for(int j=0;j<152;j++){
  double u=j/151.;
  C color=(int(20+230*u)<<16)+(int(48+108*u)<<8)+int(85+38*u);
  rect(0,199+j*2.12,1280,2.3,color);}
 dot(993,345+53*e(102,15),88,0xffdd8c);
 for(int i=0;i<15;i++)dot(24+jitter(i+7)*1230,206+jitter(i)*63,1.3+1.1*jitter(i+2),cream);
 mountain(90-36*p,204,331,0x794467);mountain(411-36*p,233,287,0x693e67);
 mountain(825-36*p,174,295,0x854568);mountain(1268-36*p,246,323,0x603a6d);
 for(int i=0;i<31;i++){
  double x=i*50-162*p,y=380+49*jitter(i);
  path(x-50,500);L(x,y);L(x+50,500);paint(0x14414d);}
 rect(0,482,1280,238,0x112945);
 for(int i=0;i<26;i++)rect(i*59-170*p,489,35,22,0x824b41);
 line(0,483,1280,483,ink,15);line(0,481,1280,481,ice,5);
 hotel(1016-225*p,460,.94);
 locomotive(404-900*(1-a)+1505*p,450,2*a+3*p);
 skill(4,"Work through problems");
 double q=e(104.54,.43);
 if(q<1){push(640,571+196*q);txt("Can I stay another night?",0,0,46,white,BOOK);end();}
 if(T<104.54)return;
 double returnFare=e(108.39,.49),cost=e(110.86,.52),remove=e(115.86,.58);
 // The ticket and room key carry their own prices.
 double tx=276-522*e(116.48,.72);
 if(T>=107.01&&T<117.23){
  enter(tx,355,107.01,-6,.94);
  label(0,0,342,139,10,cream,5,8);
  for(int j=0;j<8;j++)rect(-117,-66+j*17,3,9,smoke);
  for(int i=0;i<8;i++)rect(-157+4*i,-45,jitter(i)*3.5+1,90,ink);
  txt("RETURN TRAIN",24,-33,27,cobalt,MONO,213);
  txt("$60",25,19,54,ink,HEAVY);end();}
 if(T>=109.21 && remove<1){
  push(1009+530*(1-ramp(109.21,.6))+474*remove,397-45*sin(remove*pi),1,7+9*remove);
  label(0,0,287,122,17,butter,5,6);txt("EXTRA NIGHT",0,-29,25,ink,MONO);
  txt("$55",0,23,54,ink,HEAVY);end();}
 double r=640;
 if(T<106.9){push(0,85*(1-q));alpha(q);txt("My budget is $100.",r,568,48,butter,HEAVY);end();}
 else if(T<115.87){
  bool extra=T>=109.41;
  string calc=extra?"$100 − $60 − $55":"$100 − $60";
  double u=extra?cost:returnFare;
  txt(calc,640-195*u,570,48,white,HEAVY,595);
  if(u>0){push();alpha(u);arrow(738,570,38,0,white,5);txt(extra?"$15 short":"$40 left",954,570,51,extra?peach:mint,HEAVY,344);end();}
 }else{
  push();alpha(ramp(115.88,.34));txt("I’ll take the train home tonight.",640,548,43,butter,HEAVY,1166);
  txt("That leaves me $40.",640,607,37,white,BOLD);end();}
}
