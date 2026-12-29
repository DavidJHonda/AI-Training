// Absolute seconds on the approved Transformer.wav. Keep the two examples unnumbered.
#include "chat-layout.h"
#include "boxed-passage.h"

void exampleLine(Words words,int clue,int target,string answer,double y,double at,double solve,bool revisit){
 if(T<at)return;
 double span=0,gap=14;
 for(auto s:words)span+=tw(s,47,BOLD)+gap;
 span-=gap;
 double settle=e(solve-.88,.51);
 double scale=mix(min(1.18,1100/span),min(1.,837/span),settle);
 double x=mix(640.,471.,settle)-span*scale*.5,from=0,to=0;
 double h=e(solve-(revisit?1.32:.45),.34);
 push(0,y+16*(1-e(at,.24)));alpha(e(at,.2));
 for(int j=0;j<words.size();j++){
  double w=tw(words[j],47*scale,BOLD),cx=x+w/2;
  if(j==clue)from=cx;
  if(j==target)to=cx;
  if(j==target||j==clue){
   push();alpha(e(at,.2)*(j==target?1:(revisit?h:0)));rr(cx,0,w+12,59*scale,8,j==target?butter:mint);end();
  }
  plain(words[j],x,0,47*scale,ink,BOLD);x+=w+gap*scale;
 }
 if(revisit)linkTo(from,to,37,31,solve-1.0,teal,5);
 if(T>=solve){
  push();alpha(e(solve,.2));arrow(912,0,43,0,teal,5);end();
  enter(1111,0,solve);tile(0,0,answer,267,mint,87,46);end();
 }
 end();
}
void examples(bool pron,bool back){
 bg(cream,2,peach);
 word(pron?"What does “it” refer to?":"Which “light” do you mean?",640,150,58,ink,HEAVY,1150);
 double next=pron?(back?151.36:47.63):(back?144.18:33.88);
 double y=371-78*e(next-.45,.45);
 if(!pron){
  exampleLine({"Please","turn on","the","light."},1,3,"brightness",y,back?139.34:30.22,back?143.19:32.73,back);
  exampleLine({"The","empty","suitcase felt","light."},1,3,"not heavy",486,next,back?146.19:36.74,back);
 }else{
  exampleLine({"The","cat","was","thirsty,","so","it","drank the milk."},3,5,"cat",y,back?147.51:42.38,back?150.52:46.55,back);
  exampleLine({"The","milk","was fresh, so the cat","drank","it."},3,4,"milk",486,next,back?152.77:51.84,back);
 }
}
void compareWords(){
 desk(teal);head("Context",143,68);
 tile(640,337,"light",289,butter,106,61);
 // Two readings of the same word. The clues wait for the spoken sentences.
 if(T>22.45){
  enter(231,328,22.45,-6);dot(0,-17,80,butter,ink,6);
  for(int i=0;i<7;i++){push(0,-17,1,i*40-120);line(0,-99,0,-129,cream,8);end();}
  line(-21,-24,0,13,ink,6);line(21,-24,0,13,ink,6);
  rr(0,65,83,58,14,white,ink,6);line(-39,66,39,66,ink,5);end();
 }
 if(T>23.57){
  enter(1044,333,23.57,6);rr(0,-75,93,74,18,cream,ink,7);
  label(0,0,244,168,18,peach);for(double x:{-76.,76.})rr(x,0,22,163,5,ink);end();
 }
 if(T>24.46)band(T<27.2?"Which meaning fits?":"The sentence makes the difference.",24.46,cream,520);
}
void running(){
 desk(pine);head("One word at a time",138,61);
 Words w={"Birds","fly","south."};
 for(int j=0;j<3;j++){
  double x=240+j*400,at=59.6+j*.96;
  if(j<2)arrow(x+147,303,105,0,cream,6);
  tile(x,303,w[j],255,T>=at?accents[j]:white,111,61);
 }
 double step=e(62.48,.72)+e(63.8,.72);
 for(int j=0;j<3;j++)if(step>=j-.1)dot(240+379*step+j*42,411,17*e(61.8,.28),accents[j],ink,3);
 if(T>=61.7)word("Each word updates a running summary.",640,529,48,white,BOLD,1160);
}
void tracing(){
 desk(indigo);head("One word at a time",137,59);
 Words w={"The","tired","cat","sat","on","the","mat","during","the","May","rainstorm.","It","soon","fell","asleep."};
 double when[]={67.46,67.61,67.85,68.12,68.35,68.48,68.61,68.93,69.16,69.32,69.6,70.57,70.7,70.9,71.14};
 for(int j=0;j<15;j++){
  double x=200+220*(j%5),y=267+121*(j/5);
  tile(x,y,w[j],201,T<when[j]?white:j==2?mint:j==11?butter:lav,81,41);
  if(T>=when[j]&&(j==14||T<when[j+1]))line(x-67,y+54,x+67,y+54,butter,7);
 }
}
void reference(bool parallel){
 desk(indigo);head("What fell asleep?",118,58);
 double p=parallel?e(109.29,1.22):e(73.58,.56)*(1-e(77.1,2.12));
 push(0,-3);boxedPassage(p);end();
 if(parallel&&T<107.79){
  push();alpha(1-e(107.38,.41));word("The Transformer can read the words in parallel.",640,445,47,cream,BOLD,1160);
  for(int j=0;j<15;j++){double a=e(102.46,.52);rr(164+j*68,534,49,16+a*(16+20*jitter(j)),6,j==2?mint:j==11?butter:cream);}
  end();
  return;
 }
 if(!parallel&&T<75.54){
  if(T>73.52)reveal("The cat.",640,467,283,73.52,mint,0,51);
  return;
 }
 tile(180,434,"cat",156,mint,78,49);tile(1100,434,"It",156,butter,78,49);
 for(int j=0;j<8;j++){
  push();alpha(parallel?.52:1-(j+1)*.122*e(76.28+j*.31,.63));
  dot(325+90*j,434,parallel?10:15,parallel?white:mint);end();
 }
 if(parallel){
  if(p>0){line(1000,434,1000-720*p,434,mint,7);dot(1000-720*p,434,13,butter);}
  push();alpha(e(110.46,.3));word("Here, “it” means the cat.",640,551,52,cream,BOLD);end();
 }else word(T<79.66?"As the summary changes, details can fade.":"The model could miss that “it” meant the cat.",640,551,46,cream,BOLD,1170);
}
void breakthrough(){
 desk(teal);
 head("2017",149,74);
 paper(340,372,"Research paper",{"Eight researchers","Google"},{86.25,87.35},480);
 if(T>=88.18){
  enter(902,375,88.18,-3);title("Attention Is",0,-48,69,white,HEAVY,545);title("All You Need",0,41,72,butter,SERIF,545);end();
 }
}
void design(){
 desk(indigo);head("Attention Is All You Need",137,62);
 page(275,346,1.04,white,-5);arrow(457,336,135,0,cream);
 if(T>=91.72){
  enter(900,330,91.72);tile(0,0,"Transformer",515,mint,115,61);end();
 }
 if(T>=93.27){
  push();alpha(e(93.27,.24));
  word(T<96?"The T in ChatGPT":"The foundation for modern language models",640,524,51,cream,BOLD,1160);end();
 }
}
void stepsInPaper(){
 desk(teal);head("Inside the Transformer",139,59);
 word("From the paper Attention Is All You Need",640,224,41,cream,BOOK,1130);
 for(int j=0;j<2;j++){
  double at=113.65+j*.72;
  if(T>=at){enter(640,362+139*j,at);pointNumber(j+1,-244,0,36);plain(j?"Transformation":"Attention",-173,0,51,white,HEAVY);end();}
 }
}
void operation(bool first){
 desk(indigo);
 push(0,-54);boxedPassage(e(117.66,1.17));end();
 string s=first?"Attention":"Transformation";
 pointNumber(first?1:2,315-tw(s,49,HEAVY)/2-14,420,35);
 word(s,365,420,49,mint,HEAVY,474);
 for(int j=0;j<12;j++){
  double f=e(120.12+.037*j,1.17),b=e(125.35+.048*j,1.47),d=e(131.5+.08*j,1.7);
  double h=22+62*mix(mix(mix(jitter(j+5),jitter(j+71),f),jitter(j+97),b),jitter(j+173),d);
  rr(655+j*48,420,34,h,7,j%2?mint:butter);
 }
 string explain=first?(T<122.58?"Which words give us clues about “it”?":"“Cat” helps explain what “it” means."):"Learned patterns refine the numbers for “it.”";
 word(explain,640,533,46,white,BOLD,1165);
}
void shuffleWords(){
 desk(pine);
 head(T<167.5?"All the words at once":"Which word came first?",141,59);
 // The nouns trade places on separate arcs while the verb stays put.
 double u=e(164.87,1.76),v=e(168.42,1.65),p=u-v;
 for(int j=0;j<3;j++){
  double sign=j-1,x=640+sign*(1-2*p)*356,y=360+sign*sin(pi*p)*119;
  push(x,y,1,sign*6*sin(pi*p));tile(0,0,Words{"dog","bites","man"}[j],307,accents[j],95,52);end();
 }
 if(T>170.39)band("Word order matters.",170.39,cream,531);
}
void order(bool pos){
 desk(indigo);
 // Compare both orders first. Only the sentence being counted stays for the demonstration.
 if(!pos){
  head("Same words, different events",134,57);
  for(int j=0;j<2;j++){
   double y=369-68*e(174.04,.56)+156*j;
   row(j?Words{"man","bites","dog"}:Words{"dog","bites","man"},y,173.12+j*1.44,.18,1,1044,83,49);
  }
  return;
 }
 head(T<192.15?"Positional encoding":"Each token has a place",151,61);
 double y=377+62*e(188.26,.61);
 row({"dog","bites","man"},y,183.68,.18,1,1080,121,64);
 const double count[]={188.96,190.03,190.97};
 for(int n=0;n<3;n++){
  if(T<count[n])continue;
  enter(640+360*(n-1),y-133,count[n]);
  txt(to_string(n+1),0,0,70,mint,HEAVY);end();
 }
}
void endNarration(){
 bg(dark,2);double lift=e(198.13,.55);
 push(640,353-111*lift,1+.025*e(196.48,6),-2);
 title("Attention is all you need.",0,0,79,cream,HEAVY,1140);end();
 if(T>=198.74){
  enter(640,420,198.74);
  title("AI uses relationships between words",0,-39,62,butter,SERIF,1140);
  title("to help interpret your message.",0,39,62,butter,SERIF,1140);end();
 }
}
bool edited(int k,double t){
 if(T<5.36)exchange("ChatGPT","Can you help with my essay?","Sure. What’s your main idea?",3);
 else if(T<10){desk(indigo);head("unbelievable",355-143*e(5.94,.56),62);row({"un","belie","vable"},345,6.5,.43,-1,986,117,60);band("Tokens",7.87,mint,484);}
 else if(T<15.01){slide("Embedding","Starting meaning","A row of numbers",10,teal);nums(924,358,11.7);}
 else if(T<20.04){desk(indigo);head("Let’s use whole words",157,58);row({"The","cat","fell","asleep."},385,15.52,.49);}
 else if(T<30.16)compareWords();
 else if(T<37.96)examples(false,false);
 else if(T<42.39){desk(ocean);head("What does “it” refer to?",143,57);row({"cat","milk","it"},364,38.07,.34,2);linkTo(1013,267,301,-83,39.44);linkTo(1013,640,426,75,40.61,mint);}
 else if(T<53.19)examples(true,false);
 else if(T<58.44){desk(ocean);head("Surrounding words give clues",144,53);row({"turn on","light","brightness"},303,53.18,.28);row({"empty suitcase","light","not heavy"},479,55.21,.29);}
 else if(T<65.89)running();
 else if(T<71.93)tracing();
 else if(T<84.65)reference(false);
 else if(T<91.04)breakthrough();
 else if(T<99.63)design();
 else if(T<113.12)reference(true);
 else if(T<116.24)stepsInPaper();
 else if(T<128.87)operation(true);
 else if(T<134.61)operation(false);
 else if(T<138.81){desk(grape);head("Each token gets an update",149,58);row({"The","tired","cat","sat"},310,134.67,.21);for(int i=0;i<4;i++)nums(220+i*280,472,135.57+.39*i,i,.48);}
 else if(T<147.4)examples(false,true);
 else if(T<153.98)examples(true,true);
 else if(T<161.74)exchange("Read the situation","My bus left without me. Just great.","“Great” could be sarcastic here.",157.28,"More than the literal words",159.45);
 else if(T<173.12)shuffleWords();
 else if(T<176.77)order(false);
 else if(T<184.11){desk(grape);head(T<180.42?"Without position information":"Who bit whom?",134,58);for(int j=0;j<3;j++){double x=274+j*365+33*sin(T*1.3+j);push(x,341+13*cos(T+j*4),1,sin(T+j)*7);tile(0,0,Words{"bites","dog","man"}[j],268,accents[j]);nums(0,106,178.88,j,.54);end();}}
 else if(T<196.45)order(true);
 else endNarration();
 return true;
}
