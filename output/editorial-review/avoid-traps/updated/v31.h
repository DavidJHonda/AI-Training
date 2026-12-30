// Campus visits, dinner table and student belongings. Coordinates include the 56 px footer offset.
vector<double> transitions={108.05};
void tCloud(double x,double y,double s){
 push(x,y,s);rr(0,0,95,20,10,white);dot(-19,-8,15,white);dot(5,-12,21,white);dot(23,-6,11,white);end();
}
void visit31(double x,double y,bool mi,double size,double tilt){
 push(x,y,size,tilt);
 C red=mi?0x314680:0xae3445, facade=mi?0xffd376:0xf58c69;
 label(0,0,494,405,9,white,5,10);
 push();CGContextClipToRect(g,CGRectMake(-224,-180,448,274));
 rect(-225,-181,450,276,mi?sky:0xffc288);
 dot(mi?-138:132,-110,41,butter);
 tCloud(-200+fmod(T*10,390),-128,.87);tCloud(190-fmod(T*6,365),-82,.63);
 for(int a:{-1,1}){
  for(int j=0;j<6;j++){double xx=185*a;dot(xx+44*cos(j),22+39*sin(j),48,pine);}
  rr(132*a,39,155,108,1,facade,ink,4);
  path(51*a,-14);L(75*a,-54);L(189*a,-54);L(216*a,-14);paint(red,ink,4);
  for(int j=0;j<4;j++)for(int k=0;k<2;k++){
   rr(a*(91+30*j),11+37*k,14,23,2,ink);line(a*(94+30*j),4+37*k,a*(94+30*j),12+37*k,white,3);}
 }
 if(mi){
  rr(0,-15,107,221,2,cream,ink,5);
  for(int j=-1;j<=1;j++)rr(27*j,19,11,108,5,red,ink,3);
  for(int j=-1;j<=1;j++)rr(42*j,-142,13,43,2,cream,ink,3);
  rr(0,-120,121,15,2,cream,ink,4);
  dot(0,-76,26,white,ink,4);line(0,-76,-12,-87,ink,4);line(0,-76,12,-81,ink,4);
 }else{
  rr(0,20,172,164,2,0xffdfa9,ink,4);
  path(-88,-61);L(0,-130);L(88,-61);paint(0xffdfa9,ink,4);
  path(-99,-55);L(0,-135);L(99,-55);stroke(red,12);
  dot(0,-70,19,red,ink,3);line(-12,-70,12,-70,cream,4);line(0,-82,0,-58,cream,4);
  rr(0,57,92,162,46,ink);rr(0,63,75,156,37,pine);line(-65,-24,-65,68,red,7);line(65,-24,65,68,red,7);
 }
 rect(-225,75,450,32,mi?mint:0x9fce8a);
 path(-51,94);L(-25,74);L(25,74);L(51,94);paint(cream);
 for(int a:{-1,1}){
  double xx=a*193;path(xx-44,75);L(xx,-73);L(xx+44,75);paint(a==1?teal:mint,ink,4);
  line(xx,32,xx,84,ink,5);line(xx,52,xx+12*a,43,ink,4);
 }
 end();
 txt(mi?"Michigan":"Indiana",0,145,58,red,BOOK,418);
 push(0,-196,1,mi?-4:5);rr(0,0,130,46,2,0xf1d8a7);for(int i=-48;i<62;i+=21)line(i-9,21,i+4,-21,0xe1b876,4);end();
 end();
}
void dinner31(double x,double y,double s){
 push(x,y,s,-7);
 oval(9,12,153,153,ink);dot(0,0,154,cream,ink,5);dot(0,0,128,white,teal,4);
 for(int j=0;j<6;j++){
  double d=j==1?26+7*sin(T*2):2;
  push(0,0,1,j*60);push(0,-d);
  path(0,0);L(-53,-92);Q(0,-123,53,-92);paint(butter,ink,3);
  path(-54,-92);Q(0,-124,54,-92);stroke(ink,15);
  path(-54,-92);Q(0,-124,54,-92);stroke(peach,9);
  dot(-11,-66,13,coral,brick,2);dot(18,-81,10,coral,brick,2);
  end();end();
 }
 for(int j=-1;j<2;j++)line(-201+j*12,-110,-201+j*12,-43,ink,9);
 rr(-201,-42,36,24,7,mint,ink,4);rr(-201,35,17,151,8,mint,ink,4);
 rr(200,51,18,119,7,peach,ink,4);path(191,-5);L(191,-74);Q(190,-112,210,-113);L(210,-5);paint(white,ink,4);
 end();
}
void bubble31(double x,double y,double w,Words lines,C c,double sz,bool left=true){
 push(x,y);double h=lines.size()*sz*1.27+62;
 label(0,0,w,h,33,c,5,8);double a=left?-1:1;
 path(a*(w*.31),h*.5-5);L(a*(w*.42),h*.5+38);L(a*(w*.40),h*.5-5);paint(c,ink,5);
 line(a*(w*.30),h*.5-5,a*(w*.4),h*.5-5,c,12);
 copyLines(lines,0,0,sz,w-52,ink,BOLD);end();
}
void study31(double x,double y,double s,double a){
 push(x,y,s,a);label(0,0,436,373,20,0x608ed3,5,9);rr(9,-5,404,357,10,white,ink,4);
 for(int j=0;j<9;j++)line(-189,-128+34*j,210,-128+34*j,0xafd1e7,2);
 line(-142,-179,-142,170,peach,3);
 for(int j=0;j<7;j++){dot(-178,-144+j*46,7,ink);rr(-204,-144+j*46,59,9,4,cream,ink,3);}
 txt("2x² + 5x = 12",20,-121,43,ink,BOOK,310);
 txt("x =",-81,18,51,ink,BOOK);
 double p=e(28.85,.36),u=beat(27.7,.84);
 if(p>.02){
  push();CGContextClipToRect(g,CGRectMake(-10,-22,72,p*82));
  txt("?",15,18,71,brick,SERIF);end();
 }
 double away=e(29.21,.39);
 double draw=beat(28.85,.36);
 pencil(15+71*away+15*draw+6*u,14+33*p+47*away-5*u,.60+.19*away,31+7*u-15*away);
 end();
}
void bag31(double x,double y,double s,int j){
 C c=vector<C>{peach,mint,lav}[j];
 push(x,y,s,4*(j-1));oval(0,125,123,14,ink);
 rr(0,-101,72,69,29,c,ink,6);rr(0,-101,42,39,16,ink);
 rr(0,4,236,239,85,ink);rr(0,6,211,237,70,c,ink,5);
 rr(0,37,192,176,35,c,ink,5);rr(0,71,156,95,19,white,ink,5);
 line(-73,43,74,43,ink,4);rr(55,56,10,24,4,gold,ink,3);
 if(j==0){
  push(-97,71,1,-21);dot(0,0,53,0xf17e3d,ink,5);
  line(-52,0,52,0,ink,4);line(0,-52,0,52,ink,4);
  for(int a:{-1,1}){path(a*33,-40);Q(a*6,0,a*33,40);stroke(ink,4);}end();
 }else if(j==1){
  path(-126,-20);B(-126,-187,126,-187,126,-20);stroke(ink,20);
  path(-126,-20);B(-126,-187,126,-187,126,-20);stroke(cream,10);
  for(int a:{-1,1})rr(115*a,-16,39,74,14,indigo,ink,5);
  path(-22,-13);L(-22,-64);L(24,-77);L(24,-23);stroke(ink,7);dot(-29,-15,11,ink);dot(17,-24,11,ink);
 }else{
  pencil(102,46,.91,19);push(88,54,1,9);rr(0,0,119,81,12,teal,ink,5);dot(0,0,31,cream,ink,4);dot(0,0,19,indigo);dot(-6,-6,6,white);end();
 }
 end();
}

