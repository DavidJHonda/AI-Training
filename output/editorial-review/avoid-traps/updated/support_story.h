// Native artwork for Support Trap, in the original 1280-wide lesson coordinates.
namespace support {
constexpr C navy=0x15284a;
void light(double x,double y,double r,C c,double intensity){
 CGFloat stops[]={0,1},colors[]={ (c>>16)/255.,(c>>8&255)/255.,(c&255)/255.,intensity,(c>>16)/255.,(c>>8&255)/255.,(c&255)/255.,0};
 auto space=CGColorSpaceCreateDeviceRGB();
 auto grad=CGGradientCreateWithColorComponents(space,colors,stops,2);
 CGContextDrawRadialGradient(g,grad,{x,y},0,{x,y},r,0);
 CGGradientRelease(grad);CGColorSpaceRelease(space);
}
void situations(){
 desk(teal);head("Three different situations",224,62);
 for(int j=0;j<3;j++){
  double x=246+j*394;
  label(x,457,351,162,22,cream,4,7);
  pointNumber(j+1,x,377,40);
  txt(Words{"Venting","Preparation","Danger"}[j],x,474,46,ink,HEAVY,308);
 }
}
// Only the back of a physical frame is visible. No likeness or message content.
void frameBack(){
 oval(34,0,247,15,0x131c31);
 push(0,0,1,-4);
 path(-176,-349);L(146,-392);L(184,-383);L(184,7);L(-122,-1);paint(0x7c4938);
 path(-176,-349);L(146,-392);L(165,-386);L(-157,-343);paint(0xffd9a6);
 path(-160,-342);L(165,-386);L(184,7);L(-104,-7);paint(0xd19464);
 path(-141,-327);L(146,-364);L(161,-15);L(-88,-26);paint(0x452e2c);
 path(-134,-319);L(142,-356);L(157,-20);L(-84,-28);paint(0x91634b);
 for(int j=0;j<67;j++){
  double x=j*4.14;
  line(-130+x,-316-x*.128,-81+x*.85,-30+x*.03,j%3?0x97684f:0x895e47,.7);
 }
 line(-157,-337,161,-380,0xf4c590,2);
 line(-101,-13,180,1,0x9c6040,3);
 for(auto z:vector<pair<int,int>>{{-121,-238},{-99,-94},{152,-278},{157,-97},{-36,-334},{82,-350},{-21,-23},{96,-19}}){
  rr(z.first,z.second,22,9,3,0x3a2926);dot(z.first-4,z.second,2,0xe7b977);
 }
 rr(8,-291,38,17,4,0x50392e);line(2,-292,12,-292,0xb49063,4);
 path(-10,-229);L(67,-235);L(123,-14);L(21,-23);paint(0x563928);
 path(-10,-229);L(67,-235);L(151,36);L(65,36);paint(0x59342a);
 path(-9,-223);L(62,-229);L(140,33);L(68,33);paint(0xb47b51);
 line(-9,-222,68,32,0xe0ab7c,3);
 push(27,-230,1,-5);rr(0,0,86,26,3,0x633e2d);rr(0,-1,84,20,3,0xb68b54);
 for(int i:{-31,31})dot(i,-1,3,0x4a3830);
 rr(0,0,49,9,2,0x735133);line(-23,-2,23,-2,0xffdb9f,2);end();
 end();
}
void silentChat(double t){
 oval(0,4,178,12,0x101831);
 rr(0,-217,244,447,42,0x0e192a,0x8b9fad,4);
 rr(0,-216,225,429,35,0x203650);
 rr(0,-413,72,12,6,0x0a172b);
 rr(0,-21,82,5,2,0xadc4ce);
 for(int j=0;j<6;j++){
  double p=q((t-j*1.22)/.76);
  if(!p)continue;
  bool side=j%2;
  push(side?-20:20,-354+j*55+7*(1-p));alpha(p);
  double width=j%3==0?138:155;
  rr(0,0,width,41,15,side?0x55708d:0x81b6ba);
  // Smooth, unmarked silhouettes, never pretend to quote a real conversation.
  double x=(side?-1:1)*(width*.5-10);
  path(x,11);L(x+(side?-12:12),21);L(x+(side?14:-14),19);paint(side?0x55708d:0x81b6ba);
  end();
 }
}
void account(){
 double f=e(126.25,1.25),phone=e(134.18,2.36),wide=e(160.79,3.32);
 double fade=e(165.36,.85);
 bg(0x101d36);
 // A single tabletop. Pan between two objects, then pull back to reveal the distance.
 double scale=1.13-.06*f+.09*phone-.41*wide;
 double anchor=1175-1075*phone+540*wide;
 double focus=948-578*phone+270*wide;
 push(focus,382,scale);push(-anchor,-386);
 light(1200,320,590,0xf3b478,.42);
 light(120,390,490,0x70b9da,.23);
 rect(-1700,498,5000,566,0x24324a);
 line(-1700,499,3000,499,0x41475c,2);
 push(1140,559,1,0,.26);light(0,0,680,0xd99e66,.46);end();
 push(96,572,1,0,.28);light(0,0,480,0x477fa3,.55);end();
 push(1180,553);frameBack();end();
 push(100,601);silentChat(T-136.1);end();
 end();end();
 push();alpha(1-e(126.72,.48));
 txt("2025",108,258,40,0xecc899,BOLD,340,0);
 txt("Laura Reiley",104,357,76,cream,BOOK,594,0);
 txt("wrote about her daughter",107,446,43,white,BOLD,660,0);
 txt("Sophie, age 29.",107,506,43,white,BOLD,650,0);end();
 push();alpha(e(127.2,.61)*(1-e(134.05,.64)));
 copyLines({"They knew she","was struggling."},396,363,64,646,cream,BOOK,1.25);end();
 push();alpha(e(136.46,.85)*(1-e(160.82,.62)));
 copyLines({"For months, Sophie","shared her distress","with ChatGPT."},863,352,52,632,white,BOLD,1.3);end();
 push();alpha(e(162.67,.51)*(1-e(165.36,.52)));
 copyLines({"Her family found","the chats."},640,358,43,467,white,BOLD,1.36);end();
 push();alpha(fade);rect(0,0,1280,720,navy);end();
 push();alpha(e(166.21,.62));txt("“A black box.”",640,380,89,cream,BOOK,1090);end();
}
// A quiet pool of warm light leads from the corridor into a counselor's office.
void counselor(){
 double p=e(200.43,3.6);
 light(369,450,354,0x537a95,.49);
 push(333,609,.95);
 path(-287,0);L(232,0);L(374,62);L(-295,62);paint(0x243652);
 path(-162,-368);L(146,-368);L(146,0);L(-162,0);paint(0x0d192f);
 rect(-146,-353,276,353,0xf4ce94);rect(-146,-350,276,264,0xffe6b5);
 line(-145,-86,128,-86,0xf9d897,5);
 rect(-131,-319,214,170,0xe7ac72);
 rect(-123,-311,198,154,0xfff6da);
 rect(-119,-305,187,141,0xa6daca);
 dot(8,-257,23,0xffeda6);
 path(-119,-204);Q(-95,-273,-38,-225);Q(16,-192,68,-237);L(68,-164);L(-119,-164);paint(0x65aa9d);
 path(-119,-198);Q(-57,-226,10,-197);L(68,-220);L(68,-164);L(-119,-164);paint(0x367979);
 rect(-33,-311,9,151,0xfff9dd);
 rect(-133,-160,220,11,0xfff6d9);
 rr(-14,-97,99,83,14,0x336563);
 rect(-56,-90,85,33,0x254445);
 for(int i:{-95,70})rect(i,-65,13,65,0x754a3f);
 rr(-5,-77,221,18,3,0x9d6146);
 for(int i=0;i<3;i++)rect(32+i*15,-130,13,44,(i==0?0xb57544:i==1?0x46736f:0x513f48));
 rect(-168,-368,21,374,0x7995a6);rect(129,-368,19,372,0x8da8ae);
 rect(-168,-374,316,18,0xb4c9cb);
 path(-147,0);L(129,0);L(235,62);L(-226,62);paint(0xd6af7d);
 path(-147,0);L(129,0);L(18,62);L(-226,62);paint(0xffdb9e);
 light(86,-162,235,0xffdb82,.23);
 // Swing the door in perspective about its left hinge.
 double w=272*cos((40+34*p)*pi/180),d=62*sin((40+34*p)*pi/180);
 path(-147,-353);L(-147+w,-353-d);L(-147+w,0+d);L(-147,0);paint(0x704431);
 path(-147,-353);L(-157+w,-353-d);L(-157+w,d);L(-147,0);paint(0xab7050);
 for(int j=1;j<10;j++)line(-147+j*(w-10)/10,-352-d*j/10,-147+j*(w-10)/10,d*j/10,0xb47b55,1);
 line(-158+w,-350-d,-158+w,d,0xedbd80,3);
 rr(-163+w,-152,13,42,4,0x654638);
 line(-163+w,-159,-178+w,-159,0xffde93,7);
 rr(234,-217,151,61,5,0xdee3db);
 txt("Counselor",234,-217,26,ink,HEAVY,134);
 end();
}
void help(int n){
 bg(navy);
 if(n==1){
  numberedHeading(1,"Leave the chat",145);
  txt("Tell a trusted adult or school counselor now.",640,270,47,white,BOLD,1120);
  for(int j=0;j<2;j++){
   double x=351+577*j;rr(x,469,540,218,20,j?cream:mint);
   txt(j?"Immediate danger":"Crisis support",x,411,38,ink,HEAVY,495);
   txt(j?"Call 911":"Call or text 988",x,510,56,ink,HEAVY,493);
  }
  txt("In the United States",640,619,32,cream,BOLD);return;
 }
 if(n==2){
  numberedHeading(2,"Do it now",154);counselor();
  copyLines({"“I’m worried","about my friend.","Can you help?”"},925,425,56,585,cream,BOOK,1.32);return;
 }
 if(T>=221.1){
  copyLines({"Your next move must reach","someone who can act."},640,386,64,1140,white,BOLD,1.37);return;
 }
 numberedHeading(3,"Tell someone anyway",180);
 push();alpha(1-e(215.56,.71));
 copyLines({"“Promise me you won’t","tell anyone.”"},640,420,68,1100,cream,BOOK,1.36);end();
 push();alpha(e(216.27,.65));
 copyLines({"Safety outranks","secrecy."},640,425,76,1124,mint,HEAVY,1.25);end();
}
}
