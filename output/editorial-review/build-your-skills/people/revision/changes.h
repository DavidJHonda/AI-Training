// Local clocks for the replacement scenes. Retiming will follow the new voice.
namespace team {
void portraits(int person,double x,double y,double scale){
 push(x,y,scale);
 // Profiles identify the same four people across the scenes.
 C tint[]={mint,lav,peach,sky};
 dot(0,0,96,tint[person],ink,6);
 CGContextAddEllipseInRect(g,CGRectMake(-94,-94,188,188));CGContextClip(g);
 if(person==1||person==3)CGContextScaleCTM(g,-1,1);
 path(-90,99);Q(-83,55,-31,40);L(-26,10);Q(-67,-66,-1,-71);
 Q(35,-72,35,-32);L(44,-14);Q(46,-11,36,-10);L(32,9);Q(31,16,8,12);
 L(10,35);Q(72,50,76,107);paint(ink);
 if(person==0){oval(-46,-49,28,26,ink);path(-29,0);Q(-51,-4,-67,64);L(-26,51);paint(ink);}
 if(person==1){path(-40,-30);L(-47,-49);L(-33,-47);Q(-40,-84,11,-72);Q(47,-77,44,-51);L(30,-40);paint(ink);
 line(22,-32,44,-32,ink,4);path(42,-32);L(39,-19);L(32,-19);stroke(ink,3);}
 if(person==2){for(int i=0;i<7;i++)dot(-1+41*cos(3+i*.47),-27+39*sin(3+i*.47),13,ink);}
 if(person==3){path(-31,4);Q(-84,37,-47,53);Q(-67,-80,-11,-71);paint(ink);}
 path(-37,43);Q(-5,66,20,40);stroke(tint[person],4);
 end();
}
void welcome(){
 if(T<4.9){
  desk(indigo);
  double open=e(.8,1.1),answer=e(3.22,.66);
  double x=332-90*open,z=615+425*open,y=920-290*open;
  line(x,379,z,379,butter,6);
  for(int j=0;j<3;j++){double at=j==0?x:j==1?z:y;
    push(at,382-(j==2?175*sin(pi*open):0),1.08+.07*beat(1.38+j*.21));alpha(j==2?.36+.64*open:1);
    portraits(j,0,0,1);end();}
  if(T>.81){enter(398,136,.81);speech(0,0,605,{"What do you think?"},49,white,-1);end();}
  if(answer){enter(747,542,3.22);speech(0,0,477,{"I’ve got an idea."},42,mint);end();}
 }else{
  booth(546);twoFriends(546,1.16,0,T<8.47,T>8.68,6.66);
  speech(460,88,578,{"I interrupted you."},49,cream,-1);
  if(T>=6.63){enter(629,219,6.63);speech(0,0,598,{"I’m sorry. Go ahead."},46,mint,-1);end();}
 }
}
void pin(double x,double y,C color){
 push(x,y);path(0,23);Q(-36,-14,-7,-23);Q(5,-27,14,-18);Q(28,-6,0,23);paint(color,ink,3);dot(0,-7,6,cream);end();
}
void presentation(double x,double y,double s,int who,double map){
 push(x,y,s);
 label(0,0,352,213,12,white,5,7);
 C band[]={teal,grape,russet};
 rr(0,-71,325,45,7,band[who]);txt("The river trail",0,-71,34,white,HEAVY);
 double v=1-map;
 if(v>.001){
  push(0,-24*map);alpha(v);
  for(int j=0;j<3;j++){double yy=-20+j*42;
   dot(-137,yy,8,band[who]);rr(0,yy,215,9,4,ink);rr(99-32*j,yy+13,64,4,2,lav);}
  end();
 }
 if(map>0){
  push();alpha(map);clip(-158,-39,316,129);rect(-158,-39,316,129,0xa5e1bc);
  for(int j=-4;j<4;j++)line(-145+61*j,-45,-69+61*j,96,cream,13);
  path(-180,2);B(-30,-81,-36,146,178,41);stroke(sky,36);
  path(-118,42);B(-37,-64,29,124,113,7);stroke(ink,11);
  path(-118,42);B(-37,-64,29,124,113,7);stroke(butter,5);
  pin(-118,19,coral);pin(113,-15,butter);end();
 }
 end();
}
void standout(){
 desk(indigo);numberedHeading(1,"You’ll stand out",94);
 double separate=e(4.85,.83);
 if(T<5.68)for(int i:{0,2}){
  double x=640+(i-1)*(401+500*separate);
  portraits(i,x,239,.76);presentation(x,443,.93,i,0);
 }
 double middle=640-334*separate;
 portraits(1,middle,239,.76);
 presentation(middle,443,.93+.27*separate,1,e(8.76,.73));
 if(T>5.42&&T<11.27){
  enter(873,278,5.42);speech(0,0,623,{"What would help?"},49,white,-1);end();
  if(T>7.04){enter(847,447,7.04);speech(0,0,625,{"Could you show a map?"},45,mint,1);end();}
 }else if(T>=11.27){
  enter(852,357,11.27);speech(0,0,655,{"Want to work","together again?"},57,butter,-1);end();
 }
}
void grateful(){
 desk(ocean);numberedHeading(3,"Show people they matter",88);
 if(T<10.75){
  surface(553);
  student(203,553,1.26,true,0,T>3&&T<4.46);
  student(1069,553,1.22,false,0,T>7.78,-4*beat(5.1,.82));
  cup(398,570,.82,butter);cup(812,564,.84,white);
  if(T<5.0)speech(617,314,560,{"Did you get","the job?"},53,white,-1);
  else speech(642,330,628,{"Practicing with you","helped me answer the","toughest question."},47,mint,1);
 }else{
  presentation(298,357,1.27,1,1);
  if(T<13.69)speech(884,342,640,{"I loved the opening!"},47,white,1);
  else {portraits(2,894,258,.91);speech(883,458,636,{"That opening was","Sam’s idea."},48,butter);}
 }
}
void invitation(double x,double y,double s,double rotation=0){
 push(x,y,s,rotation);
 label(0,0,205,261,7,butter,4,7);
 rect(-91,-118,182,236,ink);
 txt("NIGHT",0,-87,41,cream,HEAVY,156);txt("MARKET",0,-44,38,butter,COND,165);
 for(int k=-2;k<=2;k++){
  rect(-16+32*k,-7,32,28,k%2?cream:coral);
  dot(32*k,21,16,k%2?cream:coral);
 }
 for(int k:{-1,1})line(k*71,37,k*71,65,cream,6);
 rect(-77,64,154,7,cream);
 txt("SATURDAY",0,94,24,mint,HEAVY);end();
}
void social(double x,double y,double scale){
 push(x,y,scale);label(0,0,265,394,36,ink,5,7);
 rr(0,0,243,370,26,white);
 txt("Instagram",0,-145,34,ink,SERIF);
 invitation(0,-2,.89);rr(0,145,175,38,17,blue);txt("Share",0,145,24,white,HEAVY);end();
}
void outreach(){
 desk(berry);numberedHeading(4,"Challenge ideas, not people",91);
 if(T<5.75){
  // The feedback moves to the proposal. The person stays in view.
  portraits(1,264,353,1.29);
  if(T<2.89){speech(836,341,634,{"What might we","be missing?"},55,cream,-1);}
  else speech(839,341,642,{"How could we","reach more people?"},53,mint,-1);
 }else if(T<9.76){
  social(281,358,1);speech(843,340,670,{"Let’s advertise the","event on Instagram."},50,cream,-1);
 }else{
  double flies=e(15.1,.63),b=e(16.08,.7);
  social(152-400*flies,356,.82);
  // The same four people stay fixed. Only the last two missed the post.
  for(int j=0;j<4;j++){
   double x=420+213*j,vis=j<2?e(10.2+j*.44,.5):b;
   push(x,273,1);alpha(.41+.59*vis);portraits(j,0,0,.75);end();
   if(vis>0){push(x+48,326,vis);dot(0,0,25,mint,ink,4);tick(0,0,.76,ink);end();}
  }
  if(T<15.1)speech(756,477,886,{"If we only advertise on Instagram,","we’ll miss people who don’t use it."},46,white);
  else{
   push(173-377*(1-flies),360,1,-5);
   rr(0,0,248,344,11,wood,ink,6);invitation(0,1,.96,3);dot(0,-117,10,coral,ink,3);end();
   speech(766,476,873,{"What if we put up flyers, too?"},49,mint);
  }
 }
}
}
