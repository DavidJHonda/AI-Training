// After the cut, screen time runs 0.3 seconds ahead of the original scene clock.
if(T>=109.3 && T<158.2){
 const double s=T+.30;
 auto easeAt=[&](double a,double d){return q((s-a)/d);};
 auto checkMark=[](double x,double y,double scale){
  push(x,y,scale);dot(0,0,39,mint,ink,5);
  path(-19,-1);L(-6,14);L(20,-16);stroke(ink,9);end();
 };
 int j=s<121.32?0:s<137.68?1:2;
 bg(j==0?0x075049:j==1?deep:0x36296f,2);
 numberedHeading(j+1,Lines{"Better training","More compute","AI helps build AI"}[j],155);
 if(j==0){
  static auto photo=[](){auto provider=CGDataProviderCreateWithFilename("dogs.png");
   auto image=CGImageCreateWithPNGDataProvider(provider,nullptr,false,kCGRenderingIntentDefault);
   CGDataProviderRelease(provider);return image;}();
  // Mix up the training examples, sort them, then correct the label.
  double spread=easeAt(111.1,2.36),fix=easeAt(117.05,.43);
  for(int i:{0,2,1}){
   double p=easeAt(109.62+.48*(i==0?1:i==2?2:0),.64);
   double x=640+(i-1)*(87+293*spread);
   double y=394+30*(1-spread)*abs(i-1)+420*(1-p);
   push();clip(0,205,1280,370);push(x,y,.94+.06*spread,(i-1)*(14-12*spread));
   label(0,0,316,319,12,cream,5,8);
   if(i==1){
    push();clip(-141,-141,282,202);CGContextScaleCTM(g,1,-1);
    CGContextDrawImage(g,CGRectMake(-564-247,-279,1128,434),photo);end();
   }else if(i==0){
    rect(-141,-141,282,202,lav);push(0,-40,1,-22-110*(1-spread));
    dot(0,0,83,peach,ink,6);line(-82,0,82,0,ink,5);line(0,-81,0,81,ink,5);
    for(int k:{-1,1}){path(55*k,-60);Q(-4*k,0,55*k,60);stroke(ink,5);}end();
   }else{
    rect(-141,-141,282,202,sky);
    push(0,-40,1,-23);
    for(int k=0;k<3;k++)line(-119,18*k-39,-81,18*k-39,cream,4);
    path(113,0);Q(105,-15,61,-15);L(21,-15);L(-23,-87);L(-45,-87);
    L(-23,-15);L(-71,-15);L(-95,-41);L(-111,-41);L(-102,0);L(-111,41);
    L(-95,41);L(-71,15);L(-23,15);L(-45,87);L(-23,87);L(21,15);L(61,15);Q(105,15,113,0);paint(white,ink,5);
    for(int l=0;l<6;l++)dot(57-l*18,0,4,ink);end();
   }
   bool wrong=i==1&&s<117.19;
   if(wrong&&s>115.1)rr(0,108,143,67,12,peach);
   txt(i==0?"Basketball":i==2?"Plane":wrong?"Cat":"Dog",0,109,42,ink,HEAVY,274);
   if(wrong&&s>116.1)line(-53,122,-53+106*easeAt(116.1,.42),122-27*easeAt(116.1,.42),warn,8);
   double pass=i==1?fix:easeAt(i?114.5:113.85,.35);
   if(pass>0)checkMark(132,-131,pass);
   end();end();
  }
  txt(s<114.98?"More examples":s<117.44?"Does every label fit?":"Better labels can improve accuracy.",640,626,45,cream,BOLD,1130);
  return;
 }
 if(j==1){
  // Nested views. The central processor stays in place as the camera retreats.
  double board=easeAt(125.15,3.18),aisle=easeAt(129.64,3.8),inset=easeAt(125.25,1.46);
  auto chip=[&](double x,double y,double z){
   push(x,y,z);
   for(int r=0;r<4;r++){
    push(0,0,1,90*r);
    for(int k=-4;k<=4;k++){
     rr(k*23,-118,11,33,3,butter,ink,2);
     if(z>.3 && x==0 && board<.5){push();alpha(1-q(board/.5));double d=31+k%3*8;
      path(k*23,-134);L(k*23,-134-d);L(k*37,-184-d);L(k*37,-240-d);stroke(0x4bb8a2,4);
      double t=fmod(s*1.15+.13*(k+4)+r*.23,1.);dot(k*23,-135-d*t,4,mint);end();}
    }end();
   }
   rr(0,0,225,225,16,ink,lav,6);rr(0,0,180,180,12,0x28526b,mint,4);
   for(int a=-2;a<=2;a++)for(int b=-2;b<=2;b++)
    rr(a*32,b*32,25,25,3,sin(s*4+.7*a+1.2*b)>.35?mint:0x398883);
   dot(-99,-98,5,butter);end();
  };
  auto cabinet=[&](double x,double y,double z,int id){
   push(x,y,z);
   rr(5,6,163,303,7,ink);rr(0,0,163,303,7,0x424c76,lav,3);
   for(int r=-4;r<=4;r++){
    rr(0,r*31,145,26,3,ink);
    for(int c=-4;c<3;c++)line(c*11-7,r*31-5,c*11-7,r*31+5,0x546289,4);
    for(int n=0;n<3;n++)dot(39+n*11,r*31,3.7,sin(s*4.2+id+r+n)>.1?mint:gold);
   }end();
  };
  push();clip(0,218,1280,360);
  // Pull back from one rack to two banks in perspective.
  if(aisle>.01){
   push();alpha(aisle);
   rect(0,219,1280,359,0x191d3c);
   path(0,580);L(508,422);L(772,422);L(1280,580);paint(0x354965);
   for(int k=0;k<6;k++){double y=423+153*pow(k/5.,2);line(0,y,1280,y,0x516084,3);}
   for(int k=-2;k<=2;k++)line(640+37*k,424,640+k*275,580,0x516084,3);
   for(int k=1;k<5;k++)rr(640,335-5*k*k,75+39*k,5+k,3,cream);
   for(int i=0;i<5;i++){
    double a=pow(1.365,i),z=.32*a,run=easeAt(130.45+i*.93,.60);
    for(int r:{-1,1}){
     double xx=640+r*(141*a+26);
     if(i<3||run>0)cabinet(xx,394,z*(i<3?1:run),i+r*5);
    }
   }end();
  }
  push(640,393,1-.76*aisle);
  if(board>.12){
   push();alpha(q((board-.12)/.42));cabinet(0,0,1.08,1);end();
  }
  if(aisle<.63){
   push(0,0,pow(.113,board));alpha(1-q(aisle/.63));
   rr(0,0,1600,357,18,0x143f4a,ink,7);
   for(int i=-2;i<=2;i++){if(i!=0&&inset<.01)continue;push();if(i)alpha(inset);chip((935-618*inset)*i,0,1.12-.24*inset);end();}
   end();
  }
  end();end();
  txt(s<125.16?"Specialized chips run the calculations.":s<129.93?"Many chips work together.":s<133.85?"A data center can house thousands of chips.":"AI companies are expanding their data centers.",640,632,41,cream,BOLD,1164);
  return;
 }
 // Show the code passing between the developer, AI assistant and human reviewer.
 auto code=[&](double x,double y,double z,double start){
  push(x,y,z);for(int k=0;k<4;k++){
   double a=easeAt(start+.22*k,.21);
   if(a==0)continue;
   double px=k==1||k==2?-64:-90;
   rr(px+19*a,-47+32*k,38*a,13,5,butter);
   double len=k==0?115:k==1?64:k==2?97:88;
   rr(px+(48+len/2)*a,-47+32*k,len*a,13,5,k==1?lav:mint);
  }end();
 };
 auto transfer=[&](double x,double start){
  double p=easeAt(start,1.02);if(!p)return;
  arrow(x,376,(start<141?94:114)*p,0,cream,6);
  if(p<.98){push(x+p*114,375-34*sin(p*pi),.83,-13);label(0,0,91,69,8,butter);txt("</>",0,0,34,ink,MONO);end();}
 };
 double split=easeAt(139.72,.92),last=easeAt(144.33,.95);
 double x=640-228*split-177*last,cx=925-285*last;
 push(x,375,1.03-.10*split);
 label(0,-3,305,201,16,cream);
 rr(0,-4,276,168,7,ink);
 rr(0,107,353,26,10,cream,ink,5);
 txt(">_",-69,-3,70,mint,MONO);
 if(s<139.9&&fmod(s,1)<.54)line(21,15,76,15,cream,8);
 txt("Developer",0,188,43,cream,HEAVY);end();
 if(split>0){
  push(cx,376,split);
  for(int k=0;k<4;k++){push(0,0,1,90*k);for(int r=-3;r<=3;r++)rr(r*27,-112,13,35,4,butter,ink,3);end();}
  label(0,0,221,218,18,mint);rr(0,0,198,190,12,ink);
  if(s<141.83)txt("AI",0,0,81,mint,HEAVY);else code(0,0,.92,141.77);
  txt("AI coding help",0,175,40,cream,HEAVY,337);end();
  transfer(x+171-9*last,140.83);
 }
 if(last>0){
  push(1041+170*(1-last),376,last);
  label(0,0,241,205,12,cream);
  rr(0,0,215,177,6,ink);code(0,0,.97,145.05);
  double a=easeAt(145.67,1.38);
  push(-61+114*a,-61+80*a,1,-9);
  line(40,40,98,98,ink,29);line(40,40,98,98,butter,17);
  dot(0,0,58,0x102d4e,ink,9);dot(0,0,53,0x193453,butter,7);
  if(s>147.12)checkMark(0,0,easeAt(147.12,.30));
  else{txt("</>",0,0,39,mint,MONO);}
  end();txt("Human review",0,175,40,cream,HEAVY);end();
  transfer(781,144.49);
 }
 txt(s<146.3?"Developers use AI to write code for the next model.":"People still direct the work.",640,648,40,cream,BOOK,1160);
 return;
}
