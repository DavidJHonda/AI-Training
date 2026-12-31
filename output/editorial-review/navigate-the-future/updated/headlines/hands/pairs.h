// Five pairs, one fixed reading order. Timing here uses the short-pause cut's clock.
namespace inhand {
void ticks(double x,double y,double p,C c=butter){
 for(int i=0;i<3;i++){push(x,y,1,-36+36*i);
 line(0,-6,0,-6-32*p,c,8);end();}
}
void job(double t) {
 double a=q(t/.75),b=q((t-1.15)/.7);
 push(0,12-15*sin(pi*a),1,-7+9*a-4*b);
 rr(0,-93,103,59,15,butter,ink,8);rr(0,-91,73,32,8,ink);
 label(0,12,330,194,20,peach,7,10);
 rr(0,-32,331,104,16,0xe96a49,ink,6);
 for(int j:{-1,1}){rr(j*103,21,31,48,6,butter,ink,5);line(j*103-8,22,j*103+8,22,ink,4);}
 push(0,39,1,-7+13*b);dot(0,0,51,cream,ink,6);
 txt("?",0,-1,78,ink,HEAVY);end();end();
}
void books(double t){
 for(int j=0;j<3;j++){
  double p=ease((t-.36*j)/.56);
  push((1-p)*(j%2?-31:36),87-j*76-8*(1-p),1,(j-1)*2);
  C c=vector<C>{lav,peach,butter}[j];
  label(0,0,335-17*j,70,12,c,6,7);
  if(j==1){rr(12,0,275,42,5,cream,ink,4);for(int i:{-1,1})line(-108,i*7,130,i*7,0xb08671,2);}
  else{for(int k:{-1,1})for(int z:{-5,5})line(k*(130-j*9)+z,-29,k*(130-j*9)+z,29,ink,4);
  txt(j?"Physics":"Design",0,0,37,ink,SERIF);}
  end();
 }
 double p=ease((t-1.4)/.65);
 push(101,-80,1,-6);
 path(-18,0);L(18,0);L(18,8+56*p);L(0,43*p);L(-18,8+56*p);paint(0xe64e39,ink,4);end();
 if(t>1.97)ticks(154,-88,sin(sat((t-1.97)/.85)*pi));
}
void speed(double t){
 push(0,83,1,0);
 path(-177,0);B(-177,-237,177,-237,177,0);L(177,18);L(-177,18);paint(cream,ink,7);
 path(-153,0);B(-153,-204,153,-204,153,0);paint(navy,ink,4);
 for(int j=0;j<15;j++){push(0,0,1,-82+j*164./14);
 line(0,-136,0,j%2?-121:-106,j>10?coral:j>6?butter:mint,10);end();}
 push(0,0,1,-66+128*q(t/1.55)+4*sin(12*t)*sat(t)*sat((2.6-t)*2));path(-14,4);L(0,-122);L(14,4);paint(peach,ink,4);end();
 dot(0,0,26,butter,ink,5);end();
}
void toolset(double t){
 double p=q(t/.7),b=q((t-.58)/.75);
 // Pencil, ruler and wrench emerge from the tool caddy.
 push(-77,-40-27*p,.84,-4-20*p);press36::pencilTip(0,-87,90);end();
 push(63,-37-34*b,1,7+17*b);rr(0,24,66,193,7,lav,ink,5);
 for(int i=0;i<8;i++)line(-31,-56+i*19,i%2?-17:-4,-56+i*19,ink,4);end();
 push(0,-22-34*q((t-1)/.6),1,-8+12*q((t-1)/.6));
 rr(0,71,38,163,14,sky,ink,6);
 path(-14,5);Q(-70,-25,-24,-69);L(-20,-34);L(11,-23);L(29,-39);L(25,-71);Q(77,-23,17,5);paint(sky,ink,6);end();
 label(0,64,265,117,14,0xe96140,6,8);rr(0,21,285,35,9,peach,ink,6);
 rr(0,80,86,62,13,cream,ink,4);
 double v=ease((t-1.65)/.55);
 if(v>0){path(-20,79);L(-5,94);L(-5+29*v,94-31*v);stroke(teal,10);}
}
void pages(double t){
 for(int j=0;j<5;j++){
  double p=ease((t-j*.24)/.5);
  push((j-2)*(11+38*p),10*(j-2)*(j-2)-15-14*sin(p*pi),.86,(j-2)*(1+8*p));
  label(0,0,170,221,8,j==4?cream:j%2?lav:sky,6,7);
  for(int r=0;r<6;r++)line(-51,-69+r*27,r==5?7:52,-69+r*27,r?navy:coral,r?7:13);
  end();
 }
}
void idea(double t){
 double p=q((t-.52)/.54);
 for(int i=-3;i<=3;i++){
  push(0,-25,1,i*34);
  if(p>0)line(0,-110,0,-110-p*(28+9*sin(pi*sat(t-1))),butter,9);end();}
 push(0,0,1,-8+8*p);
 path(-42,66);B(-44,25,-95,31,-95,-31);B(-95,-158,95,-158,95,-31);B(95,31,44,25,42,66);paint(p>.45?butter:cream,ink,7);
 path(-16,69);L(-34,-26);L(0,1);L(34,-26);L(16,69);stroke(ink,6);
 path(-65,-44);Q(-57,-74,-32,-80);stroke(white,11);
 dot(0,104,24,ink);for(int j=0;j<3;j++)rr(0,65+j*18,104-j*9,21,10,mint,ink,5);end();
}
void talk(double t){
 for(int i=0;i<3;i++){
  double p=ease((t-i*.45)/.48);
  push((i==1?59:-49)+(i==1?1:-1)*22*(1-p),-88+86*i,.92+.08*p, i==1?4:-5);
  C c=vector<C>{cream,lav,peach}[i];
  label(0,0,235,84,32,c,5,7);
  if(i==1){txt("?",0,0,56,ink,HEAVY);}
  else for(int j=-1;j<=1;j++)dot(36*j,-10*sin(pi*sat((t-i*.45-.12*j)/.5)),10,ink);
  if(i==2){path(-80,33);L(-90,68);L(-35,35);paint(c,ink,5);line(-77,34,-41,34,c,10);}end();
 }
}
void join(double t){
 double p=ease((t-.4)/1.28);
 for(int j:{-1,1}){
  push(j*(42*(1-p)),j*26*(1-p),1,j*8*(1-p));
  if(j==-1){
   path(0,-91);L(-144,-91);L(-144,91);L(0,91);L(0,30);
   B(65,57,65,-57,0,-30);paint(butter,ink,7);
   txt("You",-76,0,43,ink,HEAVY,102);
  }else{
   path(0,-91);L(156,-91);L(156,91);L(0,91);L(0,30);
   B(65,57,65,-57,0,-30);paint(mint,ink,7);
   txt("Team",99,0,43,ink,HEAVY,100);
  }end();
 }
 if(t>1.64){double z=sin(pi*sat((t-1.64)/.72));if(z>.02)ticks(0,-100,z);}
}
void paper(double t){
 push(0,0,1,-8+8*q(t/.58));
 label(0,0,338,215,5,cream,6,9);txt("NEWS",0,-69,54,ink,HEAVY);
 line(-143,-34,143,-34,ink,5);rr(-88,27,108,87,4,lav,ink,4);
 txt("?",-88,27,69,ink,HEAVY);
 for(int j=0;j<4;j++)line(-10,-9+j*24,95+44*q((t-.14*j)/.62),-9+j*24,ink,7);
 line(-141,84,138,84,coral,8);end();
}
void plane(double t){
 double p=q(t/1.9);
 line(-193,82,-184,78,cream,5);
 for(int i=0;i<10;i++){double x=-165+i*20;if(i<=10*p)line(x,72-(x+165)*.43,x+8,68-(x+165)*.43,cream,5);}
 push(-51+122*p,30-55*p,1,-10*p);
 path(-146,-36);L(135,-63);L(-87,83);L(-70,20);paint(cream,ink,6);
 path(-70,20);L(135,-63);L(-50,44);L(-87,83);paint(lav,ink,5);
 path(-50,44);L(135,-63);L(5,104);paint(butter,ink,6);end();
}
void compare(double t){
 const double start[]={107.06,115.94,123.34,130.64,140.6};
 const double act[]={110.52,118.64,126.29,134.23,144.59};
 const Lines left[]={{"How AI changes","future jobs"},{"How quickly","AI changes"},{"How much work","AI produces"},{"How other people","use AI"},{"What the next","headline predicts"}};
 const Lines right[]={{"Go deeper in a subject","you care about."},{"Stay curious. Keep","the tools that work."},{"Practice coming up","with original ideas."},{"Choose how you use AI","and work with others."},{"Start making","something real."}};
 int j=0;while(j<4&&t>=start[j+1])++j;
 double a=t-start[j],b=t-act[j],p=q(b/.35);
 bg(0x382569,2,lav);push();clip(640,0,640,664);bg(0x00625a,2,mint);end();
 line(640,0,640,664,ink,6);
 for(int i=0;i<2;i++){
  double x=i?960:320;
  C c=i?mint:peach;
  title(i?"In your hands":"Out of your hands",x,88,57,c,HEAVY,517);
  double h=i?p:1-p;
  if(h>.01){push();alpha(h);path(x-109,134);Q(x+8,125,x+109,134);stroke(butter,7);end();}
  push(x,316,1,0);
  if(i==0){
   if(j==0)job(a);if(j==1)speed(a);if(j==2)pages(a);if(j==3)talk(a);if(j==4)paper(a);
  }else{
   if(j==0)books(b);if(j==1)toolset(b);if(j==2)idea(b);if(j==3)join(b);if(j==4)plane(b);
  }
  end();
  auto words=i?right[j]:left[j];
  for(int k=0;k<2;k++)txt(words[k],x,523+k*63,50,cream,HEAVY,558);
 }
 dot(644,92,40,ink);dot(640,88,40,butter,ink,5);txt(to_string(j+1),640,88,48,ink,HEAVY);
}
}
