// Visuals use the shortened take's local clock. Keep the original lesson and outro.
namespace shopping {
using job::sneaker;
using job::popAt;
void pairOfShoes(double x,double y,double scale){
 push(x,y,scale);
 oval(5,139,192,18,ink);
 label(0,83,346,115,7,0xde653d,5,6);
 label(0,35,370,45,5,peach,5,5);
 rr(87,101,115,48,4,cream);
 for(int j=0;j<16;j++)line(42+j*6,86,42+j*6,116,ink,2+j%4);
 sneaker(-45,-76+sin(2*T)*3,1.15,-13);
 sneaker(28,-48+cos(2*T)*4,1.22,5);
 end();
}
void question(){
 bg(0x382670,1,lav);
 double p=e(2.31,.67);
 if(p<1){push(0,-150*p);alpha(1-p);thoughtLines({"How much of the job","would you hand over?"},640,377,80,1130,cream,HEAVY);end();}
 if(p>0){push(0,66*(1-p));alpha(p);
 pairOfShoes(316,405,1.21);
 if(T>=3.56){popAt(3.56,899,380);job::request({"Find me the best","deal on basketball","shoes."},0,0,cream,620);end();}
 end();}
}
void receipt(){
 bg(0x382670,1,lav);
 pairOfShoes(316,405,1.21);
 double ship=e(8.58,.42),tot=e(9.55,.41);
 double h=158+116*ship+130*tot;
 push(902,390-h/2);
 label(0,h/2,584,h,13,cream);
 lt("Shoes",-248,80,47,ink,HEAVY);txt("$90",248,80,55,ink,HEAVY,186,1);
 if(ship>0){push(0,20*(1-ship));alpha(ship);lt("Shipping",-248,193,47,ink,HEAVY);txt("+ $20",248,193,55,ink,HEAVY,186,1);end();}
 if(tot>0){push();alpha(tot);line(-250,258,250,258,ink,5);
 lt("Total",-248,331,53,ink,HEAVY);txt("$110",248,331,64,warn,HEAVY,209,1);end();}
 end();
 if(T>10.38){popAt(10.38,902,639);txt("Buy them?",0,0,52,butter,HEAVY);end();}
}
void choice(int i,double x,double y,double z,bool pick,bool cost){
 push(x,y,z);
 label(0,0,317,276,20,pick?mint:cream,5,7);
 txt("Store "+string(1,'A'+i),0,-95,38,ink,HEAVY);
 sneaker(-3,1,.76,-5);
 if(cost)txt(Lines{"$110","$94","$99"}[i],0,91,52,i==0?warn:ink,HEAVY);
 end();
}
void goal(){
 bg(0x17335c,2,lav);
 numberedHeading(1,"Goal",149);
 thoughtLines({"“Find the best deal","on these basketball","shoes in a size 11.”"},358,407,54,604,cream,BOOK);
 push(964,435,1,-8);
 sneaker(0,0,1.72,-4);
 if(T>15.36){
  double p=ramp(15.36,.51);
  line(-105,-65,-173,-142*p,butter,5);
  popAt(15.36,-158,-151,1,-6);
  label(0,0,191,82,14,butter);txt("Size 11",0,0,41,ink,HEAVY);end();
 }
 end();
}
void boundaries(){
 bg(0x17335c,2,lav);
 numberedHeading(2,"Boundaries",149);
 thoughtLines({"“Compare three reputable stores and keep the","total under $100, including shipping.”"},640,281,42,1165,cream,BOOK);
 for(int i=0;i<3;i++){
  double start=16.96+.49*i;
  if(T<start)continue;
  popAt(start,248+392*i,532,.91);
  choice(i,0,0,1,false,T>19.94+.30*i);
  if(!i&&T>21.07)sweep(-75,115,75,67,21.07,coral,9,.32);
  end();
 }
}
void approval(){
 bg(0x17335c,2,lav);
 numberedHeading(3,"Approval",149);
 thoughtLines({"“Show me your","recommendation","and wait for my approval","before buying anything.”"},381,414,48,680,cream,BOOK);
 choice(1,969,383,1.04,true,true);
 // Leave the purchase pending. The user still needs to decide.
 if(T>24.66){popAt(24.66,969,602);label(0,0,404,87,44,butter);txt("Buy for $94?",0,0,43,ink,HEAVY);end();}
}
void decision(){
 bg(0x006052,2,mint);
 if(T<30.85){
  if(T<29.10)title("Size 11. Under $100 delivered.",640,203,59,cream,HEAVY,1164);
  else title("The agent compares prices.",640,203,60,cream,HEAVY,1160);
  for(int i=0;i<3;i++){
   double p=e(29.47,.53);
   choice(i,246+394*i,456-(i==1?19*p:0),1+(i==1?.1:-.08)*p,i==1&&T>29.52,true);
  }
 }else{
  choice(1,307,379,1.36,true,true);
  thoughtLines({"You decide","whether to buy."},878,375,66,663,cream,HEAVY);
 }
}
void draw(){
 if(T<6.40)return question();
 if(T<12.19)return receipt();
 if(T<13.48){bg(0x382670,1,lav);title("Try this instead.",640,381,85,cream);return;}
 if(T<16.93)return goal();
 if(T<23.12)return boundaries();
 if(T<27.29)return approval();
 decision();
}
}
void scene(){
 if(T<300)return earlierScene();
 T-=300;shopping::draw();
}
