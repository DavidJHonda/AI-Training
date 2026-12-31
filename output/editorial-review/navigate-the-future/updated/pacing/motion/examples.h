// Use seconds from the approved tracker source for the two examples before the race.
if(T>=36.86 && T<73.55){
 double s=T+5.4;
 auto tween=[&](double a,double d){return q((s-a)/d);};
 auto tick=[](double x,double y,double z){
  push(x,y,z);dot(3,4,39,ink);dot(0,0,39,mint,ink,5);
  path(-19,0);L(-5,15);L(20,-15);stroke(ink,9);end();
 };
 if(s<64.66){
  bg(0x302563,2,lav);
  double open=tween(55.8,1.54),width=705+461*open;
  title("Context window",640,151,56);
  rr(646,391,width,336,28,ink);rr(640,384,width,336,28,0x191834,mint,7);
  auto page=[&](int k,double x,double y,double tilt){
   push(x,y,1,tilt);
   label(0,0,180,236,9,k==1?butter:cream,4,5);
   rr(-22,-78,85,15,5,k==1?ink:teal);
   for(int l=0;l<5;l++)line(-63,-48+l*21,62-((l+2*k)%4)*10,-48+l*21,0x433755,6);
   txt(to_string(k),0,79,36,ink,BOOK);end();
  };
  if(s<56.76){
   double off=217*(tween(51.62,1.25)+tween(53.38,1.24));
   push();clip(640-width*.5+6,225,width-12,317);
   for(int k=0;k<5;k++){
    double start=42.32+.52*k;
    if(s<start)continue;
    double x=423+k*217-off,y=384+336*(1-tween(start,.7))+338*tween(55.79+.095*k,.64);
    if(k<2 && off>k*217)continue;
    page(k+1,x,y,0);
   }
   end();
   for(int k=0;k<2;k++){
    double a=51.62+1.76*k,d=tween(a,1.28);
    if(s>a && d<1)page(k+1,423-593*d,384-55*sin(pi*d)+407*pow(d,3),-28*d);
   }
  }
  if(s>56.15){
   push();clip(50,222,1180,333);
   for(int j=0;j<5;j++){
    double t=tween(56.18+.68*j,.83);
    if(t<=0)continue;
    push(212+214*j,378-327*(1-t),.91+.09*t,(j-2)*(1-t)*8);
    alpha(t);
    C jacket[]={0x25499a,0x7b2852,0x0b6659,0x59319a,0x92432a};
    C sun[]={butter,peach,mint,lav,cream};
    rr(7,8,177,250,9,ink);rr(0,3,177,250,9,cream,ink,4);
    rr(-3,-4,176,244,7,jacket[j],ink,4);
    rect(-83,-121,9,233,0x23203b);
    txt("ORBIT",3,-81,34,cream,BOOK,147);
    dot(11-j*6,-8,36+2*j,sun[j]);
    for(int k=0;k<8;k++){double x=-58+jitter(k+17*j)*124;double y=-54+jitter(71*k+j)*75;dot(x,y,k%2?2:3,cream);}
    path(-73,35);L(-44,5-j*5);L(-5,38);L(34,12+4*j);L(82,44);L(82,71);L(-73,71);paint(0x241f43);
    path(-73,50);L(-31,32);L(4,49);L(44,19+j);L(82,53);L(82,113);L(-73,113);paint(0x12162b);
    txt("Vol. "+to_string(j+1),3,85,31,cream,BOOK);end();
   }
   end();
  }
  string sub=s<45.72?"What can AI keep in view?":s<51.5?"2023   •   A few pages at a time":s<55.51?"The first pages drop out.":s<60.13?"2026   •   Up to a million tokens in some models":"A whole series in view at once";
  txt(sub,640,624,43,cream,BOLD,1160);
  return;
 }
 bg(0x075049,2,mint);
 auto plane=[](double x,double y,double size,double angle){
  push(x,y,size,angle);
  path(86,0);Q(80,-13,56,-13);L(22,-13);L(-20,-74);L(-37,-74);L(-18,-12);L(-58,-10);L(-75,-30);L(-85,-30);L(-78,0);
  L(-85,30);L(-75,30);L(-58,10);L(-18,12);L(-37,74);L(-20,74);L(22,13);L(56,13);Q(80,13,86,0);paint(cream,ink,5);
  rr(53,0,18,16,5,ink);for(int j=0;j<4;j++)dot(31-j*13,0,3,teal);end();
 };
 if(s<71.2){
  title(s<67.06?"Can you book a flight for me?":"2023   •   AI explains how",640,162,54);
  double r=tween(64.66,2.32),z=tween(66.98,.6);
  push(640-310*z,414,1-.44*z);
  for(int k=0;k<=38;k++){double u=k/38.;dot(-418+836*u,62-149*sin(pi*u),k%38?5:16,k%38?mint:butter);}
  txt("BOS",-418,130,46,cream,HEAVY);txt("SEA",418,130,46,cream,HEAVY);
  plane(-418+782*r,62-149*sin(r*pi)-62*r,.99,-18*cos(r*pi));end();
  for(int k=0;k<3;k++){double a=67.17+.78*k;if(s<a)continue;
   push(642+75*(1-tween(a,.36)),304+k*115);alpha(tween(a,.36));
   rr(0,0,32,32,4,cream,ink,4);
   lt(Lines{"Pick a flight.","Choose a seat.","Confirm the booking."}[k],46,0,44,cream,BOLD,542);end();}
  return;
 }
 title(s<74.12?"2026   •   AI can take action":"Agents do the work",640,156,56);
 double slide=tween(75.53,.67),book=tween(74.74,.40);
 push(640-328*slide,420,1.12-.25*slide,-3+2*slide);
 label(0,0,580,320,24,cream,6,8);
 for(int k=0;k<10;k++)line(115,-151+k*32,115,-137+k*32,ink,3);
 dot(115,-160,16,teal,ink,4);dot(115,160,16,teal,ink,4);
 txt("BOS",-201,-69,52,ink,HEAVY);txt("SEA",27,-69,52,ink,HEAVY);
 plane(-89,-69,.54,0);
 txt("Seat",199,-68,33,teal,BOLD);txt("12A",199,6,54,ink,HEAVY);
 line(-253,-10,71,-10,ink,4);
 if(s<74.74){
  txt("With your approval",-86,61,34,teal,HEAVY,338);
  if(s>72.37){double f=tween(72.37,.57);push(232-65*f,156-91*f,.72);path(0,0);L(5,83);L(25,61);L(48,100);L(67,88);L(44,49);L(76,43);paint(white,ink,6);end();}
 }else{
  push(-91,64,1+.22*(1-book),-4);rr(0,0,318,80,9,mint,teal,5);
  txt("Flight booked",0,0,39,teal,HEAVY);end();tick(202,92,book*.81);
 }
 end();
 if(slide>0){
  push(939+480*(1-slide),427,1,2-2*slide);
  label(0,-13,521,299,17,ink);rr(0,-22,483,246,10,0x132646,lav,5);
  rr(0,140,577,27,11,cream,ink,5);
  bool fixed=s>77.64;
  for(int j=0;j<5;j++){double k=tween(75.87+j*.144,.27);if(!k)continue;
   double x=-198+(j==2||j==3?49:0),y=-101+j*40;
   rr(x+36*k,y,72*k,16,6,lav);
   double len=j==2?167:80+34*(j%3);C col=j==2&&!fixed?coral:j%2?cream:mint;
   rr(x+90*k+len*k/2,y,len*k,16,6,col);}
  if(s>=76.71){
   push(191,5,1+beat(77.62,.35)*.2);if(fixed)tick(0,0,1);
   else{dot(0,0,38,coral,ink,5);txt("!",0,0,55,cream,HEAVY);}end();}
  txt(fixed?"Error fixed":"Write code",0,213,43,cream,HEAVY);end();
 }
 return;
}
