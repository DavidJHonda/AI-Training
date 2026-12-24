// Start Smarter — original animated lesson series
#include <CoreGraphics/CoreGraphics.h>
#include <CoreText/CoreText.h>
#include <cstdio>
#include <string>
#include <map>
#include <vector>
#include <cmath>
#include <algorithm>
#include <cstdint>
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
enum Face{BOLD,HEAVY,COND,SERIF,FAT,MONO,ITAL,BOOK,POSTER,HAND,ZH};
const char* names[]={"AvenirNext-Bold","AvenirNext-Heavy","AvenirNextCondensed-Heavy","Georgia-BoldItalic","Futura-Bold","Menlo-Bold","AvenirNext-HeavyItalic","Georgia-Bold","Futura-CondensedExtraBold","Noteworthy-Bold","PingFangSC-Semibold"};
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
#include "art.h"
string songs[]={"Blinding Lights","Levitating","As It Was","Shake It Off"},artist[]={"The Weeknd","Dua Lipa","Harry Styles"};

#include "comparison-edit.h"
void bottle(double x,double y,double s,double a,C c=mint){
 push(x,y,s,a);rr(47,-138,68,73,30,cream,ink,8);rr(47,-138,40,47,18,ink);
 rr(0,-91,101,85,13,c,ink,6);rr(0,31,166,261,39,c,ink,8);
 rr(0,-134,119,51,13,lav,ink,7);for(int j=-4;j<=4;j++)line(j*11,-144,j*11,-127,ink,3);
 line(-59,-57,-59,116,white,8);rr(0,48,158,128,5,blue,ink);
 path(-51,28);Q(-28,2,0,28);Q(28,54,51,28);stroke(mint,10);txt("REFILL",0,77,36,white,COND,134);
 end();
}

void press(double x,double y,double s,double z,bool run){
 push(x,y,s);double p=run?.5-.5*cos(4.4*z):0;
 rr(0,173,432,44,6,0x994633,ink,7);
 for(int i:{-1,1}){rr(i*161,0,45,397,5,0xc25e38,ink,6);line(i*161-10,-180,i*161-10,146,peach,6);rr(i*161,175,74,58,6,gold,ink,6);}
 rr(0,-136,434,55,4,0x9b452f,ink,7);
 push(0,53*p);rr(0,-88,47,221,5,butter,ink,6);for(int i=-5;i<=4;i++)line(-19,i*17-88,19,i*17-102,ink,5);
 push(0,-48,1,-11+18*p);line(-202,0,202,0,ink,17);dot(190,0,17,coral,ink);dot(-190,0,17,coral,ink);end();
 rr(0,32,250,33,4,peach,ink,6);rr(0,59,201,21,2,dark,ink,6);end();
 rr(0,142,260,24,3,peach,ink,6);rr(0,124,239,12,1,cream,ink,4);end();
}
void poster(double x,double y,double s,double a,double p){
 push(x,y,s,a);label(0,0,246,304,5,cream);
 rr(0,-7,220,257,2,blue);
 dot(0,-9,77*p,butter);
 if(p>.3){path(-110,67);L(-44,0);L(12,48);L(54,19);L(110,57);L(110,123);L(-110,123);paint(mint,ink,4);}
 if(p>.65){title("LIVE",0,-82,65,white,HEAVY);txt("FRIDAY",0,89,36,ink,HEAVY);}
 end();
}
void mac(double x,double y,double s,double p){
 push(x,y,s);label(0,0,381,387,26,cream,6,11);rr(0,-30,332,267,21,dark,ink);rr(0,-30,304,241,13,teal);
 rr(91,148,113,11,4,ink);dot(-135,144,11,coral,ink,4);rr(0,201,326,24,5,peach,ink);
 if(p>0)poster(0,-27,.68,0,p);cursor(65+34*p,-62+71*p,.7);end();
}

void pizza(double x,double y,double s,double a){
 push(x,y,s,a);dot(0,10,147,ink);dot(0,0,151,0xe69346,ink,7);dot(0,0,127,coral,ink,4);dot(0,0,116,butter);
 for(int i=0;i<8;i++){push(0,0,1,i*45);line(0,0,0,-150,ink,4);dot(33,-84,17,russet,ink,3);oval(14,-46,8,13,teal,ink,2);end();}end();
}
void bubble(double x,double y,double w,string s,C c,double start){
 if(T<start)return;enter(x,y,start);balloon(0,0,w,s,c,34);end();
}

#include "editorial.h"
#include "detail.h"
int main(int argc,char**argv){
 int w=atoi(argv[1]),h=w*9/16;vector<unsigned char>pixels(w*h*4);auto cs=CGColorSpaceCreateDeviceRGB();g=CGBitmapContextCreate(pixels.data(),w,h,8,w*4,cs,kCGBitmapByteOrder32Little|(unsigned)kCGImageAlphaNoneSkipFirst);
 CGContextScaleCTM(g,w/1280.,w/1280.); CGContextTranslateCTM(g,0,720);CGContextScaleCTM(g,1,-1);CGContextSetLineCap(g,kCGLineCapRound);CGContextSetLineJoin(g,kCGLineJoinRound);
 vector<int8_t>grain(w*h);unsigned r=121;for(int i=0;i<w*h;i++){r=r*1664525+1013904223;grain[i]=(int((r>>24)+(r>>16&255))-255)*.013;}
 auto provider=CGDataProviderCreateWithFilename((string(argv[5])+".png").c_str());
 if(!provider)return 2;
 auto bar=CGImageCreateWithPNGDataProvider(provider,nullptr,false,kCGRenderingIntentDefault);
 CGDataProviderRelease(provider);
 if(!bar)return 2;
 int frames=atoi(argv[3]);double fps=atof(argv[4]);
 for(int i=0;i<frames;i++){T=atof(argv[2])+i/fps;push();detail(atoi(argv[5]));end();
 push(0,80);CGContextScaleCTM(g,1,-1);
 CGContextSetInterpolationQuality(g,kCGInterpolationHigh);
 CGContextDrawImage(g,CGRectMake(0,0,1280,80),bar);end();CGContextFlush(g);
 for(int j=w*(h/9);j<w*h;j++){int n=grain[j];for(int k=0;k<3;k++){int v=pixels[j*4+k]+n;pixels[j*4+k]=min(255,max(0,v));}}
 if(fwrite(pixels.data(),w*4,h,stdout)!=h)return 1;
 }
 CGImageRelease(bar);
}
