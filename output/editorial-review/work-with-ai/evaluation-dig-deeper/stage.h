void misses(){
 desk(grape);head("What could go wrong?");
 // One failed result at a time, held together for the pause.
 for(int j=0;j<3;j++){
  double at=vector<double>{18.26,19.94,22.28}[j];if(T<at)continue;
  enter(251+j*389,385,at,j*4-4);
  label(0,0,345,282,18,cream,5,8);
  if(j==0){
   balloon(0,-32,262,"Knock, knock.",butter,29);
   for(int k=-1;k<=1;k++)dot(k*28,34,8*e(at+.65,.34),ink);
  }else if(j==1){
   txt("x = ?",0,-34,68,ink,SERIF);
   for(int k:{0,1})rr(0,-97+131*k,224-23*k,10,5,k==0?teal:coral);
  }else{
   for(int k=0;k<2;k++){rr(0,-72+72*k,287,61,8,k?peach:mint,ink,4);txt(k?"4:00   Work":"4:00   Game",0,-72+72*k,31,ink,HEAVY);}
   if(T>23.35)cross(138,-32,1.48,russet);
  }
  txt(vector<string>{"Falls flat","Confusing","Can’t do both"}[j],0,89,37,ink,HEAVY,311);end();
 }
}
void questions(){
 desk(indigo);
 if(T<31.16){
  split("Two questions,","every time.","",26);
  page(929,368,2.33,white,5);glass(912+81*cos(T*1.67),356+94*sin(T),1.06);
 }else{
  head("Two questions, every time",162,58);
  if(T>=31.22){enter(640,316,31.22,-1.3);label(0,0,758,127,18,mint);txt("Is it right?",0,0,65,ink,HEAVY);end();}
  if(T>=32.17){enter(640,485,32.17,1);label(0,0,1124,134,18,butter);txt("Is it good enough for what I need?",0,0,54,ink,HEAVY,1053);end();}
 }
}
void overview(double actual){
 desk(grape);head("Three steps to check an answer",151,60);
 double at[]={34.52,41.36,48.98};
 for(int j=0;j<3;j++){
  if(T<at[j])continue;
  double x=253+386*j;
  enter(x,397,at[j]);
  label(0,0,338,256,18,white,6,8);
  if(!j)txt("Quick review",0,-21,42,ink,HEAVY,310);
  else {
   txt(j==1?"Dig deeper":"Make your",0,-43,42,ink,HEAVY,300);
   txt(j==1?"if needed":"move",0,1,42,ink,HEAVY,300);
  }
  if(j==0){for(int k=-1;k<=1;k++){
    rr(71*k,57,52,52,8,mint,ink,4);
    if(T>at[j]+2.1+.57*k)tick(71*k,57,.85,ink);
   }}
  else if(j==1)glass(20*sin(T*2),61,.38);
  else cursor(41-58*e(49.9,1),42,.84);
  end();
 }
 // Let the three markers appear together before the narrator starts the first step.
 double t=T; T=actual;
 double fold=e(37.54,.57);
 for(int j=0;j<3;j++){
  double at=34.81+.36*j;
  if(actual<at)continue;
  double x=253+386*j, y=mix(388,269,fold);
  if(j>0&&actual>36.15){
   double u=e(36.15+.33*(j-1),.34)*(1-e(37.46,.35));
   if(u>.001)arrow(x-292,y,192*u,0,cream,6);
  }
  enter(x,y,at,0,mix(1.64,1.,fold));
  dot(0,0,44,accents[j],ink,6);
  txt(to_string(j+1),0,0,48,ink,HEAVY);end();
 }
 T=t;

}
void quickLeft(){
 const double times[]={56.43,64.39,75.62};
 for(int j=0;j<3;j++){
  if(T<times[j])continue;
  double y=278+j*118;
  enter(292,y,times[j]);label(0,0,432,91,13,cream,5,6);
  rr(-160,0,49,49,7,accents[j],ink,4);
  txt(vector<string>{"Read","Understand","Validate"}[j],40,0,45,ink,HEAVY,285);
  if(T>times[j]+.61)tick(-160,0,1.02,ink);
  end();
 }
}
void validation(){
 enter(876,406,75.58,1);notebook(0,0,669,353);
 txt("Suggest three outings",0,-96,43,ink,HEAVY,607);
 txt("for under $50 total.",0,-48,43,ink,HEAVY,607);
 line(-281,-9,281,-9,smoke,3);
 if(T>77.42){
  txt("Gallery",-139,31,37,ink,BOLD);txt("Movie",-153,84,37,ink,BOLD);
  if(T>82.52){
   txt("Price?",169,31,34,russet,HEAVY);txt("Price?",169,84,34,russet,HEAVY);
   ring(169,58,93,54,82.6);
  }
  if(T>83.46)writeIn("Third outing?",-86,133,34,325,83.46,.45,russet,HEAVY);
 }
 end();
}
void review(){
 desk(pine);stageHeading(1,"Quick review");
 if(T<56.44){
  enter(636,403,54.27,-4);page(0,0,1.91);glass(25,21,.86);end();return;
 }
 quickLeft();
 if(T<64.4){
  page(886,389,2.36,white,0);
  for(int j=0;j<6;j++){push();alpha(.46);rect(786,306+38*j,201*e(58.19+j*.63,.65),21,butter);end();}
 }else if(T<70.6){
  bound(887,397,1.19,butter,"Meaning?",6);glass(861+80*sin(T),408,.88);
 }else if(T<75.62){
  enter(881,403,70.55,-2);label(0,0,627,239,36,white,6,10);
  txt("Explain the second",0,-50,44,ink,BOLD,577);
  txt("paragraph in",0,0,44,ink,BOLD,577);
  txt("simpler terms.",0,57,47,teal,HEAVY,577);end();
 }else if(T<86.38)validation();
 else{
  for(int j=0;j<3;j++)if(T>86.41+.65*j)line(204,309+j*118,204+235*e(86.41+.65*j,.39),309+j*118,coral,5);
  if(T<89.04){enter(876,408,86.41);page(0,0,1.78);stamp("CHECKED",3,7,87.76,teal,.85);end();}
  else{ticket(873,344,1.33,-6,"MOVIE",peach);reveal("Low stakes?",880,519,449,90.37,mint,2,41);}
 }
}
void challenge(){
 desk(brick);subhead("Challenge the answer");
 bool second=T>=154.86;
 double t=second?154.86:147.43;
 enter(258,439,t,-5);page(0,0,1.72);end();
 glass(234+42*sin(T*1.7),425+40*cos(T),.94);
 enter(827,438,t+.3,2);label(0,0,731,284,33,butter,6,10);
 txt(second?"What important":"What’s the strongest",0,-63,50,ink,HEAVY,663);
 txt(second?"information did you":"argument against",0,0,50,ink,HEAVY,663);
 txt(second?"leave out?":"this?",0,66,56,ink,SERIF,648);end();
}
// Carry the earlier outings into a decision. The response itself changes.
void outings(double x,double y,double s,double angle,bool fix){
 push(x,y,s,angle);label(0,0,534,343,9,cream,6,8);
 txt("Three outings under $50",0,-122,37,ink,HEAVY,486);line(-229,-83,229,-83,ink,4);
 for(int j=0;j<3;j++){
  double yy=-41+62*j;
  if(j==2&&fix&&T<183.65)txt("Third outing?",-207,yy,35,russet,BOLD,286,0);
  else txt(vector<string>{"Gallery","Movie","Picnic"}[j],-207,yy,40,ink,BOLD,310,0);
  if(!fix||T>=183.8){
   if(fix){push();alpha(e(183.8+j*.41,.24));}
   txt(vector<string>{"$12","$15","$8"}[j],153,yy,39,pine,HEAVY,142);
   if(fix)end();
  }else txt("?",154,yy,39,russet,HEAVY);
 }
 if(fix&&T<183.8)ring(154,21,74,99,182.09);
 if(fix&&T>186.45){enter(0,145,186.45,-3);label(0,0,454,67,9,mint);txt("$12 + $15 + $8 = $35",0,0,34,ink,HEAVY,429);end();}
 end();
}
void move(){
 stageHeading(3,"Make your move");
 if(T<176.62){
  enter(640,409,172.21,-3);page(0,0,1.89);end();
  cursor(810-125*e(173.14,1.8),519-115*e(173.14,1.8),1.14);
 }else if(T<181.82){
  double u=e(179.34,1.33);
  title("Use it",251,376,81,butter,SERIF,422);
  if(u>.01){
   enter(918,407,179.34);notebook(0,0,551,376);txt("My plan",0,-108,40,ink,HEAVY);end();
  }
  outings(764+155*u,410+40*u,1-.35*u,-4+4*u,false);
  if(T<180.82)cursor(991+85*u,493+17*u,.82);
  else tick(1132,306,1.25);
 }else if(T<189.04){
  title("Fix it",288,324,81,butter,SERIF,433);
  reveal(T<186.44?"Add what’s missing.":"Check the total.",303,466,498,182.12,mint,-2,40);
  outings(880,397,1.03,2,true);
  if(T>187.6)tick(1154,548,.96,mint);
 }else{
  title("Walk away",312,380,73,butter,SERIF,505);
  double u=e(191.52,.59);
  if(u<1){push(907,385,1-.94*u,5*u);alpha(1-u);
   window(0,0,511,285,"Chat");
   txt("Still no prices.",0,21,46,ink,HEAVY,475);
   cross(213,-111,.87);end();
   cursor(952+166*e(190.55,.82),419-147*e(190.55,.82),.76);
  }else{
   enter(911,388,192.07,4);ticket(0,-52,1.12,-5,"MOVIE",peach);end();
   reveal("Ask the box office.",901,499,527,193.47,mint,1,41);
  }
 }
}
void scene(){
 // Freeze the complete three-step diagram for the added room tone.
 if(T>=37.25) T=max(37.25,T-24906./48000.);
 double actual=T;
 if(actual>=125.55)T+=185./30.-3.6-31533./48000.;
 else if(actual>=59.94)T=max(56.34,T-3.6-31533./48000.);
 else if(actual>=34.49)T=max(34.49,T-3.60);
 double now=T;
 // The published v2 animation removed 559 frames from v1. The later
 // narration edits shift the original timestamps by another 6.381 s.
 push();
 if(T<18.3){
  int k=0;for(int i=1;i<=3;i++)if(T>=starts[i])k=i;draw(k,starts[k]);
 }else if(T<26.175)misses();
 else if(T<34.49)questions();
 else if(T<54.16)overview(actual);
 else if(T<97.43)review();
 else if(T>=147.43&&T<162.29)challenge();
 else if(T>=171.97&&T<196.59){desk(T<189.04?pine:brick);move();}
 else{
  T+= (559.+189.+22.)/30.-(1-16687./48000.);
  int k=22;for(int i=23;i<=37;i++)if(T+1e-6>=starts[i])k=i;
  if(now>=162.29&&k<31)k=31;
  if(now>=196.59)k=37;
  draw(k,starts[k]);
 }
 end();T=now;
 bool deeper=now>=97.43 && now<171.97;
 bool inner=deeper && now>=97.69 && now<171.71;
 if(deeper && !inner)stageHeading(2,"Dig Deeper");
 for(double at:{11.2,26.175,34.49,54.16,97.43,127.79,147.43,162.29,171.97,196.59}){
  double relative=at==34.49?actual-at:now-at;
  if(abs(relative)<.26){
   if(inner) {push();clip(0,209,1280,511);}
   push(-1160+3590*q((relative+.26)/.52),360,1,12);
   rect(-918,-760,1818,1520,mint);rect(-804,-760,1623,1520,butter);rect(-770,-760,99,1520,coral);end();if(inner)end();
  }
 }
 if(inner)stageHeading(2,"Dig Deeper");
}
