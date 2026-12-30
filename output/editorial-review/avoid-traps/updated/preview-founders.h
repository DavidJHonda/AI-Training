vector<double> transitions={};
bool revise(int k,double t){
 const int frame=round(T*30);
 if(frame<110){
  desk(pine);thought({"Your first clue"},640,270,64,1110);
  slip({"“Something doesn’t feel right.”"},640,429,1065,cream,55,-1,SERIF);return true;}
 desk(pine);
 const Words people={"Steve Jobs","Melanie Perkins","Bill Gates","Steve Chen","Eric Yuan","Larry Page","Kevin Systrom","Jensen Huang","Julia Hartz","Luis von Ahn"};
 const Words firms={"Apple","Canva","Microsoft","YouTube","Zoom","Google","Instagram","NVIDIA","Eventbrite","Duolingo"};
 const bool wait=frame>=308;const double p=e(13.03,.55);
 head(wait?"Why are all ten in tech?":"Who made the list?",157-26*p,56);
 for(int j=0;j<10;j++){
  int row=j%5,col=j/5;double u=(134+row*32)/30.;
  if(T<u)continue;
  double x=343+594*col,y=249+78*row-(40+row*9)*p;
  enter(x,y,u,0,1-p*.15);
  rr(0,0,570,68,12,white);
  txt(people[j],-266,0,33,ink,BOLD,313,0);
  if(wait){push();alpha(e(10.73+row*.085,.24));rr(167,0,220,55,8,butter);end();}
  txt(firms[j],167,0,34,ink,HEAVY,204);end();
 }
 if(p>0){
  push();alpha(p);txt("10 entrepreneurs",640-(frame>=454?162:0)*e(15.13,.3),578,52,cream,HEAVY,503);
  if(frame>=454){enter(919,578,15.13,-2);tile(0,0,"1 industry",318,butter,85,47);end();}
  end();}
 return true;}
