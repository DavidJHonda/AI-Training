// Project sketchbook
const C paper=0xfff9ea, sea=0x006d63, rust=0xae382a;
string ideas[]={"Ancient Egypt","Printing press","Silk Road","Moon landing","Roman Empire","Industrial Revolution","Civil rights movement","History of voting","Invention of flight","Berlin Wall"};
double at[]={597./30.,608./30.,619./30.,630./30.,641./30.,652./30.,663./30.,674./30.,685./30.,696./30.};
string type(string s,double a,double d){return s.substr(0,min(s.size(),(size_t)(s.size()*sat((T-a)/d)+.5)));}
void mask(double x,double y,double w,double h){CGContextClipToRect(g,CGRectMake(x,y,w,h));}
void tick(double x,double y,C c=ink,double s=1){push(x,y,s);path(-16,0);L(-5,11);L(17,-12);stroke(c,8);end();}
void pencil(double x,double y,double size,double ang){
 push(x,y,size,ang);
 rr(0,-167,30,55,10,coral,ink,4);rr(0,-100,30,147,2,butter,ink,4);rect(5,-163,8,134,gold);line(-7,-150,-7,-34,white,3);
 rr(0,-163,32,20,2,mint,ink,4);path(-15,-26);L(0,2);L(15,-26);paint(peach,ink,4);path(-6,-10);L(0,2);L(6,-10);paint(ink);end();
}
void rocket(double x,double y,double s,double ang,double fly){
 push(x,y,s,ang);
 path(-13,44);Q(-22,65,0,95+fly*15);Q(23,68,13,44);paint(gold,ink,4);
 path(-6,45);L(0,76);L(8,45);paint(cream);
 for(int i:{-1,1}){path(15*i,0);Q(50*i,20,47*i,58);L(i*16,39);paint(coral,ink,5);}
 rr(0,43,38,18,4,lav,ink);path(0,-79);Q(-44,-33,-22,36);L(22,36);Q(44,-33,0,-79);paint(white,ink);
 path(0,-79);Q(-16,-63,-21,-42);L(21,-42);Q(16,-63,0,-79);paint(coral,ink,4);
 dot(0,-10,16,sky,ink);line(-6,-14,-2,-18,white,4);end();
}
void poster(int i,double age){
 double p=ease(age/1.08);
 push(0,0,.97+.03*p);
 dot(0,0,162,ink);dot(0,-6,162,i==3?dark:i==6?mint:sky,ink,7);
 push();CGContextAddEllipseInRect(g,CGRectMake(-159,-165,318,318));CGContextClip(g);
 if(i!=3){dot(73,-53-p*23,43,butter);oval(-83,96,200,90,cream);oval(111,126,195,100,peach);}
 switch(i){
 case 0:{
 for(int j:{1,0}){push(-35+j*127,79+j*20+(1-p)*45,1-j*.29);
 path(-120,0);L(0,-174);L(120,0);paint(butter,ink,6);path(0,-174);L(40,0);L(120,0);paint(gold,ink,5);
 for(int k=0;k<4;k++)line(-75+k*20,-30-k*27,-48+k*20,-30-k*27,rust,4);end();}
 break;}
 case 1:{
 rr(0,88,213,23,5,grape,ink);for(int j:{-1,1})rr(j*80,0,22,170,4,coral,ink);
 rr(0,-86,214,23,6,coral,ink);
 push(0,-47+23*beat(0+T-age,.85));rr(0,-30,24,102,1,lav,ink);rr(0,17,131,22,3,butter,ink);
 push(0,-7,1,-24+40*p);line(-53,0,52,0,ink,9);dot(51,0,9,gold,ink,4);end();end();
 rr(0,72,129,18,2,ink);rr(0,59+p*35,100,75,3,white,ink,4);txt("Aa",0,59+p*35,45,ink,BOOK);break;}
 case 2:{
 for(int j=-1;j<2;j++){path(-112+j*130,12);L(-48+j*130,-90);L(20+j*130,12);paint(sea,ink,5);}
 for(int j=0;j<19*p;j++){double t=j/18.;dot(-120+240*t,60-24*sin(t*pi*2.5),5,berry);}
 for(int j:{-1,1})dot(120*j,48-j*12,13,coral,ink,5);break;}
 case 3:{
 for(int j=0;j<28;j++)dot(jitter(j)*320-160,jitter(j+40)*320-160,2.5,cream);
 dot(-96,194,155,lav,ink);oval(-77,83,24,9,grape);oval(-14,118,18,8,grape);
 rocket(-50+p*78,79-p*105,1.18,32,sin(23*T));break;}
 case 4:{
 for(int j=-2;j<=2;j++){push(j*45,0,1);rr(0,21+(1-p)*65,31,105,1,cream,ink);rr(0,-34+(1-p)*65,41,15,3,white,ink);line(-6,-19+(1-p)*65,-6,65,peach,5);end();}
 rr(0,82,263,23,2,cream,ink);path(-133,-42);L(0,-115);L(133,-42);paint(cream,ink,6);dot(0,-72,16,butter,ink,4);break;}
 case 5:{
 for(int j=0;j<3;j++)dot(40+j*22,-75-j*27-22*p,15+j*4,white,ink,4);
 rr(44,-9,37,106,4,coral,ink);path(-131,94);L(-131,0);L(-55,-45);L(-55,0);L(21,-45);L(21,0);L(110,0);L(110,94);paint(peach,ink);
 for(int j=0;j<5;j++)rr(-103+j*46,44,24,40,1,blue,ink,4);
 push(55,72,1,45*p);for(int j=0;j<8;j++){push(0,0,1,j*45);rr(0,42,20,26,2,ink);end();}dot(0,0,42,butter,ink,7);dot(0,0,16,cream,ink,6);end();break;}
 case 6:{
 for(int k:{-1,1,0}){push(k*108,k==0?0:71,1,k*12);line(0,25,0,185,ink,16);
 label(0,-9-29*p,k==0?195:130,118,7,k?butter:white);if(!k){txt("EQUAL",0,-35-29*p,39,ink,HEAVY);txt("RIGHTS",0,14-29*p,39,berry,HEAVY);}end();}break;}
 case 7:{
 rr(0,61,213,120,6,blue,ink,6);rr(0,13,214,46,6,mint,ink,6);line(-63,11,63,11,ink,11);
 push();mask(-94,-157,188,169);push(0,-97+66*p,1,-9+9*p);rr(0,0,91,110,4,white,ink);tick(0,-10,teal,1.6);end();end();txt("VOTE",0,75,32,white,HEAVY);break;}
 case 8:{
 push(-61+72*p,20-39*p,1,-14);
 for(int j:{-1,1}){rr(-5,j*41,186,17,6,butter,ink);line(j*65,-31,j*65,31,ink,6);}
 line(-129,0,87,0,ink,10);rr(-119,-14,23,44,8,coral,ink);rr(8,0,100,26,13,coral,ink);line(90,-23*sin(T*17),90,23*sin(T*17),ink,8);dot(15,61,13,ink);end();break;}
 case 9:{
 for(int j=0;j<4;j++)for(int k=-3;k<4;k++){double x=k*70+(j%2)*35;if(abs(x)<50&&j<2)continue;rr(x,-30+41*j+max(0.,(1-p)*58-abs(x)/4),70,41,0,lav,ink,4);}
 for(int j:{-1,1}){push(j*85,7,1,j*8);txt("FREEDOM",0,0,25,grape,COND,124);end();}break;}
 }
 end();end();
}
void notebook(double x,double y,double s,double a,double written){
 push(x,y,s,a);label(0,0,437,451,18,blue,6,10);rr(-3,-5,415,428,11,white,ink,4);
 for(int i=0;i<7;i++)line(-210,-107+i*47,202,-107+i*47,0xa8cdd9,2);
 line(-169,-215,-169,206,0xf49b86,2);
 for(int i=-4;i<=4;i++){dot(i*43,-190,9,ink);rr(i*43,-212,13,57,6,mint,ink,4);}
 txt("History project",-149,-145,37,ink,HEAVY,330,0);txt("Topic",-149,-82,25,grape,BOLD,0,0);
 line(-55,-67,165,-67,ink,3);
 if(written>=0){
 string name="Moon landing";txt(name.substr(0,round(written*name.size())),-54,-86,29,ink,SERIF,216,0);
 if(written>.65){push(-3,63,.71*ease((written-.65)/.35));rocket(0,0,1.25,33,0);end();}
 }else{txt("?",47,-89,40,blue,SERIF);}
 end();
}
void desk(bool closing){
 bg(sea,2);rect(0,546,1280,174,0xd98751);line(0,546,1280,546,ink,7);
 for(int i=0;i<35;i++){double x=jitter(i)*1320-40,y=564+jitter(i+64)*160;line(x,y,x+100*jitter(i+402),y,0xb96442,3);}
 if(closing){
 notebook(933,388,.98,5,1);pencil(1102,596,.93,19);
 push(338,269,1,-3);label(0,0,536,160,25,cream);txt("You’ve got a tool",0,-31,47,ink,HEAVY);txt("that can help.",0,30,49,teal,HEAVY);end();
 if(T>=149.07){push(355,475,pop(149.07,.36),2);label(0,0,568,166,13,butter);txt("What can it help",0,-33,54,ink,HEAVY);txt("you do?",0,29,63,ink,SERIF);end();}return;}
 // Articulated desk light, hardback textbooks and a ruled page.
 double z=e(4.37,1.4),ask=e(6.79,.6);
 push(0,13*ask);
 push(110,516,.88);line(4,0,-31,-138,ink,23);line(4,0,-31,-138,lav,12);line(-31,-138,100,-226,ink,24);line(-31,-138,100,-226,lav,12);
 dot(-31,-138,19,butter,ink);rr(0,14,145,29,11,lav,ink);
 push(108,-224,1,-43+26*z);dot(0,44,33,cream,ink,5);rr(0,-35,68,55,18,coral,ink);path(-78,40);L(-41,-32);L(41,-32);L(78,40);paint(butter,ink,6);rr(0,41,167,15,7,gold,ink);end();end();
 for(int i=0;i<3;i++){push(304+14*(i%2),510-47*i,1);rr(0,0,201-i*15,46,13,i==1?lav:coral,ink,6);rr(10,0,175-i*15,25,4,cream,ink,3);line(-51,0,89-i*8,0,peach,3);end();}
 end();
 double drop=e(6.82,.6);
 notebook(897+drop*54,379+drop*76,.95-.16*drop,5+2*z,-1);pencil(1075+drop*58,594,.97,21-10*z);
 if(T<6.99){push(461,217,1-.16*z,-4);title("History",0,-47,85);title("project",0,32,82,butter,SERIF);end();
 if(T>=2.8){push(528,352,pop(2.8),3);tag("NO TOPIC YET",0,0,26,mint);end();}}
 else{
 push(450,179,pop(6.98,.32));path(76,53);L(59,112);L(135,61);paint(white,ink);label(0,0,697,137,26,white);txt("Give me 10 ideas for my",0,-28,43,ink,HEAVY);txt("next history project.",0,26,43,blue,HEAVY);end();
 if(T<11.99){push(545,483);for(int i=0;i<3;i++)if(T>10.63+.34*i)dot(i*37,0,10,cream);end();}
 else {push(548,477,pop(11.99,.23),-4);label(0,0,247,73,10,butter);txt("Nothing.",0,0,41,ink,HEAVY);end();}
 }
}
void windowBox(string name,double y=365){
 label(640,y,1000,447,27,white,6,10);line(143,y-158,1137,y-158,ink,5);for(int j=0;j<3;j++)dot(184+j*32,y-191,10,j==0?coral:j==1?butter:mint,ink,3);txt(name,640,y-190,32,ink,HEAVY);
}
void ask(){
 bool ai=T>=17.5;bg(ai?blue:grape,1);
 windowBox(ai?"Ask AI":"Ask a friend");
 label(781,303,616,122,25,ai?blue:grape);txt("Give me 10 ideas for my",781,278,35,white,BOLD);txt("next history project.",781,326,35,white,BOLD);
 double t=ai?18.46:15.26;
 if(T<t){for(int j=0;j<3;j++)dot(235+35*j,460-10*beat(t-.91+.15*j,.5),9,teal);}
 else{push(458,470,pop(t,.3));label(0,0,533,106,26,mint);
 if(ai){txt("10 history project ideas",-223,-7,37,ink,HEAVY,453,0);rr(0,31,444,7,3,white);double d=e(t+.18,1.12);rr(-222+222*d,31,444*d+.1,7,3,teal);}
 else txt("Let’s brainstorm.",0,0,41,ink,HEAVY);end();}
}
void listScene(bool choose){
 bg(choose?blue:grape,2);int k=0;for(int i=0;i<10;i++)if(T>=at[i])k=i;
 if(choose)k=3;
 double picked=choose?e(50.4,.58):0;
 push(320,369,1,-3);title(choose?"Your call":"10 ideas",0,-189,64,butter,HEAVY);end();
 push(320,406,1.08+.045*picked);poster(k,choose?T-48.7:1.8*(T-at[k]));end();
 label(886,374,635,492,21,paper,5,10);
 for(int i=0;i<10;i++){
 if(T<at[i])continue;
 double y=176+i*44;bool active=i==k && (!choose||T>50.4);
 if(active)rr(886,y,589,43,9,choose?mint:butter);
 txt(to_string(i+1),646,y,23,grape,MONO,0,1);
 txt(ideas[i],675+21*(1-ramp(at[i],.17)),y,31,ink,active?HEAVY:BOLD,450,0);
 if(choose&&active)tick(1140,y,teal,picked*.9);
 }
 if(choose)pencil(1163,172+44*3+120*(1-e(49.05,1.38)),.71,27);
}
void define(){
 bg(dark,2);push(640,371,1+.035*e(36,4),-2);
 txt("AI is software",0,-134,87,cream,HEAVY);
 if(T>36.74)line(-111,-86,-111+404*ramp(36.74,.54),-86,mint,8);
 if(T>37.05){push(0,-8,pop(37.05,.4));txt("built to do things that",0,0,59,white);end();}
 if(T>37.89){push(0,95,pop(37.89,.4));txt("used to take a",-255,0,58,cream);label(217,0,480,112,14,butter);txt("human brain.",217,0,61,ink,SERIF);end();}end();
}
void tasks(){
 bg(sea,1);
 string verbs[]={"Understand","Summarize","Translate"};double a[]={40.18,42.13,43.93};
 for(int i=0;i<3;i++){if(T<a[i])break;push(234+404*i,360+60*(1-ramp(a[i])),pop(a[i],.26),i*3-3);
 label(0,0,348,361,19,cream);txt(verbs[i],0,115,39,ink,HEAVY,308);
 if(i==0){rr(0,-53,243,156,36,blue,ink,6);path(-58,16);L(-67,59);L(-11,20);paint(blue,ink,5);txt("?",0,-52,119,white,HEAVY);}
 if(i==1){double p=e(42.47,.94);rr(0,-38,165,208-96*p,8,white,ink,6);for(int j=0;j<7;j++){if(j>=3&&p>(6-j)*.22)continue;line(-55,-113+48*p+25*j,j==2?14:53,-113+48*p+25*j,j==0?coral:ink,8);}}
 if(i==2){label(-31,-86,214,79,23,lav);txt("Hello!",-31,-86,38,ink,HEAVY);push(29,10,pop(44.58,.4));label(0,0,212,80,23,butter);txt("¡Hola!",0,0,39,ink,HEAVY);end();}end();}
}
void limits(){
 bg(blue,2);title("A tool",311,285,90,cream);title("can help.",311,388,84,butter,SERIF);
 if(T<48.68){push(919,368,1,-4);label(0,0,480,277,26,mint);txt("Does it think",0,-54,54,ink,HEAVY);txt("like a friend?",0,12,55,ink,HEAVY);if(T>47.68)tag("DON’T ASSUME SO",0,124,25,butter);end();}
 else if(T<51.94)listScene(true);
 else{double p=e(52.54,1.54);notebook(913,385,1,4,p);pencil(867+209*p,298+25*p+6*sin(58*T)*beat(52.54,1.54),.8,40);if(T>54.15){push(322,515,pop(54.15),-3);tag("YOU CHOOSE.",0,0,30,mint);end();}}
}
// Same medium, two jobs
void vinyl(double x,double y,double s,C c,double a){
 push(x,y,s,a);dot(0,6,95,ink);dot(0,0,95,ink,white,4);for(int j=0;j<4;j++){pen(0x494266,2);CGContextStrokeEllipseInRect(g,CGRectMake(-83+j*9,-83+j*9,166-j*18,166-j*18));}
 for(int j:{1,-1}){line(j*52,j*-24,j*76,j*-36,lav,4);line(j*54,j*-15,j*80,j*-23,lav,3);}
 dot(0,0,42,c);dot(0,0,8,ink);line(-12,-21,12,-21,ink,4);end();
}
void note(double x,double y,double s,C c){
 push(x,y,s,-9);oval(0,0,17,12,c);line(13,-2,13,-60,c,8);path(13,-60);Q(43,-46,41,-26);L(13,-41);paint(c);end();
}
void staff(double x,double y,double scale,double p){
 push(x,y,scale);rr(0,0,414,151,18,white,ink,5);
 for(int j=-2;j<3;j++)line(-180,20*j,180,20*j,0x958ca3,2);
 int notes[]={3,2,0,1,-1,2,1,-1};for(int j=0;j<8;j++){double k=ease(p*9-j);if(k>0)note(-155+43*j,10*notes[j]+8,k*.77,j<4?ink:blue);}
 if(p<1)line(-170+p*342,-52,-170+p*342,52,coral,5);end();
}
#include "../start-smarter-animated/points.h"
const string kinds[]={"Recommendation AI","Generative AI"};
void compare(bool recap){
 bg(dark,2);
 if(!recap){title("Different AI, different jobs.",640,181,60);}
 else title("Two kinds of AI",640,177,63);
 for(int j=0;j<2;j++){
 double p=pop((recap?95.64:58.22)+j*(recap?1.84:.58),.39);
 if(!p)continue;
 push(344+j*589,421,p,j?2:-2);label(0,0,535,335,24,j?lav:mint,6,9);
 push(0,recap?-24:-9,recap?.88:1);
 if(!j){for(int k=-1;k<=1;k++)vinyl(k*116,-33+16*abs(k),.73,k?peach:butter,0);
 if(recap){vinyl(0,-38,1.02,butter,19*T);dot(79,19,27,butter,ink,4);tick(79,19,ink,.85);}}
 else staff(0,-33,1,e(recap?97.5:60.11,1.2));
 end();
 pointLabel(j+1,kinds[j],0,recap?65:109,491,37);
 if(recap)txt(j?"Create a song":"Pick a song",0,122,33,ink,BOLD);
 end();}
}
void pin(double x,double y,double s=1,C c=coral){
 push(x,y,s);path(0,0);B(-7,-17,-37,-35,-37,-61);B(-37,-110,37,-110,37,-61);Q(37,-37,0,0);paint(c,ink,5);dot(0,-61,14,white,ink,4);end();
}
void route(double p,double scale){
 push(0,0,scale);
 for(int j=0;j<3;j++)for(int k=0;k<4;k++)rr(j*100-100,k*89-133,85,75,10,(j+2*k)%4?0xc3ead1:0xa4dcfa);
 double x[]={-101,-101,50,50,100},y[]={136,89,89,-46,-46};
 for(int j=0;j<4;j++){double v=sat(p*4-j);if(!v)continue;line(x[j],y[j],mix(x[j],x[j+1],v),mix(y[j],y[j+1],v),blue,12);}
 dot(-101,136,12,blue,white,4);pin(100,-46,.91);
 if(p>0){int j=min(3,int(p*4));double v=sat(p*4-j);dot(mix(x[j],x[j+1],v),mix(y[j],y[j+1],v),12,butter,ink,4);}end();
}
void movie(double x,double y,double s){
 push(x,y,s);rr(0,0,202,137,13,ink);rr(0,0,181,117,8,blue);dot(-42,-24,21,butter);path(-90,54);L(-26,-4);L(9,24);L(54,-22);L(90,7);L(90,55);paint(0x5abca1);dot(0,0,33,white,ink,4);path(-9,-16);L(17,0);L(-9,16);paint(ink);end();
}
void recommend(){
 bg(sea,2);numberedHeading(1,kinds[0],171);
 if(T<73.61){
 string names[]={"Track A","Track B","Track C"};C col[]={peach,lav,butter};
 double rank=e(68.68,1.51),pull=e(70.78,1.09);
 double p=e(65.18,.48);
 push(328,393,1,-3);alpha(p);
 if(T<68.3){txt("Choose from",0,-49,62,cream,HEAVY,524);txt("what already",0,17,61,cream,HEAVY,524);txt("exists.",0,88,71,butter,SERIF);}
 else{txt("Rank the options.",0,-58,51,white,HEAVY,525);if(T>70.72){push(0,50,pop(70.72,.33));label(0,0,492,127,16,butter);txt("Select the likely",0,-25,41,ink,HEAVY);txt("best match.",0,26,43,ink,HEAVY);end();}}end();
 for(int j=0;j<3;j++){
 double a=pop(62.69+j*.57,.61);if(!a)continue;
 double b=beat(68.68,1.51);
 double x=909+42*b*(j==2?-1:1),y=288+122*mix(j,(j+1)%3,rank);
 push(x,y,a*(1+(j==2?.1:-.06)*pull));label(0,0,460,104,15,j==2&&pull>.16?butter:white);
 vinyl(-155,-1,.45,col[j],(j+1)*20+102*rank+pull*80);txt(names[j],-11,0,38,ink,HEAVY);
 if(rank>.94){if(j==2&&pull>.44)tick(166,0,teal,1.12);else txt("#"+to_string(1+(j+1)%3),161,0,32,grape,MONO);}end();}
 }else{
 double a[]={73.62,76.72,77.87};string labels[]={"Netflix show","Spotify song","Maps route"};
 for(int j=0;j<3;j++){if(T<a[j])continue;push(242+397*j,413,pop(a[j],.34),j*3-3);
 label(0,0,351,348,17,white);if(!j)movie(0,-24,1.27);if(j==1)vinyl(0,-26,1.04,butter,T*48);if(j==2){push(0,-32,.6);route(e(77.94,.82),1);end();}txt(labels[j],0,119,38,ink,HEAVY,305);end();}
 }
}
void outputIcon(int i,double s=1){
 push(0,0,s);
 if(i==0){rr(0,0,157,109,9,butter,ink,6);path(-73,-47);L(0,9);L(72,-47);stroke(ink,7);}
 if(i==1){rr(0,0,102,129,6,white,ink,6);for(int j=0;j<5;j++)line(-28,-39+19*j,j==4?6:30,-39+19*j,j?ink:coral,6);}
 if(i==2){rr(0,0,162,118,9,sky,ink,6);dot(-37,-21,17,butter);path(-74,53);L(-3,-17);L(28,21);L(49,3);L(77,29);L(77,53);paint(teal);}
 if(i==3){rr(0,0,168,116,9,white,ink,6);line(-81,-29,81,-29);for(int j=-1;j<2;j++)dot(-52+j*14,-44,4,coral);rr(-41,13,57,57,4,lav);for(int j=0;j<3;j++)line(3,-8+j*19,62,-8+j*19,ink,6);}
 if(i==4){note(-30,47,1.4,grape);note(35,20,1.1,blue);}
 if(i==5)movie(0,0,.86);end();
}
void generate(){
 bg(grape,1);numberedHeading(2,kinds[1],170);
 if(T<88.53){
 bool pr=T>=84.6;
 if(pr){tag("PROMPT",312,277,31,mint);txt("The question or",315,373,45,white,HEAVY);txt("instructions",315,431,50,butter,HEAVY);txt("you give it.",315,491,45,white,HEAVY);}
 else{push(313,397,pop(81.52),-3);title("Make",0,-53,77);title("something",0,18,73);title("new.",0,96,82,butter,SERIF);end();}
 label(894,318,564,134,24,white);txt(type("Write a song about",80,.85),894,291,38,ink,HEAVY);txt(type("the moon landing.",80.85,.85),894,344,38,blue,HEAVY);
 if(pr)arrow(467,286,112,18,mint,6);
 if(T>81.84){arrow(894,401,0,39,butter,6);push(894,538,pop(81.84,.34));staff(0,0,1.14,e(82.09,2.12));end();}
 }else{
 string names[]={"Email","Essay","Image","Website","Song","Video"};double times[]={88.53,90.86,91.74,92.47,93.29,94.06};
 for(int j=0;j<6;j++){if(T<times[j])continue;push(264+376*(j%3),318+201*(j/3),pop(times[j],.33));label(0,0,344,174,17,white);
 push(-90,0);outputIcon(j,.76);end();txt(names[j],68,0,37,ink,HEAVY,172);end();}
 }
}
void middle(){if(T<62.56)compare(false);else if(T<79.48)recommend();else if(T<95.49)generate();else compare(true);}
// Five everyday uses
C tile[]={butter,mint,lav,peach,sky};
string apps[]={"Recommendations","Navigation","Face recognition","Voice assistants","Chatbots"};
double beginAt[]={104.88,112.5,119.03,126.01,132.49,139.4};
void scan(double p){
 for(int i:{-1,1})for(int j:{-1,1}){path(72*i,41*j);L(72*i,72*j);L(41*i,72*j);stroke(ink,7);}
 oval(0,-23,27,32,white,ink,5);path(-45,48);Q(-44,13,0,13);Q(44,13,45,48);paint(white,ink,5);
 if(p>0&&p<1)line(-80,-69+138*p,80,-69+138*p,blue,6);
}
void wave(double t){
 for(int j=-5;j<=5;j++){double r=.35+.65*pow(cos(.5*j+5*t),2);rr(j*15,0,10,13+106*r*(1-abs(j)*.16),5,ink);}
}
void appIcon(int i,double s){
 push(0,0,s);label(0,0,168,168,41,tile[i],6,8);
 if(i==0)movie(0,0,.65);
 if(i==1)pin(0,60,1.25);
 if(i==2){push(0,0,.78);scan(0);end();}
 if(i==3){push(0,0,.79);wave(0);end();}
 if(i==4){rr(0,-6,122,85,26,white,ink);path(-39,32);L(-43,57);L(-13,34);paint(white,ink,4);for(int j=-1;j<=1;j++)dot(j*24,-8,7,blue);}
 end();
}
void overview(bool later){
 bg(later?sea:blue,2);
 if(!later)title("Where AI already lives",640,212,71);
 else{title("AI was already part of your day",640,202,58);
 if(T>=141.4){push(640,295,pop(141.4,.31));txt("before chatbots arrived.",0,0,59,butter,SERIF);end();}}
 for(int j=0;j<5;j++){
 double a=pop((later?139.38:99.56)+j*(later?.14:.46));
 if(a==0)continue;
 push(151+245*j,later?476:395,a);appIcon(j,1.02);
 if(!later){
  pointNumber(j+1,0,104,31);
  txt(apps[j],0,177,29,white,HEAVY,225);
 }end();}
}
void phone(int idx){
 label(0,0,353,521,49,ink,6,10);rr(0,0,328,493,38,white);
 rr(0,-220,94,18,10,ink);dot(31,-220,4,blue);rr(0,221,104,7,4,ink);
 push();mask(-161,-199,322,399);
 double t=beginAt[idx];
 if(idx==0){
 txt("Up next",0,-154,38,ink,HEAVY);
 double p=e(106.9,.89);
 for(int j=0;j<3;j++){
 double y=-48+106*j;
 push(0,y+40*(1-ramp(105.04+j*.25,.45)));
 rr(0,0,285,92,13,j?cream:p>.5?mint:cream,ink,4);
 if(j==0)movie(-77,0,.53);
 if(j==1)vinyl(-77,0,.38,lav,0);
 if(j==2){push(-77,0,.55);outputIcon(2);end();}
 for(int k=0;k<2;k++)line(-3,-10+k*23,k?58:91,-10+k*23,ink,7);
 if(j==0&&p>.48){dot(110,21,21,butter,ink,3);tick(110,21,ink,.62);}end();}
 }
 if(idx==1){route(e(t+.5,2.84),1);if(T>115.57){push(-57,-116,pop(115.57));label(0,0,149,61,12,butter,4,3);txt("12 min",0,0,34,ink,HEAVY);end();}}
 if(idx==2){
 push(0,-43,1.54);scan(e(t+.54,2.62));end();
 bool open=T>122.4;
 if(!open){rr(0,104,44,54,20,lav,ink);rr(0,126,72,48,7,butter,ink);dot(0,126,6,ink);}
 else{label(0,124,247,75,16,mint);tick(-83,124,teal,.83);txt("Match",20,124,35,ink,HEAVY);}}
 if(idx==3){
 push(0,-66,1.48);wave(min(T-t,2.8));end();
 double p=pop(128.48);if(p){push(0,79,p);label(0,0,270,87,22,peach);txt(type("Hey Google",128.54,.87),0,0,36,ink,HEAVY,226);end();}}
 if(idx==4){
 double p=pop(132.65);push(10,-122,p);rr(0,0,257,131,22,blue);txt("Any ideas for",0,-29,30,white,BOLD);txt("my project?",0,14,30,white,BOLD);end();
 if(T<134.93){for(int j=0;j<3;j++)dot(-105+28*j,23-12*beat(133.67+.24*j,.63),8,sea);}
 else{push(-7,78,pop(134.93,.3));rr(0,0,273,206,26,mint);txt("How about the",0,-68,28,ink,HEAVY);txt("moon landing?",0,-31,28,ink,HEAVY);rocket(0,39,.57,30,0);end();}}
 end();
}
void everyday(){
 int j=0;while(j<4 && T>=beginAt[j+1])j++;double t=beginAt[j];
 bg(j%2?sea:grape,1);
 push(964,385,1,3-6*e(t,1));phone(j);end();
 string line1[]={"Predict what you","Predict traffic","Check whether","Turn speech","Carry on a"};
 string line2[]={"might like next.","and arrival time.","a face matches.","into words.","conversation."};
 string names[]={"Spotify, Netflix, TikTok","Google Maps, Waze","Phone unlock, photo tagging","Siri, Alexa, “Hey Google”","ChatGPT, Claude, Gemini"};
 double when[]={109.46,116.77,123.48,129.27,136.44};
 numberedHeading(j+1,apps[j],248,386,696);
 push(383,406+29*(1-ramp(t+.66)));alpha(e(t+.6,.35));txt(line1[j],0,-28,46,cream);txt(line2[j],0,34,50,butter,HEAVY);end();
 if(T>=when[j]){push(387,559,pop(when[j],.32));label(0,0,640,82,17,tile[j]);txt(names[j],0,0,37,ink,HEAVY,594);end();}
}
void focus(){
 bg(blue,1);title("This course focuses on",640,183,54);push(640,304,1,-2);label(0,0,796,135,18,butter,5,9);txt("generative AI.",0,0,89,ink,HEAVY);end();
 for(int j=0;j<6;j++){push(185+182*j,509,pop(143.44+.17*j,.36));label(0,0,139,130,21,white);outputIcon(j,.64);end();}
}
void scene(){
 // Rejoin the original animation clock on the definition wipe.
 double local=T;
 if(T>=24.36) T=(round(T*30)+348)/30.;
 if(T<14.28)desk(false);
 else if(T<19.90)ask();
 else if(T<35.96)listScene(false);
 else if(T<40.28)define();
 else if(T<46)tasks();
 else if(T<57.43)limits();
 else if(T<99.4)middle();
 else if(T<104.88)overview(false);
 else if(T<139.4)everyday();
 else if(T<143.29)overview(true);
 else if(T<146.43)focus();
 else desk(true);
 if(local<24.36 && T>=24.1) T+=11.6;
 for(double t:{14.28,35.96,57.43,79.48,99.40,139.4,146.43}){
 if(abs(T-t)<.26){push(-1160+3590*q((T-t+.26)/.52),360,1,12);rect(-918,-760,1818,1520,mint);rect(-804,-760,1623,1520,butter);rect(-770,-760,99,1520,coral);end();}}
}
