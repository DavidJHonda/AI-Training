// Work With AI — original animated lesson series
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
using Lines=vector<string>;
const C navy=0x142147, sheet=0xfffcf3, fog=0xeaf0f5, jade=0x006354, jade2=0xc9f5e4, penblue=0x1940ae, pale=0xdde6ff, mark=0xffdd78, grey=0x505970, warn=0x9e2a37;
void lt(string s,double x,double y,double z=32,C col=navy,int f=BOLD,double w=1100){txt(s,x,y,z,col,f,w,0);}
void lines(Lines l,double x,double y,double w,double z=33,C col=navy,int f=BOLD,double lead=1.29){
 for(auto &s:l){lt(s,x,y,z,col,f,w);y+=lead*z;}}
void inkIn(string s,double x,double y,double w,double z,double start,double dur,C col=navy,int f=BOLD){
 if(T<start)return;push();clip(x-2,y-z,min(w,tw(s,z,f))*sat((T-start)/dur)+4,z*2);lt(s,x,y,z,col,f,w);end();}
void show(double t){double p=ramp(t,.34);push(0,(1-p)*15);alpha(p);}
void wash(double x,double y,double w,double t,C c=mark,double h=44){if(T>t)rect(x,y-h*.5,w*ramp(t,.55),h,c);}
void small(string s,double x,double y,C c=jade,double w=520){lt(s,x,y,23,c,MONO,w);}
void top(string title,string right,C c=navy,C back=fog){
 bg(back);rect(0,80,1280,77,c);
 for(int i=0;i<3;i++)rr(49+11*i,121,8,18+9*i,4,i==1?butter:mint);
 lt(title,104,119,32,white,HEAVY,745);txt(right,1236,119,24,mint,MONO,414,1);}
void frame(string label,string sub){top(label,sub);rect(0,157,624,563,sheet);rect(624,157,3,563,0xc5d0dc);}
void bar(string msg,C c=navy,C fg=cream,double size=34){rect(0,604,1280,116,c);txt(msg,640,657,size,fg,HEAVY,1190);}
void pill(string s,double x,double y,double w,C back=jade,C col=white,double z=27){rr(x,y,w,58,29,back);txt(s,x,y,z,col,HEAVY,w-26);}
void say(bool me,double y,Lines l,double t,double x=56,double w=1168,double z=34){
 show(t);double h=73+z*1.3*l.size();
 rr(x+w/2,y+h/2,w,h,21,me?pale:sheet,me?0:0xd0dbe4,2);
 small(me?"YOU":"AI",x+28,y+33,me?penblue:jade);
 lines(l,x+28,y+76,w-56,z);end();}
void progress(int i,int n,double start,double len){rect(0,152,1280,5,grey);rect(0,152,1280*(i-1+sat((T-start)/len))/n,5,butter);}
void guide(double x,double y,double w,double h,double t,C col){
 if(T<t)return;push(x,y,1+.13*(1-e(t,.42)));alpha(e(t,.32));
 for(int a:{1,-1})for(int b:{1,-1}){path(a*(w*.5-34),b*h*.5);L(a*w*.5,b*h*.5);L(a*w*.5,b*(h*.5-34));stroke(col,6);}end();}

#include "shared.h"
#if SECTION == 17
#include "inside.h"
#elif SECTION == 27
#include "traps.h"
#elif SECTION == 35
#include "future.h"
#elif SECTION == 44
#include "skills.h"
#else
#include "extra.h"
#endif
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
 for(int i=0;i<frames;i++){T=atof(argv[2])+i/fps;push();revision(atoi(argv[5]));end();
 push(0,80);CGContextScaleCTM(g,1,-1);
 CGContextSetInterpolationQuality(g,kCGInterpolationHigh);
 CGContextDrawImage(g,CGRectMake(0,0,1280,80),bar);end();
#if SECTION == 52
 txt(atoi(argv[5])==52?"AI Brain Break":"The Hanoi Rat Story",1247,40,32,white,BOLD,510,1);
#endif
 CGContextFlush(g);
 for(int j=w*(h/9);j<w*h;j++){int n=grain[j];for(int k=0;k<3;k++){int v=pixels[j*4+k]+n;pixels[j*4+k]=min(255,max(0,v));}}
 if(fwrite(pixels.data(),w*4,h,stdout)!=h)return 1;
 }
 CGImageRelease(bar);
}
