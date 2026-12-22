// The Lunch Counter — original vector animation for What's an LLM?
#include <CoreGraphics/CoreGraphics.h>
#include <CoreText/CoreText.h>
#include <cstdio>
#include <string>
#include <map>
#include <vector>
#include <cmath>
#include <algorithm>
#include <cstdint>
#include "work/timing.h"
using namespace std;
using C=unsigned;
constexpr C ink=0x211933, cream=0xfff3d8, white=0xfffcf2, butter=0xffcb42, peach=0xffad7a, coral=0xf44a3b, berry=0x9b2659, mint=0x83e2c2, teal=0x00645e, blue=0x294acd, lav=0xbeb0ff, grape=0x553194, dark=0x24203f, gold=0xf5a739, sky=0x8bd9f5;
constexpr double pi=M_PI;
thread_local CGContextRef g;
thread_local double T;
double sat(double a){return min(1.,max(0.,a));}
double q(double x){x=sat(x);return x*x*(3-2*x);}
double e(double a,double d=.5){return q((T-a)/d);}
double ease(double t){return 1-pow(1-sat(t),3);}
double ramp(double a,double d=.5){return ease((T-a)/d);}
double pop(double a,double d=.45){double f=sat((T-a)/d)-1;return 1+2.55*f*f*f+1.55*f*f;}
double beat(double a,double d=.35){return sin(sat((T-a)/d)*pi);}
double mix(double a,double b,double p){return a+(b-a)*p;}
double jitter(int s){double n=sin(s*398.23+912.5)*5325.567;return n-floor(n);}
void fill(C c){CGContextSetRGBFillColor(g,(c>>16)/255.,(c>>8&255)/255.,(c&255)/255.,1);}
void pen(C c,double w){CGContextSetRGBStrokeColor(g,(c>>16)/255.,(c>>8&255)/255.,(c&255)/255.,1);CGContextSetLineWidth(g,w);}
void alpha(double a){CGContextSetAlpha(g,sat(a));}
void push(double x=0,double y=0,double s=1,double angle=0,double sy=0){CGContextSaveGState(g);CGContextTranslateCTM(g,x,y);if(angle)CGContextRotateCTM(g,angle*pi/180);CGContextScaleCTM(g,max(s,.0001),sy?max(.0001,sy):max(.0001,s));}
void end(){CGContextRestoreGState(g);}
void path(double x,double y){CGContextBeginPath(g);CGContextMoveToPoint(g,x,y);}
void L(double x,double y){CGContextAddLineToPoint(g,x,y);}
void Q(double x,double y,double a,double b){CGContextAddQuadCurveToPoint(g,x,y,a,b);}
void B(double x,double y,double a,double b,double c,double d){CGContextAddCurveToPoint(g,x,y,a,b,c,d);}
void paint(C c,C edge=0,double w=5){CGContextClosePath(g);fill(c);if(edge)pen(edge,w);CGContextDrawPath(g,edge?kCGPathFillStroke:kCGPathFill);}
void stroke(C c=ink,double w=5){pen(c,w);CGContextStrokePath(g);}
void line(double x,double y,double a,double b,C c=ink,double w=5){path(x,y);L(a,b);stroke(c,w);}
void rect(double x,double y,double w,double h,C c){fill(c);CGContextFillRect(g,CGRectMake(x,y,w,h));}
void rr(double x,double y,double w,double h,double r,C c,C edge=0,double k=5){
 r=min(r,min(w,h)/2);auto p=CGPathCreateWithRoundedRect(CGRectMake(x-w/2,y-h/2,w,h),r,r,nullptr);CGContextAddPath(g,p);CGPathRelease(p);paint(c,edge,k);}
