void odds26(bool picks){
 const int weight[]={22,17,14,9,6,32};
 for(int j=0;j<6;j++){
  double y=picks?199+j*50:220+j*54;
  if(!picks&&T<45.24+j*.58)continue;
  double x=picks?347:407,scale=picks?8.35:16;
  word(j==5?"All others":dogs[j],picks?121:x-127,y,37,cream,HEAVY,picks?192:222);
  double w=weight[j]*scale*(picks?1:e(45.24+j*.58,.66));
  if(w>1)rr(x+w*.5,y,w,31,8,accents[j]);
  word(to_string(weight[j])+"%",picks?278:x+scale*32+71,y,38,accents[j]);
 }
}
bool edited(int k,double t){
 if(k==5&&T<29.24){
  steps("Three things shape an answer",{"Model","Input","Token choice"},{14.9,15.49,16.2},14.5);
  marker(1020,448,217,26.5,teal);return true;
 }
 if(k==6){
  desk(teal,1);word("You could name him ___",640,289,80,cream,HEAVY,1160);
  if(T>=40.7){marker(1040,344,135,40.72);word("Which token comes next?",640,462,48,butter);}
  return true;
 }
 if(k==7||k==8){
  desk(indigo);head("You could name him ___",142,54);
  odds26(false);
  if(T>=50.71)marker(285,246,107,50.71);
  word("Example odds",1045,556,34,cream,BOLD);
  return true;
 }
 if(k==9){
  desk(ocean);
  word("What does",281,206,54,cream);
  title("22%",281,327,114,butter,HEAVY);
  word("mean?",281,430,57,cream,SERIF);
  for(int j=0;j<100;j++){
   double x=594+j%10*53,y=129+j/10*47;
   bool lit=j<22&&T>=59.24+.105*j;
   dot(x,y,lit?19:16,lit?butter:0x97b2d2,ink,3);
  }
  if(T>62.42){word("About 22 in 100 tries",288,521,40,butter,HEAVY,500);word("on average",288,572,42,cream,BOLD);}
  return true;
 }
 if(k==11||k==12){
  desk(indigo);
  head("You could name him ___",144,54);
  odds26(true);
  word("Example odds",168,503,33,white,BOLD);
  word("Five separate draws",946,205,39,mint,HEAVY,465);
  int pick[]={1,0,2,3,1};double at[]={75.17,77.72,79.66,81.66,83.58};
  for(int j=0;j<5;j++){
   double x=j<3?796+155*j:910+159*(j-3),y=j<3?283:379;
   int idx=pick[j];C c=accents[idx];
   rr(x,y,146,90,14,ink);
   word(to_string(j+1),x,y,38,lav);
   if(T<at[j]-.42)continue;
   double u=e(at[j]-.42,.59);
   double left=347+8.35*vector<int>{22,17,14,9,6}[idx];
   double from=199+idx*50;
   if(T<at[j]+.75)marker(122,from+24,97,at[j]-.42,c);
   dot(mix(left,x,u),mix(from,y,u)-44*sin(pi*u),13,c,ink,3);
   if(T>=at[j]){enter(x,y,at[j]);tile(0,0,dogs[idx],146,c,85,39);end();}
  }
  if(T>84.9&&T<89.05){ring(951,283,86,53,84.93,coral);}
  if(T>89.1)word("Another five could differ.",944,541,38,white,BOLD,498);
  return true;
 }
 return false;
}
