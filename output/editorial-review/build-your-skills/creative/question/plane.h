// Optional alternate for the existing "find another way" animation.
// Fold the two front corners in, then fold the wings to lift off.
void letter(double x,double y,double angle,double f,double g1,double zoom){
 push(x,y,zoom,angle);
 double w=91, h=69;
 // Keep the nose on the centerline. Each triangle folds about a diagonal crease.
 if(g1<=0){path(-w,-h);L(5,-h);L(w,0);L(5,h);L(-w,h);paint(white,ink,5);
 for(int i:{-1,1}){
  path(5,i*h);L(w,0);L(mix(w,6,f),i*h*(1-f));paint(f>.5?0xf0c351:white,ink,4);}
 if(f==0)rr(0,0,w*2,h*2,3,white,ink,5);
 }
 if(g1<1){
  push();alpha((1-g1)*(1-f*.8));line(-64,-36,-4,-36,berry,9);
  for(int j=0;j<4;j++)line(-66,-9+j*15,j==3?-12:21,-9+j*15,0x918db5,4);end();}
 if(g1>0){

  double t=1-g1;

  path(-w,-h);L(5*t-w*g1,-h*t-g1*h);L(w,0);L(-w,-8*g1);paint(0xffe185,ink,5);
  path(-w,-8*g1);L(w,0);L(-45,69*g1);L(-w,69*t);paint(0xcd741c,ink,4);
  path(-w,69*t+39*g1);L(w,0);L(5*t-45*g1,69*t+23*g1);L(-w,69*t+39*g1);paint(cream,ink,4);
  path(-45,69*g1);L(-45,23*g1);L(-91,39*g1);paint(0xe6a33d,ink,4);
 }
 end();
}
void wall(){
 desk(pine);
 double p=e(7.64,1.02),recoil=e(8.66,.53),crease=e(9.17,.47),fold=e(9.62,.49);
 double air=e(10.09,3.50),rise=e(12.26,.55);
 push(0,-74*rise);
 double impact=beat(8.57,.25);
 push(629+impact*7,400,1,impact*2,.84);
 for(int i=0;i<5;i++){
  int width=139;
  rr(4,95-50*i,width+1,48,7,ink,ink,6);
  rr(0,90-50*i,width,47,6,i%2?peach:0xfa8b58,ink,5);
  line(-55,77-50*i,55,77-50*i,0xffc989,4);
 }
 end();
 for(int i=0;i<3;i++){double off=(i-1)*25;
 if(impact>.005){push(553,400,1,off);line(-12,-5,-12-24*impact,-5-45*impact,butter,6);end();}}
 double start=322,stop=1073;
 auto px=[&](double u){return start+(stop-start)*u;};
 auto py=[&](double u){return 400-195*sin(pi*u);};
 // Dashed trajectory follows the page. The old route stops at the wall.
 push();alpha(.45);
 for(int j=0;j<13;j++){double xx=81+34*j;if(xx<135+330*p)line(xx,400,xx+14,400,cream,5);}
 end();
 for(int i=0;i<28;i++){double s=i/28.,t=min(air,(i+.55)/28.);if(t>s)line(px(s),py(s),px(t),py(t),butter,7);}
 double ax=px(air),ay=py(air),turn=atan2(-195*pi*cos(pi*air),stop-start)*180/pi;
 double xx=135+330*p-143*recoil;
 double angle=-5*beat(8.64,.5)+turn*e(9.86,.49)*(1-e(13.10,.59));
 if(T<10.09)ax=xx;
 letter(ax,ay,angle,crease,fold,.96-.07*air-.09*impact+.145*beat(9.58,.74));
 if(T>13.52){enter(1197,387,13.52);dot(0,0,31,mint,ink,4);tick(0,0,1.18,ink);end();}
 end();
 if(T<12.44)head("Find another way through",84,57);
 else{head("Creative thinking",71,60);if(T>12.68)
 txt("It’s the ability to see a problem differently,",640,483,44,white,BOLD,1160);
 if(T>15.61)txt("question the obvious approach,",640,537,44,white,BOLD);
 if(T>17.04)txt("and find an angle other people missed.",640,596,44,butter,BOLD);}
}
