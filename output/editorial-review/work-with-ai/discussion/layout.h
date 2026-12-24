const C violetNight=0x20194f,purple=0x7067ae,lilac=0xccc4ff,coal=0x18152e,grass=0x00725c;
void spark4(double x,double y,double r,C c){
 push(x,y,r);path(-1,0);Q(0,0,0,-1);Q(0,0,1,0);Q(0,0,0,1);Q(0,0,-1,0);paint(c);end();}
void stackMark(){
 for(int k=2;k>=0;k--){
 double h=(k-1)*(49+12*beat(20.56,.92));
 push(0,h);path(-115,0);L(0,-59);L(115,0);L(115,15);L(0,75);L(-115,15);paint(0xe48632,coal,6);
 path(-115,0);L(0,-59);L(115,0);L(0,60);paint(k==0?butter:cream,coal,6);
 if(k==0){for(int j=-1;j<2;j++)line(-29+j*17,-1+j*9,29+j*17,-23+j*9,coal,5);}
 end();}}
void dialMark(){
 dot(0,0,111,0x328998,coal,7);dot(0,-7,109,mint,coal,6);dot(0,-7,88,cream,coal,5);
 for(int j=-4;j<=4;j++){push(0,-7,1,j*29);line(0,-71,0,-61,coal,6);end();}
 push(0,-7,1,-71+131*e(21.2,.88));path(-11,0);L(0,-57);L(11,0);paint(coral,coal,4);end();
 dot(0,-7,13,coal);dot(0,-7,5,white);for(int j=-1;j<2;j++)dot(j*19,35,5,teal);}
void bookMark(){
 rr(0,13,234,168,15,purple,coal,6);
 for(int k:{-1,1}){path(0,-68);Q(47*k,-99,101*k,-84);L(101*k,72);Q(51*k,61,0,86);paint(cream,coal,6);
 for(int j=0;j<5;j++){int y=-45+21*j;path(20*k,y);Q(43*k,y-13,76*k,y-12);stroke(purple,4);}}
 push(36+30*e(21.96,1.1),-41+36*e(22.5,1.5),1,-11);line(38,41,85,96,ink,25);line(38,41,85,96,butter,15);
 dot(0,0,59,lilac,coal,6);dot(0,0,46,0x8ddcef,coal,4);path(-30,-7);Q(-24,-29,-3,-32);stroke(white,7);end();}
void options(){
 bg(violetNight,2,purple);
 double p=e(19.32,.88);
 mid("Your options depend on your app and plan.",243-32*p,47,white,BOLD,1142);
 for(int k=0;k<3;k++){
 double x=249+k*391,tt=vector<double>{20.52,21.27,21.98}[k];
 enter(x,446-61*p,16.54+k*.58,0,.91+.06*beat(tt,.68));
 if(k==0)stackMark();if(k==1)dialMark();if(k==2)bookMark();end();
 show(tt);txt(Lines{"Model","Thinking","Research"}[k],x,558,52,vector<C>{butter,mint,lilac}[k],HEAVY);end();}}
void clap(){
 push(1024,387,1.07,-7);
 rr(8,25,311,216,15,coal,coal,6);rr(0,15,311,215,15,0x332461,coal,7);
 rr(0,-61,311,55,7,white,coal,6);
 for(int k=0;k<5;k++){int x=-135+59*k;path(x,-85);L(x+28,-85);L(x+8,-37);L(x-19,-37);paint(ink);}
 push(-151,-94,1,-17-12*e(46.1,.35)+29*e(46.73,.24)-11*e(47.05,.35));
 rr(151,-24,315,54,6,white,coal,6);
 for(int k=0;k<5;k++){int x=4+59*k;path(x,-48);L(x+29,-48);L(x+49,-1);L(x+20,-1);paint(ink);}end();
 rr(-137,-75,51,101,6,lav,coal,5);dot(-137,-114,7,coal);dot(-137,-48,7,coal);
 dot(0,38,52,butter,ink,6);path(-13,11);L(26,38);L(-13,65);paint(ink);end();
 for(int j=0;j<3;j++)spark4(844+j*45,244-j*29,16+9*beat(46.86+.07*j),butter);}
void mowerMark(){
 double p=e(51.1,2.6);
 push(1024+52*(p-1),425,1.1);
 for(int j=0;j<19;j++){
 int x=159-18*j;double z=18+19*jitter(j);if(x<99)z=10;
 path(x,93);L(x-7,93-z);L(x+3,87);L(x+9,90-z);L(x+5,93);paint(mint);}
 line(-178,96,186,96,mint,5);
 path(-49,5);L(-111,-166);L(-171,-166);stroke(ink,21);path(-49,5);L(-111,-166);L(-171,-166);stroke(cream,10);
 line(-143,-166,-182,-166,butter,20);
 path(-67,3);L(-164,3);L(-137,55);L(-65,55);paint(0x288575,ink,6);
 rr(33,-26,124,80,19,0x2e3044,ink,6);rr(37,-63,116,29,10,butter,ink,6);
 for(int j=0;j<3;j++)line(9+j*20,-33,12+j*20,-13,lav,6);
 rr(23,26,266,66,23,coral,ink,6);line(-93,16,138,16,peach,5);
 for(int j:{-1,1}){push(25+87*j,55,1,p*128);dot(0,0,41,coal);dot(0,0,28,cream);dot(0,0,13,ink);
 for(int k=0;k<4;k++){push(0,0,1,k*90);dot(0,20,3.5,ink);end();}end();}
 for(int j=0;j<4;j++){double a=fmod(T*1.4+j*.25,1.);line(154+31*a,64-51*a,161+32*a,55-50*a,mint,4);}
 end();}
void example(bool more){
 double t=more?50.67:45.78;C mark=more?mint:butter;
 bg(more?0x083e3c:violetNight,2,more?0x56ad92:purple);
 show(t);lt(more?"More capable model":"Everyday model",70,219,60,mark,HEAVY,719);end();
 enter(0,0,t+.1,0,1);if(more)mowerMark();else clap();end();
 if(!more){show(47.84);lines({"“Suggest a funny movie","to watch tonight.”"},70,356,724,51,white,BOOK,1.37);end();}
 else{show(54.09);lines({"“Help me plan a summer","business including costs,","pricing, and how many","customers I’ll need.”"},70,321,740,48,white,BOOK,1.32);end();
 underMark(544,416,125,56.04,mint);underMark(71,482,180,56.65,mint);underMark(71,546,249,57.42,mint);}
}
void revision(int){
 if(T<30)options();else example(T>=50.66);
}

