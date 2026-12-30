// Logical canvas is 1280 x 664; the standard footer occupies the remaining 56 px.
CGImageRef art(string key){
 static map<string,CGImageRef> images;
 if(!images.count(key)){
  auto src=CGDataProviderCreateWithFilename((key+".png").c_str());
  if(!src)abort();
  auto img=CGImageCreateWithPNGDataProvider(src,nullptr,false,kCGRenderingIntentDefault);
  CGDataProviderRelease(src);if(!img)abort();
  images[key]=img;
 }
 return images[key];
}
void layer(string key,double x,double y,double w,double a=1){
 if(a<=0)return;
 auto img=art(key);double h=w*CGImageGetHeight(img)/CGImageGetWidth(img);
 push(x,y);alpha(a);CGContextScaleCTM(g,1,-1);
 CGContextDrawImage(g,CGRectMake(-w/2,-h/2,w,h),img);end();
}
void light(double x,double y,double r,C tint,double intensity){
 CGFloat rgb[]={CGFloat(tint>>16)/255,CGFloat((tint>>8)&255)/255,CGFloat(tint&255)/255};
 CGFloat col[]={rgb[0],rgb[1],rgb[2],intensity,rgb[0],rgb[1],rgb[2],0};
 static auto cs=CGColorSpaceCreateDeviceRGB();auto grad=CGGradientCreateWithColorComponents(cs,col,nullptr,2);
 CGContextDrawRadialGradient(g,grad,{x,y},0,{x,y},r,0);CGGradientRelease(grad);
}
void veil(C c,double a){push();alpha(a);rect(-1,-1,1282,666,c);end();}
void compass(double x,double y,double z,double angle){
 const C brass=0xc8944c, hi=0xffe5a5, black=0x211a19;
 push(x,y,z);light(9,12,298,0x000000,.98);
 for(int i=0;i<6;i++)dot(0,0,235-i*4,vector<C>{black,brass,hi,0x98602f,hi,black}[i]);
 dot(0,0,210,0x102432);dot(0,0,185,0x0d1b2a,brass,2);
 light(-75,-90,192,0x266778,.47);
 for(int j=0;j<120;j++){
  push(0,0,1,3*j);line(0,205,0,j%5?201:190,j%5?brass:hi,j%5?1.3:2.5);end();}
 for(int j=0;j<16;j++){
  push(0,0,1,j*22.5);double r=j%2?81:j%4?113:137;
  path(0,-r);L(-18,-19);L(0,0);paint(j%2?0x775430:brass);
  path(0,-r);L(18,-19);L(0,0);paint(j%2?brass:hi);
  if(j%4==0) {push(0,-161,1,-j*22.5);txt(Lines{"N","E","S","W"}[j/4],0,0,30,hi,BOOK);end();}
  end();
 }
 for(int k=0;k<2;k++){
  push(0,0,1,angle+k*180);
  path(-18,0);L(0,-173);L(18,0);paint(k?0x9fbbbc:0xbb3223,black,3);
  path(-17,0);L(0,-171);L(0,0);paint(k?0xf9f8e2:0xff7350);end();}
 dot(0,0,21,brass,black,4);dot(-3,-4,12,hi);
 light(-110,-132,145,0xfff8dd,.14);end();
}
void opening(){
 layer("desk",640,332,1320);veil(0x08152a,.61);
 double t=T;double slide=e(2.24,1.22),spin=600*(1-exp(-t*.68))+42*sin(t*5.8)*exp(-t*.34)+45*sin(t*2.9);
 compass(640+306*slide,331,1.14-.24*slide,spin);
 if(t>2.86){push();alpha(e(2.86,.6));txt("Where does all",367,276,68,cream,HEAVY,612);
 txt("this actually land?",367,376,69,0xffcf77,SERIF,636);end();}
}
void tram(double x){
 push(x,196);
 for(int j=0;j<4;j++){
  push(-117*j,0);
  rr(-3,-6,118,9,4,0x1b2932);rr(0,-18,115,30,9,0xcee7e8,0x445b69,1.4);
  rr(0,-20,109,16,6,0x0d3449);line(-53,-8,53,-8,0xce6044,3);
  for(int k=-2;k<=2;k++)rect(20*k,-28,3.4,16,0x94b7bc);
  if(!j){path(48,-33);Q(74,-33,91,-7);Q(94,-2,82,-3);L(47,-3);paint(0xddebed);
   path(51,-29);Q(67,-30,80,-14);L(51,-14);paint(0x102838);light(86,-10,20,0xffdd80,.9);}
  end();
 }end();
}
void street(){
 double t=T; double optimism=e(6.1,1.15),cold=e(16,1.32),split=e(21.22,1.24);
 double z=1.025+.15*q((t-7)/9)-.15*q((t-16)/7);
 push(640,332,z);push(-640,-332);
 if(cold<1||split>0)layer("city",640,332,1280);
 if(cold<1)tram(-100+272*(t-9.1));
 if(cold>0){
  push();clip(640*split,-35,1300,745);layer("empty",640,332,1280,cold);
  for(int i=0;i<360;i++){
   double y=fmod(jitter(i)*740+t*(530+380*jitter(i+442)),740.)-40;
   double x=fmod(1440*jitter(321+i)+15000-.18*T*(530+380*jitter(i+442)),1440.)-75;
   push();alpha(cold*(.11+.24*jitter(i+21)));line(x,y,x-3,y+16,0xbddeed,1.4);end();
  }
  for(int j=0;j<4;j++)light(871+70*j,60-17*sin(j),12,0xff3b22,cold*(.36+.35*sin(5*t+j)));
  end();
 }
 end();end();
 if(split>0)line(640*split,0,640*split,664,0xffda91,3);
 if(optimism<1){push();alpha(1-optimism);CGContextBeginTransparencyLayer(g,nullptr);opening();CGContextEndTransparencyLayer(g);end();}
 if(t>23){
  double a=e(23,1.2);layer("map",640,332,3110,a);
  push();alpha(e(23.55,.58)*(1-e(26.42,1)));txt("Nobody knows.",640,322,95,0x33251f,BOOK,1040);end();
 }
}
void rolled(double p){
 double edge=-640+p*1280;
 push();clip(-640,-360,1280*p,720);layer("map",0,0,1280);end();
 double w=29*(1-p)+11;
 push(edge,0);if(p<1){
  for(int j=0;j<24;j++){push();alpha(.035*(1-e(30.72,.38)));rect(-w-2*j,-360,2*w+j*6,725,0x150c03);end();}
  for(int j=-35;j<35;j++){
   double f=(j+35)/70.;double b=.56+.37*sin(pi*f)+.07*cos(pi*(f-.28)*2);
   rect(w*j/35.,-360,2*w/70.+.9,720,(int(253*b)<<16)+(int(211*b)<<8)+int(148*b));
  }
  line(-w,-359,-w,359,0x835124,2);
 }end();
}
// Spread printing ink over the chart along a broken, feathered edge.
void etched(string key,double x,double y,double width,double p,bool multiply){
 if(p<=0)return;
 push();if(multiply)CGContextSetBlendMode(g,kCGBlendModeMultiply);
 if(p<1){
  double r=x+width*(p*1.17-.59);
  path(-1000,-700);for(int j=-700;j<780;j+=3)L(r+18*sin(j*.043)+21*cos(j*.017)+13*jitter(j+800),j);
  L(-1000,800);CGContextClosePath(g);CGContextClip(g);
 }
 layer(key,x,y,width);end();
}
void chart(){
 double t=T;
 layer("desk",640,332,1310);
 light(50,45,470,0xff9b36,.2+.035*cos(t*9));
 double move=e(31,4.9),back=e(42.1,4.15);
 double mag=.79+.58*move-.52*back+.44*e(46.2,2.6);
 push(640-107*move+74*back,332+21*move-21*back,mag,-3+4*move-3*back);
 if(t<31.1)rolled(e(27.9,3.2));else layer("map",0,0,1280);
 if(t>36.42)etched("beast",100,1,510,e(36.42,5.1),true);
 end();
 if(t<28)layer("map",640,332,3110,1-e(27.1,.9));
}
void weather(){
 double t=T;
 double f=e(48.03,.86);
 if(f<1)chart();
 double p=e(48,5.65);
 layer("storm",640+125*(1-p),333+65*(1-p),1310+305*(1-p),f);
 if(t<54.5)light(920,183,510,0xffe2bc,.55*beat(50.7,.48)+.21*beat(51.17,.29));
 double c=e(52.8,1.55);
 if(c>0){
  double d=e(53.1,8.1);
  layer("calm",640+119*d,331-12*d,1290+335*d,c);
  light(724+140*d,288-23*d,280,0xffdb88,.25*c);
 }
}
double swell(double x,double t){
 return 6*sin(.021*x+2.5*t)+4*sin(.041*x+3*t)+1.5*sin(.17*x+4*t)+.7*sin(x*.32+t*3);
}
void landfall(){
 double t=T-60.65,clear=e(68.3,3.35),d=e(60.7,12.75);
 double bob=6*sin(2*t)+3*sin(2.8*t);
 push(640,332+bob,.99+.08*d,.65*sin(1.5*t));
 layer("mist",0,0,1380);layer("coast",0,0,1380,clear);
 for(int k=0;k<6;k++)light(-790+310*k+100*cos(.44*t+k),-15+74*sin(.8*t+k),393,0xe9f4f3,(1-clear)*.33);
 end();
 // The hull rides successive wave crests. Increasing distance brings the waterline
 // toward the horizon and decreases the visible pitch and size.
 double x=288+303*d,y=576-99*d+8*sin(2.1*t)+bob;
 double z=1.07-.47*d;
 push(x,y,z,3.4*sin(t*2.1+.5)+1.4*sin(3*t));
 path(-450,-600);L(450,-600);for(int j=450;j>=-450;j-=3)L(j,swell(j,t));
 CGContextClosePath(g);CGContextClip(g);
 layer("ship",0,-163,584);
 end();
 for(int k=0;k<280;k++){
  double u=fmod(jitter(k+12)+t*(.4+.13*jitter(k)),1.);
  double a=x+z*(169-380*jitter(k+739)-103*u);
  double b=y+z*(swell((a-x)/z,t)+u*15-14*sin(pi*u)*jitter(k+71));
  push();alpha(.8*sin(pi*u));line(a,b,a+z*(3+jitter(k)*17),b-1,0xf8f5dd,1.3+jitter(k+142)*2.4);end();
 }
 for(int i=0;i<72;i++){
  double u=fmod(.56*t+jitter(i+34),1),cx=814+420*jitter(i+56)-60*u;
  double cy=460+198*jitter(i)+8*sin(2.1*t+i);push();alpha(.42*sin(pi*u));
  line(cx,cy,cx+16*u,cy-2,0xffe3b4,1.6);end();
 }
 if(T<61.55)layer("calm",759,319,1625,1-e(60.65,.9));
}
void rediscover(){
 double zoom=e(78.1,5.33);
 layer("desk",640,332,1320);
 push(640-260*(1-zoom),332-27*(1-zoom),1.52-.73*zoom,2.1-5*zoom);
 layer("map",0,0,1280);
 etched("island",0,0,1280,sat(.32+.68*q((T-73.12)/7.56)),false);
 end();
 if(T<74.27){push();alpha(1-e(73.23,1.04));CGContextBeginTransparencyLayer(g,nullptr);landfall();CGContextEndTransparencyLayer(g);end();}
 if(T>82.2){
  double p=e(82.2,.77);
  veil(0x10223a,.75*p);
  push();alpha(p);txt("AI is here to stay.",640,334,94,cream,BOOK,1130);end();
 }
}
void scene(){
 CGContextSetInterpolationQuality(g,kCGInterpolationMedium);
 if(T<6.1)opening();
 else if(T<27.1)street();
 else if(T<48.03)chart();
 else if(T<60.65)weather();
 else if(T<73.23)landfall();
 else if(T<86.68)rediscover();
 else{
  push(0,-56);
  if(T<104.105){T+=27.561666667;questions();}
  else closeLesson({"Nobody has a map of what’s coming."},{"You’re ready to sail into the blank space."},106.29);
  end();
 }
}
