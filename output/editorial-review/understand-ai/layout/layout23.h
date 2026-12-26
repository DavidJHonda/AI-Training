#include "boxed-passage.h"
string value23(double a){
 char s[30];snprintf(s,30,"%.2f",abs(a)<.005?0.:a);return s;
}
void pair23(double x,double y,double a,double b,C c){
 label(x,y,402,105,14,c);
 word(value23(a),x-88,y,53,ink,MONO);word(value23(b),x+89,y,53,ink,MONO);
}
bool edited(int k,double t){
 if(k==3){desk(ocean);head(T<24.5?"What fell?":"Test each possibility",133,59);tile(636,363,"fell",267,butter);reveal("barn?",265,362,288,20.1,peach);reveal("horse?",1015,362,288,21.77,mint);linkTo(620,262,300,-34,24);linkTo(659,1016,443,59,25.73);if(T>27.5)strike(265,362,243,28.3);return true;}
 if(k==4){desk(pine);head(T<34.43?"The missing idea":"The horse fell.",135,61);tile(191,351,"The horse",240,butter,129,38);tile(703,351,"that someone raced past the barn",744,mint,129,39);tile(1160,351,"fell.",135,lav,129,39);linkTo(1160,191,439,68,33.6);return true;}
 if(k==5){desk(indigo);head("What does each verb do?",134,57);field(641,326,1031,"raced","describes which horse",35.6);field(641,466,1031,"fell","says what the horse did",36.76,mint);return true;}
 if(k==9){desk(pine);head("Numbers in, updated numbers out",134,54);tile(209,378,"0.42",243,cream);net(635,389,.77,t);reveal("0.19",1062,378,247,60.6,butter);band("Many layers in between",62.7);return true;}
 if(k==10){desk(indigo);head(T<70.8?"Inside each layer":"Each step updates the numbers",134,55);row({"Attention","Transformation"},323,66.43,1.63);nums(640,454,69.5,2);return true;}
 if(k==11){desk(ocean);head("The output becomes the next input",134,52);row({"0.42","0.51","0.27","0.19"},349,t,.78);for(int i=0;i<3;i++)linkTo(220+280*i,500+280*i,419,43,t+i*.79);band("One example value",74.7);return true;}
 if(k==22){desk(teal);head(T<136.25?"Some published designs":"Dozens • Sometimes over 100",134,58);for(int i=0;i<100;i++){if(T<t+i*.039)continue;int a=i%20,b=i/20;rr(146+a*52,286+b*52,42,38,6,accents[b],ink,3);}return true;}
 if(k==23){desk(grape);head("How much work does it take?",133,56);note(640,391-39*e(142.51,.49),"The horse raced past the barn fell.","A few reads",cream,0,1010);chips({"Sarcasm","Plot twists","Reasoning"},{143,144.1,145.3},502);return true;}
 if(k==25){desk(ink);head("Every layer has a cost",132,57);clockFace(351,350,.71,T*.42);cog(925,350,1.05,mint,T*23);chips({"Time","Computing power"},{159.7,160.55},495);return true;}
 if(k==26){desk(ocean);head("Is the benefit worth the cost?",134,53);row({"Improvement","Time and compute"},362,t,.77);linkTo(355,923,444,47,163.8);return true;}

 if(k==1||k==2){
  desk(teal);head(T<10.2?"Try this sentence":"Is a word missing?",212+148*(1-e(4.81,.54)),56);
  if(T>=5.35){
   double y=387-47*e(16.24,.55);label(640,y,1170,132,16,cream);
   word("The horse raced past the barn fell.",640,y,61,ink,BOOK,1100);
   marker(1100,y+44,103,14.42,russet);
  }
  if(T>16.83)word("Read it again.",640,472,54,butter,SERIF);return true;
 }
 if(k<13||k>20)return false;
 desk(indigo);
 // Center the first sentence, then open the card for “It” and settle above the values.
 if(T>=82.69){
  const double expand=e(85.51,.59);
  push(0,330-40*expand-144*e(87.1,.6)-219);
  boxedPassage(e(97.83,1.2),expand,T>=86.1);
  end();
 }
 if(T<91.16){
  if(T>87.7){enter(640,425,87.7);word("What does “It” refer to?",0,0,56,butter);end();}
  return true;
 }
 int j=T<96.84?0:T<102.55?1:T<109.12?2:T<119.55?3:4;
 double vals[][2]={{.12,-.34},{.18,-.22},{.25,-.09},{.41,.06},{.41,.06}};
 double a=.12+.06*e(96.84,.97)+.07*e(102.55,1)+.16*e(110,9.6);
 double b=-.34+.12*e(96.84,.97)+.13*e(102.55,1)+.15*e(110,9.6);
 if(!j){
  word("Starting values for “It”",305,386,47,cream,HEAVY,559);word("2 of many values",305,458,40,mint);pair23(963,420,a,b,mint);
 }else{
  int prev=min(2,j-1);
  pair23(253,420,vals[prev][0],vals[prev][1],lav);
  pair23(1025,420,a,b,mint);
  word(Words{"Start","Layer 1","Layer 2"}[prev],254,514,40,lav);
  word(Words{"Start","Layer 1","Layer 2","More layers","Result"}[j],1025,514,40,mint);
  int n=j<3?1:7;
  arrow(491,420,285,0,white,5);
  for(int k=0;k<n;k++){
   double u=j==1?96.85:j==2?102.6:110+k*1.2;
   double x=639+35*(k-(n-1)*.5);
   push(x,420,1,-12);rr(0,0,20,80+26*beat(u,.7),5,T>=u?butter:cream,ink,4);end();
  }
 }

 return true;
}
