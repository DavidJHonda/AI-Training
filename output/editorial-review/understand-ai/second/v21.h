Words traits21={"Sweet","Bitter","Fizz","Heat","Caffeine","Dark","Citrus"};
void row21(double y,int j,bool hidden,bool citrus,double w){
 int values[3][7]={{1,9,0,9,8,10,0},{9,1,10,2,3,8,1},{9,1,10,2,3,8,10}};
 word(hidden?"?":Words{"Coffee","Coke","Pepsi"}[j],137,y,46,white,HEAVY,205);
 for(int h=0;h<6+citrus;h++){
  double x=317+w*h; double u=h==6?vector<double>{100.85,102.38,103.88}[j]:0;
  if(h==6&&T<95.76)continue;
  rr(x,y,w-12,69,12,h==6?butter:(j==0?peach:mint),ink,4);
  if(T>=u)word(to_string(values[j][h]),x,y,43,ink);
  else word("?",x,y,39,ink);
 }
}
void cols21(double y,bool citrus,double w){
 for(int j=0;j<6+citrus;j++)word(traits21[j],317+w*j,y,31,j==6?butter:cream,HEAVY,w-5);
}
bool edited(int k,double t){
 if(k==6&&T>=83.9){
  desk(indigo);bool citrus=T>=95.76;
  head(citrus?"Does citrus separate the colas?":"Can you tell the colas apart?",147,53);
  double w=163-e(94.76,.91)*23;
  bool hide=T>87.43&&T<95.8;
  cols21(207,citrus,w);row21(271,1,hide,citrus,w);row21(352,2,hide,citrus,w);
  if(T>98.6&&T<102.37){enter(0,0,98.6);row21(445,0,false,true,w);end();}
  if(T>105.3){marker(1157,405,127,105.3);word("Same first six scores. Different citrus ratings.",640,519,43,white,BOLD,1170);}
  return true;
 }
 if(k<8||k>15)return false;
 desk(pine);
 bool names=T>=149.25;
 if(T<134){
  head(T<119.7?"A drink has a row of ratings.":"An embedding is a learned row of numbers for a token.",157,52);
  cols21(203,true,140);row21(263,1,false,true,140);
  if(T>=119.7){
   word("cat",135,343,49,cream,SERIF);
   Words a={"0.12","−0.3","0.87","…","−0.16","0.02","…"};
   for(int j=0;j<7;j++){enter(317+140*j,343,119.84+.09*j);tile(0,0,a[j],132,lav,78,36);end();}
   if(T>126.59){double y=T<129.4?263:343;arrow(37,y,32,0,butter,6);}
  }return true;
 }
 if(T<140.36){
  head("How many dimensions?",163,58);
  word("Coke",157,261,48,cream);word("cat",157,345,53,cream,SERIF);
  for(int j=0;j<7;j++)tile(319+87*j,261,to_string(vector<int>{9,1,10,2,3,8,1}[j]),79,mint,70,41);
  word("7",1065,261,68,mint);
  double p=e(137.13,1.5);
  for(int j=0;j<7;j++)for(int a=0;a<1+int(9*p);a++){
   double w=78/(1+int(9*p));
   rr(319+87*j+(a-(int(9*p))*.5)*w,345,.84*w,60-p*37*jitter(j*11+a),3,lav);
  }
  if(p>.25)word("Often thousands",1056,345,42,lav,HEAVY,327);
  return true;
 }
 head(T<145.6?"People rate drinks from 0 to 10.":T<149.3?"The model learns its values during training.":T<153.6?"People name the traits.":T<158.68?"The model learns patterns in how words are used.":T<163.2?"Learned dimensions have no preset labels.":"The values work together to represent meaning.",137,50);
 cols21(193,true,140);row21(252,1,false,true,140);
 if(names){marker(317,216,110,149.63);marker(597,216,98,151.07);}
 word("cat",130,338,52,cream,SERIF);
 Words a={"0.12","−0.3","0.87","…","−0.16","0.02","…"};
 for(int j=0;j<7;j++){
  double x=317+j*140;
  if(T<145.64){double f=sin(3*T+j*.72)*.5+.5;rr(x,338,115,62,9,ink);line(x-44,338,x-44+88*f,338,lav,13);}
  else{enter(x,338,145.64+.17*j);tile(0,0,a[j],129,lav,76,36);end();}
 }
 return true;
}
