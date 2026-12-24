// The lens magnifies the very same lines of type beneath it.
void application(){
 for(int i=4;i>=0;i--){push(648+i*8,433,1,i*1.24);rr(5,8,818,385,6,ink);rr(0,0,818,385,6,i?0xe2d6c1:white,ink,4);end();}
 lefty("Arts Scholarship",289,294,40,cobalt,BOOK);
 txt("SAMPLE   /   PAGE 2",897,295,22,smoke,MONO,261);
 line(290,333,1004,333,cobalt,4);
 lefty("Include a letter from your teacher.",290,378,33,ink,BOLD,700);
 lefty("Attach a sample of your work.",290,440,33,ink,BOLD,700);
 double h=e(95.7,.87);
 rect(282,481,535*h,49,0xffdf75);
 lefty("Submit your work by May 1.",290,505,36,ink,BOOK,707);
 lefty("Keep a copy for your records.",290,569,33,ink,BOLD,700);
}
void searchScene(){
 bg(0x81294c,1);
 if(T<98.86){
  push();clip(0,212,1280,508);
  application();
  // Pages fan past before the scan stops on the requirements.
  for(int i=0;i<3;i++){
   double p=e(88.5+i*.46,.72);
   if(p>=1)continue;
   push(630-1320*p,436-114*sin(p*pi),1,-3+i*3-p*27);
   label(0,0,823,392,8,white,5,8);lefty(Words{"Application","Instructions","Scholarships"}[i],-351,-136,45,ink,BOOK);
   for(int k=0;k<6;k++)rr(-330+273+25*(k%3),-54+k*39,546+50*(k%3),13,5,0xb7bdd8);
   end();
  }
  double a=ramp(89.63,.83);
  if(a>0){
   double x=393+438*e(90.52,1.15)-436*e(91.76,.64)+379*e(92.4,1.34)-387*e(93.94,.61)+347*e(94.52,1.48)+624*e(97.34,.57);
   double y=376+63*e(91.79,.65)+67*e(93.94,.65);
   x+=936*(1-a);
   double r=86+23*e(95.57,.56);
   push(x,y,1,-53);rr(0,r+78,38,169,16,ink);rr(0,r+93,28,119,10,peach,ink,4);line(0,r+48,0,r+136,coral,7);end();
   dot(x,y,r+12,butter,ink,5);dot(x,y,r,white,ink,5);
   push();CGContextAddEllipseInRect(g,CGRectMake(x-r+2,y-r+2,2*r-4,2*r-4));CGContextClip(g);
   push(x,y,1.29+.12*e(95.2,.5));push(-x,-y);application();end();end();end();
   if(T>96.78){enter(933,411,96.78,6);dot(0,0,52,mint,ink,4);tick(0,0,1.65);end();}
   path(x-r*.7,y-r*.38);Q(x-r*.59,y-r*.67,x-r*.31,y-r*.74);stroke(0x9cc9ec,7);
  }
  end();
 }else{
  for(int k:{0,1}){
   enter(337+603*k,395,98.8+.25*k,k?3:-3);
   label(0,0,538,282,3,white);
   txt(k?"Article B":"Article A",0,-94,31,smoke,MONO);line(-236,-57,236,-57,ink,3);
   txt(k?"Many families still":"Printing lowered",0,-5,39,ink,BOOK,486);
   txt(k?"couldn’t afford one.":"the price of books.",0,55,39,ink,BOOK,487);
   line(-194,92,-194+388*e(99.42+.46*k,.48),92,k?redpen:blue,6);end();}
  if(T>=100.12){enter(640,597,100.12);txt("Can both be true?",0,0,47,butter,HEAVY);end();}
 }
 skill(3,"Find what matters");
}
#include "trip.h"
