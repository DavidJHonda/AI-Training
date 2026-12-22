// Keep the two workplaces in the same positions as the later launch decisions.
void mug(double x,double y,C c,int side){
 push(x,y);oval(37*side,-8,26,27,c,ink,6);oval(37*side,-8,13,14,peach,ink,4);
 rr(0,0,76,90,12,c,ink,6);oval(0,-41,38,10,white,ink,5);oval(0,-40,28,5,0x75422d);
 line(-24,-20,-24,24,white,5);end();
}
void display(int j,int k){
 rr(0,0,435,265,20,ink,ink,6);rr(0,0,407,231,9,white);
 rr(0,141,495,27,8,lav,ink,6);rr(0,134,95,10,5,ink);
 if(k<=5){
  if(T<17.56){
   rr(0,0,407,231,9,0x203562);
   string label="First day";txt(label,0,-17,51,white,BOOK);
   line(-112,42,-112+224*e(15.06,1.33),42,butter,7);
  }else if(k==4&&T>20.6){
   if(T<22.34){
    rr(0,0,407,231,9,0x203562);
    txt("</>",0,-18,66,mint,MONO);
    for(int h=0;h<3;h++)line(-91,40+17*h,-91+(139+41*(h%2))*e(20.71+.15*h,.35),40+17*h,h==1?lav:butter,7);
   }else if(T<23.08)page(0,1,1.13,cream,-3,e(22.35,.55));
   else for(int z=0;z<3;z++){tick(-106,-54+54*z,.78,teal);line(-72,-54+54*z,109,-54+54*z,ink,8);}
  }else{
   cog(0,0,1.22,butter,33*T+28*j);
   rr(0,0,82,64,11,ink);txt("AI",0,0,36,white,HEAVY);
  }
 }else if(k==7){
  txt("AI chat",-103,-78,24,teal,HEAVY);line(-182,-50,182,-50,ink,3);
  double t=36.83+.17*j;
  txt(type(j?"Plan a launch":"Create a launch",t,1.06),-165,-6,32,ink,BOLD,336,0);
  txt(type(j?"for our bottle.":"plan for a bottle.",t+1.13,1.02),-165,41,32,ink,BOLD,336,0);
  if(T>t+2.21)tick(155,84,.91,teal);
 }else{
  txt("Launch plan",0,-80,35,grape,HEAVY);
  for(int h=0;h<3;h++){double t=40.22+j*.15+h*.62;
   if(T>t){dot(-135,-24+h*48,16,accents[h],ink,3);txt(to_string(h+1),-135,-24+h*48,20,ink,HEAVY);
   txt(type(vector<string>{"Sales projections","Customer email","Market research"}[h],t,.51),-101,-24+h*48,28,ink,BOLD,266,0);}
  }
 }
}
void team(int k,double t){
 bg(grape,2);
 rect(0,462,1280,258,0xd58455);line(0,462,1280,462,ink,7);
 for(int j=0;j<2;j++){
  double z=j?14.52:23.77;if(T<z)continue;
  double x=j?923:357;
  int side=j?1:-1;
  push(x,391+(1-e(z,.44))*49);alpha(e(z,.44));oval(0,159,255,17,0xa95036);
  display(j,k);
  mug(side*271,76,j?butter:mint,side);
  tag(j?"YOU":"COWORKER",0,-158,24,j?butter:lav,j?2:-2);
  end();
 }
 if(k==3)lead("Fast forward","a few years.",331,337,557,66);
 if(k==4)for(int i=0;i<3;i++)lineUp(314,237+128*i,447,20.56+i*1.02,vector<string>{"Code","Drafts","Plans"}[i],i+1,accents[i]);
 if(k==5)head(T<27.19?"Two coworkers":"Same job. Same AI.",146,50);
 if(k==7)head("Similar prompts",145,51);
 if(k==8){head("Similar plans",145,51);if(T>42.8)reveal("Same starting point",639,607,458,42.87,mint,0,35);}
}
void askForHelp(){
 double a=e(165.2,.53);
 push(900,397+34*(1-a),.94+.06*a,-3);alpha(a);
 window(0,0,529,204,"New message");
 txt(type("Can you explain this?",165.74,1.42),0,23,37,ink,HEAVY,479);
 end();reveal("Who would you ask?",890,574,541,167.71,butter);
}
