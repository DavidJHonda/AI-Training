// All animation cues use the incoming review clock. Frames are cut in agents.py.
namespace job {
void popAt(double t,double x,double y,double scale=1,double angle=0){
 double p=ramp(t,.48);push(x,y+36*(1-p),scale*(.88+.12*p+.05*beat(t+.14,.35)),angle);alpha(p);
}
void tap(double x,double y,double t){
 if(T<t-.68||T>t+.66)return;
 double p=e(t-.68,.63),s=e(t,.52); push(x+95*(1-p),y+104*(1-p),1-.2*beat(t-.14),-8);alpha(p*(1-e(t+.28,.38)));
 if(T>t){push();alpha(1-s);dot(0,0,9+52*s,butter,ink,3);end();}
 path(0,0);L(7,64);L(23,48);L(38,76);L(52,68);L(36,41);L(59,38);paint(white,ink,5);end();
}
void screen(double width,double player,double button,double fit,double opened,double press,bool problem){
 double side=width/2-28;
 phoneFrame(0,0,width,546);
 txt("What Is AI?",0,-184,49,navy,BOOK,width-72);
 if(player>0){
  push(0,0);alpha(player);
  lt("Watch the lesson",-side,-95,24,navy,HEAVY,side-8);
  double y=42-17*opened+62*(1-player);
  rr(0,y,2*side,199-42*opened,16,deep);
  dot(0,y,41,aqua);path(-10,y-18);L(20,y);L(-10,y+18);paint(deep);end();
 }
 if(button>0){
  double bx=side-39-fit*64;
  push(bx,-95+27*(1-button),1-.05*beat(press-.17));alpha(button);
  rr(0,0,222-fit*29,58,17,problem?0xffbfaf:mint,ink,3);
  txt(opened>.48?"Hide transcript":"Show transcript",0,0,25,ink,HEAVY,204-29*fit);end();
  if(problem)line(width/2,-144,width/2,-48,coral,6);
  tap(bx+47,-80,press);
 }
 if(opened>0){
  push(0,36*(1-opened));alpha(opened);
  rr(0,181,side*2,127,13,pale);
  thoughtLines({"You need to start your","next history project, but you","haven’t picked a topic."},0,181,26,side*2-20,navy);end();
 }else{
  for(int i=0;i<2;i++)rr(-side*.16*i,190+i*29,side*(2-.32*i),10,5,muted);
 }
}
void request(Lines words,double x,double y,C col=cream,double width=545){
 label(x,y,width,76+61*(words.size()-1)+48,26,col);
 thoughtLines(words,x,y,46,width-44,ink,HEAVY);
}
void intro(){
 bg(0x352765,1,lav);
 if(T<5.48){
  request({"How can I make","the button fit?"},640,244,cream,802);
  if(T>=2.29){
   popAt(2.29,640,511);request({"Make the button","fit on a phone."},0,0,butter,802);end();
  }
 }else{
  title("AI agent",333,229,88,butter,HEAVY,542);
  thoughtLines({"It can plan the steps","and use the tools","you allow to get","the job done."},334,466,48,555,cream,BOOK);
  push(917,381,.91);screen(510,1,1,e(10.51,1.33),0,90,T<11.79);end();
 }
}
void files(){
 if(T<36.94){
 double p=e(35.92,.9),open=e(34.84,.56);
 push(313,403,1-.1*p,-4+4*p);
 rr(0,25,433,254,15,butter,ink);rr(-112,-107,208,75,14,butter,ink);
 for(int k=-1;k<=1;k++){
  double h=k==0?p:0;
  push(k*90,-29-76*open-66*h,1+.1*h,k*open*15);
  label(0,0,162,187,12,k==0?mint:cream);
  for(int j=0;j<4;j++)rr(0,-57+28*j,117-8*j,9,4,navy);
  end();
 }
 path(-222,145);L(-250,-40+30*open);L(233,-40+30*open);L(218,149);paint(gold,ink);
 txt("Course",0,67,45,ink,HEAVY);end();
 }
 if(T>36.53){
  popAt(36.53,313,375);
  label(0,0,526,328,22,deep);lt("index.html",-225,-108,36,cream,MONO);rule(-259,-59,519,muted);
  lt(".transcript {",-222,-12,34,white,MONO);
  rr(0,53,452,55,9,T<38.28?pink:mint);
  lt(T<38.28?"gap: 48px;":"gap: 8px;",-177,53,36,deep,MONO);lt("}",-222,112,33,white,MONO);end();
  tap(364,436,38.28);
 }
}
void course(){
 bg(0x153958,2,muted);
 double b=ramp(30.78,.63),f=e(40.08,1.16),a=e(47.4,.48);
 push(929,383,1);screen(526,ramp(16.34,.72),b,f,a,47.4,b>0&&f<.98);end();
 if(T<19.5){
  title("This course",335,316,76,cream,HEAVY,564);
  if(T>16.1){show(16.1);txt("Our lesson layout",335,429,48,butter,SERIF,560);end();}
 }else if(T<23.36){
  thoughtLines({"We didn’t know","how to write","the code."},330,374,54,560,cream,BOOK);
 }else if(T<27.62){
  thoughtLines({"We used the coding","agents in ChatGPT","and Claude."},330,374,52,572,cream,BOOK);
 }else if(T<34.78){
  request({"Put the video first.","Make the transcript","easy to open","on a phone."},329,377,cream,577);
 }else if(T<39.65)files();
 else if(T<42.44){
  thoughtLines(T<41.2?Lines{"Does the","button fit?"}:Lines{"It fits."},335,371,64,552,T<41.2?cream:mint,HEAVY);
 }else if(T<54.58){
  thoughtLines(T<47.48?Lines{"Before publishing,","we try it ourselves."}:Lines{"Can you follow","the transcript","and still see","the video?"},335,377,53,566,cream,BOOK);
 }else{
  title("We were still",331,323,68,cream,HEAVY,549);
  txt("the editors.",331,430,78,butter,SERIF,537);
 }
}
void sneaker(double x,double y,double z,double a=0){
 push(x,y,z,a);
 // High-top canvas, heel patch, stitched rubber toe and a ribbed outsole.
 path(-126,44);Q(-123,-5,-109,-72);L(-39,-88);Q(-18,-68,-7,-42);L(44,-9);Q(117,-6,126,26);L(129,47);paint(coral,ink,6);
 path(-115,-57);L(-106,-80);L(-37,-94);L(-31,-72);paint(cream,ink,5);
 path(-111,29);L(-104,-27);Q(-69,-7,-56,27);paint(berry,ink,4);
 path(52,26);Q(57,0,77,-4);Q(119,-2,126,26);paint(white,ink,5);
 for(int j=0;j<4;j++){double u=-16+j*16,v=-56+j*13;line(u,v,u-19,v+17,ink,13);line(u,v,u-19,v+17,cream,8);}
 dot(-78,-30,21,cream,ink,4);dot(-78,-30,9,blue);
 rr(0,39,263,28,9,cream,ink,5);line(-119,39,120,39,navy,3);
 for(int i=0;i<10;i++)line(-99+22*i,49,-99+22*i,54,ink,3);
 end();
}
void shop(){
 bg(0x37276a,1,lav);
 if(T<70.1){
  title("Price",307,303,92,cream);txt("research",307,425,94,butter,SERIF,530);
  push(908,421,1.72,-12+2*sin(T*2));oval(0,62,143,13,ink);sneaker(-10,-41,1,-7);sneaker(8,5,1,9);end();return;
 }
 double collect=e(76.95,1.4);
 for(int i=0;i<3;i++){
  double x=241+i*399,t=70.1+1.49*i;
  if(T<t)continue;
  double y=384-80*collect;
  popAt(t,x,y);
  label(0,0,345,390,22,cream);line(-172,-121,172,-121);
  for(int j=0;j<3;j++)dot(-139+j*21,-159,7,j==0?coral:j==1?gold:jade);
  txt("Site "+string(1,'A'+i),25,-158,36,ink,HEAVY);
  sneaker(0,5+42*e(77.55,.97),1.02+.08*collect,-4);
  end();
  double p=e(76.94+i*.38,.89);
  double yy=mix(y+126,585,p);
  if(p>0)rr(x,yy,252,103,17,mint,ink,5);
  if(T>t+.17){show(t+.17);txt(Lines{"$42","$36","$49"}[i],x,yy,61,ink,HEAVY);end();}
 }
 if(T>79.15){double p=e(79.15,.66);path(640,518);for(int j=1;j<=80;j++){double a=2.06*pi*p*j/80;L(640+147*sin(a),585-66*cos(a));}stroke(butter,10);}
}
void parcel(double x,double y,double z){
 push(x,y,z);
 path(-80,-45);L(0,-83);L(80,-45);L(80,42);L(0,83);L(-80,42);paint(0xe79648,ink,6);
 path(-80,-45);L(0,-83);L(80,-45);L(0,-7);paint(0xffd389,ink,5);
 path(0,-7);L(80,-45);L(80,42);L(0,83);paint(0xc37338,ink,5);
 path(-52,-59);L(-28,-70);L(52,-32);L(52,1);L(29,13);L(29,-21);paint(cream,ink,3);
 push(-40,16,1,26);rr(0,0,50,32,3,white);
 for(int j=-5;j<=5;j++)line(4*j,-10,4*j,9,ink,j%2?3:1);end();end();
}
void delivery(){
 bg(0x006052,2,mint);
 if(T<90.86){
  // Two incoming channels converge on the same order.
  double scale=e(87.1,.62);
  for(int j=0;j<2;j++){
   double x=290+700*j;
   if(j&&T<85.77)continue;
   push(x,370,1,j?4:-4);phoneFrame(0,0,372,456);
   if(!j){
    dot(0,-58,66,teal);
    push(0,-58,1,-43);path(-17,-40);L(11,-40);L(11,-18);L(-1,-14);Q(-6,0,-1,14);L(11,18);L(11,40);L(-17,40);Q(-41,0,-17,-40);paint(white);end();
    for(int k=-8;k<=8;k++){double h=10+51*pow(sin(7*T+k*9),2);rr(k*16,75,10,h,5,teal);}
   }else{
    rr(0,-56,329,135,26,penblue);thoughtLines({"Where’s my","package?"},0,-56,39,310,white);
    for(int k=-1;k<=1;k++)dot(k*37,81-sin(6*T-k)*8,12,navy);
   }end();
  }
  if(scale>0){push(640,370,scale);parcel(0,0,1.25);end();}
  return;
 }
 double lookup=e(93.08,.83),scan=e(94.46,.74),travel=e(95.28,1.03);
 if(T<93.06){
  parcel(284,379,1.9);request({"Order #4802"},846,382,white,615);return;
 }
 push(320,379);
 label(0,0,486,435,21,white);txt("Orders",0,-152,47,navy,HEAVY);
 for(int j=0;j<3;j++){
  double y=-57+j*103;
  if(j==1)rr(0,y,433,94,14,mint);
  txt("#"+to_string(4801+j),-88,y,44,ink,MONO);
  if(j==1)parcel(113,y,.49);else rr(109,y,118,12,6,muted);
 }
 end();
 if(T<94.4){
  push(320,379-57+103*lookup);
  for(int k:{-1,1})for(int j:{-1,1}){path(k*190,j*46);L(k*218,j*46);L(k*218,j*18);stroke(blue,7);}end();
  parcel(907,366,1.47);txt("#4802",907,556,55,cream,MONO);
 }else{
  push(908,354);
  txt("#4802",0,-181,47,cream,MONO);
  rr(0,66,554,12,6,cream);
  double x=-171+305*travel;
  push(x,-6,1,0);
  rr(7,17,206,58,12,butter,ink,5);rr(68,-8,65,80,15,butter,ink,5);
  rr(68,-18,39,32,6,sky,ink,4);rr(-44,-20,160,122,13,white,ink,5);parcel(-44,-21,.57);
  for(int i:{-75,69}){dot(i,45,26,ink);dot(i,45,11,white);}end();
  if(scan<1)line(-230,-117+172*scan,-15,-117+172*scan,coral,7);
  if(T>96.24){popAt(96.24,0,177);rr(0,0,586,105,23,mint,ink);txt("It’s out for delivery.",0,0,45,ink,HEAVY,540);end();}
  end();
 }
}
void sales(){
 bg(0x392667,1,lav);
 double p=e(101.52,1.24);
 double sx=640-319*p;
 push(sx,380,1.06-.1*p);
 label(0,0,508,446,19,white);txt("Weekly sales",0,-161,47,ink,HEAVY);
 for(int j=0;j<3;j++){
  double y=-60+j*105;
  line(-252,y-53,252,y-53,ink,4);line(1,y-53,1,y+50,ink,4);
  txt(Lines{"Mon","Tue","Wed"}[j],-126,y,44,navy,HEAVY);
  double f=e(106.45+.65*j,.65);
  if(f>0)rr(122,y,213,81,12,accents[j]);
  if(T>99.6+j*.58)txt(to_string(12+4*j+int(round((6+4*j)*f))),123,y,51,navy,MONO);
 }
 end();
 if(p>0){
  push(931,378,p);
  rr(0,196,18,122,7,ink);rr(0,252,236,17,7,cream,ink);
  label(0,-22,540,412,17,cream);rr(0,-229,579,30,9,butter,ink);
  for(int j=0;j<3;j++){
   double f=e(106.65+.65*j,.65);
   double x=-160+160*j,h=(12+4*j+(6+4*j)*f)*8;
   rr(x,94-h/2,107,h,8,accents[j],ink,4);txt(Lines{"Mon","Tue","Wed"}[j],x,138,34,ink,HEAVY);
  }
  line(-236,94,236,94);end();
 }
}
void loop(){
 bg(0x192653,2,lav);
 if(T<121.5){thoughtLines({"How does an agent","do the work?"},640,378,78,1120,cream,BOOK);return;}
 int step=T<123.78?1:T<126.12?2:T<128?3:4;
 // Shrink the test viewport without scaling the controls, then return to the plan.
 double narrow=e(129.98,1.42),fix=e(135.82,.89),opened=e(138.35,.46);
 if(T>=134.36&&T<135.48)step=2;
 if(T>=135.48&&T<136.78)step=3;
 if(T<137.79)numberedHeading(step,Lines{"Goal","Plan","Act","Check"}[step-1],142);
 else title("Your call",640,142,56,cream);
 Lines words;
 if(T>=137.79)words={"Is the lesson","easy to use?"};
 else if(T>=136.78)words={"Now it fits."};
 else if(T>=135.48)words={"Move the button."};
 else if(T>=134.36)words={"Try again."};
 else if(T>=131.37)words={"The button runs","off the edge."};
 else if(T>=129.86)words={"What about a","smaller phone?"};
 else if(step==4)words={"Does it fit?"};
 else if(step==3)words={"The agent edits","the lesson file."};
 else if(step==2)words={"Find the button.","Adjust the spacing.","Test the layout."};
 else words={"Make the transcript","easy to open","on a phone."};
 thoughtLines(words,340,426,49,575,T>=131.37&&T<134.36?peach:cream,BOOK);
 push(926,426,.79);
 // Keep the same margin as the wide version until a second edit fixes the overflow.
 double width=612-124*narrow,fit=1-.95*narrow+fix*.95;
 screen(width,1,ramp(126.35,.75),fit,opened,138.35,narrow>.32&&fix<.94);
 end();
 if(T>=136.78&&T<137.79){popAt(136.78,344,539);dot(0,0,44,mint,ink,4);tick(0,0,1,ink);end();}
}
}
void scene(){
 if(T<13.43)return job::intro();
 if(T<59.5)return job::course();
 if(T<82.16)return job::shop();
 if(T<98.22)return job::delivery();
 if(T<110.74)return job::sales();
 if(T<140.63)return job::loop();
 closeLesson({"Agents do the work,","but the name on it is yours."},{"You ask, it acts. You make it better."},143.98);
}
