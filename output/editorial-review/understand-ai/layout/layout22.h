#include "chat-layout.h"
#include "boxed-passage.h"
void clue22(Words parts,int a,int b,double y,string answer,double from,double to,double again){
 if(T<from)return;
 const bool shortLine=answer=="brightness"||answer=="not heavy";
 const bool solved=from>160;
 const double space=solved?15:12;
 double width=space*(parts.size()-1);
 for(auto &s:parts)width+=tw(s,48,BOLD);
 double scale=min(1.,894/width),x=shortLine?100:58,x1=0,x2=0;
 if(from==28.45||from==47.16||from==164.82||from==182.8)
  x=mix(640-width*scale/2,x,e(to-1.55,.52));
 // Show the sentence at reading size first. Leave space for the answer only as it lands.
 if(solved){
  double settle=e(to-1.22,.56);
  scale=mix(min(1.4,1140/width),min(shortLine?1.18:1.,833/width),settle);
  x=mix(640-width*scale/2,shortLine?81:47,settle);
 }
 double p=e(to-.98,.7);
 for(int j=0;j<parts.size();j++){
  double w=tw(parts[j],48*scale,BOLD),mid=x+w/2;
  if(j==a)x1=mid;if(j==b)x2=mid;
  if((j==a||j==b)&&p>0){push();alpha(p);rr(mid,y,w+13,solved?60*scale:58,8,j==a?butter:mint);end();}
  plain(parts[j],x,y,48*scale,ink,BOLD);
  x+=w+space*scale;
 }
 double baseline=y+(solved&&y<460?40:33),bend=solved?(y<460?34:22):27;
 if(T>=to-.67)linkTo(x1,x2,baseline,bend,to-.67,teal,solved?5:4);
 if(T>=to){
  double center=solved?(shortLine?1086:1116):(shortLine?1010:1110);
  if(solved){
   double right=x-space*scale+19;
   push();alpha(e(to,.26));arrow(right,y,center-(shortLine?163:138)-right,0,teal,6);end();
  }
  enter(center,y,to);tile(0,0,answer,solved?(shortLine?284:224):260,mint,solved?91:82,solved?48:45);end();
  if(T>=again&&T<again+2.35){
   double u=e(again,1.1);dot(mix(x1,x2,u),baseline+4*bend*u*(1-u),10,coral,ink,2);
   marker(center,y+54,193,again+1,teal);
  }
 }
}
bool edited(int k,double t){
 if(k==3){desk(indigo);head("Let’s use whole words",134,58);row({"The","cat","fell","asleep."},352,t,.47);band("Two problems",20.65,butter,483);return true;}
 if(k==4){desk(teal);head(T<26.6?"What could change the meaning?":"Look at the sentence",134,55);note(333,382,"1    Same word","light",butter,-4,466);note(942,382,"2    Pronouns","it",mint,4,466);ring(330,382,283,143,23.9);return true;}
 if(k==7){desk(teal);head(T<45.43?"What could change the meaning?":"What does “it” refer to?",134,55);note(333,382,"1    Same word","light",butter,-4,466);note(942,382,"2    Pronouns","it",mint,4,466);ring(947,382,284,140,43.7);return true;}
 if(k==9){desk(ocean);head(T<63.78?"Which one does “it” point to?":"Look at the rest of the sentence",134,55);row({"cat","milk","it"},378,t,.54);linkTo(1013,267,317,-45,60.9);linkTo(1013,640,452,52,62.9,mint);return true;}
 if(k==10){desk(ocean);head(T<71.24?"Surrounding words give clues":"People connect these quickly",134,54);row({"turn on","light","brightness"},320,t,.25);row({"empty suitcase","light","not heavy"},458,69.3,.26);return true;}
 if(k==16){desk(indigo);head(T<109?"Attention Is All You Need":"The T in ChatGPT",136,58);page(354,385,1.15,white,-4);arrow(522,374,119,0,cream);reveal("Transformer",911,367,458,107.6,mint,0,52);return true;}
 if(k==19||(k==20&&T<136.6)){desk(teal);head("Which words matter most?",134,58);row({"cat","sat","mat","rainstorm","it"},344,127.45,.4);linkTo(1088,192,288,-24,130.45);nums(642,468,133.3);return true;}
 if(k==35){desk(grape);head(T<237.8?"Without position information":"Who bit whom?",134,58);for(int j=0;j<3;j++){double x=274+j*365+33*sin(T*1.3+j);push(x,341+13*cos(T+j*4),1,sin(T+j)*7);tile(0,0,Words{"bites","dog","man"}[j],268,accents[j]);nums(0,106,232.23,j,.54);end();}return true;}
 if(k==37){desk(pine);head("Track the order",134,58);row({"1     dog","2     bites","3     man"},354,t,.55);band("Each token has a place",256,butter,480);return true;}

 if(k==0){exchange("ChatGPT","Can you help with my essay?","Sure. What’s your main idea?",3);return true;}
 if(k==1){
  desk(indigo);head("unbelievable",355-143*e(5.94,.56),62);
  row({"un","belie","vable"},345,6.5,.43,-1,986,117,60);
  band("Tokens",7.87,mint,484);return true;
 }
 // The earlier 3.67 s trim left a few frames of the network card on both sides.
 if(k==17)k=18;
 if(k==13||k==18||k==31){
  desk(indigo);
  string h=k==13?"One word at a time":"A message in parallel";
  if(k==13&&T>=90.2)h="Several words separate “cat” and “it”";
  if(k==18&&T>=123.2)h="“It” can draw on “cat”";
  head(h,133,55);
  Words w={"The","tired","cat","sat","on","the","mat","during","the","May","rainstorm.","It","soon","fell","asleep."};
  double tm[]={0,.33,.66,1.03,1.33,1.64,1.92,2.33,2.62,2.92,3.35,4.21,4.55,4.96,5.3};
  for(int j=0;j<15;j++){
   double u=k==13?83.81+tm[j]:k==18?115.32:205.71;
   if(T>=u){enter(200+220*(j%5),299+92*(j/5),u);tile(0,0,w[j],201,j==2?mint:j==11?butter:white,72,41);end();}
  }
  if(k!=13){
   double from=k==18?121.94:206.88;
   if(T>=from){
    double p=e(from,1.17);
    path(420,438);L(420+110*ramp(from,.18),438);
    if(p>.11)L(530,438-93*e(from+.18,.8));
    if(T>=from+.98)L(530+110*ramp(from+.98,.19),345);
    stroke(coral,5);
   }
   if(k==31){linkTo(860,199,256,-3,208.04,mint,4);linkTo(1080,641,438,0,209.5,cream,4);}
  }
  return true;
 }
 if(k==32){exchange("Read the situation","My bus left without me. Just great.","“Great” could be sarcastic here.",215.4,"More than the literal words",217.5);return true;}
 if(k==34||k==36){
  bool pos=k==36;desk(indigo);
  head(pos?(T<249.45?"Add position information":"Positional encoding"):"Same words, different events",133,56);
  double first=pos?242.42:225.87;
  for(int j=0;j<2;j++){
   double y=pos?338+145*j:386-66*e(first+.85,.49)+132*j;
   row(j?Words{"man","bites","dog"}:Words{"dog","bites","man"},y,first+j*1.34,.33,1,1044,83,49);
   if(pos)for(int n=0;n<3;n++){
    double at=246.1+n*.93+j*.2;
    if(T>=at){enter(640+348*(n-1),y-54,at);dot(0,0,29,mint,ink);txt(to_string(n+1),0,0,34,ink,HEAVY);end();}
   }
  }return true;
 }
 bool pair=k==5||k==8||(k>=26&&k<=30);
 if(pair){
  bool pron=k==8||k>=28,early=k<10;
  bg(cream,2,peach);
  word(pron?"What does “it” refer to?":"Two meanings of “light”",640,133,59,ink);
  double second=pron?(early?52.74:189.69):(early?33.75:168.73);
  double firstY=early?377-75*e(second-.55,.55):402-100*e(second-.55,.55);
  double secondY=early?447:468;
  if(!pron){
   clue22({"Please","turn on","the","light."},1,3,firstY,"brightness",early?28.45:164.82,early?31.69:167.15,early?999:172.3);
   clue22({"The","empty","suitcase felt","light."},1,3,secondY,"not heavy",early?33.75:168.73,early?36.47:171.04,early?999:179.15);
  }else{
   clue22({"The","cat","was thirsty, so","it","drank the milk."},1,3,firstY,"cat",early?47.16:182.8,early?50.71:188.4,early?999:194.2);
   clue22({"The","milk","was fresh, so the cat drank","it."},1,3,secondY,"milk",early?52.74:189.69,early?56.3:192.89,early?999:196.2);
  }
  return true;
 }
 if(k>=20&&k<=24){
  desk(indigo);
  // The 720p card spans y=108..264. Keep the space beneath it clear for captions.
  push(0,-73);boxedPassage(e(143.22,1.2),1,true,true);end();
  constexpr double stepY=405, explanationY=497;
  word(T<151.67?"1   Attention":"2   Transformation",316,stepY,49,mint,HEAVY,541);
  double f=e(145.95,1.43),g2=e(152.6,2.2);
  for(int j=0;j<12;j++){
   double x=655+j*48;
   double h=18+48*mix(mix(jitter(j+5),jitter(j+71),f),jitter(j+173),g2);
   rr(x,stepY,34,h,7,j%2?mint:butter);
  }
  word(T<151.67?"“It” draws on information from “cat.”":"Learned patterns update the numbers for “It.”",640,explanationY,46,white,BOLD,1165);
  return true;
 }
 if(k==38){
  bg(dark,2);
  // One takeaway, in the same order and wording as the approved voice track.
  double lift=e(260.28,.55);
  push(640,360-109*lift,1+.025*e(258.6,6),-2);
  title("Attention is all you need.",0,0,79,cream,HEAVY,1140);end();
  if(T>=260.88){
   enter(640,420,260.88);
   title("AI uses relationships between words",0,-39,62,butter,SERIF,1140);
   title("to help interpret your message.",0,39,62,butter,SERIF,1140);end();
  }
  return true;
 }
 return false;
}
