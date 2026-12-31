// Draw on the pre-trim review clock. The footer begins at y=720.
namespace benefit {
const C night=0x172346, violet=0x35206a,sea=0x075457;
void outline(double x,double y,double r,C col,double width){
 pen(col,width);CGContextStrokeEllipseInRect(g,CGRectMake(x-r,y-r,2*r,2*r));
}
void crop(double x,double y,double r){
 CGContextAddEllipseInRect(g,CGRectMake(x-r,y-r,2*r,2*r));CGContextClip(g);
}
// Two registered, entirely invented textures. Only the five flecks differ.
// Never turn the highlight into a diagnosis.
void tissue(bool later){
 push();
 path(-218,-146);B(-91,-142,148,-106,210,-5);B(179,102,22,131,-218,150);
 L(-218,-146);CGContextClip(g);
 rect(-220,-155,450,310,0x374d69);
 for(int i=0;i<39;i++){
   double y=300*jitter(i+34)-150;
   alpha(.09+.08*jitter(i*32));
   path(-224,y);B(-120,y+146*(jitter(i*51)-.5),22,(jitter(i*221)-.5)*163,216,-5);
   stroke(i%3?0xb5c7dd:0x0a142c,3+27*jitter(i*97));
 }
 for(int i=0;i<115;i++){
   double x=-225+jitter(i+44)*390,y=jitter(i*19)*293-151;
   push(x,y,.7+.4*jitter(i+17),-y*.29);
   alpha(.08+.12*jitter(i*51));
   oval(0,0,8+jitter(i*77)*35,6+jitter(i*83)*14,i%4?0xa1bada:0x112441);
   end();
 }
 for(int i=0;i<36;i++){
   double y=310*jitter(i*153)-155;
   alpha(.22+.3*jitter(i+81));
   path(-224,y);B(-92,y+85*(jitter(i*93)-.5),14,131*(jitter(i*442)-.5),203,-4);
   stroke(0xc5d7e8,1.5+3*jitter(i*78));
 }
 for(int i=0;i<67;i++){
   double x=jitter(101+i)*355-198,y=jitter(77+i*63)*192-96;
   if(hypot(x-58,y+25)<32)continue;
   alpha(.25+.55*jitter(702+i));dot(x,y,1.7+2.9*jitter(508+i),0xe9eff6);
 }
 if(later){
   alpha(.96);
   for(auto p:vector<pair<int,int>>{{-11,5},{-5,-8},{5,1},{12,-9},{4,12}})
      dot(58+p.first,-25+p.second,4.2,0xf7fbff);
 }
 end();
 path(-218,-146);B(-91,-142,148,-106,210,-5);B(179,102,22,131,-218,150);
 stroke(0xbacde1,4);
}
void scan(){
 bg(violet,2,lav);
 numberedHeading(2,"Help doctors find cancer",133);
 double z=e(103.8,1.18);
 string prompt=T<90.55?"Can you spot the change?":T<99.1?"In the Swedish trial, doctors using AI found more cancers.":T<103.8?"AI flags an area for review.":"The doctor examines it and decides what to do.";
 mid(prompt,229,44,T<90.55?butter:cream,BOOK,1170);
 for(int side=0;side<2;side++){
   push(640+(side?1:-1)*286,439);
   label(0,0,534,335,20,0x0b1429);
   tissue(side);
   txt(side?"Later":"Earlier",0,214,35,mint,HEAVY);
   if(side && T>=99.1){
     double r=ramp(99.1,.65);
     push();alpha(r);outline(58,-25,72-32*r,butter,7);end();
   }
   end();
 }
 if(z>0){
   double x=mix(984,878,z),y=mix(414,435,z),radius=40+115*z,zoom=1+2.6*z;
   dot(x+5,y+7,radius+5,ink);
   push();crop(x,y,radius);rect(x-radius,y-radius,2*radius,2*radius,0x0b1429);
   push(x-58*zoom,y+25*zoom,zoom);tissue(true);end();end();
   outline(x,y,radius,butter,8);
 }
}
}
namespace benefit {
void house(double x,double y,double z,C roof=coral){
 push(x,y,z);
 rr(0,12,112,85,3,cream,ink,5);
 rect(-54,-19,108,15,0xe6b077);
 rect(9,6,29,46,navy);
 rr(-23,19,30,30,2,sky,ink,4);
 line(-23,5,-23,33,ink,3);line(-36,19,-10,19,ink,3);
 rr(36,-43,17,39,1,peach,ink,4);
 path(-70,-16);L(0,-68);L(70,-16);L(70,-11);L(-70,-11);paint(roof,ink,5);
 line(-50,-24,0,-60,0xffba87,4);
 dot(16,29,3,butter);
 end();
}
void soup(double x,double y,double z){
 push(x,y,z);
 path(-95,-28);B(-89,84,89,84,95,-28);paint(0x9bdfe8,ink,6);
 oval(0,-28,95,36,cream,ink,6);
 oval(0,-27,81,25,0xde4629,ink,3);
 path(-49,-25);B(-42,-45,69,-39,50,-24);B(34,-9,-39,-16,-6,-27);stroke(0xffcc81,4);
 push(13,-29,1,-17);oval(0,0,19,8,jade);oval(-11,-6,8,13,0x65b93f);end();
 path(-71,-1);Q(-58,28,-30,34);stroke(white,6);
 end();
}
// A continuous strand for closeups and small recurring illustrations.
void strand(double x,double y,double size,double fold,double phi){
 struct P {double x,y,z;};
 vector<P> nodes;vector<int> order;
 for(int k=0;k<=160;k++){
   double a=k*.176,b=sin(.36*a)*128+36*cos(a*2),d=99*sin(.58*a)+42*cos(2.3*a),c=136*cos(a*.58)+44*sin(2.3*a);
   nodes.push_back({mix(-367+4.59*k,c*cos(phi)-d*sin(phi),fold),mix(39*sin(a),b,fold),fold*(d*cos(phi)+c*sin(phi))});
   if(k<160)order.push_back(k);
 }
 sort(order.begin(),order.end(),[&](int a,int b){return nodes[a].z<nodes[b].z;});
 push(x,y,size);
 C shades[]={0x6288ed,0x4dd0e1,0x66dbab,0xffcb42,0xff826b};
 for(int k:order){
  auto a=nodes[k],b=nodes[k+1];double v=790/(900-a.z),u=790/(900-b.z);
  C c=shades[k/32];
  line(v*a.x,v*a.y,u*b.x,u*b.y,ink,29*v);
  line(v*a.x,v*a.y,u*b.x,u*b.y,c,22*v);
  line(v*a.x-2,v*a.y-4,u*b.x-2,u*b.y-4,cream,3*v);
 }
 end();
}
void tile(int j,double x,double y,double z){
 push(x,y,z);
 if(j==0)strand(0,0,.73,1,.3);
 if(j==1){
   push(-10,-6,.44,-5);label(0,0,496,361,12,0x0b1429,9,9);tissue(true);end();
   line(61,16,113,74,ink,27);line(61,16,113,74,butter,15);
   dot(35,-5,60,ink);dot(35,-5,55,butter);dot(35,-5,46,0x324969);
   for(int i=0;i<5;i++)dot(35+23*cos(i*1.257),-5+23*sin(i*1.257),6,cream);
 }
 if(j==2){
   push(-32,-10,1,-10);label(0,0,137,172,6,cream);txt("Lunch",0,-48,25,jade,SERIF);
   for(int k=0;k<4;k++)line(-43,-13+21*k,38,-13+21*k,navy,5);end();
   soup(36,38,.92);
 }
 if(j==3){
   house(-3,-16,1.17,coral);
   for(int k=0;k<3;k++){
     path(-107,37+18*k);for(int a=-107;a<=107;a+=2)L(a,37+18*k+7*sin(a*.069));
     stroke(k%2?sky:0x428ae7,12);
   }
 }
 end();
}
const Lines shortNames={"Investigate","Find","Read","Prepare for"};
const Lines nouns={"disease","cancer","a menu","a flood"};
void intro(){
 bg(violet,1,lav);
 double rise=e(7,3),out=e(11.35,2.7),overview=e(14.35,.66);
 double cx=910-270*rise,cy=390+45*rise;
 if(T<10){
   push(-106*rise,0);alpha(1-e(7,1.6));
   title("What’s",382,289,73);title("underneath?",382,382,79,butter,SERIF,635);
   if(T>4.12){push();alpha(ramp(4.12)*(1-e(7,1.6)));tag("A giant calculator",373,520,41,mint,-3);end();}
   end();
 }
 if(out<1){
   push(cx,cy+500*out,1-.8*out,-6+6*rise);
   label(0,0,393,499,38,cream,7,11);rr(0,-149,332,126,17,mint,ink,6);
   long long n=(long long)(T*28+T*T*38*exp(T*.94));
   string value=to_string(n%10000000);
   txt(value,137,-148,63,ink,MONO,285,1);
   for(int k=0;k<16;k++){
      double x=-124+83*(k%4),y=-37+73*(k/4);
      int on=((int)(T*(1.5+T*1.15))%16)*7%16;
      rr(x,y,72,61,10,on==k?butter:k%4==3?peach:k==14?mint:lav,ink,4);
      txt(Lines{"7","8","9","÷","4","5","6","×","1","2","3","−","0",".","=","+"}[k],x,y,34,ink,HEAVY);
   }end();
 }
 if(T>8.4&&T<14.95){
   for(int j=0;j<84;j++){
     double p=sat((T-8.4-2.94*jitter(j+44))/3.26);
     if(p<=0||p>=1)continue;
     int group=j%4;
     double x=mix(640+198*(jitter(71+j)-.5),190+300*group,p)+(jitter(139+j)-.5)*440*sin(pi*p);
     double y=mix(286,393,p)-(53+186*jitter(21+j))*sin(p*pi);
     push(x,y,.45+sin(pi*p),175*(jitter(411+j)-.5)*p);alpha(sin(p*pi));
     txt(to_string(j%10),0,0,26+18*jitter(j+88),vector<C>{butter,sky,peach,mint}[group],MONO);end();
   }
 }
 if(T>11.9){
   double header=e(24.45,.55);
   if(overview>0){
     push();alpha(overview*(1-e(28.3,.5)));
     mid(header<.5?"What can AI help us do?":"The big upside is already here.",153,56,cream,HEAVY);
     end();
   }
   for(int j=0;j<4;j++){
     double x=190+300*j,arrive=e(11.9+.38*j,.98);
     if(!arrive)continue;
     double fade=e(28.28,.52),focus=j?0:e(28.8,1.2);
     if(j&&fade>=1)continue;
     push();alpha(j?1-fade:1);CGContextBeginTransparencyLayer(g,nullptr);
     tile(j,mix(x,640,focus),mix(393-63*overview,415,focus),arrive*(j?1.08:.92+.76*focus));CGContextEndTransparencyLayer(g);
     double at[]={15.10,17.78,20.02,21.67};
     if(T>=at[j]){
       push();alpha(ramp(at[j])*(1-fade));
       pointNumber(j+1,x,490,32);
       txt(shortNames[j],x,568,40,cream,HEAVY,280);
       txt(nouns[j],x,620,40,cream,HEAVY,280);
       end();
     }
     end();
   }
 }
}
void recap(){
 bg(violet,1,lav);
 for(int i=0;i<4;i++)tile(i,190+300*i,333+65*(1-ramp(173.85+.14*i,.64)),1.08);
 if(T>174.72){show(174.72);mid("Computational power supports human effort.",550,51,cream,BOOK,1170);end();}
}
}
namespace benefit {
// A simplified binding pocket. The connector and opening share the same
// geometry, so the fit can be seen directly without a label or a second chart.
void binding(double x,double y,double z){
 push(x,y,z);
 path(-171,-133);B(-113,-206,-60,-182,-17,-135);Q(24,-171,63,-143);
 L(93,-91);L(22,-91);L(-18,-41);L(-92,-41);L(-92,45);L(-20,45);L(22,91);L(103,91);
 Q(118,169,40,167);Q(-28,218,-101,152);B(-199,167,-231,85,-185,20);
 Q(-228,-87,-171,-133);paint(0x39b9b7,ink,7);
 path(-174,-31);B(-125,-59,-153,-149,-66,-145);stroke(mint,13);
 path(-161,68);Q(-95,65,-94,116);Q(-41,105,-13,142);stroke(0x177582,14);
 path(94,-91);L(22,-91);L(-18,-41);L(-92,-41);L(-92,45);L(-20,45);L(22,91);L(103,91);stroke(cream,6);
 double a=e(42,2.75),b=e(50,2.3);
 push(171*(1-a)+114*b,0,1,-13*(1-a)+10*b);
 path(-81,-31);L(-14,-31);L(28,-80);L(119,-80);L(177,-29);L(177,34);L(119,79);L(28,79);
 L(-14,34);L(-81,34);paint(butter,ink,6);
 path(12,-24);L(43,-56);L(107,-56);stroke(cream,10);
 dot(122,13,23,gold);end();
 end();
}
// Small multiples share a strand palette. Only the central fold at full
// size is detailed, so the camera can pull back to more than 1,000 shapes.
void collection(){
 double p=e(58.3,5.1),q2=e(67.85,4.8);
 double step=320*pow(74./320,p)*pow(14./74,q2);
 push(326,413);
 CGContextClipToRect(g,CGRectMake(-270,-201,540,402));
 int rows=int(208/step+.6),cols=int(283/step+.6);
 for(int i=-rows;i<=rows;i++)for(int j=-cols;j<=cols;j++){
   int key=i*981+j*79+333;
   if(!i&&!j && step>49){strand(0,0,step/365,1,.3+.5*sin((T-58)*.57));continue;}
   push(j*step,i*step,step/100,jitter(key)*180);
   C colors[]={mint,sky,butter,peach,lav};
   double f=2+jitter(key+2)*2;
   for(int k=0;k<2;k++){
     path(-38+k*38,25*sin((k*3.14)*f));
     for(int s=1;s<=9;s++){
       double a=(k+s/9.)*pi;
       L(-38+a*12+11*sin(a*3.43),31*sin(a*f));
     }
     stroke(colors[int(jitter(key+k+82)*5)],8);
   }
   end();
 }
 end();
}
void science(){
 bg(0x09273c,2,0x4aa4c4);
 numberedHeading(1,"Investigate disease",131);
 if(T<58.3){
   double zoom=e(39.1,2),shift=e(52.3,.72);
   double folded=1-e(30,2.2)+e(34.9,4.3);
   double phi=.3+sin((T-30)*.42)*folded;
   strand(640-323*zoom,411-14*zoom,1.22-.22*zoom,folded,phi);
   if(zoom>0){
     push();alpha(e(40.26,.84));CGContextBeginTransparencyLayer(g,nullptr);
     if(shift<1){
       push();alpha(1-shift);CGContextBeginTransparencyLayer(g,nullptr);
       binding(854,394,.94);CGContextEndTransparencyLayer(g);
       end();
       alpha(1-shift);txt("Shape helps determine what a protein does.",640,644,45,cream,BOOK,1160);
     }
     if(shift>=1){
       push();alpha(ramp(53.02));
       txt("Finding the shape",918,354,50,cream,HEAVY,572);
       txt("took time.",918,433,63,butter,SERIF,523);
       end();
     }
     CGContextEndTransparencyLayer(g);end();
   }
   return;
 }
 collection();
 if(T<62.12){
  title("AlphaFold",920,365,74,cream,HEAVY,540);
  txt("changed the scale.",920,453,50,mint,SERIF,565);return;
 }
 double n=e(67.67,.72);
 txt("Determined by experiment",932,365-111*n,42,mint,HEAVY,560);
 txt("About 200,000",932,445-111*n,65,cream,BOOK,570);
 if(T>=67.93){
  show(67.93);
  txt("Predicted by AlphaFold",932,453,42,butter,HEAVY,589);
  txt("Over 200 million",932,528,65,cream,BOOK,575);end();
 }
 if(T>=74.23){
   show(74.23);
   mid(T<77.9?"A prediction isn’t a finished medicine.":"Scientists still have to test their ideas.",650,41,cream,BOOK);end();
 }
}
}
namespace benefit {
void lunch(double x,double y,double scale,double angle){
 push(x,y,scale,angle);
 label(0,0,495,450,9,cream,5,10);
 rr(0,0,463,418,5,cream,jade,3);
 txt("Lunch",0,-136,66,jade,SERIF);
 line(-197,-78,197,-78,jade,4);
 for(int j=0;j<3;j++){
   double lineY=-18+81*j;
   if(T>130.57&&j==0){push();alpha(e(130.57,.37));rr(0,lineY,432,69,8,butter);end();}
   lt(Lines{"Tomato soup","Garden salad","Apple tart"}[j],-196,lineY,38,navy,BOOK,303);
   txt(Lines{"$6","$8","$5"}[j],196,lineY,38,navy,MONO,72,1);
 }end();
}
void oats(){
 push(640,422,.94,5);
 path(-119,-168);L(-73,-202);L(169,-202);L(122,-168);paint(peach,ink,5);
 path(122,-168);L(169,-202);L(169,137);L(122,173);paint(0xe5743a,ink,5);
 rr(1,2,241,340,2,butter,ink,5);
 txt("OATS",0,-102,62,navy,HEAVY,203);
 oval(0,40,91,93,0xfff1bd);
 path(-82,26);Q(0,192,82,26);paint(0x3876c8,ink,5);oval(0,26,82,26,white,ink,4);
 for(int k=0;k<28;k++)oval(-62+jitter(32+k)*124,10+jitter(92+k)*26,9,5,0xe2ac5d);
 for(int k=0;k<6;k++)dot(-54+k*21,9+14*cos(k*4),10,k%2?berry:navy,ink,2);
 end();
}
void signpost(){
 push(1026,373,1,-5);
 rr(0,97,28,310,5,muted,ink,5);
 for(int k=0;k<7;k++)dot(0,62+27*k,5,navy);
 label(0,-20,322,111,12,0x027b57,5,6);
 rr(0,-20,302,91,9,0x027b57,white,4);txt("PINE ST",0,-20,51,white,HEAVY);
 rr(0,98,202,77,6,white,ink,5);arrow(-65,98,132,0,navy,10);
 end();
}
void reading(){
 double table=e(124.42,1.7);
 bg(0x04625e,3,0x33cab4);
 push();alpha(table);bg(0xbc8250,3,0xfce4a5);end();
 if(table>0){
   push();alpha(table);
   for(int j=0;j<9;j++){
     line(0,133+78*j,1280,133+78*j,0x935a32,3);
     for(int k=0;k<4;k++){
       double x=1130*jitter(j*41+k);
       line(x,152+78*j+12*k,x+94+28*k,152+78*j+12*k,0xdca471,3);
     }
   }
   end();
 }
 numberedHeading(3,"Read a menu",134);
 double shift=e(119,1.1);
 if(T<114.84)mid("What have you read today?",395,62,cream,BOOK);
 if(T>=114.84){
   if(shift<1){
    if(T>116.31){push(0,326*shift+42*(1-ramp(116.31)));alpha((1-shift)*ramp(116.31));CGContextBeginTransparencyLayer(g,nullptr);oats();CGContextEndTransparencyLayer(g);end();}
    if(T>117.65){push(0,326*shift+42*(1-ramp(117.65)));alpha((1-shift)*ramp(117.65));CGContextBeginTransparencyLayer(g,nullptr);signpost();CGContextEndTransparencyLayer(g);end();}
   }
   double arrival=ramp(114.84,.47);
   lunch(237+95*shift,438+64*(1-arrival),(.68+.29*shift)*(.85+.15*arrival),-8+4*shift);
 }
 if(T>120.02&&table<1){
   push();alpha((1-table)*e(120.02,.45));
   thoughtLines({"What if you can’t","see the print?"},933,400,52,539,cream,BOOK);end();
 }
 if(T<125.84)return;
 double approach=e(125.84,2.52),move=e(129.05,1.68);
 // The camera sweeps over the printed line, then holds the enlarged result.
 double x=mix(902,353,approach)+586*move,y=441+646*(1-approach)+4*move;
 push(x,y,.923,-4*(1-move));phoneFrame(0,0,466,472,deep);
 txt("Read aloud",0,-160,39,mint,HEAVY);
 rr(0,-27,410,130,15,sheet);
 push();CGContextClipToRect(g,CGRectMake(-197,-87,394,120));
 double h=147*(1-e(126.78,1.84));
 txt("Lunch",0,-27+h-120,50,jade,SERIF);
 txt("Tomato soup  $6",0,-27+h,43,navy,BOOK,372);
 end();
 guide(0,-27,412,130,128.43,butter);
 int index=clamp(int(round((T-134)*30)),0,119);
 double volume=T>=134.89&&T<137.28?voice[index]:0;
 for(int k=0;k<33;k++){
    double a=(.32+.68*abs(cos(k*.83+T*8)))*(.3+.7*sin(k*pi/32));
    rr((k-16)*11,122,6,8+94*a*volume,3,mint);
 }
 end();
}
}
namespace benefit {
void pine(double x,double y,double z,C c=0x126052){
 push(x,y,z);rect(-6,-40,12,40,0x774427);
 for(int k=0;k<3;k++){
   int r=45-8*k,h=-24-29*k;
   path(-r,h);L(0,h-76+9*k);L(r,h);paint(c,sea,3);
 }
 end();
}
void cloud(double x,double y,double size,C c){
 push(x,y,size);rr(0,0,251,49,24,c);
 dot(-54,-16,39,c);dot(6,-33,51,c);dot(65,-10,35,c);end();
}
double hill(double x){return 587-221*q((x-703)/415);}
void walker(double x,double y,double z,double phase,C col){
 push(x,y,z);
 double walk=sin(phase),lift=fabs(cos(phase))*3;
 for(int dir:{1,-1}){
    double step=dir*walk;
    double foot=dir*cos(phase);
    double k=step*10+max(0.,foot)*9;
    path(0,-34-lift);L(k,-18-lift);L(16*step,-2-11*max(0.,foot));stroke(navy,9);
    line(16*step-2,-2-11*max(0.,foot),16*step+6,-2-11*max(0.,foot),ink,6);
 }
 push(0,-lift,1,7);
 rr(-14,-52,17,28,6,navy,ink,3);
 rr(0,-51,23,38,9,col,ink,3);
 path(-4,-60);L(-4-13*walk,-45);L(5-20*walk,-41);stroke(ink,9);
 path(-4,-60);L(-4-13*walk,-45);L(5-20*walk,-41);stroke(col,6);
 dot(1,-81,11,0xd38f63,ink,3);path(-11,-81);Q(-11,-103,12,-88);L(8,-82);L(-5,-82);L(-8,-75);paint(ink);
 end();end();
}
void river(){
 bg(0x345983,2,0x789bc2);
 // Layers of high ground, downstream homes and the trail to safety.
 path(-2,437);L(165,225);L(289,362);L(392,295);L(504,391);L(738,220);
 L(858,324);L(1011,205);L(1282,366);L(1282,724);L(-2,724);paint(0x587893);
 path(-2,426);L(180,287);L(335,463);L(480,366);L(584,433);L(840,294);
 L(944,371);L(1131,230);L(1282,296);L(1282,724);L(-2,724);paint(0x225368);
 for(int k=0;k<27;k++){
   double x=50*k;pine(x,hill(x)-127+24*sin(k*.67),.49+jitter(32+k)*.39,0x134a50);
 }
 path(-10,421);B(362,367,583,559,780,436);B(983,357,1130,234,1290,283);L(1290,736);L(-10,736);paint(0x56aa87);
 for(int k=0;k<15;k++)pine(70*k+60,hill(70*k+60)-55+25*cos(.7*k),.57+.4*jitter(k),jade);
 path(-12,505);Q(270,437,619,524);B(885,551,964,278,1292,316);L(1292,735);L(-12,735);paint(0x90c574);
 for(int k=0;k<97;k++){
   double x=1280*jitter(k+183),y=hill(x)+jitter(k+213)*220-52;
   line(x,y,x+6,y-5,0x68a65b,3);
 }
 // A winding river brings rainwater down to the town.
 double swell=e(149,12),arrive=e(169.53,3.18);
 for(int k=0;k<2;k++){
   path(171,414);B(0,497,426,442,240,551);B(94,644,283,649,119,786);
   stroke(k?0x2879b9:0x92daeb,36+48*swell-13*k);
 }
 for(int k=0;k<7;k++){
   double p=fmod(T/5+k/7.,1.);
   double x=171*(1-p)*(1-p)*(1-p)+426*3*p*p*(1-p)+240*p*p*p;
   double y=414*pow(1-p,3)+497*3*p*pow(1-p,2)+442*3*p*p*(1-p)+551*p*p*p;
   line(x-7,y,x+6,y,sky,3);
 }
 for(int k=0;k<2;k++){
   path(411,587);
   for(int x=412;x<=1290;x+=3)L(x,hill(x));
   stroke(k?0xf6d99a:0xa68356,k?37:45);
 }
 house(429,486,1.06,coral);house(628,482,1.23,gold);
 house(1139,274,1.33,0xe35538);pine(1262,352,1.45);
 // Storm stays upstream of the route.
 for(int j=0;j<85;j++){
   double x=30+268*jitter(602+j),a=fmod(jitter(j+9)+T*1.42,1.);
   line(x-46*a,274+146*a,x-46*a-4,291+146*a,sky,3);
 }
 cloud(72+15*sin(.56*T),263,1.04,0x9bb0cc);
 cloud(215+19*sin(.45*T),266,.88,0xcedeeb);
 numberedHeading(4,"Prepare for a flood",131);
 if(T>154.75&&T<166.47){
   double a=e(154.75,.46)*(1-e(165.84,.63));
   push(641,293+17*(1-a),.94+.06*a);alpha(a);CGContextBeginTransparencyLayer(g,nullptr);
   path(-80,60);L(-69,119);L(-19,56);paint(cream,ink,5);
   label(0,0,565,162,20,cream,5,6);
   path(-202,-47);L(-246,35);L(-158,35);paint(butter,ink,6);
   txt("!",-202,6,45,ink,HEAVY);
   txt("Flood warning",45,-22,50,navy,HEAVY,404);
   txt(T<162.4?"River may overflow":"Days to prepare",45,35,36,teal,BOLD,408);
   CGContextEndTransparencyLayer(g);end();
 }
 if(T>166.3){
   for(int k=0;k<3;k++){
     double p=sat((T-166.3-k*.52)/5.7);
     if(p<=0)continue;
     double x=615-49*k+(541-11*k)*p;
     push();alpha(sat(p*8));CGContextBeginTransparencyLayer(g,nullptr);
     walker(x,hill(x)-3,.96-k*.07,p*14*pi,vector<C>{butter,coral,sky}[k]);
     CGContextEndTransparencyLayer(g);end();
   }
 }
 // Water arrives after the group has left, while the upper road stays dry.
 double reach=208+70*swell+526*arrive;
 for(int band=0;band<2;band++){
   double y=621-86*arrive+band*10;
   path(-2,y);
   for(int x=0;x<=reach;x+=4)L(x,y+4*sin(.043*x+2*T)+.00052*max(0.,x-reach*.6)*max(0.,x-reach*.6));
   Q(reach+41,y+76,reach+222,743);L(-2,743);paint(band?0x277abb:0xa7e9f6);
   for(int j=0;j<14;j++){
     double x=fmod(94*j+37*T,reach-60),b=y+35+109*jitter(j+34);
     line(x,b,x+29,b,0x80cde5,4);
   }
 }
}
}
void scene(){
 if(T<30)return benefit::intro();
 if(T<80.97)return benefit::science();
 if(T<111.2)return benefit::scan();
 if(T<137.5)return benefit::reading();
 if(T<173.93)return benefit::river();
 if(T<178.67)return benefit::recap();
 closeLesson({"The big upside is happening today."},{"AI is already accelerating work","that protects and improves lives."},181.03);
}
