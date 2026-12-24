// Reusable props for the Navigate the Future lessons
void card(double x,double y,double w,double h,string top,Words lines,double t,C c=cream,double a=0,double d=.59){
 if(T<t)return;enter(x,y,t,a);label(0,0,w,h,18,c,5,8);
 double Y=-h/2;rr(0,Y+42,w-20,64,11,ink);txt(top,0,Y+42,36,white,HEAVY,w-47);
 double dy=(h-93)/max(1,(int)lines.size());for(int j=0;j<lines.size();j++)writeIn(lines[j],0,Y+83+(j+.5)*dy,min(43.,dy*.74),w-51,t+.31+j*d,.76);
 end();}
void pairT(string title_,string a,Words b,string c,Words d,double t,double u,string bottom="",double v=0,C col=teal){
 desk(col);head(title_,161,54);card(348,361,533,247,a,b,t,peach,-1.7);card(928,361,533,247,c,d,u,mint,1.6);
 if(bottom.size())band(bottom,v);}
void ask(string top,Words a,double t,string foot="",double u=0,C c=indigo){
 desk(c);head(top);card(636,354,1065,248,"Your prompt",a,t,cream,-1);
 if(foot.size())band(foot,u,mint);}
void listT(string title_,Words a,vector<double> ts,C c=indigo){
 desk(c);head(title_,165,54);for(int j=0;j<a.size();j++)lineUp(640,300+j*117,1064,ts[j],a[j],j+1,accents[j]);}
void caution(double x,double y,double s,double t){
 push(x,y,s,-4);path(-150,109);L(0,-153);L(150,109);paint(butter,ink,9);rr(0,-19,25,97,12,ink);dot(0,66,15,ink);end();}
void beam(double x,double y,double s,double t){
 push(x,y,s);for(int i=0;i<23;i++){double f=jitter(i+4);double a=12+f*78*(.58+.42*sin(T*6+i*.89));rr((i-11)*19,0,12,a*2,6,i%3?mint:butter);}end();}
void verifyT(double x,double y,double s,double t){
 push(x,y,s);page(-26,0,1.66,white,-7);glass(32+53*sin(1.55*(T-t)),16+39*sin((T-t)*1.07),1.05);end();}
void tickbox(double x,double y,double s,double t,C c=mint){
 push(x,y,s);label(0,0,277,235,29,cream,6,10);rr(0,0,157,152,19,c,ink,7);if(T>t){enter(0,0,t);tick(0,0,3.25,ink);end();}end();}
void bookT(double x,double y,double s,string text,C c=mint,double a=0){
 push(x,y,s,a);label(0,0,270,333,10,white,7,7);for(int j=0;j<3;j++)line(-118,132+j*11,118,132+j*11,smoke,2);rr(0,-18,276,312,11,c,ink,6);line(-101,-168,-101,129,ink,5);rr(12,-52,196,102,7,cream,ink,4);txt(text,12,-53,37,ink,HEAVY,174);line(-53,54,80,54,ink,5);line(-24,72,51,72,ink,5);end();}
void handset(double x,double y,double s,string name,Words lines,double t,C c=mint,double a=-5){
 push(x,y,s,a);label(0,0,321,437,41,ink,8,9);rr(0,0,295,414,29,white);rr(0,-181,96,19,9,ink);txt(name,0,-125,35,ink,HEAVY,249);
 for(int i=0;i<lines.size();i++){double Y=i*70-42;if(T>=t+.56*i){enter(i%2?-8:8,Y,t+.56*i);rr(0,0,248,54,18,i%2?lav:c,ink,3);txt(lines[i],0,0,29,ink,BOLD,224);end();}}
 rr(0,179,116,8,4,ink);end();}
void statement(string a,string b,string c,double t,C back=indigo){
 desk(back,1);push(640,329,1+.038*e(t,6),-2);title(a,0,-60,71,cream,HEAVY,1114);title(b,0,40,72,butter,SERIF,1114);end();band(c,t+1.49,mint,522);}
void progressT(double x,double y,double w,double p,C c=butter){rr(x,y,w,27,12,ink);if(p>.03)rr(x-w*(1-p)*.5,y,w*p,20,9,c);}