void phone31(double x,double y,double size,double tilt,bool question){
 push(x,y,size,tilt);
 label(0,0,351,463,42,ink,6,8);rr(0,0,321,436,30,white);
 rr(0,-190,100,16,9,ink);rr(0,194,103,8,4,ink);
 if(question){
  rr(10,-12,271,209,24,lav,ink,4);
  copyLines({"Should I","choose","Michigan","or Indiana?"},10,-12,35,248,ink,HEAVY,1.23);
  rr(-75,138,111,50,18,mint,ink,4);
  for(int i=0;i<3;i++)dot(-102+27*i,138-5*sin(T*6-i*1.13),7,ink);
 }else{
  txt("Chatbot",0,-126,37,ink,HEAVY,264);
  rr(-7,-9,260,132,23,mint,ink,4);
  copyLines({"Ask me","a question."},-7,-9,37,235);
  rr(0,124,263,57,25,white,ink,4);dot(102,124,22,indigo);
  arrow(102,135,0,-23,white,3);
  if(sin(T*6)>0)line(-105,109,-105,139,indigo,4);
 }
 end();
}
void school31(){
 if(T<17.34){
  desk(indigo);head("Picking a college",157,64);
  for(int j=0;j<2;j++){
   double p=e(10.05+j*.26,.67);
   visit31(340+600*j,436+413*(1-p),!j,.89,(j?5:-5)*(2-p));}
  return;
 }
 if(T<23.14){
  desk(pine);double v=e(18.75,.65),h=e(20.02,.62);
  dinner31(640-322*v,375+85*h,1.24-.26*v-.12*h);
  if(v>0){push();alpha(v);phone31(959,372+88*h,.9-.22*h,8-6*v,false);end();}
  if(h>0){push();alpha(h);head("Should I choose Michigan or Indiana?",171,54);end();}
  return;
 }
 if(T<27.45){
  desk(brick,1);
  double u=e(23.91,.52);
  visit31(318+20*(1-u),377+25*(1-u),false,.88+.08*u,-4+7*u);
  title("Mom",907,203,66,butter,HEAVY);
  if(u>0){enter(898,334,23.87);bubble31(0,0,553,{"“Indiana.”"},cream,59);end();}
  if(T>=25.48){enter(899,528,25.48);copyLines({"“You seemed more","comfortable there.”"},0,0,45,562,white,BOLD);end();}
  return;
 }
 if(T<33.58){
  desk(indigo);study31(322,389,1.06,-6);
  double h=e(29.52,.22);
  if(h<1){push();alpha(1-h);title("When you’re stuck,",899,251,53,cream,HEAVY,593);
   title("you go quiet.",899,344,70,butter,SERIF,557);
   if(T>27.78){enter(892,486,27.78);bubble31(0,0,269,{" "},white,45);
    for(int j=-1;j<2;j++)dot(j*38,-6*beat(27.95+.22*j,.63),11,grape);end();}end();}
  if(T>=29.74){
   double p=e(29.74,.25);push(903,386+10*(1-p));alpha(p);
   title("Being somewhere",0,-90,62,cream,HEAVY,586);
   title("you’ll ask for help",0,-9,62,cream,HEAVY,586);
   title("matters.",0,91,90,butter,SERIF,575);end();}
  return;
 }
 if(T<37.9){
  desk(pine,1);
  visit31(293,397,false,.84,-7);study31(536,301,.58,9);
  title("She knows",944,307,70,cream,HEAVY,527);
  title("you.",931,436,125,butter,SERIF);
  double p=e(34.72,.91);
  if(p>0){path(796,508);Q(796+145*p,508-28*p,796+290*p,508-56*p+44*p*p);stroke(butter,9);}
  return;
 }
 if(T<48.07){
  desk(ocean);visit31(332,383,true,.99,-4);
  double p=e(38.72,.34);title("Chatbot",907,165,56,cream,HEAVY);
  if(p<1){push();alpha(1-p);bubble31(921,378,315,{" "},lav,53,false);
   for(int i=-1;i<=1;i++)dot(921+i*41,378-12*sin(T*9-i),11,grape);end();}
  if(p>0){push();alpha(p);
   double a=e(39.27,.47),z=e(42.65,.42);
   double hh=117+146*a+112*z,top=319-58*a-26*z;
   label(918,top+hh/2,595,hh,31,white,5,8);
   txt("Michigan.",918,top+57,49,indigo,HEAVY,532);
   if(a>.72){push();alpha((a-.72)/.28);copyLines({"It offers world-class academics","and a vibrant campus community."},918,top+168,38,552,ink,BOLD,1.39);end();}
   if(z>.79){push();alpha((z-.79)/.21);copyLines({"It could be an excellent","fit for you."},918,top+296,39,540,indigo,HEAVY,1.16);end();}
   end();}
  return;
 }
 if(T<54.92){
  desk(indigo);
  title("What AI saw",340,167,51,cream,HEAVY);
  phone31(340,423,.89,-4,true);
  if(T>=48.55){
   enter(927,167,48.55);title("What it missed",0,0,51,butter,HEAVY);end();
   enter(928,368,48.78);study31(0,0,.64,5);end();
   if(T>49.65){enter(933,569,49.65);copyLines({"You go quiet","when you’re stuck."},0,0,43,524,cream,BOLD);end();}
  }return;
 }
 if(T<56.67){
  desk(pine);head("Whose advice would you trust?",172,63);
  visit31(337,405,false,.72,-4);visit31(939,405,true,.72,4);
  tag("Mom",360,578,43,butter,3);tag("Chatbot",917,578,43,lav,-3);return;
 }
 if(T<65.56){
  desk(ocean,1);double p=e(59.31,1.5),u=e(62.34,.67);
  visit31(337-679*u,385,true,.96,-5);
  push(916-276*u,385+43*u,1+.255*u,-1.6+1.6*u);
  label(0,0,600,347,24,white,5,9);
  txt("Michigan.",0,-109,45,indigo,HEAVY);
  copyLines({"It offers world-class academics","and a vibrant campus community."},0,-17,38,552,ink,BOLD,1.36);
  rect(-264,67,528*p,69,butter);txt("It could be an excellent fit for you.",0,101,39,ink,HEAVY,508);
  if(u>0){push();alpha(u);title("Which detail is about you?",0,-220,45,cream,HEAVY,790);end();}
  if(T>63.15){double l=e(63.15,1);path(207,126);Q(207+34*l,126-8*l,207+68*l,126-16*l+13*l*l);stroke(brick,5);}
  end();return;
 }
 desk(pine);head("Who else could get that answer?",150,53);
 for(int j=0;j<3;j++){
  double x=240+j*400,st=65.56+j*.65;
  double p=e(st,.55);bag31(x,522+325*(1-p),.98,j);
  if(T>st+.43){enter(x,269,st+.43);bubble31(0,0,355,{"“An excellent fit","for you.”"},cream,37);end();}
 }
}
bool revise(int k,double t){
 if(T<9.98){slide("How much should","you trust AI?","A big decision",6.1);dial(922,361,167,.86-.52*e(6.52,2.79));return true;}
 if(T<70.85){school31();return true;}
 if(T<76.16){desk(indigo);title("Trust Trap",640,196,83,butter,HEAVY);
 thought({"Giving a human-sounding answer","the trust you would give someone","who knows you."},640,436,55,1144,cream,BOLD);return true;}
 if(T<84.05){
  desk(ocean,1);double p=e(80.23,.67);
  thought({"Why do we trust","AI so much?"},640,373-83*p,81,1145);
  if(p>0){push();alpha(p);title("Two reasons",640,511,79,butter,SERIF);end();}return true;}
 if(k>=14&&k<=17){
 point(1,"AI sounds like a person",ocean);
 if(k==15){
  double pull=e(86.46,.77);
  handset(640-301*pull,421,.78,"AI assistant",{"I think…","I feel…"},87.18);
  if(pull<1){
   push(640-301*pull,421);alpha(1-pull);
   rr(0,-26,156,64,25,lav,ink,3);
   for(int i=-1;i<=1;i++)dot(35*i,-24-7*sin((T-84.05)*8-1.17*i),9,ink);
   end();
  }
  reveal("I think…",862,342,438,87.32,butter,-2,51);reveal("I feel…",939,481,401,89.46,mint,3,51);}
 else if(k==16){beam(640,410,1.4,t);}
 else{slip({"“I feel…”"},640,351,565,white,63);txt("AI can generate those words without feeling anything.",640,525,43,cream,HEAVY,1140);}
 return true;}
 if(k==18||k==19){point(2,"We look for a person",indigo);slip({"“That sounds like a tough choice.”"},640,388,1026,mint,48);glass(354+576*e(100.2,5),480,.74);return true;}
 if(k==20){desk(teal);head("Useful jobs for AI",164);
 for(int j=0;j<3;j++){double u=vector<double>{108.82,111.3,113.7}[j];if(T<u)continue;
 enter(640,289+119*j,u);tile(0,0,Words{"Gather facts you can check","Organize your options","Challenge your assumptions"}[j],959,accents[j],91,42);end();}return true;}
 if(k==23){slide("Before you","decide","Talk it through",135.6,pine);dinner31(949,389,1.03);return true;}
 if(k==24){closeScene({"Sounding human","doesn’t make AI human."},{"For important decisions, talk","to people who know you."},143.05);return true;}
 return false;}
