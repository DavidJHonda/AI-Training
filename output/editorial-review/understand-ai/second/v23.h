#include "passage.h"
string value23(double a){
 char s[30];snprintf(s,30,"%.2f",abs(a)<.005?0.:a);return s;
}
void pair23(double x,double y,double a,double b,C c){
 label(x,y,382,98,14,c);
 word(value23(a),x-88,y,50,ink,MONO);word(value23(b),x+89,y,50,ink,MONO);
}
bool edited(int k,double t){
 if(k==1||k==2){
  desk(teal);head(T<10.2?"Try this sentence":"Is a word missing?",160,60);
  if(T>=5.35){
   label(636,317,1169,144,16,cream);
   word("The horse raced past the barn fell.",636,317,59,ink,BOOK,1100);
   marker(1087,362,103,14.42,russet);
  }
  if(T>16.83)word("Read it again.",640,499,54,butter,SERIF);return true;
 }
 if(k<13||k>20)return false;
 desk(indigo);
 rainy(82.69,86.1,97.83,1+e(102.6)+e(115));
 if(T<91.16){
  if(T>87.7){enter(640,368,87.7);word("What does “It” refer to?",0,0,56,butter);end();}
  return true;
 }
 int j=T<96.84?0:T<102.55?1:T<109.12?2:T<119.55?3:4;
 double vals[][2]={{.12,-.34},{.18,-.22},{.25,-.09},{.41,.06},{.41,.06}};
 double a=.12+.06*e(96.84,.97)+.07*e(102.55,1)+.16*e(110,9.6);
 double b=-.34+.12*e(96.84,.97)+.13*e(102.55,1)+.15*e(110,9.6);
 if(!j){
  word("Starting values for “It”",310,312,47,cream,HEAVY,559);word("2 of many values",310,368,40,mint);pair23(963,352,a,b,mint);
 }else{
  int prev=min(2,j-1);
  pair23(253,349,vals[prev][0],vals[prev][1],lav);
  pair23(1025,349,a,b,mint);
  word(Words{"Start","Layer 1","Layer 2"}[prev],254,450,40,lav);
  word(Words{"Start","Layer 1","Layer 2","More layers","Result"}[j],1025,450,40,mint);
  int n=j<3?1:7;
  arrow(491,350,285,0,white,5);
  for(int k=0;k<n;k++){
   double u=j==1?96.85:j==2?102.6:110+k*1.2;
   double x=639+35*(k-(n-1)*.5);
   push(x,350,1,-12);rr(0,0,20,80+26*beat(u,.7),5,T>=u?butter:cream,ink,4);end();
  }
 }

 return true;
}
