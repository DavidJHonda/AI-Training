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
double pop(double a,double d=.45){return ramp(a,d);}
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
void arrow(double x,double y,double dx,double dy,C c=ink,double w=6){push(x,y,1,atan2(dy,dx)*180/pi);double d=hypot(dx,dy);line(0,0,d,0,c,w);path(d-2.5*w,-2.3*w);L(d,0);L(d-2.5*w,2.3*w);stroke(c,w);end();}
void checks(double y,double z,C a,C b,int n=2){rect(-2,y,1284,z*n,a);for(int i=0;i<n;i++)for(int j=-1;j<1280/z+2;j++)if((i+j)%2==0)rect(j*z,y+i*z,z,z,b);}
void bg(C c,int mode=0,C second=cream){
 rect(0,0,1280,720,c);
 if(mode==1){push();alpha(.058);for(int i=-10;i<24;i++)line(84*i,720,84*i+480,0,second,26);end();}
 if(mode==2){push();alpha(.13);for(int i=0;i<23;i++)line(64*i,0,64*i,720,second,1.6);for(int i=0;i<13;i++)line(0,64*i,1280,64*i,second,1.6);end();}
 if(mode==3){push();alpha(.085);for(int i=0;i<18;i++)rect(i*80,0,40,720,second);for(int i=0;i<10;i++)rect(0,i*80,1280,40,second);end();}
}
#include "labels.h"
void jar(double x,double y,double s,bool jelly=false,double a=0,bool illustrated=true){
 if(s<.001)return;push(x,y,s,a);C body=jelly?0x881850:0xbf6023,hi=jelly?0xdb437f:0xf59b38,lid=jelly?0x8254cf:coral;
 rr(0,-107,146,56,10,cream,ink,6);rr(0,12,192,232,37,body,ink,7);rr(-10,2,168,213,33,hi);
 rr(0,-123,178,51,12,lid,ink,7);for(int i=-5;i<=5;i++)line(14*i,-136,14*i,-112,ink,2.6);
 line(-68,-141,49,-141,cream,4);path(-77,-61);Q(-76,-84,-56,-85);stroke(cream,7);line(-76,84,-72,93,cream,6);
 rr(0,10,191,131,9,cream,ink,5);rect(-91,-46,182,9,jelly?lav:butter);rect(-91,57,182,9,jelly?lav:butter);
 if(illustrated)ingredient(jelly);
 if(jelly)txt("Jelly",0,illustrated?31:7,illustrated?41:67,berry,SERIF,158);
 else{txt("Peanut",0,illustrated?23:-12,illustrated?27:41,ink,HEAVY,158);txt("Butter",0,illustrated?46:27,illustrated?27:41,ink,HEAVY,158);}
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
void pencil(double x,double y,double s,double a){
 push(x,y,s,a);label(0,-145,42,225,3,butter,4,3);rect(-16,-253,9,218,cream);rr(0,-277,42,38,8,coral,ink,5);rr(0,-253,44,23,2,mint,ink,4);
 path(-21,-32);L(0,10);L(21,-32);paint(peach,ink,4);path(-7,-3);L(0,10);L(7,-3);paint(ink);end();}

void revision(int){
 bg(cream,3,0xc76e39);
 double split=e(80.46,.74);double slide=138*split;
 txt("Peanut butter and",364,342-slide,63,ink,HEAVY,625);
 if(T>78.58){push(763,342-slide,ramp(78.58));arrow(-56,0,109,0,ink,8);end();}
 if(T>=79.78){push(1024,337-slide,pop(79.78),-4);jar(-102,0,.55,true,-7);txt("jelly",82,0,69,berry,SERIF);end();}
 if(T>80.52){
 line(70,325,1210,325,0xc9af8c,3);
 push(0,560*(1-ramp(80.76,.65)));
 txt("Peanut butter and",366,417,63,ink,HEAVY,625);
 if(T>82.8){push(363,517,pop(82.8,.45),-4);rr(0,0,473,98,42,butter,ink,5);banana(-126,-2,.54);txt("banana",75,1,61,ink,HEAVY);end();}
 if(T>83.53){push(763,476,ramp(83.53));arrow(-56,0,109,0,ink,8);end();}
 if(T>83.86 && T<87.95){
  double r=ramp(83.86,.26)*(1-e(87.65,.28));
  push(1025,470,r);txt("Your guess?",0,-16,52,berry,SERIF,340);line(-153,36,153,36,ink,4);end();}
 if(T>87.95){push(1020,454,pop(87.95,.5));sandwich(0,0,.58,40+31*(1-e(88.12,.61)));txt("sandwich",0,116,58,teal,SERIF,382);end();}
 end();}
 if(T>88.95){push(640,660,pop(89.0));tag("Different context, different prediction",0,0,31,mint,0);end();}}
int main(int argc,char**argv){
 int w=atoi(argv[1]),h=w*9/16;vector<unsigned char>pixels(w*h*4);auto cs=CGColorSpaceCreateDeviceRGB();g=CGBitmapContextCreate(pixels.data(),w,h,8,w*4,cs,kCGBitmapByteOrder32Little|(unsigned)kCGImageAlphaNoneSkipFirst);
 CGContextScaleCTM(g,w/1280.,w/1280.); CGContextTranslateCTM(g,0,720);CGContextScaleCTM(g,1,-1);CGContextSetLineCap(g,kCGLineCapRound);CGContextSetLineJoin(g,kCGLineJoinRound);
 vector<int8_t>grain(w*h);unsigned r=121;for(int i=0;i<w*h;i++){r=r*1664525+1013904223;grain[i]=(int((r>>24)+(r>>16&255))-255)*.019;}
 auto provider=CGDataProviderCreateWithFilename((string(argv[5])+".png").c_str());
 if(!provider)return 2;
 auto bar=CGImageCreateWithPNGDataProvider(provider,nullptr,false,kCGRenderingIntentDefault);
 CGDataProviderRelease(provider);
 if(!bar)return 2;
 int frames=atoi(argv[3]);double fps=atof(argv[4]);
 for(int i=0;i<frames;i++){T=atof(argv[2])+i/fps;push();revision(atoi(argv[5]));end();
 push(0,80);CGContextScaleCTM(g,1,-1);
 CGContextSetInterpolationQuality(g,kCGInterpolationHigh);
 CGContextDrawImage(g,CGRectMake(0,0,1280,80),bar);end();CGContextFlush(g);
 for(int j=w*(h/9);j<w*h;j++){int n=grain[j];for(int k=0;k<3;k++){int v=pixels[j*4+k]+n;pixels[j*4+k]=min(255,max(0,v));}}
 if(fwrite(pixels.data(),w*4,h,stdout)!=h)return 1;
 }
 CGImageRelease(bar);
}
