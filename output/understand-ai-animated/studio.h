double sourceTime(double t){return t;}
const C ocean=0x175688,pine=0x075049,brick=0x9f3046,indigo=0x36296f;
void desk(C c=teal,int mode=2){bg(c,mode);checks(649,36,ink,c==dark?grape:0x433a65);}
void writeIn(string a,double x,double y,double z,double w,double t,double dur=.85,C c=ink,int f=BOLD){
 if(T<t)return;push();clip(x-w*.5-2,y-z,w*ramp(t,dur)+5,z*2);txt(a,x,y,z,c,f,w);end();}
void note(double x,double y,string a,string b,C c=butter,double angle=-3,double w=355){
 push(x,y,1,angle);label(0,0,w,180,6,c,4,8);push(0,-89,1,2);alpha(.75);rect(-58,-13,116,30,cream);end();txt(a,0,b.empty()?0:-31,43,ink,HEAVY,w-40);txt(b,0,35,37,ink,SERIF,w-36);end();}
void split(string a,string b,string c,double t,C color=butter){
 push(325,346,1+.035*e(t,5),-3);title(a,0,-52,70,cream,HEAVY,518);title(b,0,36,72,color,SERIF,520);end();
 if(!c.empty())reveal(c,335,528,497,t+.9,color,-2,34);}
void stamp(string a,double x,double y,double t,C c=russet,double s=1){
 if(T<=t)return;push(x,y,s*(1+.52*(1-ramp(t,.22))),-9);alpha(ramp(t,.1));rr(0,0,tw(a,54,HEAVY)+58,94,10,cream,c,7);txt(a,0,0,54,c,HEAVY);end();}
void chips(vector<string> a,vector<double> ts,double y=559,double w=1130){
 double dx=w/a.size();for(int j=0;j<a.size();j++)reveal(a[j],640+dx*(j+.5-a.size()*.5),y,dx-24,ts[j],accents[j],j%2==0?-1.6:1.6,36);}
void steps(string h,vector<string>a,vector<double>ts,double t,C c=grape){
 desk(c,1);head(h,171,58);for(int j=0;j<a.size();j++){double x=640+(j-(a.size()-1)*.5)*1140/a.size();if(T<ts[j])continue;
 enter(x,387,ts[j],j%2?2:-2);label(0,0,1140/a.size()-28,221,19,white);dot(0,-110,48,accents[j],ink,5);txt(to_string(j+1),0,-110,49,ink,HEAVY);
 txt(a[j],0,12,43,ink,HEAVY,1140/a.size()-65);end();
 if(h!="Evaluate the answer"&&h!="Which fits you?"&&T>=ts[j]&&(j+1==a.size()||T<ts[j+1])){double p=e(ts[j],.55);line(x-80,452,x-80+p*160,452,coral,9);}
 }}
void chat(string h,string a,string b,double t,double t2,string c="",double t3=0,C back=indigo){
 desk(back,1);window(639,369,1088,475,h);
 double w=min(930.,max(260.,tw(a,37,HEAVY)+80));balloon(1144-w/2,277,w,a,blue,37);
 if(T<t2){for(int j=0;j<3;j++)dot(187+j*28,412,8+2*sin(7*T-j),smoke);}
 else{double w2=min(945.,max(260.,tw(b,37,HEAVY)+80));enter(142+w2/2,410,t2);balloon(0,0,w2,b,mint,37);end();}
 if(!c.empty())reveal(c,690,554,816,t3,butter,-1,35);}
void paper(double x,double y,string title_,vector<string>a,vector<double> ts,double w=544,double z=34,double angle=2,C c=white){
 push(x,y,1,angle);double h=141+a.size()*72;notebook(0,0,w,h,c);
 txt(title_,0,-h/2+79,43,ink,HEAVY,w-62);
 for(int j=0;j<a.size();j++){double Y=-h/2+155+72*j;line(-w/2+30,Y+26,w/2-30,Y+26,0xc7d0dd,2);
 if(T>=ts[j]){rr(-w/2+53,Y,26,26,4,accents[j%6],ink,3);writeIn(a[j],23,Y,z,w-132,ts[j],.65);}}
 end();}
