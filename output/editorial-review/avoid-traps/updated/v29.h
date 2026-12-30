// The new recording has its own clock, starting at the exam question.
vector<double> transitions={35.76,73.32,92.82};
void advice29(){
 desk(indigo);
 double faces=e(16.85,.38),thin=e(26.7,.38),isolate=e(27.9,1.15);
 if(faces<1){push();alpha(1-faces);head("How much should I study for my exam?",176,53);end();}
 if(faces>0&&thin<1){push();alpha(faces*(1-thin));head("Three people. Three perspectives.",176,57);end();}
 if(thin>0){push();alpha(thin);head("What if AI learned from only one?",176,57);end();}
 for(int j=0;j<3;j++){
  double x=251+j*389,u=vector<double>{6.75,9.55,13.34}[j];
  double y=425-44*beat(u,.58);
  if(j==0)x+=389*isolate;
  else x+=isolate*960;
  push(x,y,1+.14*isolate,j*3-3+isolate*3);
  if(j)alpha(1-isolate);
  double turn=e(19.76+.55*j,.56)-e(26.23+.16*j,.46);
  push(0,0,max(.015,abs(cos(pi*turn))),0,1);
  label(0,0,344,298,18,accents[j],5,9);
  txt(Words{"Science teacher","Mom","Best friend"}[j],0,-81,39,ink,HEAVY,300);
  line(-140,-24,140,-24,ink,4);
  if(turn>.5){
   if(!j)lab(0,65,.46,19.4);
   if(j==1)clockFace(0,62,.46,5+4*e(21.42,2.9));
   if(j==2){rr(0,54,188,91,32,white,ink);path(-41,97);L(-59,123);L(3,97);paint(white,ink,4);
    for(int a=-1;a<2;a++)dot(a*39,54+7*sin(4*T-a),11,ink);}
  }else if(T<u)for(int k=-1;k<2;k++)dot(35*k,54-9*beat(4+j*.58+k*.19,.54),9,ink);
  else{
   enter(0,51,u);
   txt(Words{"Three hours","30 minutes","Overrated!"}[j],0,0,49,ink,SERIF,307);end();}
  end();end();
 }
 if(T>=11&&T<13.39){enter(640,636,11,-1);txt("You have work tonight.",0,0,40,cream,HEAVY,900);end();}
}
void site29(double x,double y,double s,double rot,bool recommendation){
 push(x,y,s,rot);
 label(0,0,346,264,13,white,6,9);
 rr(0,-101,325,39,7,ink);
 for(int j=-1;j<2;j++)dot(-109+j*18,-101,6,accents[j+1]);
 txt("Study tips",0,-38,44,ink,HEAVY,308);
 if(recommendation){rr(0,60,293,85,8,butter);txt("3 hours",0,60,58,ink,HEAVY);}
 else{lab(-90,56,.31,29.7);for(int j=0;j<3;j++)line(-18,28+27*j,123-28*(j==2),28+27*j,teal,10);}
 end();
}
void teacher29(){
 desk(pine);
 double p=e(32.3,1.3);
 for(int j=0;j<3;j++){
  if(!p&&j<2)continue;
  site29(332+(j-1)*75*p,397+(1-j)*25*p,1.25-.12*p,(j-1)*15*p-5,false);}
 thought({"Study advice"},929,307,64,566);
 if(T>32.24){enter(924,458,32.24,-3);copyLines({"Only from","science teachers"},0,0,56,557,butter,SERIF);end();}
}
void meaning29(){
 desk(teal,1);
 // One bright slice slides away from the rest of the circle.
 double p=e(37.13,1.16),fade=e(42.84,.34);
 push(263-620*fade,385,.94,-18+14*e(35.76,3.23));
 for(int j=1;j<=8;j++){
  push(j==8?61*p:0,0,1,45*j);
  path(0,0);for(int k=-12;k<=12;k++){double a=k*pi/96;L(191*cos(a),191*sin(a));}
  paint(j==8?butter:(j%2?mint:sky),ink,6);end();}
 end();
 double x=880-240*fade;
 if(fade>0){push();alpha(fade);title("Training bias",640,200,78,butter,HEAVY,1040);end();}
 thought({"When AI learns from a","narrow slice of the world,"},x,305+60*fade,50,640);
 if(T>39.27){enter(x,489+54*fade,39.27);copyLines({"its advice may fit only","one type of person."},0,0,54,645,cream,SERIF);end();}
}
void repeat29(){
 point(1,"Shows up too often",ocean);
 if(T<51.75){
  thought({"The same advice,","again and again."},353,429,54,557);
  for(int j=0;j<5;j++){
   double u=47.55+.61*j;if(T<u)continue;
   enter(886+j*21,388+j*15,u,-13+5*j);site29(0,0,.97,0,false);end();}
 }else{
  double p=e(55.04,.53);
  for(int j=0;j<3;j++){double u=51.75+j*.68;if(T<u)continue;
   enter(249+j*391,435-66*p,u,3*j-3);site29(0,0,.96,0,true);end();}
  if(p>0){enter(640,594,55.04);title("“Three hours” becomes the default.",0,0,51,butter,SERIF,1148);end();}
 }
}
void missing29(){
 point(2,"Gets left out",pine);
 if(T<61.58){
  clockFace(326,423,1.15,5+4*e(57.75,3.25));
  thought({"Whose experience","is missing?"},891,420,59,619);
 }else{
  paper(347,432,"Tonight",{"School ends","Work until 9","Study for exam"},{61.52,62.28,63.41},503,36,-3);
  if(T<66.04){
   enter(918,424,61.6);copyLines({"What about students","who work evenings?"},0,0,49,565,cream,HEAVY);end();
  }else{
   enter(912,359,66.11);folder(0,0,.91,"Training data",66.15);end();
   if(T>=69.25){enter(915,568,69.25);copyLines({"Almost no examples of","how they study."},0,0,40,557,butter,HEAVY);end();}
  }
 }
}
void entrepreneurs29(){
 desk(pine);
 const Words people={"Steve Jobs","Melanie Perkins","Bill Gates","Steve Chen","Eric Yuan","Larry Page","Kevin Systrom","Jensen Huang","Julia Hartz","Luis von Ahn"};
 const Words firms={"Apple","Canva","Microsoft","YouTube","Zoom","Google","Instagram","NVIDIA","Eventbrite","Duolingo"};
 const bool wait=T>=86.30; const double p=e(88.56,.53);
 head(wait?"Why are all ten in tech?":"Ten successful entrepreneurs",157-22*p,56);
 for(int j=0;j<10;j++){
  int row=j%5,col=j/5;double u=81.65+row*.765;
  if(T<u)continue;
  double x=343+594*col,y=249+78*row-(40+row*9)*p;
  enter(x,y,u,0,1-p*.15);
  rr(0,0,570,68,12,white);
  txt(people[j],-266,0,33,ink,BOLD,313,0);
  if(wait){push();alpha(e(86.72+row*.10,.24));rr(167,0,220,55,8,butter);end();}
  txt(firms[j],167,0,34,ink,HEAVY,204);end();
 }
 if(p>0){
  push();alpha(p);txt("10 entrepreneurs",640-173*e(90.78,.3),578,52,cream,HEAVY,503);
  if(T>=90.78){enter(919,578,90.78,-2);tile(0,0,"1 industry",318,butter,85,47);end();}
  end();}
}
void move29(int n,string header,Words prompt,double start,C c){
 desk(c);double p=e(start-.46,.44);numberedHeading(n,header,370-184*p);
 if(T>=start-.08){enter(640,427,start-.08,-1);slip(prompt,0,0,1110,white,51);end();}
}
bool revise(int k,double t){
 if(T<3.68){
  desk(pine);clockFace(305,386,1.33,1+2*e(.15,3));
  thought({"How much should","I study for","my exam?"},863,380,70,663);
 }else if(T<29.8)advice29();
 else if(T<35.77)teacher29();
 else if(T<44.98)meaning29();
 else if(T<47.51){
  desk(indigo,1);thought({"Two ways"},640,300,84,1040);
  title("training bias can show up",640,455,77,butter,SERIF,1138);
 }else if(T<57.32)repeat29();
 else if(T<73.32)missing29();
 else if(T<77.11){
  desk(brick);verifyT(319,386,1.37,73.31);
  thought({"How can you","spot training bias?"},870,383,68,679);
 }else if(T<81.08){
  desk(pine);thought({"Your first clue"},640,270,64,1110);
  slip({"“Something doesn’t feel right.”"},640,429,1065,cream,55,-1,SERIF);
 }else if(T<92.82)entrepreneurs29();
 else if(T<96.35){
  desk(indigo,1);thought({"Suspect training bias?"},640,303,75,1130);
  if(T>94.49){enter(640,474,94.49,-2);tile(0,0,"Three moves to try",690,butter,122,55);end();}
 }else if(T<99.64)move29(1,"Ask what’s missing",{"What’s missing from this answer?"},98.03,indigo);
 else if(T<106.15)move29(2,"Ask for exceptions",{"Show me examples that don’t fit","the pattern you just gave."},102.72,teal);
 else if(T<113.05){
  point(2,"Ask for exceptions",teal);
  if(T<109.39){
   for(int j=0;j<3;j++){
    enter(279+j*362,423,106.16+.22*j,3*j-3);
    tile(0,0,Words{"Apple","Canva","Google"}[j],317,cream,132,47);end();}
  }else{
   enter(640,420,109.36,-1.4);
   slip({"Who else would make the list","if we looked outside tech?"},0,0,1116,mint,54);end();}
 }else if(T<119.44)move29(3,"Remove the famous",{"Answer again, leaving out","the most famous examples."},116.28,grape);
 else if(T<124.62){
  desk(ocean);verifyT(330,385,1.31,119.4);
  thought({"Look at the","whole picture."},876,328,67,622);
  if(T>122.62){enter(880,513,122.62,-2);tile(0,0,"Does it make sense?",573,butter,107,45);end();}
 }else closeScene({"AI learns from its training data."},{"Bias in the data can shape the answer."},126.88);
 return true;
}
