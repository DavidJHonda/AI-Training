void whiskers(double x,double y,double s){
 push(x,y,s);path(-99,-16);L(-111,-98);L(-48,-65);Q(5,-89,48,-65);L(111,-98);L(99,-16);
 B(141,132,-141,132,-99,-16);paint(butter,ink,7);
 for(int i:{-1,1}){
  oval(44*i,-6,9,14,ink);
  for(int j=-1;j<=1;j++)line(61*i,27+j*9,148*i,28+j*22,cream,5);
 }
 path(-12,14);L(12,14);L(0,26);paint(ink);path(-24,36);Q(-12,45,0,25);Q(12,45,24,36);stroke(ink,5);end();
}
bool edited(int k,double t){
 if(k<22||k>28)return false;
 if(k<=24){
  desk(indigo,1);bool lookup=T>=146.2;
  head(lookup?"In this tokenizer":"What comes to mind?",163,61);
  double x=640-316*e(142.9,.93);
  tile(x,332,"cat",387,white,138,94);
  if(T>143.24&&!lookup){enter(925,349,143.24,3);whiskers(0,0,1.16);end();}
  if(lookup){
   double l=e(146.43,.87);
   if(l>.1)arrow(566,332,144*l,0,butter,9);
   if(T>=148.6){enter(946,332,148.6);tile(0,0,"4719",387,mint,138,86);end();}
   if(T>153.83)word("The ID identifies the token, not its meaning.",640,512,47,cream,BOLD,1150);
  }return true;
 }
 if(k==25){
  desk(teal,1);head("1   Start with text",161,57);
  if(T>160.3){enter(638,315,160.3);balloon(0,0,1085,"What should I name my new dog?",cream,58);end();}
  if(T>162.36){enter(1054,469,162.36);tile(0,0,"Send",229,butter,79,42);end();cursor(1216-121*e(163,.94),602-123*e(163,.94),.72);}
  return true;
 }
 bool reply=k==28;
 desk(reply?pine:teal,1);
 Words a=reply?Words{"You","·could","·name","·him","·Spot","."}:Words{"What","·should","·I","·name","·my","·new","·dog","?"};
 Words b=reply?Words{"413","732","1051","1370","1689","2008"}:Words{"107","426","745","1064","1383","1702","2021","2348"};
 int n=a.size();
 double join=reply?e(189.02,.94):0;
 if(join<1){
  head(reply?"From IDs back to words":k==26?"2   Split into tokens":"3   Look up token IDs",145,51);
  double step=1180./n;
  for(int j=0;j<n;j++){
   double x=640+(j-(n-1)*.5)*step;
   double split=e(164.95,.75);
   double up=reply?e(185.82+j*.18,.59):e(171.66+j*.14,.56);
   if(!reply&&split<1){
    if(j==0){push();alpha(1-split);balloon(640,315,1085,"What should I name my new dog?",cream,58);end();}
   }
   double f=reply?up:split;
   if(f>0){
    push(x,241+(reply?73*(1-up):65*(1-e(171.6,.68)))+join*66);
    alpha(f*(1-join));tile(0,0,a[j],step-9,white,75,43);end();
   }
   if(k==27||reply){
    double p=reply?e(181.8+j*.07,.35):up;
    if(p>0){push(x,reply?260+84*e(185.7,.5):404-p*60);alpha(p*(1-join));
     tile(0,0,b[j],step-9,mint,74,43);end();}
   }
  }
  if(!reply||T>186.4)word("·  marks a leading space",263,466,35,butter,BOLD,435);
  if(k>=27)word("Example IDs",1070,466,35,mint,BOLD,353);
 }else{
  head("The reply",158,58);balloon(640,325,988,"You could name him Spot.",mint,64);
 }
 return true;
}
