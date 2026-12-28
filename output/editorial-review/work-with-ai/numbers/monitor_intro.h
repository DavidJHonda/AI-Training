// On the final edit clock, continue the opening computer into the question.
// Coordinates are in the same local space as the original slide (before its 25 px shift).
void resultScreen(double x,double y,double scale,bool right){
 push(x,y,scale);
 monitor(0,0,1,"","",0);
 const double at=right?11.07:10.85;
 if(T>=at){
  double p=e(at,.18);
  push(0,-12,.76+.24*p+.10*beat(at,.29),-5+5*p);
  alpha(p);
  txt(right?"A+":"C",0,0,165,right?mint:peach,HEAVY,351);
  end();
 }
 end();
}
void monitorIntro(){
 desk(indigo,1);
 double zoom=e(6.04,1.22);
 double pull=e(9.87,.55);
 double separate=e(10.31,.58);
 double x=mix(924,640,zoom), y=mix(353,323,zoom)+73*pull;
 double scale=mix(1.03,1.70,zoom)-.62*pull;
 if(zoom<1){
  push(-715*zoom,0);
  split("You’ve met","the tool.","Now what?",3.7);
  end();
 }
 if(T<10.31){
  push(x,y,scale);
  monitor(0,0,1,"","",0);
  if(T<6.96){
   push();alpha(1-e(6.52,.44));
   txt("AI",0,-47,54,mint,HEAVY,382);
   txt("Ask anything…",0,41,38,white,MONO,383);
   cursor(22/1.03,49/1.03,1-.21*beat(6.24,.25));
   end();
  }
  if(T>=6.96){
   double appear=e(6.96,.34);
   push(0,-13+10*(1-appear),.94+.06*appear,-2);
   alpha(appear*(1-e(9.86,.38)));
   txt("How do you",-3,-41,53,cream,HEAVY,390);
   txt("work with AI?",0,32,57,butter,SERIF,391);
   double u=e(7.61,.54);
   if(u>0){path(106,68);Q(106+37*u,68-5*u,106+74*u,68-7*u+4*u*u);stroke(mint,4);}
   end();
  }
  end();
 }else{
  // Split one chassis into two, with identical sizes and a common baseline.
  resultScreen(x-312*separate,y,scale,false);
  if(separate>0)resultScreen(x+312*separate,y,scale,true);
 }
 if(T>10.23){
  const string a="Same tool.",b="Different results.";
  const double w=tw(a,61,HEAVY), h=tw(b,61,SERIF);
  double rise=e(10.23,.27);
  push(640,121+14*(1-rise));alpha(rise);
  title(a,-(h+28)/2,0,61,cream,HEAVY);
  if(T>10.93){double p=e(10.93,.22);alpha(p);title(b,(w+28)/2,9*(1-p),61,butter,SERIF);}
  end();
 }
}
