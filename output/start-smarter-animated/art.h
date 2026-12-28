#include "points.h"
const C sea=0x00685e,russet=0xb6363f,rose=0xff98ab,plum=0x452885,ice=0xe5f3ff,smoke=0x58516b;
C accents[]={butter,mint,lav,peach,sky,rose};
void clip(double x,double y,double w,double h){CGContextClipToRect(g,CGRectMake(x,y,w,h));}
string type(string s,double t,double dur){return s.substr(0,(size_t)round(s.size()*sat((T-t)/dur)));}
void tick(double x,double y,double s=1,C c=teal){push(x,y,s);path(-15,0);L(-5,11);L(17,-13);stroke(c,8);end();}
void cross(double x,double y,double s=1,C c=russet){push(x,y,s);line(-13,-13,13,13,c,8);line(13,-13,-13,13,c,8);end();}
void enter(double x,double y,double t,double a=0,double s=1){double p=pop(t,.41);push(x,y+24*(1-p),s*(.88+.12*p),a);alpha(p);}
void pencil(double x,double y,double s=1,double a=28){
 push(x,y,s,a);rr(0,-151,29,50,10,coral,ink,4);rr(0,-84,29,120,2,butter,ink,4);line(6,-132,6,-29,gold,7);line(-7,-129,-7,-34,white,3);
 rr(0,-140,32,21,2,mint,ink,4);path(-15,-26);L(0,2);L(15,-26);paint(peach,ink,4);path(-6,-10);L(0,2);L(6,-10);paint(ink);end();
}
void glass(double x,double y,double s=1,double a=-39){
 push(x,y,s,a);rr(0,102,31,118,11,ink);rr(0,119,22,75,8,coral,ink,4);dot(0,0,72,butter,ink,6);dot(0,0,57,sky,ink,5);
 path(-38,-5);Q(-35,-29,-11,-37);stroke(white,9);end();
}
void cog(double x,double y,double s,C c,double a){
 push(x,y,s,a);for(int i=0;i<10;i++){push(0,0,1,i*36);rr(0,66,26,32,3,c,ink,6);end();}
 dot(0,0,64,c,ink,6);for(int i=0;i<10;i++){push(0,0,1,i*36);rr(0,62,20,12,0,c);end();}
 dot(0,0,34,white,ink,5);dot(0,0,14,ink);end();
}
void page(double x,double y,double s,C c=white,double a=0,double p=1){
 push(x,y,s,a);label(0,0,128,163,7,c,5,4);line(-41,-55,9,-55,coral,8);
 for(int j=0;j<6;j++){double k=sat(p*6-j);if(k>0)line(-41,-30+16*j,-41+k*(j==5?42:j==2?69:82),-30+16*j,ink,5);}end();
}
void notebook(double x,double y,double w,double h,C c=white){
 label(x,y,w,h,17,c,5,9);for(int k=0;k<9;k++){double a=x+(k-4)*w/10;dot(a,y-h/2+26,8,ink);rr(a,y-h/2+5,14,55,7,mint,ink,4);}
}
void bound(double x,double y,double s,C c,string name,double a=0){
 push(x,y,s,a);label(0,0,225,266,13,c,6,7);rr(0,114,209,24,7,white,ink,4);line(-89,115,98,115,peach,3);line(-84,-128,-84,99,ink,4);rr(10,-50,158,64,4,cream,ink,4);txt(name,10,-50,29,ink,HEAVY,141);end();
}
void cursor(double x,double y,double s=1){
 push(x,y,s);path(0,0);L(4,59);L(18,45);L(32,73);L(46,65);L(32,39);L(54,34);paint(white,ink,5);end();
}
void window(double x,double y,double w,double h,string name,C c=white){
 label(x,y,w,h,22,c,5,8);line(x-w/2+2,y-h/2+61,x+w/2-2,y-h/2+61,ink,4);
 for(int i=0;i<3;i++)dot(x-w/2+29+26*i,y-h/2+30,8,i==0?coral:i==1?butter:mint,ink,2.7);
 txt(name,x+31,y-h/2+31,27,ink,HEAVY,w-204);
}
void balloon(double x,double y,double w,string text,C c=white,double z=36){
 label(x,y,w,z+48,20,c,4,5);txt(text,x,y,z,c==blue||c==grape||c==ink||c==sea?white:ink,HEAVY,w-36);
}
void lead(string a,string b,double x=325,double y=344,double w=535,double z=74){
 push(x,y,1,-3);title(a,0,-z*.57,z,cream,HEAVY,w);title(b,0,z*.64,z+2,butter,SERIF,w);end();
}
void head(string s,double y=166,double z=62){title(s,640,y,z,cream,HEAVY,1154);}
void strike(double x,double y,double w,double t,C c=coral){if(T>=t)line(x-w*.5,y+6,x-w*.5+w*ramp(t,.4),y+6-13*ramp(t,.4),c,8);}
// A supporting action belongs to the current teaching point.
void supportRow(double x,double y,double w,double t,const string &s,double z=36){
 if(T<t)return;
 enter(x,y,t);label(0,0,w,86,15,white);
 tick(-w*.5+47,0,1.03,teal);
 txt(s,-w*.5+89,0,z,ink,HEAVY,w-115,0);end();
}
void lineUp(double x,double y,double w,double t,string s,int n,C c=butter,double z=36){
 if(T<t)return;enter(x,y,t);label(0,0,w,86,15,white);dot(-w*.5+48,0,28,c,ink,4);txt(to_string(n),-w*.5+48,0,31,ink,HEAVY);txt(s,-w*.5+98,0,z,ink,HEAVY,w-125,0);end();
}
void reveal(string s,double x,double y,double w,double t,C c=butter,double a=-2,double z=43){
 if(T<t)return;push(x,y,pop(t,.33),a);label(0,0,w,z+51,14,c,4,6);txt(s,0,0,z,ink,HEAVY,w-42);end();
}
void pulse(double x,double y,double s,C c){
 for(int j=-5;j<=5;j++){double k=sin(6*T+j*.65);rr(x+j*18*s,y,11*s,(19+pow(k,2)*(117-18*abs(j)))*s,5*s,c);}
}
void bars(double x,double y,double s,double p){
 push(x,y,s);for(int j=0;j<4;j++){double h=(38+31*j)*ease(p*3-.54*j)+1;rr(-82+55*j,61-h/2,40,h,6,accents[j],ink,4);}line(-119,63,116,63,ink,6);end();
}
void globe(double x,double y,double s){
 push(x,y,s);dot(0,0,96,sky,ink,6);for(int j:{-1,1}){path(j*5,-94);Q(j*96,0,j*5,94);stroke(ink,4);line(-82,44*j,82,44*j,ink,4);}line(-95,0,95,0,ink,4);line(0,-96,0,96,ink,4);end();
}
void ring(double x,double y,double rx,double ry,double t,C c=coral,double duration=.69){
 if(T<=t)return;push(x,y,1,-4);path(rx,0);for(int k=1;k<=round(80*e(t,duration));k++)L(rx*cos(k*pi/39),ry*sin(k*pi/39));stroke(c,7);end();
}
void wipeText(string a,string b,double t,C c=dark){
 bg(c,2);push(640,352,1+.035*e(t,4),-2);title(a,0,-64,76,white,HEAVY,1110);if(T>t+.72){push(0,61,pop(t+.72));label(0,0,min(1144.,tw(b,67,SERIF)+103),134,18,butter);txt(b,0,0,67,ink,SERIF,1070);end();}end();
}
void face(double x,double y,double s,C shirt,C hair,C skin){
 push(x,y,s);path(-91,106);Q(-95,47,-29,40);L(29,40);Q(95,47,91,106);paint(shirt,ink,5);rr(0,33,43,54,12,skin,ink);oval(0,-21,55,66,skin,ink,5);
 path(-55,-2);B(-79,-62,-45,-109,5,-94);B(54,-116,75,-67,53,-16);L(37,-48);Q(-12,-35,-30,-57);L(-48,0);paint(hair,ink);
 for(int j:{-1,1}){oval(j*21,-16,4,7,ink);line(j*26,-31,j*15,-32,ink,4);}
 path(1,-14);L(-5,0);L(2,0);stroke(ink,3);path(-12,15);Q(1,21,13,13);stroke(ink,3.5);end();
}
void routeLine(double x,double y,double dx,double dy,double t,double dur,C c=butter){
 if(T<t)return;double p=e(t,dur);if(p>.08)arrow(x,y,dx*p,dy*p,c,6);
}