void oval(double x,double y,double w,double h,C c,C edge=0,double k=5){CGContextAddEllipseInRect(g,CGRectMake(x-w,y-h,2*w,2*h));paint(c,edge,k);}
void dot(double x,double y,double r,C c,C edge=0,double k=5){oval(x,y,r,r,c,edge,k);}
void label(double x,double y,double w,double h,double r,C c,double border=4,double shadow=6){rr(x+shadow,y+shadow,w,h,r,ink,ink,border);rr(x,y,w,h,r,c,ink,border);}
enum Face{BOLD,HEAVY,COND,SERIF,FAT,MONO,ITAL,BOOK,POSTER};
const char* names[]={"AvenirNext-Bold","AvenirNext-Heavy","AvenirNextCondensed-Heavy","Georgia-BoldItalic","Futura-Bold","Menlo-Bold","AvenirNext-HeavyItalic","Georgia-Bold","Futura-CondensedExtraBold"};
struct Text{CTLineRef l;CGRect b;};
thread_local map<string,Text>cache;
Text typeset(string s,int f){
 string key=to_string(f)+s;if(cache.count(key))return cache[key];
 auto nm=CFStringCreateWithCString(0,names[f],kCFStringEncodingUTF8);auto font=CTFontCreateWithName(nm,100,0);CFRelease(nm);
 const void*ks[]={kCTFontAttributeName,kCTForegroundColorFromContextAttributeName};const void*vs[]={font,kCFBooleanTrue};
 auto at=CFDictionaryCreate(0,ks,vs,2,&kCFTypeDictionaryKeyCallBacks,&kCFTypeDictionaryValueCallBacks);
 auto str=CFStringCreateWithCString(0,s.c_str(),kCFStringEncodingUTF8);auto st=CFAttributedStringCreate(0,str,at);auto l=CTLineCreateWithAttributedString(st);auto b=CTLineGetBoundsWithOptions(l,kCTLineBoundsUseGlyphPathBounds);
 CFRelease(st);CFRelease(str);CFRelease(at);CFRelease(font);return cache[key]={l,b};
}
double tw(string s,double z,int f=BOLD){return typeset(s,f).b.size.width*z/100;}
void txt(string s,double x,double y,double size,C c=ink,int f=BOLD,double maxwidth=0,double align=.5){
 if(s.empty()||size<.3)return;auto [l,b]=typeset(s,f);double z=size/100;if(maxwidth>0)z=min(z,maxwidth/b.size.width);
 push(x,y,z);CGContextScaleCTM(g,1,-1);fill(c);CGContextSetTextMatrix(g,CGAffineTransformIdentity);CGContextSetTextPosition(g,-b.origin.x-b.size.width*align,-b.origin.y-b.size.height*.5);CTLineDraw(l,g);end();
}
void title(string s,double x,double y,double size,C c=cream,int f=HEAVY,double maxw=0){txt(s,x+5,y+7,size,ink,f,maxw);txt(s,x,y,size,c,f,maxw);}
void tag(string s,double x,double y,double z=22,C bg=butter,double a=-3){push(x,y,1,a);label(0,0,tw(s,z,HEAVY)+40,z+25,10,bg,3,4);txt(s,0,0,z,ink,HEAVY);end();}
void spark(double x,double y,double r,C c=cream,double a=0){if(r<.4)return;push(x,y,r,a);path(0,-1);Q(.1,-.12,.81,0);Q(.1,.12,0,1);Q(-.1,.12,-.81,0);Q(-.1,-.12,0,-1);paint(c);end();}
void shine(double x,double y,double r,C c=butter){for(int i=0;i<5;i++){double a=2*pi*i/5+.3; spark(x+cos(a)*r,y+sin(a)*r*.87,12+10*sin(3.8*T+2*i),c,12*sin(3*T+i));}}
void burst(double x,double y,double a,double r,C c=cream,int n=11){if(T<a||T>a+.8)return;double p=ramp(a,.8);for(int i=0;i<n;i++){double b=i*2*pi/n+.2;push(x,y,1,b*180/pi);line(.5*r+.52*r*p,0,(.5+.52*p+.29*beat(a,.8))*r,0,c,7*(1-p)+.15);end();}}
void arrow(double x,double y,double dx,double dy,C c=ink,double w=6){push(x,y,1,atan2(dy,dx)*180/pi);double d=hypot(dx,dy);line(0,0,d,0,c,w);path(d-2.5*w,-2.3*w);L(d,0);L(d-2.5*w,2.3*w);stroke(c,w);end();}
void checks(double y,double z,C a,C b,int n=2){rect(-2,y,1284,z*n,a);for(int i=0;i<n;i++)for(int j=-1;j<1280/z+2;j++)if((i+j)%2==0)rect(j*z,y+i*z,z,z,b);}
void bg(C c,int mode=0,C second=cream){
 rect(0,0,1280,720,c);
 if(mode==1){push();alpha(.063);for(int i=0;i<32;i++){push(650,350,1,i*11.25+T*1.65);path(0,0);L(1000,0);L(1000,94);paint(second);end();}end();}
 if(mode==2){push();alpha(.13);for(int i=0;i<23;i++)line(64*i,0,64*i,720,second,1.6);for(int i=0;i<13;i++)line(0,64*i,1280,64*i,second,1.6);end();}
 if(mode==3){push();alpha(.085);for(int i=0;i<18;i++)rect(i*80,0,40,720,second);for(int i=0;i<10;i++)rect(0,i*80,1280,40,second);end();}
}
void brand(bool light=true){return;
 C c=light?cream:ink;
 push(54,44,1,T*8);for(int i=0;i<8;i++){push(0,0,1,45*i);line(0,-8,0,-17,light?butter:ink,4);end();}dot(0,0,6,light?butter:ink);end();
 txt("BE SMARTER THAN THE TOOL",86,44,20,c,COND,0,0);txt("WHAT’S AN LLM?",1238,44,18,c,HEAVY,0,1);}
void face(double x,double y,double s,double look=0,bool smile=true){
 push(x,y,s);double blink=(fmod(T+.19,3.75)<.115)?.11:1;
 for(int i:{-1,1}){oval(29*i,0,7,13*blink,ink);if(blink==1)dot(29*i+2+look,-5,2.4,white);oval(i*41,15,9,4,0xfd8774);}
 if(smile){path(-13,9);Q(0,29,13,9);stroke(ink,4.7);}else oval(0,12,6,8,ink);end();}
