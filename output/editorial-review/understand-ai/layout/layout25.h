// “You” and “Spot” travel out of the odds and into the same reply.
void question25(){
 desk(indigo);
 Words heads={"Tokens","Positions","Starting vectors","Layers","Follow the last token"};
 int i=T<22.25?0:T<24.91?1:T<30.09?2:T<42.21?3:4;
 head(heads[i],133,56);
 double above=e(21.72,.53),lift=e(35.24,.59)*(1-e(42.21,.48));
 double y=381-58*above-26*lift;
 for(int j=0;j<8;j++){
  double x=136+j*144;
  enter(x,y,19.95+.068*j);tile(0,0,tokens8[j],133,j==7?butter:white,81,39);end();
  if(i==1){enter(x,454,22.38+.11*j);word(to_string(j+1),0,0,51,mint);end();}
  if(i>=2){
   double p=e(24.94+j*.17,.6);
   for(int h=0;h<6;h++){
    double v=mix(jitter(7+j*6+h),jitter(102+j*6+h),e(31+j*.58,.99));
    rr(x-50+20*h,454-49*lift,13,1+p*(18+v*64),5,j==7?butter:mint);
   }
   if(i==3&&T>35.83&&j<7)linkTo(1144,x,454,20+(6-j)*6,36+(6-j)*.54,accents[j%6],4);
  }
 }
 if(i==4)ring(1144,y,73,52,43.28,coral);
}
void contexts25(){
 desk(pine);head(T<65?"How do these questions end?":"Same last token, different vectors",133,54);
 for(int j=0;j<2;j++){
  if(T<(j?63.29:61.76))continue;
  double y=j?449:382-67*e(62.75,.54);
  string prompt=j?"What should I eat for dinner":"What should I name my new dog";
  txt(prompt,688,y,46,white,BOLD,642,1);
  tile(741,y,"?",78,butter,74,53);
  for(int h=0;h<14;h++){
   double v=mix(jitter(33+h),jitter(40+j*30+h),e(65.14+j*.65+h*.051,.81));
   rr(835+28*h,y,19,13+69*v,5,j?lav:mint);
  }
 }
 if(T>68.4)marker(598,369,159,68.41);
 if(T>69.4)marker(602,502,162,69.41);
}
void vector25(double x,double y,int j,double u,double s=1){
 push(x,y,s);
 for(int k=0;k<12;k++){
  double p=e(u+k*.05,.64);
  double h=16+76*mix(jitter(120+j*12+k),jitter(132+j*12+k),p);
  rr(-154+28*k,0,19,h,6,k%3?mint:butter);
 }end();
}
void grow25(double offset){
 Words reply={"You","could","name","him","Spot","."};
 double at[]={136.34,160.98,164.65,167.61,190.08,200.65};
 double x[]={191,399,624,811,1003,1112};
 double width[]={167,206,202,137,174,35};
 bool names=T>=181.62;
 bool choices=(T>=125.9&&T<=137.62)||(T>=181.62&&T<=191.36);
 int count=0;
 for(int j=0;j<6;j++)if(T>=at[j])count++;
 // One intact question above one growing reply.
 if(T<125.9){word("How will the reply begin?",640,353,62,butter,SERIF);return;}
 if(T>=196.94){
  double y=343-67*e(202.31,.54);
  if(T<200.65)balloon(640,y,1024,"You could name him Spot",white,59);
  else balloon(640,y,1024,"You could name him Spot.",white,59);
  if(T>202.85){enter(640,409,202.85);tile(0,0,"End-of-answer token",644,mint,88,43);end();}
  return;
 }
 double home=274;
 for(int j=0;j<5;j++){
  if(T<at[j])break;
  bool travel=j==0||j==4;
  if(travel&&T<at[j]+1.28)continue;
  double u=(travel||j==1)?1:e(at[j],.46);
  push(x[j],home+32*(1-u));alpha(u);
  tile(0,0,reply[j],width[j],j==count-1?butter:cream,88,51);
  end();
 }
 if(choices){
  Words labels=names?Words{"Spot  22%","Max  17%","Buddy  14%","Others  47%"}:Words{"You  18%","A  14%","Great  9%","Others  59%"};
  double show[4]={names?182.15:127.6,names?184.33:130.36,names?186.44:132.07,names?188.21:134.13};
  double from=names?190.08:136.34,to=names?1003:191;
  if(T<from){
   line(to-81,home+31,to+81,home+31,butter,7);
   word("Example odds for the next token",637,451,41,mint,BOLD);
  }
  for(int j=0;j<4;j++){
   if(T<show[j])continue;
   double xx=194+296*j;
   if(j==0&&T>=from){
    double u=e(from,1.28);
    push(mix(xx,to,q(u/.72)),mix(374,home,names?q((u-.67)/.33):e(from,1.28)),1,-4*sin(pi*u));
    tile(0,0,reply[names?4:0],mix(269,width[names?4:0],u),butter,88,51);end();
   }else{
    enter(xx,374,show[j]);alpha(1-e(from,.135));tile(0,0,labels[j],269,accents[j],74,39);end();
   }
  }return;
 }
 if(T<160.98){
  if(T<141.55){word("The new last token",708,278,49,mint,BOLD);arrow(444,275,-124,0,mint,6);return;}
  // The question and selected token inform the updated vector.
  push();alpha(1-e(159.2,.35));vector25(626,276,6,144.21);
  if(T>142.1){double f=e(142.1,.62);arrow(312,274,107*f,0,cream,5);}
  if(T>143.67){double f=e(143.67,.8);arrow(628,248-offset,0,(offset-22)*f,mint,4);}
  if(T>146.95){
   word("The question + the reply so far",640,431,44,mint,BOLD);
   if(T>150.4){marker(640,249-offset,739,150.4,mint);marker(191,335,154,152.46);}
  }
  end();if(T>155.06){
   if(T<159.37)arrow(827,277,126,0,butter,6);double f=e(159.36,1.62);
   if(f==0)tile(1074,276,"?",148,lav,84,56);
   else {push(mix(1074,399,f),276+32*sin(pi*f));tile(0,0,"could",206,butter,88,51);end();}
  }
  return;
 }
 if(T<181.62){
  if(T<169.15){
   int i=min(4,count);
   line(x[i]-width[i]*.4,306,x[i]+width[i]*.4,306,white,5);
   if(T>161.84){
    double u=at[count-1]+.64;
    if(T>u)linkTo(x[count-1],x[i],343,64,u,butter,6);
   }
  }else{
   marker(811,336,118,171.96);
   if(T>173.8){vector25(785,440,8,174.12,.97);if(T>176.73)linkTo(180,791,347,12,176.75,cream,4);}
   if(T>178.27){line(918,305,1092,305,butter,6);word("A name?",1101,430,43,butter);}
  }
 }else if(T>193.3){
  word("A new run could choose a different name.",640,419,45,mint,BOLD,1140);
 }
}
bool edited(int k,double t){
 if(k==18){desk(ocean);head("Predict the first answer token",134,55);nums(347,350,t,2);arrow(602,350,151,0,cream);reveal("___",968,349,301,88.61,butter);band("Use the final prompt token’s vector",89.24,butter,490);return true;}
 if(k==19){desk(indigo);head("Both phrases end with “and”",135,55);row({"peanut butter","and"},380-65*e(93.44,.5),t,.45,1);row({"salt","and"},452,93.95,.58,1);return true;}
 if(k==20){desk(pine);head("Two contexts for “and”",135,55);for(int i=0;i<2;i++){tile(335,318+134*i,i?"salt and":"peanut butter and",497,white);nums(919,318+134*i,t+i*1.49,i+5);}return true;}
 if(k==21){desk(grape);head(T<101.31?"What would you predict?":"Learned patterns",135,58);tile(358,310,"peanut butter and",530,cream);tile(358,468,"salt and",530,cream);for(int j=0;j<2;j++)arrow(667,310+158*j,103,0,white);reveal("jelly",974,310,326,104.01,mint);reveal("pepper",974,468,326,108.01,butter);return true;}
 if(k==22){desk(ocean);head(T<115.18?"Context changes the odds":"Add the choice. Predict again.",134,58);row({"peanut butter","and","jelly"},343,t,.53,2);linkTo(1013,267,418,53,114.25);return true;}

 if(k==1){desk(teal);word("How does an answer begin?",640,314,79,white,HEAVY,1162);for(int j=0;j<3;j++)dot(581+j*59,428,15+5*sin(5*T-j),butter);return true;}
 if(k==2){desk(grape);head("A simplified example",134,59);word("We’ll use one token per word.",640,324,63,white,BOLD);word("Real words can split into pieces.",640,461,46,butter,BOLD);return true;}
 if(k==3){desk(indigo);balloon(640,366-99*e(16.38,.57),1140,prompt8,cream,61);if(T>16.95)word("Four steps before the first answer token",640,425,49,mint);return true;}
 if(k>=4&&k<=9){question25();return true;}
 if(k==11||k==12){
  desk(teal);namePrompt(134,57);
  tile(303,388-47*e(53.95,.52),"?",151,butter,144,87);arrow(455,388-47*e(53.95,.52),127,0,cream);
  vector25(873,388-47*e(53.95,.52),4,52.1,1.22);
  if(T>=54.47)word("The vector now carries information about naming a dog.",640,497,41,white,BOLD,1132);
  return true;
 }
 if(k>=13&&k<=17){contexts25();return true;}
 if(k>=24&&k<=38){desk(indigo);namePrompt(209,57);
  double offset=56+54*e(137.65,.54)*(1-e(146.4,.55))+38*e(161.04,.57)*(1-e(168.45,.57));
  push(0,offset);grow25(offset);end();return true;}
 return false;
}
