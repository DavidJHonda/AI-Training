#include "passage.h"
void point24(double x,double y,string name,C c,double offset,double t){
 if(T<t)return;
 enter(x,y,t);dot(0,0,22,c,ink,5);word(name,0,offset,43,ink,HEAVY,258);end();
}
void drinks24(){
 desk(indigo);
 bool solved=T>=117.43,second=T>=122.33;
 head(T<103.38?"A simplified drink map":!solved?"Which cola is closer to A?":!second?"Pepsi is closer to A.":T<129.9?"What is close to B?":"Which drinks are neighbors?",157,54);
 oval(350,372,301,155,lav,ink);oval(953,372,256,155,mint,ink);
 point24(197,343,"Coke",blue,-51,83.06);
 point24(505,343,"Pepsi",blue,-51,85.1);
 if(!solved||second)point24(1002,327,"Coffee",blue,-52,91.45);
 double f=e(117.45,.91),x=351+117*f,y=375+14*f;
 if(solved)line(x,y,505,343,ink,5);
 point24(x,y,"A",butter,53,103.42);
 if(solved&&!second){
  word("Citrus gaps",945,292,42,ink);
  word("Coke    9 − 1 = 8",952,362,42,ink,HEAVY,402);
  word("Pepsi   10 − 9 = 1",952,433,42,ink,HEAVY,401);
 }
 if(second){
  point24(946,393,"B",butter,54,122.65);
  if(T>129.95)line(962,372,989,332,ink,4);
 }
}
bool edited(int k,double t){
 if(k==8||k==10||k==11||k==13){drinks24();return true;}
 if(k==9){
  desk(pine);
  if(T<110.59){
   head("The first six scores match",147,58);
   for(int j=0;j<3;j++){
    double y=234+87*j;word(Words{"A","Coke","Pepsi"}[j],175,y,49,j?white:butter);
    for(int h=0;h<6;h++)tile(374+h*121,y,Words{"9","1","10","2","3","8"}[h],111,mint,69,43);
    tile(1130,y,j==0?"?":j==1?"1":"10",111,butter,69,43);
   }
  }else{
   head("Compare the citrus scores",143,54);
   for(int j=0;j<3;j++){
    double x=295+345*j;
    word(Words{"Coke","A","Pepsi"}[j],x,224,49,j==1?butter:white);
    push(x,318,1+(j==1?.14*beat(112.79,.54):0));
    tile(0,0,j==0?"1":j==1?(T<112.73?"?":"9"):"10",274,j==1?butter:cream,110,75);end();
   }
  }
  return true;
 }
 if(k==12){
  desk(ocean);head("Compare all seven ratings",145,54);
  for(int j=0;j<2;j++){
   double y=254+111*j;word(j?"Coffee":"B",168,y,49,j?white:butter);
   for(int h=0;h<7;h++){
    auto a=j?Words{"1","9","0","9","8","10","0"}:Words{"2","8","0","8","7","9","0"};
    double x=337+h*133;tile(x,y,a[h],116,j?cream:butter,88,51);
    if(j&&T>129.7)marker(x,432,82,129.73+.29*h,mint);
   }
  }if(T>=131.2)word("Each score is at most one point apart.",640,520,46,white);
  return true;
 }
 if(k==18||k==19||k==20){
  desk(pine);rainy(166.62,171.58,179.05);
  double f=e(177.3,5.62),x=970-606*f,y=378-27*f-51*sin(f*pi);
  for(int j=0;j<58;j++)dot(64+jitter(j)*1150,315+jitter(j+83)*252,3,0x35887b);
  word("cat",188,346,50,mint);dot(253,350,18,mint,ink,4);
  if(T>=171.55){
   for(int j=0;j<39;j++){double p=double(j)/39;if(p<f)dot(970-606*p,378-27*p-51*sin(p*pi),4,cream);}
   dot(x,y,18,butter,ink,4);word("It",x+53,y-5,54,butter);
  }
  if(T>183.68)word("“It” stays a separate token.",640,511,49,cream,BOLD);
  return true;
 }
 return false;
}