#include "labels.h"
void jar(double x,double y,double s,bool jelly=false,double a=0,bool eyes=true){
 if(s<.001)return;push(x,y,s,a);C body=jelly?0x881850:0xbf6023,hi=jelly?0xdb437f:0xf59b38,lid=jelly?0x8254cf:coral;
 rr(0,-107,146,56,10,cream,ink,6);rr(0,12,192,232,37,body,ink,7);rr(-10,2,168,213,33,hi);
 rr(0,-123,178,51,12,lid,ink,7);for(int i=-5;i<=5;i++)line(14*i,-136,14*i,-112,ink,2.6);
 line(-68,-141,49,-141,cream,4);path(-77,-61);Q(-76,-84,-56,-85);stroke(cream,7);line(-76,84,-72,93,cream,6);
 rr(0,10,191,131,9,cream,ink,5);rect(-91,-46,182,9,jelly?lav:butter);rect(-91,57,182,9,jelly?lav:butter);
 if(eyes)ingredient(jelly);
 if(jelly)txt("Jelly",0,eyes?31:7,eyes?41:67,berry,SERIF,158);
 else{txt("Peanut",0,eyes?23:-12,eyes?27:41,ink,HEAVY,158);txt("Butter",0,eyes?46:27,eyes?27:41,ink,HEAVY,158);}
 end();}
void banana(double x,double y,double s,double a=0){
 if(s<.001)return;push(x,y,s,a);path(-141,-14);B(-94,32,38,56,84,-77);L(80,-104);L(100,-110);L(111,-74);B(154,58,-8,176,-149,1);paint(butter,ink,7);
 path(-121,6);Q(20,102,95,-53);stroke(0xe38f19,11);path(-36,15);Q(36,9,71,-42);stroke(cream,6);
 line(-147,1,-140,-11,ink,10);line(81,-110,98,-114,ink,11);end();}
void bread(double y,C c,C top){push(0,y);path(-157,-2);L(-157,25);Q(-158,38,-140,44);L(-10,93);Q(0,98,16,92);L(146,33);Q(160,28,158,8);L(157,-13);paint(c,ink,6);
 path(-155,7);Q(-170,-9,-138,-23);L(-44,-67);Q(4,-91,46,-69);L(143,-26);Q(174,-8,145,7);L(12,66);Q(0,71,-13,66);L(-144,15);paint(top,ink,6);end();}
void sandwich(double x,double y,double s,double spread=0,bool pbj=false,double a=0){
 if(s<.001)return;push(x,y,s,a);bread(42,0xc97835,0xffd883);bread(15-spread*.26,0x994b1f,0xef9d48);
 if(pbj)bread(-10-spread*.57,berry,0xd74370);
 else for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++){double x=i*47+j*42,y=-26-spread*.57+i*21-j*21;oval(x,y+7,37,20,0xf6b538,ink,4);oval(x,y,37,19,cream,ink,4);oval(x,y,12,6,butter);}
 bread(-58-spread,0xc97835,0xffe1a0);for(int i=0;i<13;i++)oval(152*jitter(i)-76,-98+73*jitter(i+15)-spread,4,2.6,0xe6aa58);
 end();}
void gear(double x,double y,double s,double a,C color=butter){
 push(x,y,s,a);for(int i=0;i<12;i++){push(0,0,1,30*i);rr(0,-81,26,41,5,color,ink,6);end();}
 dot(0,0,84,color,ink,5);for(int i=0;i<12;i++){push(0,0,1,30*i);rect(-10,-90,20,17,color);end();}
 dot(0,0,53,ink);dot(0,0,42,cream);dot(0,0,21,ink);dot(0,0,12,coral);end();}
void page(double x,double y,double s,double a,C c=cream,bool code=false){
 push(x,y,s,a);rr(0,0,132,164,9,c,ink,5);rect(-47,-59,68,14,code?mint:coral);
 for(int i=0;i<6;i++)line(-46+(code?i%3*10:0),-26+16*i,42-22*(i%2),-26+16*i,code?cream:ink,5);end();}
void star(double x,double y,double r,double a=0){push(x,y,r/100,a);path(0,-100);for(int i=1;i<10;i++){double b=pi*i/5;double d=i%2?52:100;L(d*sin(b),-d*cos(b));}paint(butter,ink,5);face(0,-4,.79);end();}
void pencil(double x,double y,double s,double a){
 push(x,y,s,a);label(0,-145,42,225,3,butter,4,3);rect(-16,-253,9,218,cream);rr(0,-277,42,38,8,coral,ink,5);rr(0,-253,44,23,2,mint,ink,4);
 path(-21,-32);L(0,10);L(21,-32);paint(peach,ink,4);path(-7,-3);L(0,10);L(7,-3);paint(ink);end();}
#include "scenes.h"
#include "render.h"
