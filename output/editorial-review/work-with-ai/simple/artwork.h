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
void opener(){
 if(T<40){
 bg(fog);
 bool reveal=T>=20;
 if(reveal)heading("Same tool, different results");
 else heading("How do you work with AI?");
 for(int k:{0,1}){
  double x=42+613*k;
  double y=236+62*(1-e(6.7,.65));
  small(k?"STUDENT B":"STUDENT A",x+10,y-34);
  say(true,y,k?Lines{"Quiz me on mitosis.","Ask one question at a time."}:Lines{"Help me study.",""},6.35+k*.82,x,578,33);
  if(T>=8.72) say(false,428,k?Lines{"In which stage do chromosomes","line up in the middle of the cell?"}:Lines{"Try flashcards. Review","your notes."},8.72+.26*k,x,578,30);
  else if(T>7.68){for(int n=0;n<3;n++)dot(x+40+24*n,474,6+2*sin(T*5-n),jade);}
 }
 return;}
 bg(fog);
 say(true,196,{"Quiz me on mitosis. Ask one question at a time."},64.48);
 guide(640,274,1138,43,66.1,penblue);
 say(false,349,{"In which stage do chromosomes line up in the middle of the cell?"},68.16);
 if(T<74){inkIn("Metaphase",96,548,700,37,71.5,.9,jade,HEAVY);}
 else{show(74);rr(640,563,1168,146,20,0xfff3ce);small("CHECK YOUR CLASS NOTES",84,528);wash(78,583,1058,76.28);
 lt("In metaphase, chromosomes line up at the cell’s equator.",87,583,36,navy,BOOK,1037);if(T>77.15)tick(1167,583,ramp(77.15));end();}}
void ticket(){
 if(T<100){
 top("Three apps, overlapping skills","ONE WAY TO THINK ABOUT THEM");
 for(int j=0;j<3;j++){
 double x=233+408*j;
 rr(x,356,367,192,18,j?sheet:navy);
 txt(Lines{"ChatGPT","Claude","Gemini"}[j],x,326,43,j?navy:white,HEAVY);
 txt(Lines{"OpenAI","Anthropic","Google"}[j],x,397,30,j?grey:mint);}
 txt("Each app can do more than its nickname suggests.",640,548,36,jade,BOLD,1120);return;}

 top("Trip chat","SAMPLE TRAIN FARES");
 txt("How much is the Saturday train to Lake City?",640,185,45,navy,HEAVY,1170);
 for(int k=0;k<2;k++){
 double x=215+k*380;show(160.22+k*3.31);
 rr(x,398,337,242,18,sheet);small(k?"APP B":"APP A",x-124,323);
 bool same=T>=173.63;txt(k&&!same?"$52":"$42",x,420,80,navy,HEAVY);
 if(T>=168.3)txt(same?"Same answer":k?"Check Saturday":"Which day?",x,488,26,grey);end();}
 show(165.6);rr(1011,400,439,256,16,navy);lt("Railway fare table",825,313,29,cream,HEAVY,380);
 for(int k=0;k<2;k++){double y=391+k*76;
 bool hi=k&&((T>=170.2&&T<173.6)||T>=176);
 if(hi)wash(812,y,396,T<173.6?170.2:176,butter,63);
 C c=hi?navy:white;lt(k?"Saturday":"Friday",839,y,31,c);txt(k?"$52":"$42",1177,y,33,c,HEAVY,120,1);}
 end();if(T>170.85&&T<173.6)tick(725,320,.8);if(T>176.27)for(int k:{0,1})cross(343+380*k,321,.8);
 if(T>170.85&&T<173.63)txt("Saturday costs $52. App A gave Friday’s fare.",640,582,37,jade,HEAVY);
 if(T>=176.27)txt("Two apps can agree and still be wrong.",640,582,39,warn,HEAVY);
}
#include "strengths.h"
#include "project.h"
#include "context.h"
#include "evaluate.h"
#include "more.h"
void revision(int i){
 switch(i){case 8:opener();break;case 9:strengths();break;case 10:ticket();break;case 11:questions();break;case 12:prompts();break;case 13:context();break;case 14:evaluate();break;case 15:lawnChat();break;}}