void clockFace(double x,double y,double s,double h){
 push(x,y,s,-6);dot(6,8,142,ink);dot(0,0,142,butter,ink,7);dot(0,0,121,white,ink,5);
 for(int j=0;j<12;j++){push(0,0,1,30*j);line(0,-106,0,-90,ink,6);end();}
 push(0,0,1,h*30);line(0,0,0,-60,ink,14);end();push(0,0,1,h*360);line(0,0,0,-87,russet,9);end();dot(0,0,12,coral,ink);end();}
void folder(double x,double y,double s,string a,double t,C c=butter){
 push(x,y,s,-5);path(-190,125);L(-190,-140);L(-65,-140);L(-30,-100);L(189,-100);L(189,125);paint(gold,ink);
 for(int j=0;j<3;j++)page(-73+j*75,-94+54*e(t+.38*j,1.1),1.24,white,j*13-13);
 path(-190,124);L(-216,-64);L(214,-64);L(190,124);paint(c,ink,6);txt(a,0,30,43,ink,HEAVY,310);end();}
void monitor(double x,double y,double s,string a,string b,double t,C c=mint){
 push(x,y,s);rr(0,142,107,91,9,sky,ink);rr(0,193,239,23,7,cream,ink);
 label(0,0,482,304,22,cream,7,9);rr(0,-10,445,248,8,dark,ink);
 txt(a,0,-47,54,c,HEAVY,382);writeIn(b,0,41,38,383,t,.9,white,MONO);dot(0,132,6,ink);end();}
void phone(double x,double y,double s,string a,string b,double t,C c=mint){
 push(x,y,s,-6);label(0,0,243,395,33,ink,6,8);rr(0,0,214,363,22,cream);rr(0,-160,91,22,10,ink);
 dot(0,-65,52,c,ink,5);txt(a,0,-65,49,ink,HEAVY,95);writeIn(b,0,36,34,182,t,.7);rr(0,112,140,46,21,blue,ink,3);arrow(-26,112,53,0,white,4);end();}
void field(double x,double y,double w,string a,string b,double t,C c=butter){
 if(T<t)return;enter(x,y,t);label(0,0,w,115,14,white);rr(-w*.5+104,0,178,87,9,c,ink,3);txt(a,-w*.5+104,0,32,ink,HEAVY,157);txt(b,95,0,35,ink,BOLD,w-254);end();}
void compare(string h,string a,string b,double t,double u,string outcome="",double v=0,C c=teal){
 desk(c);head(h);field(636,296,1066,"First try",a,t-.6,peach);field(636,442,1066,"Revision",b,u,mint);
 if(T<u)cursor(962-140*e(t,3),330,.9);
 if(outcome.size())reveal(outcome,638,567,820,v,butter,-1,36);}
void ending(string a,string b,string c,double t){
 bg(dark,2);push(640,355,1+.034*e(t,6),-2);title(a,0,-100,76,cream,HEAVY,1130);title(b,0,6,78,butter,SERIF,1134);end();
 reveal(c,640,527,min(1130.,tw(c,44,HEAVY)+83),t+1.75,mint,0,44);}
void lab(double x,double y,double s,double t){
 push(x,y,s,6*sin(2*T));path(-48,-141);L(-48,-50);L(-132,97);Q(-146,132,-112,132);L(112,132);Q(146,132,132,97);L(48,-50);L(48,-141);paint(white,ink,8);
 path(-70,9);Q(-37,-18,0,0);Q(38,18,70,9);L(121,104);Q(128,119,108,119);L(-108,119);Q(-128,119,-121,104);paint(mint,ink,4);
 for(int j=0;j<7;j++)dot(31*sin(j*3.5),96-fmod((T-t)*45+28*j,177),6+j%3*3,sky,ink,3);
 rr(0,-140,126,30,10,lav,ink);end();}
void tiles(double x,double y,double s,double t){push(x,y,s,3);for(int j=0;j<4;j++){double a=(j%2-.5)*178,b=(j/2-.5)*178;push(a,b,1+.08*beat(t+.6*j,.67));label(0,0,157,157,20,accents[j]);if(j==0)page(0,0,.68,white,-7);if(j==1){for(int i=-1;i<=1;i++)arrow(0,42,46*i,-80+abs(i)*16,ink,5);}if(j==2)glass(-13,-12,.57);if(j==3)cog(0,0,.75,white,T*22);end();}end();}
