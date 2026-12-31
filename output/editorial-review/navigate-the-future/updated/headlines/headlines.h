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
#include "timeline.h"
namespace press36 {
const C plum=0x392574, pine=0x00635c, red=0xb32041;
void feed(){
 bg(press36::plum,1,lav);
 double shift=e(9.9,1.1);
 push(301,330+64*(1-ramp(0,.75)),1,-7+5*shift);
 label(0,0,329,576,52,ink,5,9);rr(0,0,299,548,42,cream);
 rr(0,-247,100,21,11,ink);rr(0,252,112,8,4,ink);
 for(int j=0;j<3;j++){
  push(0,-141+j*163);
  rr(0,0,257,139,13,vector<C>{blue,teal,grape}[j]);
  if(j==2){rr(-12,-11,152,44,17,cream);rr(14,21,133,39,16,mint,ink,3);
   for(int i=-1;i<2;i++)dot(-16+i*23,-10,5,ink);}
  else{dot(0,0,38,cream);path(-9,-19);L(19,0);L(-9,19);paint(ink);}
  end();
 }end();
 const double enter[]={.75,3.7,7.2};
 for(int j=0;j<3;j++){
  double p=ramp(enter[j],.67),exit=e(10+j*.11,.45);if(p==0||exit==1)continue;
  push(876-322*(1-p)+740*exit,175+j*153,.55+.45*p,j%2?2:-2);alpha(p);
  C c=vector<C>{peach,mint,butter}[j];label(0,0,702,115,22,c);
  txt(Lines{"AI will take your job.","AI will create new jobs.","Is this true?"}[j],0,0,52,ink,HEAVY,656);end();
 }
 show(10.58);title("Who do you",877,252,74,cream,HEAVY,645);
 title("believe?",877,386,100,butter,SERIF,631);end();
}
void printPhoto(bool h,double x,double y,double z){
 // Documentary stills remain fixed, with the source kept alongside.
 push(x,y,z);
 label(0,0,418,416,7,cream,5,9);portrait(h,0,0,388,386);
 credit(h,0,245,446);end();
}
void twoNames(bool compare){
 bg(0x282055,2,lav);

 for(int j=0;j<2;j++){
  double x=j?924:356;
  printPhoto(j,x,compare?185:276,compare?.69:.9);
  txt(j?"Geoffrey Hinton":"Dario Amodei",x,compare?415:564,compare?48:54,cream,HEAVY,535);
 }
 if(!compare)return;
 if(T<at::both)title("What do they have in common?",640,552,63,butter,SERIF,1132);
 else if(T<at::decade){
  show(at::both);txt("Both see enormous benefits.",640,502,49,mint,HEAVY,1110);end();
  show(92.39);txt("Both see serious risks.",640,573,49,peach,HEAVY,1110);end();
 }else title("Ten years from now? Neither knows.",640,550,60,butter,SERIF,1165);
}
void expert(bool h,bool flip=false){
 bg(h?0x772453:pine,2,lav);
 printPhoto(h,291,292,1.05);
 double x=893;
 title(h?"Geoffrey Hinton":"Dario Amodei",x,165,71,cream,HEAVY,647);
 if(flip){
  show(at::second+.5);thoughtLines({"What worries","him?"},x,390,81,663,peach,SERIF);end();
  return;
 }
 txt(h?"What could go wrong?":"What could go right?",x,298,57,butter,SERIF,652);
 double t=h?44.25:24.2;
 show(t);
 if(h){
  txt("Nobel Prize in Physics",x,423,46,white,BOLD,650);
  show(47.4);txt("Left Google to speak up",x,501,43,white,BOLD,654);end();
 }else{
  txt("Helped build GPT-2 and GPT-3",x,423,44,white,BOLD,653);
  show(27.25);txt("Runs Anthropic",x,501,44,white,BOLD);end();
 }end();
}
void medicine(){
 bg(pine,2,mint);
 push(276,345,1,-10);
 path(-47,-156);L(-47,-42);L(-162,157);Q(-176,190,-134,190);L(134,190);Q(176,190,162,157);L(47,-42);L(47,-156);paint(cream,ink,9);
 path(-81,46);Q(-32,20,0,43);Q(42,68,81,43);L(150,171);L(-150,171);paint(sky,ink,4);
 rr(0,-155,145,32,9,cream,ink,7);
 for(int j=0;j<6;j++)line(-52-j*16,4+j*28,-32-j*16,4+j*28,ink,4);
 for(int k=0;k<8;k++){
  double a=fmod(T*.46+jitter(k+2),1.);
  dot((jitter(k*17)-.5)*72+9*sin(6*a),119-259*a,5+10*sin(pi*a),mint,ink,3);
 }end();
 title("Medical progress",855,135,62,cream,HEAVY,719);
 show(32.3);
 double k=e(37.55,1.23);
 txt("50–100 years",855,258,66,butter,HEAVY);
 for(int j=0;j<20;j++){
  double x=553+j*31.8;
  rr(x,344,24,54,4,j<2?mint:0x33857e);
  double b=31.8*(1-.9*k);
  rr(553+j*b,344,24*(1-.9*k),54,1.1,butter);
 }
 if(k>0){show(37.9);txt("in 5–10 years?",855,480,70,mint,SERIF,700);end();}
 end();
}
void goals(){
 bg(press36::plum,1,lav);
 push(311,335,1,-5);label(0,0,334,499,40,ink);rr(0,0,305,468,24,cream);
 rr(0,-208,94,15,7,ink);
 for(int k=-2;k<=2;k++){
  push();clip(-146,-185,292,374);
  double y=k*324-324*e(57.2,1.12)+324*(1-e(53.1,1.04));
  rr(0,y,266,303,16,k==0?mint:k==1?peach:lav,ink,4);
  dot(0,y,50,ink);path(-11,y-23);L(22,y);L(-11,y+23);paint(cream);
  line(-102,y+110,102,y+110,ink,6);line(-102,y+110,-102+204*fmod(T*.51,1.),y+110,cream,6);end();
 }
 rr(0,212,92,9,4,ink);end();
 if(T<57.3){
  title("“They have",866,248,78,cream,HEAVY,638);
  title("goals.”",867,396,97,butter,SERIF);return;
 }
 tag("Keep people watching",877,143,45,butter,-2);
 show(59.02);arrow(870,212,-152,88,cream,6);txt("Find clips you like",858,366,53,mint,HEAVY,673);end();
 show(61.45);path(1110,202);Q(1250,340,1144,439);stroke(cream,5);arrow(1160,420,-16,19,cream,5);
 txt("Make it hard to stop",862,508,54,peach,HEAVY,695);end();
}
void readiness(){
 bg(0x79264e,2,lav);
 push(345,351,1,-4);label(0,0,480,413,41,cream,7,12);
 for(int j:{-1,1})for(int k:{-1,1})dot(j*208,k*173,7,ink);
 dot(0,0,161,ink);dot(0,0,149,navy);
 for(int j=0;j<29;j++){
  push(0,0,1,-126+9*j);line(0,-133,0,j%4?-118:-102,j<15?mint:j<22?butter:coral,9);end();
 }
 push(0,0,1,-105+215*e(70.7,3.38)+3*sin(T*17));path(-15,15);L(0,-121);L(15,15);paint(peach,ink,4);end();
 dot(0,0,24,butter,ink,5);txt("POWER",0,75,27,cream,HEAVY);end();
 if(T<74){thoughtLines({"“Almost","unimaginable","power”"},909,315,74,580,butter,SERIF);}
 else {title("Are we ready",912,259,76,cream,HEAVY,612);
 title("to handle it?",913,399,77,butter,SERIF,605);}
}
void detection(){
 bg(pine,2,mint);push(316,330,1,-3);
 label(0,0,449,449,30,navy,6,8);
 for(int j:{-1,1}){
  push();CGContextScaleCTM(g,j,1);
  path(30,89);Q(5,-48,55,-122);B(132,-225,206,145,131,128);Q(36,106,30,89);paint(0x479bae,sky,4);
  path(0,-141);L(0,-50);L(84,35);stroke(cream,9);
  for(int i=0;i<3;i++){path(42+14*i,-6+14*i);L(58+14*i,-46+19*i);L(91+14*i,-69+22*i);stroke(mint,4);}
  end();
 }
 double y=-186+371*e(81.11,2.3);
 line(-188,y,188,y,mint,5);dot(-113,45,9,white);
 if(T>82.57){push();alpha(e(82.57));oval(-113,45,34,34,navy,cream,4);dot(-113,45,14,butter);end();}
 end();
 txt("Hinton’s hope",905,170,55,mint,SERIF);
 thoughtLines({"Could AI help","doctors spot","cancer earlier?"},904,384,68,630,cream,HEAVY);
}
void pencilTip(double x,double y,double a){
 push(x,y,1,a);path(0,0);L(42,-16);L(42,16);paint(peach,ink,4);
 path(0,0);L(14,-5);L(14,5);paint(ink);
 rr(147,0,216,35,5,butter,ink,4);rect(43,1,194,9,gold);
 rr(258,0,29,35,6,coral,ink,4);rr(236,0,22,36,2,mint,ink,4);end();
}
void microphone(double k,C fg,C paper){
 // Pen follows each point of a continuous capsule outline.
 push(0,18,1,-13);
 vector<CGPoint> pts;
 for(int j=0;j<=48;j++){
  double a=pi*j/48;pts.push_back({-58*cos(a),-76-58*sin(a)});
 }
 for(int j=1;j<=27;j++)pts.push_back({58.,-76+j*3.});
 for(int j=0;j<=48;j++){
  double a=pi*j/48;pts.push_back({58*cos(a),5+58*sin(a)});
 }
 for(int j=1;j<=27;j++)pts.push_back({-58.,5-j*3.});
 int n=round(sat(k*1.68)*(pts.size()-1));
 if(n>0){
  path(pts[0].x,pts[0].y);for(int j=1;j<=n;j++)L(pts[j].x,pts[j].y);stroke(fg,8);
 }
 if(k>.595){
  push();alpha(q((k-.595)*6));
  rr(0,-36,117,198,56,fg);
  for(int j=0;j<6;j++){double d=j==0?29:43;line(-d,-97+j*22,d,-97+j*22,paper,8);}
  end();
 }
 if(k>.74){
  push();alpha(q((k-.74)*5));
  path(-83,-23);L(-83,6);B(-83,118,83,118,83,6);L(83,-23);stroke(fg,13);
  line(0,94,0,128,fg,13);line(-42,131,42,131,fg,13);
  end();
 }
 if(k>0&&k<.75){
  push();alpha(1-q((k-.6)/.15));pencilTip(pts[n].x,pts[n].y,-18);end();
 }
 end();
}
void print(double x,double y,double size,double angle,int theme,double timeSize,double design=1){
 C paper=vector<C>{cream,plum,pine,red,navy}[theme];
 C primary=vector<C>{ink,mint,butter,cream,butter}[theme];
 C accent=vector<C>{ink,butter,peach,mint,0xff865d}[theme];
 push(x,y,size,angle);
 label(0,0,425,552,3,cream,5,10);rect(-201,-265,402,530,paper);
 if(theme==0){
  push();alpha(.15);for(int i=-9;i<=9;i++)line(-186,i*26,186,i*26,blue,1.4);end();
 }
 if(design>.9){
  push();alpha(q((design-.9)*10));push(0,-185,1,-4);
  txt("OPEN MIC",0,0,86,primary,COND,365);end();
  for(int j:{-1,1}){
   push();CGContextScaleCTM(g,j,1);
   for(int k=-1;k<=1;k++)line(113,11+k*33,152-8*abs(k),11+k*50,primary,8);
   end();
  }
  txt("FRIDAY   7 PM",0,211,25+31*timeSize,theme?cream:ink,HEAVY,361);end();
 }
 microphone(design,accent,paper);end();
}
void poster(){
 double t=T;
 if(t<122){
  bg(pine,3,mint);
  print(359,330,1,-4,0,0,e(112.5,4.85));
  if(t<109.1){
   title("Open mic",892,237,86,cream,HEAVY,600);
   title("night",897,367,91,butter,SERIF);
   tag("Design the poster",896,501,40,mint,2);
  }else if(t<112.5){
   thoughtLines({"Will AI replace","designers?"},902,320,71,638,cream,HEAVY);
  }else if(t<117.8){
   title("Practice",921,253,82,cream,HEAVY,557);
   title("drawing.",917,391,81,butter,SERIF);
  }else{
   title("New tool?",911,238,75,cream,HEAVY);
   show(120.18);txt("Try it on your design.",910,380,54,butter,SERIF,600);
   for(int j=0;j<4;j++)dot(777+j*91,502,32,vector<C>{peach,mint,lav,butter}[j],ink,4);end();
  }
  if(t<112.5)pencilTip(490-202*e(111.9,.6),549-249*e(111.9,.6),-71+36*e(111.9,.6));
 }else if(t<125.37){
  bg(0x30225a,2,lav);title("Try colors with AI.",640,91,62,cream,HEAVY);
  for(int k=0;k<3;k++){
   double v=ramp(122+k*.26,.53);
   print(259+k*380,375+(1-v)*608,.72,k*4-4,k+2,0);
  }
 }else if(t<128.37){
  bg(press36::plum,2,lav);
  for(int j=0;j<32;j++){
   double v=ramp(125.05+j*.042,.44);
   print(94+j%8*156,93+j/8*159+(1-v)*700,.258,(j%3-1)*3,1+(j+j/8+1)%4,0);
  }
 }else if(t<132.78){
  bg(press36::plum,2,lav);
  double p=e(128.37,.6);if(p<1)for(int j=0;j<32;j++)if(j!=22){
   push();alpha(1-p);print(94+j%8*156,93+j/8*159,.258,(j%3-1)*3,1+(j+j/8+1)%4,0);end();
  }
  print(1030-722*p,411-76*p,.258+.732*p,-5*p,4,0);
  show(128.85);title("Your sketch.",891,242,77,cream,HEAVY,627);
  title("Your idea.",879,390,76,butter,SERIF);end();
 }else if(t<142.52){
  bg(pine,2,mint);
  double p=e(138.61,1.35);
  print(356,320,1.02,0,4,p);
  if(t<137.38){
   tag("A classmate",921,154,39,butter,2);
   thoughtLines({"“I can’t read","the time.”"},921,357,68,580,cream,SERIF);
   show(134.38);arrow(727,470,-191,65,peach,8);end();
  }else {
   title("Make the",912,245,74,cream,HEAVY,597);
   title("time bigger.",908,380,74,butter,SERIF,603);
   show(138.5);push(355,537);CGContextScaleCTM(g,1,.29);
   pen(peach,9);CGContextStrokeEllipseInRect(g,CGRectMake(-201,-153,402,306));end();end();
  }
 }else{
  bg(0x392476,1,lav);
  if(t<146.39){
   tag("Tomorrow’s headline",640,168,50,cream,-3);
   title("Will AI replace designers?",640,338,75,cream,HEAVY,1145);
   show(144.44);title("You can’t predict it.",640,478,63,butter,SERIF,1076);end();
  }else{
   bg(0xac6443,0);
   for(int j=0;j<770;j++){double x=jitter(j)*1280,y=jitter(j+11)*664;line(x,y,x+3,y+1,j%2?0x88462e:0xca8759,2);}
   for(int j=0;j<4;j++){
    push(102+j*352,133+j%2*354,1,j%2?8:-10);
    label(0,0,295,304,1,j%2?lav:mint);for(int k=-3;k<=3;k++)line(-115,k*34,96-22*(k%3),k*34,navy,8);end();
   }
   double p=ramp(146.17,.85);print(640,328+683*(1-p),1.07,-1,4,1);
   if(t>146.97)dot(637,46,15,coral,ink,4);
  }
 }
}
}
void scene(){
 using namespace press36;
 CGContextSetInterpolationQuality(g,kCGInterpolationHigh);
 if(T<15.43)feed();
 else if(T<at::right)twoNames(false);
 else if(T<at::medicine)expert(false);
 else if(T<at::wrong)medicine();
 else if(T<52.38)expert(true);
 else if(T<at::second)goals();
 else if(T<at::society)expert(false,true);
 else if(T<at::hope)readiness();
 else if(T<at::ask)detection();
 else if(T<at::hands)twoNames(true);
 else if(T<at::poster){
  bg(press36::plum,2,lav);
  double p=e(100.67,.78);title("What will AI do?",640,325-95*p,87-17*p,cream,HEAVY,1140);
  show(101.02);title("What’s in your hands?",640,412,87,butter,SERIF,1178);end();
 }else if(T<at::close)poster();
 else {push(0,-56);closeLesson({"You can’t control where AI goes next."},{"You can build the skill and judgment","to decide what you do next."},at::close+3.1);end();}
}
