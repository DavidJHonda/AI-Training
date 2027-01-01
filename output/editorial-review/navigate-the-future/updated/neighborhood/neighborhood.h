// Coordinates run from 56 to 720 above the shared footer.
// Clock uses the new intro through the vector, then the reviewed source times.
namespace Town {
constexpr C lake=0x075653, violet=0x362460, brick=0xbb4637,cyan=0x46c4df;
void stageBG(C c){bg(c,2,0x8dbec6);}
void bolt(double x,double y,double s,C c=butter){
 push(x,y,s,-6);path(-4,-57);L(28,-57);L(6,-12);L(39,-12);L(-23,58);L(-8,9);L(-38,9);paint(c,ink,4);end();
}
void rotor(double x,double y,double s,double speed=130){
 push(x,y,s,T*speed);dot(0,0,64,ink);dot(0,0,57,0x426077);
 for(int j=0;j<6;j++){push(0,0,1,60*j);path(0,0);Q(-32,-42,0,-52);Q(42,-56,0,0);paint(muted);end();}
 dot(0,0,13,butter,ink,4);end();
}
void bill(double x,double y,double s,bool detail){
 push(x,y,s);double h=detail?438:291;
 rr(0,0,421,h,14,sheet);double a=-h/2;
 rr(0,a+34,421,68,14,jade);rect(-210,a+35,420,34,jade);
 for(int i=0;i<3;i++)for(int j=0;j<3;j++)rect(-181+i*11,a+22+j*10,8,7,white);
 lt("Expenses",-134,a+32,35,white,HEAVY);
 for(int i=0;i<3;i++){double v=a+107+67*i;
 if(i==2&&detail)rr(0,v,396,59,5,mark);
 lt(Lines{"January","February","March"}[i],-173,v,34,navy);
 txt(Lines{"$50","$56","$94"}[i],173,v,34,navy,MONO,130,1);}
 if(detail){
 for(int j=0;j<2;j++){
 double v=a+315+60*j;
 if(j&&T>35.3){rr(0,v,391,57,7,mint);push();alpha(1-e(35.3,.6));rr(0,v,391,57,7,sheet);end();}
 lt(j?"Train ticket":"Usual costs",-145,v,30,navy);
 txt(j?"$38":"$56",172,v,31,navy,MONO,150,1);}
 path(-172,a+296);L(-172,a+374);L(-161,a+374);stroke(jade,4);}
 end();
}
void devices(){
 stageBG(deep);double close=e(3,.86),off=e(7.65,.46),p=e(10.98,.84),ret=e(15.86,1);
 double x=307-54*p;
 push(x,513,1-.18*p,0,max(.025,(1-close+.95*ret)*(.99-.16*p)));
 rr(0,-181,519,360,23,muted,ink,6);rr(0,-181,490,333,15,ink);
 bill(0,-181,1.05,false);end();rr(x,518,577-106*p,24,9,muted,ink,5);rr(x,515,82,6,3,ink);
 if(close>.01&&ret<1){double d=close*(1-ret);push(x,506,d);path(-268+48*p,0);L(-195+41*p,-85);L(195-41*p,-85);L(268-48*p,0);paint(0x819ab1,ink,4);oval(0,-44,24,10,cream);end();}
 if(T>=3.45){double r=ramp(3.45,.52);push(975+62*p,347,r*.97,-4+5*p);
 label(0,0,297,440,35,muted,6,8);rr(0,0,268,409,25,ink);
 if(off<1||ret>0){push();alpha(1-off+ret);bill(0,-2,.60,false);end();}
 rr(0,-181,80,14,8,deep);rr(0,181,82,6,3,grey);end();}
 if(p>0){
 push(647,353,p);rack(0,0,1.13);rr(0,0,117,104,8,paper,ink,4);
 for(int k=0;k<3;k++)for(int j=0;j<3;j++)rect(-45+30*k,-33+26*j,26,22,k?mint:jade);
 end();}
 if(ret>0){for(int a:{-1,1}){double d=a==1?163:94;
 line(647+a*90,358,647+a*(90+ret*d),358,mint,4);
 dot(647+a*(90+ret*d*fmod(T*.88,1.)),358,10,butter,ink,3);}}
 if(T<6.9)mid("One file. Two devices.",620,46,cream,HEAVY);
 else if(T<11)mid("Where’s the file when both are off?",620,49,cream,BOOK);
 else if(T<14)mid("Google keeps a copy on a server.",620,47,mint);
 else if(T<18.88)mid("The cloud",620,60,butter,SERIF);
 else {double f=e(20,.4);
 // Draw the two capabilities as a pair.
 txt("Store files",640-220*f,610,47,mint,HEAVY);
 push();alpha(f);txt("Run programs",912,610,47,butter,HEAVY);end();}
}
void march(){
 stageBG(lake);push(307,372,1.12,-2);label(0,0,427,448,14,cream);bill(0,0,1,true);end();
 thoughtLines({"“Why did my expenses","jump in March?”"},886,239,49,652,cream,BOOK);
 if(T<26.15)return;
 if(T<35.38){
  if(T<31){for(int i=0;i<3;i++)dot(847+i*38,426+7*sin(6*T-i),10,mint);return;}
  push(889,445);label(0,0,149,120,11,muted);for(int i=-1;i<=1;i++){rr(0,i*35,128,28,5,ink);dot(44,i*35,6,mint);}
  push(-152+135*e(31.36,2.22),-37*beat(31.36,2.22),.21*(1-e(33.05,.54)));bill(0,0,1,false);end();end();
  txt("Saving a copy",890,589,39,mint,HEAVY);return;
 }
 if(T>=35.4&&T<41.85){show(35.4);txt("$94 − $56 = $38 more",885,392,43,butter,MONO,625);end();}
 if(T>=37.95){show(37.95);thoughtLines({"The $38 train ticket explains","the increase in March."},884,516-111*e(41.85,.42),38,618,white);end();}
 if(T>=41.88){show(41.88);thoughtLines({"Answering takes more","computing power."},884,570,40,565,butter);end();}
}
void tokens(){
 stageBG(violet);
 mid(T<51.95?"Tokens":T<74?"A vector for one token":"Context changes the numbers",151,51,cream);
 if(T<48.55){rr(640,382,1109,177,21,white);mid("Why did my expenses jump in March?",382,50,ink,BOOK);return;}
 double f=e(48.56,.62);
 for(int k=0;k<4;k++){double x=220+k*278;rr(x,310,240+15*f,104,16,k==3?butter:k==0?mint:paper);
 txt(Lines{"expenses","jump","in","March"}[k],x,310,40,ink,HEAVY);}
 if(T<51.95){mid("The model breaks the question into pieces.",485,44,cream,BOOK);return;}
 if(T>=74){double p=e(74,2.4);path(220,254);Q(623,145,1054,254);stroke(mint,6);dot(1054,254,10,mint);alpha(.7+.3*p);}
 for(int j=0;j<5;j++){double x=216+211*j;rr(x,458,188,89,14,T>75+j*.7?mint:lav);
 txt((T>75+j*.7?Lines{"0.32","−0.16","0.44","0.71","−0.28"}:Lines{"0.12","−0.34","0.28","0.64","−0.19"})[j],x,458,43,ink,MONO);}
 mid(T<74?"A few of the numbers representing “March”":"“Expenses” helps connect “March” to the month.",582,38,cream,BOOK);
}
void counts(){
 stageBG(0x24204d);
 int k=T<89.35?0:T<95.44?1:2;
 double p=e(k==0?86.38:k==1?89.7:95.62,k==0?1.44:k==1?3.07:3.84);
 mid(Lines{"One token","A short answer","A longer conversation"}[k],145,54,cream,HEAVY);
 // Each cell stands for one written token. The first cell becomes a row then a page.
 int m=k==0?1:k==1?100:1000,lo=k==0?1:k==1?1:100;
 int count=lo+int(round((m-lo)*p));
 push(300,360,1,-4);label(0,0,427,299,16,cream,6,8);
 if(!k) {rr(0,0,265,106,14,butter,ink);txt("March",0,0,58,ink,HEAVY);}
 else {
 int col=k==1?10:40,rows=m/col;
 for(int i=0;i<count;i++){
 double dx=366./col,dy=230./rows;
 rect(-183+(i%col)*dx,-115+int(i/col)*dy,dx*(k==1?.87:.8),dy*.69,i==0?gold:i>=count-col?teal:navy);
 }}
 end();
 double x=873;
 string n=count==1000?"1,000":to_string(count);
 txt(n+(count==1?" token":" tokens"),x,263,47,mint,HEAVY);
 if(k&&count==m)txt(k==1?"≈ 75 English words":"≈ 750 English words",x,322,33,white,BOLD);
 int units=k?count:round(p*100);
 string total=k==0?to_string(units)+" billion":count<10?to_string(count*100)+" billion":to_string(count/10)+(count%10?"."+to_string(count%10):"")+" trillion";
 if(units>0)txt(total,x,404,78,butter,HEAVY,655);else for(int j=-1;j<=1;j++)dot(x+42*j,404+7*sin(T*5+j),12,butter);
 txt("calculations",x,492,46,cream,BOOK);
 mid("In this example, about 100 billion per token.",613,39,mint,BOLD,1142);
}
void chip(double x,double y,double s,double t){
 push(x,y,s);for(int j=-6;j<=6;j++)for(int a:{-1,1}){line(j*16,105*a,j*16,135*a,butter,7);line(105*a,j*16,135*a,j*16,butter,7);}
 label(0,0,225,225,14,teal,7,7);rr(0,0,182,182,9,deep,ink,4);
 for(int j=0;j<64;j++){double a=sin(t*5+j*.81)+cos(t*7-j*.62);rr(-73+j%8*21,-73+j/8*21,16,16,3,a>.25?butter:a>-.34?mint:0x345476);}
 end();
}
void compute(){
 stageBG(violet);
 if(T<114.46){
  title("Compute",335,309,91,cream,HEAVY,554);
  thoughtLines({"The ability to run","all that math."},340,455,48,561,mint,BOOK);
  for(int j=-1;j<=1;j++)rack(925+159*j,383,1.06);
  return;
 }
 double p=e(118.6,4.8);
 title(T<118.65?"One question":"Millions of questions",640,151,57,cream,HEAVY,1100);
 double r=176;dot(640,418,r,0x4375ab,ink,7);
 for(int j=1;j<=2;j++){pen(ink,3);CGContextStrokeEllipseInRect(g,CGRectMake(640-j*61,418-r,j*122,2*r));}
 for(int j=-2;j<=2;j++){double y=j*54,d=sqrt(r*r-y*y);line(640-d,418+y,640+d,418+y,ink,3);}
 for(int j=0;j<int(p*88);j++){double a=2*pi*jitter(j+5),d=sqrt(jitter(j+23))*r*.92;dot(640+cos(a)*d,418+sin(a)*d,7,butter,ink,1);}
 if(p<.28){push(640,374,1-.84*e(118.5,1.6));label(0,0,841,115,23,butter);txt("Why did my expenses jump in March?",0,0,40,ink,BOOK,800);end();}
}
void hallView(){
 static auto hall=[](){auto p=CGDataProviderCreateWithFilename("hall.jpg");
 auto a=CGImageCreateWithJPEGDataProvider(p,nullptr,false,kCGRenderingIntentDefault);CGDataProviderRelease(p);return a;}();
 double k=mix(2.65,1.,e(145.64,3.95)),W=1280*k,H=W/1.5;
 push(640-(W-1280)*.11,720-H/2+44*k);CGContextScaleCTM(g,1,-1);
 CGContextSetInterpolationQuality(g,kCGInterpolationHigh);CGContextDrawImage(g,CGRectMake(-W/2,-H/2,W,H),hall);end();
}
void facility(){
 stageBG(deep);
 if(T<127.18){thoughtLines({"Where does all","that math happen?"},640,380,77,1080,cream,BOOK);return;}
 if(T<135.70){
   double in=e(130.16,1.44),out=e(133.13,1.67);
   double s=mix(.92,1.65,in)-1.31*out;
   push(336,389,1-in+out);
   label(0,0,531,231,22,muted,6,9);
   rr(0,0,496,192,14,deep,ink,4);
   for(int i=0;i<4;i++){rotor(-166+107*i,-28,.67);rr(-166+107*i,53,80,16,6,i==1?butter:jade);}
   for(int j=0;j<4;j++)dot(205,-42+29*j,6,j%2?butter:mint);
   end();
   if(in>0)chip(336,389,s*in,T);
   if(T<130.5){title("A data center",904,293,70,cream,HEAVY,575);
    thoughtLines({"A building filled","with servers."},900,452,47,566,mint,BOOK);}
   else {title("GPU",908,289,88,butter);thoughtLines({"A chip that runs many","calculations at once."},906,457,45,569,cream,BOOK);}
   return;
 }
 if(T>=144){
   T-=8.30;
   stageBG(0x075248);mid("How big is a data center?",149,56,cream,BOOK);
   for(int j=0;j<3;j++){double st=135.45+j*.54;if(T<st)continue;show(st);push(276+j*364,385);
    rr(0,0,347,197,7,0x23855b,white,4);for(int x=-5;x<=5;x++)line(x*28,-96,x*28,96,white,2.5);
    for(int d:{-1,1})for(int z=-9;z<=9;z++)line(14*z,d*36,14*z,d*44,cream,2);
    for(int d:{-1,1})rect(d*152-10,-92,20,184,0x13664d);end();end();}
   if(T>137.92){double d=e(137.92,.86);push(640,385);alpha(.83*d);
    rr(0,0,1036,223,8,navy,butter,6);
    for(int j=0;j<14;j++){double x=-451+69*j;for(int i:{-1,1})rotor(x,49*i,.44,33);}end();}
   mid(T<139.47?"Some cover several football fields.":"Some use as much power as a small city.",596,44,butter);
   return;
 }
 T+=6.30;
 if(T<145.65){
   double p=e(142.37,2.23);
   for(int d:{-1,1})rack(333+177*d,388,1.00);
   push(333,388,1.84-.6*p);rack(0,0,1);
   for(int j=-6;j<=6;j++){double y=6+18*j;if(T<142.25+.2*(j+6))continue;rr(0,y,117,14,3,mint,ink,1);for(int i=0;i<6;i++)dot(-44+12*i,y,2.3,ink);dot(44,y,3,teal);}
   end();title("Server rack",879,303,72,butter);thoughtLines({"One server stacked","on top of another."},887,464,48,616,cream,BOOK);return;
 }
 hallView();
}
void home(double x,double y,double s,bool night=false){
 push(x,y,s);rect(-97,-99,194,104,night?0x675677:cream);rr(0,6,223,11,4,ink);
 rect(56,-168,25,82,brick);path(-121,-97);L(-8,-193);L(120,-97);paint(night?0x342747:brick,ink,6);
 rr(0,-28,42,65,3,night?deep:teal,ink,4);dot(11,-26,3,butter);
 for(int d:{-1,1}){rr(d*61,-54,43,47,3,night?butter:sky,ink,5);line(d*61,-73,d*61,-32,ink,4);line(d*61-20,-54,d*61+20,-54,ink,3);}
 end();
}
void depot(double x,double y,double s,bool night=false){
 push(x,y,s);
 rect(-180,-175,360,174,night?0x506487:0xbad3da);
 for(int i=-3;i<=3;i++){rect(i*49-20,-155,40,142,night?0x364567:0x7198af);
  for(int k=0;k<4;k++)rect(i*49-17,-137+k*35,34,7,deep);}
 for(int j=-1;j<=1;j++){rr(j*106,-193,102,101,7,muted,ink,5);rotor(j*106,-193,.68);}
 rr(0,-149,388,21,3,cream,ink,4);rr(0,-5,382,17,4,navy);
 rr(0,-50,62,88,3,ink);for(int i:{-1,1})rect(i*14-11,-84,22,30,mint);end();
}
void tower(double x,double y,double s){
 push(x,y,s);for(int a:{-1,1}){line(0,-230,49*a,0,cream,7);line(0,-230,0,-277,cream,7);}
 for(int i=0;i<3;i++){double r=49-13*i,t=-59*i;line(-r,t,r-12,t-59,cream,4);line(r,t,12-r,t-59,cream,4);}
 for(int j=0;j<2;j++)line(-68,-233+50*j,68,-233+50*j,cream,8);
 end();
}
void current(double x,double y,double ex,double ey){
 for(int i=0;i<2;i++){double a=y+i*37,b=ey+i*37;path(x,a);Q((x+ex)/2,(a+b)/2+77,ex,b);stroke(ink,7);
 for(int k=0;k<4;k++){double p=fmod(4+T*.5+k*.25,1.);dot(mix(x,ex,p),mix(a,b,p)+154*p*(1-p),6,butter);}}
}
void electric(){
 stageBG(lake);numberedHeading(1,"Electricity",142);
 if(T<160.05){
  txt("By 2030, data centers could use about",640,237,39,cream,BOLD);
  txt("12% of U.S. electricity",640,322,65,butter,HEAVY);
  line(0,599,1280,599,deep,8);tower(647,599,.76);current(307,481,593,422);current(702,422,952,469);
  home(1072,595,.81);home(907,595,.62);depot(230,596,.8);
  return;}
 double p=e(160.7,2.56);
 push(317,416,1,-5);dot(8,8,172,ink);dot(0,0,172,muted,ink,7);dot(0,0,146,white,ink,5);
 for(int i=-6;i<=6;i++){push(0,0,1,16*i);line(0,-126,0,-99,i<4?teal:brick,8);end();}
 push(0,0,1,-63+126*p);path(-8,0);L(0,-103);L(8,0);paint(coral,ink,2);end();dot(0,0,16,ink);
 txt("Demand",0,65,37,ink,HEAVY);end();
 push(885,414,1,2);label(0,0,531,328,10,cream);txt("Electric bill",0,-105,47,ink,HEAVY);
 for(int j=0;j<6;j++){int h=44+9*j+j*j*4*p;rect(-195+j*66,104-h,47,h,j<4?teal:brick);}
 line(-211,106,211,106,ink,4);end();
 mid("In some places, household bills rise.",646,39,white);
}
void cooling(){
 stageBG(0x163757);numberedHeading(2,"Cooling water",142);
 bool refill=T>=174;
 double x=321,y=405;
 push(x,y);
 // The red pipe runs to the cooler. The blue pipe returns to the chip.
 path(-148,-62);L(-148,-156);L(149,-156);L(149,-61);stroke(ink,34);
 path(-148,-62);L(-148,-156);L(149,-156);L(149,-61);stroke(0xf78456,23);
 path(149,56);L(149,144);L(-148,144);L(-148,56);stroke(ink,34);
 path(149,56);L(149,144);L(-148,144);L(-148,56);stroke(cyan,23);
 for(int j=0;j<6;j++){double u=fmod(T*.40+j/6.,1.)*485;
  double a=min(297.,max(0.,u-94.)),b=min(94.,min(u,485-u));
  dot(-148+a,-62-b,6,white);dot(149-a,51+b,6,white);}
 chip(-148,0,.72,T);label(149,0,164,164,13,muted);rotor(149,0,1.04);
 if(T<169.25){for(int j=-1;j<=1;j++){double t=T*4+j;path(-147+30*j,-94);Q(-136+30*j+6*sin(t),-116,-148+30*j,-138);stroke(butter,7);}}
 else{for(int j=0;j<9;j++){
  double u=fmod(T*.51+j*.314,1.);push();alpha(sin(pi*u));dot(237+u*65+sin(T*3+j)*6,-35-u*157,4+6*u,sky);end();}}
 if(T>=176.95){double p=e(176.95,.7);line(-70,207,-70,144,cyan,22);for(int j=0;j<3;j++)dot(-70,207-63*p*fmod(T*1.2+j/3.,1.),5,white);}
 end();
 if(T<169.22)thoughtLines({"Chips get hot.","Water carries","the heat away."},939,392,48,518,cream,BOOK);
 else if(!refill){txt("A large facility can use",946,286,36,cream,BOLD,533);title("1 million",942,386,83,butter,HEAVY,526);
  thoughtLines({"gallons of water","on a hot day."},945,506,43,530,cream,BOOK);}
 else thoughtLines(T<177?Lines{"Water can flow","through the system","again and again."}:Lines{"Fresh water may","replace what","evaporates."},936,401,49,536,cream,BOOK);
}
void quiet(){
 stageBG(0x1d1a46);for(int j=0;j<52;j++)dot(jitter(j)*1280,202+jitter(j+60)*284,1+2*jitter(j+18),white);
 dot(1107,216,50,cream);dot(1127,198,47,0x1d1a46);
 numberedHeading(3,"Noise",144);
 rect(0,541,1280,182,0x161532);
 depot(246,538,1.03,true);home(994,531,1.13,true);
 for(int j=0;j<5;j++){double p=fmod(T*.43+j*.2,1.);
 push();alpha(sin(p*pi));path(420+p*457,319);Q(479+457*p,381,420+457*p,443);stroke(sky,8);end();}
 if(T>185.94){show(185.94);txt("2:17 AM",990,279,40,butter,MONO);end();}
 mid(T<186?"The fans can run all night.":"That steady hum can keep neighbors awake.",617,44,cream,BOOK);
}
void crew(double x,double y,double s,C c,bool helmet){
 push(x,y,s);for(int a:{-1,1})line(9*a,-31,12*a,0,deep,11);
 rr(0,-49,43,48,10,c,ink,4);for(int a:{-1,1})line(10*a,-68,10*a,-34,cream,5);
 dot(0,-87,16,ink);if(helmet){path(-19,-89);Q(0,-132,19,-89);paint(butter,ink,3);line(-20,-89,20,-89,butter,6);}end();
}
void jobs(){
 stageBG(lake);numberedHeading(4,"Permanent jobs",144);
 bool built=T>=197.18;
 line(0,503,1280,503,deep,9);home(1095,493,.79);home(184,493,.77);
 if(!built){
  for(int j=0;j<6;j++)line(430+86*j,489,430+86*j,306,muted,15);
  for(int j=0;j<3;j++)line(418,311+71*j,875,311+71*j,white,10);
  for(int j=0;j<2;j++){line(325+27*j,491,325+27*j,218,butter,7);}
  for(int j=0;j<8;j++){double u=233+j*32;line(325,u,352,u+31,butter,4);line(352,u,325,u+31,butter,4);}
  line(249,227,745,227,butter,17);double x=590+sin(T*.87)*74;
  line(x,228,x,271+sin(T*3)*7,ink,5);rr(x,276+sin(T*3)*7,201,15,2,peach,ink,3);
 }else depot(640,495,1.11);
 for(int j=0;j<(built?2:11);j++){double x=built?591+j*99:315+j*64+7*sin(T*2+j);crew(x,530+5*sin(j+T),.79,j%2?gold:coral,!built);}
 mid(built?"Far fewer stay to run it.":"Many people build the data center.",619,46,cream,BOOK);
}
void adapt(){
 stageBG(violet);mid("How companies are adapting",163,53,cream);
 for(int k=0;k<3;k++){
 double st=k==0?208.5:k==1?212.78:215.34;if(T<st)continue;
 show(st);push(k==0?640-201*e(212.78,.55)-202*e(215.34,.55):k==1?841-201*e(215.34,.55):1043,389);
 if(!k){tower(0,108,.82);bolt(0,31,.83);}
 if(k==1){for(int j=0;j<3;j++){
  push(0,0,1,T*58+120*j);path(-94,8);Q(-87,-102,15,-93);stroke(mint,13);
  path(28,-92);L(-1,-114);L(-6,-73);paint(mint);end();}
  path(0,-60);Q(66,42,0,48);Q(-63,42,0,-60);paint(cyan,ink,4);}
 if(k==2)chip(0,0,.88,T);
 thoughtLines(k==0?Lines{"Secure more","electricity"}:k==1?Lines{"Reuse water","for cooling"}:Lines{"Make chips","more efficient"},0,183,38,374,cream,BOLD);
 end();end();}
}
}
void scene(){
 using namespace Town;
 if(T<22.32)return devices();
 if(T<46.8)return march();
 if(T<84.65)return tokens();
 if(T<108.66)return counts();
 if(T<124.96)return compute();
 if(T<150.3)return facility();
 if(T<153.65){stageBG(lake);thoughtLines({"What does a data center mean","for the people who live nearby?"},640,380,58,1120,cream,BOOK);return;}
 if(T<164.75)return electric();
 if(T<180.37)return cooling();
 if(T<190.7)return quiet();
 if(T<200.2)return jobs();
 if(T<219.4)return adapt();
 closeLesson({"Behind the answer on your screen","is a data center."},{"For someone else, that’s part","of their neighborhood."},222.9);
}
