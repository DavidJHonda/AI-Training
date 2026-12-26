#include "chat-layout.h"
void odds26(bool picks){
 const int weight[]={22,17,14,9,6,32};
 for(int j=0;j<6;j++){
  double y=275+j*45;
  if(!picks&&T<45.24+j*.58)continue;
  double x=picks?347:407,scale=picks?8.35:16;
  word(j==5?"All others":dogs[j],picks?121:x-127,y,37,cream,HEAVY,picks?192:222);
  double w=weight[j]*scale*(picks?1:e(45.24+j*.58,.66));
  if(w>1)rr(x+w*.5,y,w,31,8,accents[j]);
  word(to_string(weight[j])+"%",picks?278:x+scale*32+71,y,38,accents[j]);
 }
}
bool edited(int k,double t){
 if(k==5){desk(indigo);head("3    How a token is chosen",134,54);dial(642,351,92,.12+.69*e(27.7,4.35));chips({"Sampling","Temperature"},{31.4,32.8},496);return true;}
 if(k==15){desk(indigo);head("A single choice changes what follows",132,55);tile(640,287,"How about",417,white,68,45);for(int i=0;i<2;i++){double x=338+i*601;linkTo(640,x,329,14,112.66+i*.73);reveal(i?"Biscuit?":"Rex?",x,395,387,113.71+i*.81,accents[i],0);reveal(i?"A playful name for a foodie.":"Short and easy to call.",x,491,568,117.3+i*1.65,cream,0,35);}return true;}
 if(k==16){desk(ocean);head("Two different jobs",133,58);field(640,385-66*e(126.1,.58),1097,"Sampling","Chooses a token using the odds",123.7);field(640,458,1097,"Temperature","Changes the odds",126.68,mint);return true;}
 if(k==19){desk(indigo);head(T<171.99?"Spot leads the individual names":"Temperature changes the odds",133,54);for(int i=0;i<3;i++){double x=341+i*299,u=t+i*.63;double h=vals[i][0]*4.8*e(u,1.02);if(h>5)rr(x,440-h*.5,169,h,7,accents[i],ink);if(T>=u)txt(to_string(vals[i][0])+"%",x,400,40,ink,HEAVY);txt(Words{"Low","Starting","High"}[i],x,487,39,white,HEAVY);}return true;}
 if(k==20){desk(teal);head("Why answers vary",134,57);motor(639,349,.61,t);chips({"Different inputs","Different odds","Different choices"},{177.18,178.35,179.41},495);return true;}

 if(k==0||k==1){
  exchange(k?"New chat":"First chat","What should I name my new dog?",k?"You could name him Max.":"You could name him Spot.",k?8.88:3.53,k?"Same question. Different answer.":"",11.2,k?teal:indigo);
  return true;
 }
 if(k==18){
 desk(pine);word("How temperature changes the odds",444,129,48,cream,HEAVY,780);
 for(int j=0;j<6;j++)txt(dogs[j],174,302+j*40,35,white,HEAVY,183);
 for(int a=0;a<3;a++){
 double x=323+306*a,u=vector<double>{146.34,139.23,156.46}[a];C c=vector<C>{sky,butter,peach}[a];
 txt(Words{"Low","Starting odds","High"}[a],x+128,263,35,c,HEAVY);
 for(int j=0;j<6;j++){double y=302+j*40;rr(x+86,y,173,34,9,ink);double p=e(u+.14*j,1.06),w=vals[a][j]*4.24*p;
 if(w>1)rr(x+w/2,y,w,30,min(6.,w/2),c);
 if(T>=u+.14*j)txt(to_string(int(round(p*vals[a][j])))+"%",x+225,y,33,white,HEAVY,92);}}
 if(T>150.63)ring(831,302,54,23,150.63);if(T>153.5)ring(548,302,53,23,153.5);if(T>162)ring(1155,302,55,23,162);
 txt("Others combines",1061,112,32,mint,BOLD,349);txt("many tokens.",1061,145,32,mint,BOLD,349);
  return true;
 }
 if(k==13||k==14){
  bool same=k==13;
  desk(same?brick:pine);
  head(same?(T<99.31?"Always pick the top option?":"Replies can get repetitive"):(T<107.46?"Give other choices a chance":"More variety"),133,56);
  double start=same?95.1:102.3,pace=same?1.39:1.54;
  double y=389-47*e(start+pace-.46,.46)-48*e(start+2*pace-.46,.46);
  for(int j=0;j<3;j++){
   double at=start+pace*j;if(T<at)continue;
   enter(640,y+95*j,at);
   tile(0,0,same?"You could name him Spot.":Words{"You could name him Spot.","How about Rex?","Biscuit might fit him."}[j],956,same?white:accents[j],76,47);end();
  }return true;
 }
 if(k==5&&T<29.24){
  steps("Three things shape an answer",{"Model","Input","Token choice"},{14.9,15.49,16.2},14.5);
  marker(1020,448,217,26.5,teal);return true;
 }
 if(k==6){
  desk(teal,1);word("You could name him ___",640,355-90*e(40.17,.53),80,cream,HEAVY,1160);
  if(T>=40.7){marker(1040,318,135,40.72);word("Which token comes next?",640,439,55,butter);}
  return true;
 }
 if(k==7||k==8){
  desk(indigo);head("You could name him ___",133,56);
  odds26(false);
  if(T>=50.71)marker(285,298,107,50.71);
  word("Example odds",142,133,30,mint,BOLD);
  return true;
 }
 if(k==9){
  desk(ocean);
  word("What does",281,220,54,cream);
  title("22%",281,315,114,butter,HEAVY);
  word("mean?",281,398,57,cream,SERIF);
  for(int j=0;j<100;j++){
   double x=612+j%10*54,y=198+j/10*34;
   bool lit=j<22&&T>=59.24+.105*j;
   dot(x,y,lit?15:14,lit?butter:0x97b2d2,ink,3);
  }
  if(T>62.42){word("About 22 in 100 tries",288,459,40,butter,HEAVY,500);word("on average",288,503,42,cream,BOLD);}
  return true;
 }
 if(k==11||k==12){
  desk(indigo);
  head("You could name him ___",133,56);
  odds26(true);
  word("Example odds",142,133,30,mint,BOLD);
  word(T>89.1?"Another five could differ.":"Five separate draws",946,277,39,mint,HEAVY,465);
  int pick[]={1,0,2,3,1};double at[]={75.17,77.72,79.66,81.66,83.58};
  for(int j=0;j<5;j++){
   double x=j<3?796+155*j:910+159*(j-3),y=j<3?354:449;
   int idx=pick[j];C c=accents[idx];
   rr(x,y,146,90,14,ink);
   word(to_string(j+1),x,y,38,lav);
   if(T<at[j]-.42)continue;
   double u=e(at[j]-.42,.59);
   double left=347+8.35*vector<int>{22,17,14,9,6}[idx];
   double from=275+idx*45;
   if(T<at[j]+.75)marker(122,from+24,97,at[j]-.42,c);
   dot(mix(left,x,u),mix(from,y,u)-44*sin(pi*u),13,c,ink,3);
   if(T>=at[j]){enter(x,y,at[j]);tile(0,0,dogs[idx],146,c,85,39);end();}
  }
  if(T>84.9&&T<89.05){ring(951,354,86,53,84.93,coral);}

  return true;
 }
 return false;
}
