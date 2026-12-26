#include "passage.h"
void clue22(Words parts,int a,int b,double y,string answer,double from,double to,double again){
 if(T<from)return;
 const bool shortLine=answer=="brightness"||answer=="not heavy";
 const double space=12;
 double width=space*(parts.size()-1);
 for(auto &s:parts)width+=tw(s,48,BOLD);
 double scale=min(1.,894/width),x=shortLine?100:58,x1=0,x2=0;
 double p=e(to-.98,.7);
 for(int j=0;j<parts.size();j++){
  double w=tw(parts[j],48*scale,BOLD),mid=x+w/2;
  if(j==a)x1=mid;if(j==b)x2=mid;
  if((j==a||j==b)&&p>0){push();alpha(p);rr(mid,y,w+13,58,8,j==a?butter:mint);end();}
  plain(parts[j],x,y,48*scale,ink,BOLD);
  x+=w+space*scale;
 }
 if(T>=to-.67)linkTo(x1,x2,y+33,27,to-.67,teal,4);
 if(T>=to){
  enter(shortLine?1010:1110,y,to);tile(0,0,answer,260,mint,74,42);end();
  if(T>=again&&T<again+2.35){
   double u=e(again,1.1);dot(mix(x1,x2,u),y+33+108*u*(1-u),10,coral,ink,2);
   marker(shortLine?1010:1110,y+50,193,again+1,teal);
  }
 }
}
bool edited(int k,double t){
 bool pair=k==5||k==8||(k>=26&&k<=30);
 if(pair){
  bool pron=k==8||k>=28,early=k<10;
  bg(cream,2,peach);
  word(pron?"What does “it” refer to?":"Two meanings of “light”",640,149,55,ink);
  if(!pron){
   clue22({"Please","turn on","the","light."},1,3,231,"brightness",early?28.45:164.82,early?31.69:167.15,early?999:172.3);
   clue22({"The","empty","suitcase felt","light."},1,3,342,"not heavy",early?33.75:168.73,early?36.47:171.04,early?999:179.15);
  }else{
   clue22({"The","cat","was thirsty, so","it","drank the milk."},1,3,235,"cat",early?47.16:184.68,early?50.71:188.4,early?999:194.2);
   clue22({"The","milk","was fresh, so the cat drank","it."},1,3,342,"milk",early?52.74:189.69,early?56.3:192.89,early?999:196.2);
  }
  return true;
 }
 if(k>=20&&k<=24){
  desk(indigo);
  rainy(0,0,143.22);
  word(T<151.67?"1   Attention":"2   Transformation",316,364,47,mint,HEAVY,541);
  double f=e(145.95,1.43),g2=e(152.6,2.2);
  for(int j=0;j<12;j++){
   double x=655+j*48;
   double h=34+85*mix(mix(jitter(j+5),jitter(j+71),f),jitter(j+173),g2);
   rr(x,364,34,h,7,j%2?mint:butter);
  }
  if(T>148&&T<151.67){
   double z=e(148.38,1.2);dot(mix(444,300,z),222-36*z+28*z*(1-z),11,coral,ink,2);
  }
  word(T<151.67?"“It” draws on information from “cat.”":"Learned patterns update the numbers for “It.”",640,508,43,white,BOLD,1165);
  return true;
 }
 return false;
}
