// Logical canvas is 1280 x 664; the standard footer occupies the remaining 56 px.
CGImageRef art(string key){
 static map<string,CGImageRef> images;
 if(!images.count(key)){
  bool jpg=key=="geoff"||key=="dario";auto src=CGDataProviderCreateWithFilename((key+(jpg?".jpg":".png")).c_str());
  if(!src)abort();
  auto img=jpg?CGImageCreateWithJPEGDataProvider(src,nullptr,false,kCGRenderingIntentDefault):CGImageCreateWithPNGDataProvider(src,nullptr,false,kCGRenderingIntentDefault);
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
#include "timeline.h"
constexpr C night=0x091529, flame=0xff7661, honey=0xffcf68, aqua36=0x75e6ce;
void photo(string name,double start,double length,double z=.12,double x=640,double y=332){
 double k=q((T-start)/length)*z;
 layer(name,640+(640-x)*k,332+(332-y)*k,1286*(1+k));
}
void shade(double height=.7,C tone=night){
 for(int i=0;i<170;i++){push();alpha(height*q(i/170.));rect(-1,157+3*i,1282,3,tone);end();}
}
void sourceLabel(string s){
 rr(28+tw(s,21,BOLD)/2+14,40,tw(s,21,BOLD)+32,42,9,night);lt(s,42,40,21,white);
}
void band(string s,double t,C c=honey){
 if(T<t)return;
 double f=ramp(t);push(0,16*(1-f));alpha(f);
 rr(640,556,tw(s,42,BOOK)+72,84,12,night);
 txt(s,640,556,42,c,BOOK,1170);end();
}
void alert(double start,double x,double y,string kind,string words,C hue,double angle=0){
 if(T<start)return;
 double p=ramp(start,.48);
 push(x-270*(1-p),y,.92+.08*p,angle);alpha(p);
 rr(4,7,585,122,24,night);rr(0,0,585,122,24,white);
 dot(-239,0,29,hue);
 if(kind=="FAMILY CHAT"){rr(-239,-3,33,21,6,white);path(-248,3);L(-248,14);L(-236,4);paint(white);}
 else{path(-246,-13);L(-246,13);L(-226,0);paint(white);}
 lt(kind,-186,-23,20,hue,HEAVY);
 lt(words,-186,18,34,navy,BOLD,449);end();
}
void noise(){
 double t=T;
 photo("desk",0,8,.15,914,290);
 veil(night,.05+.17*e(3,6)+.6*e(10,.58));
 if(t<10.65){
  push(0,-880*e(10,.65));
  alert(1.12,348,149,"YOUR FEED","AI will take our jobs",berry,-2);
  alert(2.62,385,313,"YOUR FEED","AI will create new jobs",jade,2);
  alert(4.94,332,484,"YOUR FEED","Skip college?",blue,-3);
  if(t>6.26){
   double a=ramp(6.26);push(937,340+540*(1-a),.81*a,4);
   rr(0,0,665,403,17,night);layer("city",0,-6,633);
   rr(-219,-117,175,64,2,warn);txt("NEWS",-219,-117,39,white,HEAVY);
   rect(-316,54,632,118,white);txt("AI BOOM OR BUST?",0,112,51,navy,COND);end();}
  alert(8,687,229,"FAMILY CHAT","Have you seen this?",grape,-4);
  alert(8.7,777,404,"FAMILY CHAT","Is this even true?",jade,3);
  end();
 }else if(t<15.36){
  show(10.65);txt("Who do you believe?",640,312,85,white,BOOK,1100);
  line(604,384,604+492*e(11.4,.65),384,honey,7);end();
 }else{
  bg(night);light(650,265,670,0x275985,.55);
  for(int j=0;j<2;j++){
   double x=334+612*j;show(15.38+j*1.42);push(x,290);
   for(int k=-20;k<=20;k++){
    double v=sin(k*2.51+T*3)*cos(k*.8-T*6.2);double h=6+106*abs(v)*q(1-abs(k)/22.);
    rr(k*12,0,7,h*2,3,j?peach:aqua36);}
   txt(j?"Geoffrey Hinton":"Dario Amodei",0,175,48,white,BOOK,560);end();end();
  }
 }
}
void portrait(bool h,double x,double y,double bw,double bh){
 // Fixed archival photographs, with a viewport on the original frame.
 push();clip(x-bw/2,y-bh/2,bw,bh);
 double wid=h?bw*1.65:max(bw,bh*.784);
 layer(h?"geoff":"dario",x+(h?-.004:.027)*wid,h?y+.68*wid:y+.045*wid,wid);
 end();
}
void credit(bool h,double x,double y,double maxw){
 txt(h?"Arthur Petron  ·  CC BY-SA 4.0  ·  cropped":"TechCrunch  ·  CC BY 2.0  ·  cropped",x,y,19,0xbac4d9,BOLD,maxw);
}
void expert(bool h,double start){
 bg(night);light(880,283,616,h?0x69364e:0x115451,.63);
 portrait(h,286,296,506,538);credit(h,286,607,510);
 double x=900;
 txt(h?"What could go wrong?":"What could go right?",x,152,52,h?peach:aqua36,SERIF,641);
 if(T<start+1.66)return;
 show(start+1.66);txt(h?"Geoffrey Hinton":"Dario Amodei",x,300,68,white,BOOK,635);end();
 show(start+3.8);line(615,373,615+571*ramp(start+3.8,.7),373,h?peach:aqua36,3);
 thoughtLines(h?Lines{"Nobel Prize in Physics","2024"}:Lines{"Co-founder of Anthropic","Previously at OpenAI"},x,452,37,598,cream,BOLD);end();
 if(h&&T>47.3){show(47.3);txt("Left Google to speak about AI risks",x,573,32,peach,BOLD,606);end();}
}
void medicine(){
 double t=at::medicine;
 photo("lab",t,11,.15,698,338);sourceLabel("Amodei   /   Machines of Loving Grace");
 if(T<t+2.34)return;
 veil(night,.38*e(t+2.34,.8));shade(.88*e(t+2.34,.8));show(t+2.5);
 double s=e(t+8.07,1.58),x=108,y=463;
 lt("His prediction for powerful AI",x,345,34,white,BOLD);
 double width=1050*(1-.90*s);
 for(int k=0;k<100;k++){
  double xx=x+k*width/100.;
  rect(xx,y-(k%10?19:46),width/146.,k%10?38:92,k%10?honey:white);}
 lt("50–100 years of medical progress",x,570,43,white,BOOK,823);
 if(s>0){show(t+8.07);lt("in 5–10 years",x+width+36,y,61,aqua36,HEAVY,655);end();}
 end();
}
void goals(){
 bg(0x09172c,2,0x446581);light(640,345,590,0x15325e,.6);
 sourceLabel("Hinton   /   Ai4, Las Vegas");
 double st=52.38;
 if(T<57.52){
  show(st);txt("“They have goals.”",640,309,83,white,BOOK,1110);end();
  for(int i=-21;i<=21;i++)rr(640+19*i,459,8,7+abs(sin(T*4+i*.43)*cos(T*2-i*4))*81*q((22-abs(i))/15.),4,peach);
  return;
 }
 txt("Imagine a video app",640,106,49,white,BOOK);
 rr(640,225,654,92,16,cream);txt("Keep people watching",640,225,45,night,HEAVY);
 for(int j=0;j<2;j++){
  double x=333+614*j,ts=59.35+j*1.94;
  if(T<ts)continue;
  double a=e(ts,.71);
  path(640,271);Q(640,355,x*a+640*(1-a),271+119*a);stroke(j?peach:aqua36,5);
  if(a<.5)continue;
  show(ts+.38);rr(x,436,537,96,17,j?peach:aqua36);
  txt(j?"Make it hard to stop":"Find clips you like",x,436,38,night,BOLD,503);end();
 }
 if(T>62.66){show(62.66);txt("Which goal did we actually give it?",640,567,44,cream,SERIF,1160);end();}
}
void pairView(bool question){
 bg(night);double y=221;
 for(int j=0;j<2;j++){
  double x=385+510*j;
  portrait(j,x,y,356,358);credit(j,x,418,376);
  txt(j?"Geoffrey Hinton":"Dario Amodei",x,476,41,white,BOOK,474);
 }
 if(question)txt("What do they have in common?",640,575,53,honey,SERIF,1180);
 else if(T<at::decade){
  show(at::both);txt("Both see enormous benefits.",640,550,38,aqua36,HEAVY,1010);end();
  if(T>at::both+1.95){show(at::both+1.95);txt("Both see serious risks.",640,605,38,peach,HEAVY,1010);end();}
 }else{show(at::decade);txt("Ten years from now? Neither knows.",640,574,48,honey,BOOK,1160);end();}
}
void mic(double x,double y,double z,C c,C bg){
 push(x,y,z,-13);rr(0,-32,68,102,32,c);
 for(int j=-2;j<3;j++)rr(0,-33+j*14,46,6,3,bg);
 line(0,40,0,87,c,9);line(-36,88,36,88,c,9);
 path(-50,-18);L(-50,-5);Q(-50,40,0,40);Q(50,40,50,-5);L(50,-18);stroke(c,8);end();
}
void poster(double x,double y,double z,int j){
 C palette[]={night,berry,jade,0x512580,0xfbd379,0xfe8065};
 C back=palette[j%6],fg=j%6<4?cream:navy;
 push(x,y,z,(j<2?0:(j%3-1)*3));
 rect(-147,-197,294,394,white);rect(-141,-191,282,382,back);
 if(j%2){dot(0,6,94,j%6<4?navy:cream);mic(0,8,.86,j%6<4?aqua36:navy,back);}
 else mic(0,12,1,j%6<4?peach:navy,back);
 txt("OPEN MIC",0,-141,53,fg,j%3==0?BOOK:COND,246);
 txt("FRIDAY   7 PM",0,146,29,fg,HEAVY);end();
}
void studio(){
 double t=T;
 if(t<at::act){
  photo("tool",at::poster,4,.09,805,283);veil(night,.24);push(316,332,1.24,-7);poster(0,0,1,0);end();
 }else if(t<112.43){
  photo("tool",109,4,.09);veil(night,.44);alert(109.2,372,283,"YOUR FEED","Will AI replace designers?",berry,-3);
 }else if(t<117.82){
  photo("pencil",112.4,6,.23,439,229);band("Build a skill you care about.",113.59);
 }else if(t<121.35){
  photo("tool",117.8,4,.12,832,265);
  alert(118.2,353,229,"DESIGN APP","New tools available",blue);
  alert(119.43,391,389,"DESIGN APP","Update again?",grape);
 }else if(t<125.23){
  bg(night);txt("Try a color change.",361,225,54,white,BOOK,586);
  show(122.88);txt("Keep what works.",362,435,51,aqua36,HEAVY,594);end();
  poster(941,328,1.39,1);push();clip(654,0,573*e(121.85,1.85),664);poster(941,328,1.39,0);end();
  double x=654+573*e(121.85,1.85);line(x,37,x,623,white,3);dot(x,332,14,honey);
 }else if(t<128.39){
  bg(night);for(int j=0;j<32;j++){
   double s=125.23+j*.039;
   if(T>s){show(s);poster(86+j%8*159,87+j/8*163,.39,j+(j/8)*3);end();}
  }
 }else if(t<132.62){
  photo("pencil",128.39,4.6,.15,530,300);
  push(920,199,1.1,-12);rr(0,0,264,278,8,cream);push();clip(-150,-130,300,250*e(128.52,1.87));mic(0,0,1.27,0xbd3928,cream);end();end();
  band("Sketch your own idea.",129);
 }else if(t<142.47){
  photo("together",132.62,10,.18,545,285);
  if(t<137.6)band("How did you use AI?",133.54);
  else band("“AI helped with colors. I drew the mic.”",137.68,aqua36);
 }else if(t<146.55){
  photo("desk",142.45,4,.09,933,216);alert(142.75,365,246,"YOUR FEED","Is design over?",berry,-3);
  alert(144.06,404,406,"FAMILY CHAT","Did you see this?",jade,2);
  if(t>145.48){layer("tool",640,332,1286,e(145.48,.35));}
 }else photo("done",146.55,3.8,.11,814,300);
}
void scene(){
 CGContextSetInterpolationQuality(g,kCGInterpolationMedium);
 if(T<at::right)noise();
 else if(T<at::medicine)expert(false,at::right);
 else if(T<at::wrong)medicine();
 else if(T<52.38)expert(true,at::wrong);
 else if(T<at::second)goals();
 else if(T<at::society){
  bg(night);portrait(false,286,296,506,538);credit(false,286,607,510);
  txt("Dario Amodei",904,205,60,cream,BOOK,615);
  show(at::second+.39);thoughtLines({"What else","did he say?"},904,404,63,609,peach,SERIF);end();
 }else if(T<at::hope){
  photo("city",at::society,11,.19,777,293);sourceLabel("Amodei   /   The Adolescence of Technology");
  if(T<74.12)band("“Almost unimaginable power”",71.45);
  else{shade(.91);show(74.18);txt("Are we ready to handle it?",640,501,67,cream,BOOK,1120);end();}
 }else if(T<at::ask){
  photo("scan",at::hope,5,.16,477,344);sourceLabel("Hinton   /   GITEX Europe");band("Could we spot cancer earlier?",82.84,aqua36);
 }else if(T<at::hands)pairView(T<at::both);
 else if(T<at::poster){
  photo("desk",at::hands,7,.12);veil(night,.74);
  double p=e(100.68,.68);txt("What will AI do?",640,332-103*p,76-25*p,cream,BOOK);
  if(p>0){show(100.87);txt("What’s in your hands?",640,397,80,aqua36,SERIF,1168);end();}
 }else if(T<at::close)studio();
 else {push(0,-56);closeLesson({"You can’t control where AI goes next."},{"You can build the skill and judgment","to decide what you do next."},at::close+3.1);end();}
}
