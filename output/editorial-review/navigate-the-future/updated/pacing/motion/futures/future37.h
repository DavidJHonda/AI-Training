// The course clock incorporates the two approved audio cuts. Use exact playback
// frame numbers here so all later edits stay tied to the existing captions.
if(T<209.1){
 const int frame=int(round(T*30))-255;
 const double s=frame/30.;
 auto move=[&](double at,double span){return q((s-at)/span);};
 auto chip=[&](double x,double y,double size,int generation,double active){
  if(size<.01)return;
  push(x,y,size);
  C c=vector<C>{mint,lav,butter,sky,peach,mint,lav}[generation%7];
  for(int k=0;k<4;k++){
   push(0,0,1,90*k);
   for(int r=-3;r<=3;r++)rr(r*27,-112,13,35,4,butter,ink,3);
   end();
  }
  label(0,0,221,218,18,c);rr(0,0,198,190,12,ink);
  for(int k=0;k<4;k++){
   push(0,0,1,90*k);
   for(int r=0;r<min(4,generation+1);r++){
    int a=r*13-21,xx=a+14;
    path(a,-90);L(a,-78);L(xx,-65);L(xx,-56);stroke(c,4);
    dot(xx,-56,4,c);
   }end();
  }
  txt("AI",0,1,76,c,HEAVY);
  if(active>0){
   push();alpha(active);
   for(int k:{-1,1})for(int j:{-1,1}){
    line(102*k,110*j,126*k,139*j,cream,6);
    line(132*k,87*j,161*k,101*j,butter,6);
   }end();
  }end();
 };
 // Two open arcs make a single direction of travel.
 auto loop=[&](double x,double y,double z,double spin){
  push(x,y,z,spin);
  for(int k=0;k<2;k++){
   push(0,0,1,k*180);
   path(-182,0);B(-182,-131,-45,-222,80,-164);Q(122,-145,148,-106);stroke(cream,10);
   path(112,-110);L(154,-96);L(156,-141);stroke(cream,10);
   end();
  }end();
 };
 if(frame<4646){
  bg(0x36296f,2);
  double r=move(149.8,.68);
  chip(905,388,.97,0,0);loop(905,388,.89*r,12+86*move(149.8,4.92));
  title("What if the model",366,302,60,cream,HEAVY,595);
  title("could run the",366,389,60,cream,HEAVY,595);
  title("loop itself?",366,478,67,butter,SERIF,586);return;
 }
 if(frame<5037){
  bg(0x36296f,2);
  numberedHeading(1,"Recursive self-improvement (RSI)",151);
  // Each completed model becomes the builder. Shorten successive build times.
  double hits[]={157.65,161.1,163.39,164.96,166.08,166.95};
  double launch=.0;
  for(int i=0;i<5;i++)launch+=move(hits[i],hits[i+1]-hits[i]-.10);
  double offset=move(156.1,1.42),origin=640-396*offset-396*max(0.,launch-2.);
  for(int i=0;i<=5;i++){
   double creation=i?move(hits[i-1]+.38*(hits[i]-hits[i-1]),.57*(hits[i]-hits[i-1])):1;
   if(creation<=0)continue;
   double x=origin+396*i;
   double flare=i?sin(pi*sat((s-hits[i]+.15)/.58)):0;
   if(x> -180)chip(x,376,(1.10-.24*offset+.05*flare)*creation,i,flare);
   if(i==5)break;
   double u=move(hits[i],.48*(hits[i+1]-hits[i]));
   if(u>0&&x>-130){
    push();alpha(q((x+130)/188));
    double a=x+136;arrow(a,376,119*u,0,white,7);
    double d=(s-hits[i])/(hits[i+1]-hits[i]);
    if(d<.87){double k=sat(d/.87);push(a+122*k,361-56*sin(pi*k),.9,-8+16*k);
     label(0,0,89,58,8,butter);txt("</>",0,0,34,ink,MONO);end();}
    end();
   }
  }
  string text=s<161.2?"An AI model could build a better version of itself.":s<163.77?"The new version repeats the process.":"The loop runs with little or no human direction.";
  txt(text,640,601,44,cream,BOOK,1140);
  return;
 }
 // Reuse the same four objects for the comparison and the illustrated recap.
 auto task=[&](int k,double x,double y,double z,double a){
  push(x,y,z);
  if(k==0){
   push(-7,0,1,-7);label(0,1,145,169,8,cream);rr(-12,-51,71,13,4,teal);
   for(int j=0;j<5;j++){
    double u=q((a*5-j)/.84);
    if(u>0)line(-48,-23+19*j,-48+(j%2?92:79)*u,-23+19*j,ink,6);
   }end();
   // Anchor the tip to the current stroke, clearing the heading at the top of the page.
   int row=min(4,int(a*5));double u=q((a*5-row)/.84);
   double lift=row==4?0:q((a*5-row-.84)/.16);
   push(0,0,1,-7);push(-48+(row%2?92:79)*u*(1-lift),-23+19*(row+lift),.80,67);push(0,-23);
   path(-13,-127);L(-13,0);L(0,28);L(13,0);L(13,-127);paint(butter,ink,4);
   rr(0,-121,27,21,5,coral,ink,4);line(-12,-100,12,-100,ink,5);
   line(-4,-89,-4,-11,white,4);path(-11,0);L(11,0);L(0,25);paint(cream,ink,3);
   dot(0,23,4,ink);end();end();end();
  }else if(k==1){
   push(0,2,1,4);label(0,0,182,148,10,lav);
   for(int j=0;j<5;j++){rr(-60+j*30,-73,10,24,5,cream,ink,4);}
   txt("3x + 6 = 15",0,-23,32,ink,MONO,158);
   line(-73,2,73,2,grape,3);
   if(a>.38){push();alpha(q((a-.38)*3));txt("x = 3",0,35,40,ink,MONO);end();}
   end();
  }else if(k==2){
   push(0,0,1,-2);label(0,-9,191,139,12,sky);rr(0,-10,169,115,6,ink);
   txt("</>",0,-18,58,cream,MONO);
   line(-57,32,57,32,0x564574,9);if(a>0)line(-57,32,-57+114*a,32,mint,9);
   rr(0,66,232,22,10,cream,ink,5);
   if(a>.63){push(77,43,q((a-.63)/.35));dot(0,0,34,mint,ink,5);
    path(-15,0);L(-5,13);L(17,-12);stroke(ink,7);end();}end();
  }else{
   path(-116,52);L(0,11);L(116,52);L(0,96);paint(mint,ink,4);
   auto tower=[&](double cx,double cy,int floors,double amt,C face){
    push(cx,cy);double h=16+floors*22*amt;
    path(-47,-21);L(0,-4);L(0,-h);L(-47,-h-17);paint(face,ink,4);
    path(0,-4);L(44,-22);L(44,-h-18);L(0,-h);paint(0x7662ad,ink,4);
    path(-47,-h-17);L(-3,-h-35);L(44,-h-18);L(0,-h);paint(cream,ink,4);
    for(int j=0;j<floors;j++)if(amt*floors>=j+.75){
     double by=-20-j*22;
     line(-36,by-12,-12,by-4,ink,7);line(10,by-4,32,by-12,sky,6);
    }end();
   };
   tower(20,52,5,a,butter);tower(-29,68,2,q((a-.35)/.65),peach);
  }
  end();
 };
 if(frame<5761){
  bool beyond=frame>=5481;
  bg(0x124945,2,mint);
  numberedHeading(beyond?3:2,beyond?"Artificial superintelligence (ASI)":"Artificial general intelligence (AGI)",144);
  // A common line anchors all four tasks. Only the benchmark and AI positions change.
  const double floor=518;
  for(int k=0;k<4;k++){
   double x=169+k*314;
   double a=move(168.04+.65*k,1.75);
   task(k,x,278,.84,a);
   txt(Lines{"Write an essay","Solve an equation","Write code","Design a building"}[k],x,391,34,cream,HEAVY,276);
  }
  for(int k=0;k<2;k++){
   double x=54+k*711;
   for(int r=0;r<15;r++)line(x+31*r,floor,x+31*r+16,floor,butter,4);
  }
  txt(beyond?"Best humans":"Human level",640,floor,34,butter,HEAVY,235);
  for(int k=0;k<4;k++){
   double x=169+k*314,u=move(171.44+.84*k,1.30);
   double extra=move(185.0+.68*k,1.01);
   double y=floor+49*(1-u)-56*extra;
   if(extra>.03)line(x,floor,x,y,mint,7);
   push(x,y,1+.12*sin(pi*(extra>0?extra:u)));
   dot(2,4,34,ink);dot(0,0,34,mint,ink,4);txt("AI",0,0,34,ink,HEAVY);end();
  }
  txt(beyond?"AI could surpass the best humans in most fields.":s<176.96?"AI could match human ability across many kinds of work.":"There’s no agreed definition or test for AGI.",640,648,42,cream,BOOK,1156);
  return;
 }
 bg(0x36296f,2);
 for(int j=0;j<3;j++){
  double x=237+403*j;
  push(x,0);
  numberedHeading(j+1,Lines{"RSI","AGI","ASI"}[j],149,0,350);
  if(!j){
   chip(0,322,.56,2,0);loop(0,322,.56,25+115*move(192.1,6.9));
  }else{
   for(int k=0;k<3;k++){
    task(k==2?3:k,(k-1)*111,278,.43,1.);
   }
   for(int r=0;r<11;r++)line(-155+29*r,396,-141+29*r,396,butter,3);
   for(int k=0;k<3;k++){
    double dx=(k-1)*111;
    double y=396-(j==2?39*move(192.27+k*.35,.7):0.);
    if(j==2)line(dx,396,dx,y,mint,4);
    dot(dx,y,23,mint,ink,3);txt("AI",dx,y,23,ink,HEAVY);
   }
  }
  thoughtLines(j==0?Lines{"AI repeatedly","improves itself."}:j==1?Lines{"AI matches","human ability."}:Lines{"AI surpasses","the best humans."},0,509,39,369,white,BOLD);
  end();
 }
 if(s>=196.15){show(196.15);title("None is guaranteed.",640,638,53,butter,SERIF);end();}
 return;
}
