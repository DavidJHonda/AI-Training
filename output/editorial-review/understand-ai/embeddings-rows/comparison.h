// Coordinates follow the source project. Each example owns its labels.
Words traits21={"Sweet","Bitter","Fizz","Heat","Caffeine","Dark","Citrus"};
void rated21(double y,int j,bool hidden,bool citrus,double w,double height=80){
 int values[3][7]={{1,9,0,9,8,10,0},{9,1,10,2,3,8,1},{9,1,10,2,3,8,10}};
 word(hidden?"?":Words{"Coffee","Coke","Pepsi"}[j],139,y,49,white,HEAVY,205);
 for(int h=0;h<6+citrus;h++){
  double x=312+w*h;
  double u=h==6?vector<double>{100.85,102.38,103.88}[j]:0;
  rr(x,y,w-11,height,13,h==6?butter:j==0?peach:mint,ink,4);
  word(T>=u?to_string(values[j][h]):"?",x,y,48,ink);
 }
}
void cols21(double y,bool citrus,double w){
 for(int j=0;j<6+citrus;j++)word(traits21[j],312+w*j,y,35,j==6?butter:cream,HEAVY,w-5);
}
void puzzle21(){
 desk(indigo);
 bool citrus=T>=95.76;
 // Keep the mystery centered, moving up only when coffee enters.
 double extra=e(97.94,.65);
 double y=364-31*extra;
 head(citrus?"Does citrus separate the colas?":"Can you tell the colas apart?",130,54);
 double w=168-e(94.72,1)*27;
 bool hide=T>87.43&&T<95.8;
 cols21(y-62,citrus,w);double h=80-12*extra;
 rated21(y,1,hide,citrus,w,h);rated21(y+100-21*extra,2,hide,citrus,w,h);
 if(T>=98.52&&T<102.37){enter(0,0,98.52);alpha(e(98.52,.25)*(1-e(101.98,.36)));rated21(y+158,0,false,true,w,h);end();}
 if(T>=105.3){marker(1158,y+121,127,105.3);word("Same first six scores. Different citrus ratings.",640,y+165,43,white,BOLD,1170);}
}
// A single continuous strip stands for a long vector. Show a few readable
// values at its leading edge, with no holes and no alignment to drink traits.
void ribbon21(double y,double t,Words values,string name="cat",C c=lav){
 enter(0,0,t);
 word(name,144,y,60,cream,SERIF,205);
 double x0=258, dx=179;
 for(int j=0;j<4;j++){
  double x=x0+dx*(j+.5);
  double pulse=T>=153.6&&T<158.6?beat(153.8+.62*j,.84):0;
  rr(x,y,dx-6,87+9*pulse,13,c,ink,4);
  word(values[j],x,y,48,ink,HEAVY,dx-15);
 }
 for(int j=0;j<26;j++){
  double a=j/25.;
  double x=980+239*(1-pow(1-a,1.7));
  rr(x,y,13.8-12*a,80-23*a,2,c);
 }
 end();
}
void split21(double p,double boundary=395){
 if(p<=0)return;
 push(640,boundary+350*(1-p),1,-1.35);
 rect(-680,0,1360,400,0x34265F);
 push();alpha(.115);
 for(int i=-10;i<13;i++)line(64*i,0,64*i,420,lav,1.7);
 for(int i=1;i<7;i++)line(-680,64*i,680,64*i,lav,1.7);
 end();end();
}
void compare21(){
 // Before the comparison, isolate the token so "that row" has one referent.
 Words values={"0.45","−0.23","0.80","0.17"};
 if(T<122.2){
  desk(0x34265F);
  double y=335+57*e(119.48,.55);
  ribbon21(y,114,values);
  if(T>=119.88){
   enter(640,238,119.88);
   title("An embedding",0,0,82,cream,HEAVY,1060);end();
   marker(736,y+62,960,120.45,lav);
  }
  return;
 }
 desk(pine);
 if(T<134){
  // The cut enters at 126.53. Add the second row only as the voice reaches AI.
  double p=e(128.88,.62);
  split21(p,355);
  head("One row per drink",246-85*p,59);
  rated21(382-121*p,1,false,true,141);
  if(T>=129.25){
   enter(640,407,129.25);title("One row per token",0,0,59,cream,HEAVY,1120);end();
   ribbon21(501,129.53,values);
  }
  return;
 }
 split21(1);
 if(T<140.4){
  head("How many dimensions?",169,61);
  word("Coke",145,297,51,cream);word("cat",145,469,60,cream,SERIF);
  for(int j=0;j<7;j++)tile(300+90*j,297,to_string(vector<int>{9,1,10,2,3,8,1}[j]),82,mint,80,45);
  word("7",1054,297,80,mint);
  double p=e(137.17,1.5);
  // Expand from four sample values into a continuous run of dimensions.
  int n=4+int(86*p);
  double w=(265+368*p)/n;
  for(int j=0;j<n;j++)rr(257+w*(j+.5),469,w*.82,80-24*p*jitter(j+7),3,lav);
  if(p>.20){word("Often",1050,438,48,lav,HEAVY,322);word("thousands",1050,493,50,lav,HEAVY,335);}
  return;
 }
 string h=T<145.6?"People rate drinks from 0 to 10.":T<149.3?"The model learns its values during training.":T<153.6?"People name the traits.":T<158.68?"The model learns patterns in how tokens are used.":T<163.2?"Learned dimensions have no preset labels.":"The values work together to represent meaning.";
 head(h,156,57);
 cols21(234,true,141);rated21(314,1,false,true,141);
 if(T>=149.32&&T<153.6){marker(312,259,108,149.63);marker(594,259,90,151.07);}
 if(T<145.6){
  word("cat",144,489,60,cream,SERIF);
  for(int j=0;j<107;j++)rr(262+9*j,489,6,76-14*jitter(j+7),2,lav);
 }else ribbon21(489,145.6,{"0.45","−0.23","0.80","0.17"});
 if(T>=163.2)marker(739,550,959,163.2,lav);
}
bool edited(int k,double t){
 if(k==6&&T>=83.9){puzzle21();return true;}
 if(k>=8&&k<=15){compare21();return true;}
 if(k==16){
  desk(indigo);head("unbelievable",122,58);
  for(int j=0;j<3;j++){
   double u=t+1.9+.43*j;
   if(T>=u){enter(640+300*(j-1),326,u);tile(0,0,Words{"un","belie","vable"}[j],282,accents[j],110,54);end();}
  }
  band("Each fragment gets its own row",t+3.27,mint,465);return true;
 }
 if(k==17){
  desk(grape);head("Example embeddings",122,51);
  for(int j=0;j<3;j++)if(T>=t+1.37*j){
   Words a[3]={{"0.27","−0.14","0.81","0.06"},{"0.39","0.60","−0.22","0.11"},{"−0.11","0.18","0.51","−0.07"}};
   ribbon21(288+101*j,t+1.37*j,a[j],Words{"un","belie","vable"}[j],accents[j]);
  }
  return true;
 }
 if(k==18){
  desk(dark);
  push(640,374-84*e(182.96,.61),1+.025*e(t,7),-1.65);
  title("AI uses numbers to work with meaning.",0,-59,62,cream,HEAVY,1155);
  if(T>=183.62){
   title("Those numbers help AI recognize",0,29,62,butter,SERIF,1130);
   title("similarities and differences.",0,97,65,butter,SERIF,1125);
  }
  end();return true;
 }
 return false;
}
