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
void heading(string s,C c=navy){
 if(s.empty())return;
 txt(s,640,145,44,c,HEAVY,1160);}
void top(string title,string unused="",C c=navy,C back=fog){
 bg(back);
 if(title=="Trip chat" || title=="Study chat" || title=="Summer business" || title=="Thinking about college")return;
 heading(title,(back==0x123d40||back==0x152d49||back==0x162b42)?white:navy);}
void frame(string label,string sub){
 bg(fog);heading(label);rr(316,420,592,484,25,sheet);}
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
#include "chat.h"
 void revision(int i){comparison();}
