using Words=vector<string>;
void tile(double x,double y,string s,double w,C c=cream,double h=87,double f=43){
 label(x,y,w,h,13,c);txt(s,x,y,f,ink,HEAVY,w-23);}
void band(string s,double t,C c=butter,double y=562){
 reveal(s,640,y,min(1150.,max(350.,tw(s,40,HEAVY)+86)),t,c,-1,40);}
void row(Words words,double y,double t,double step=.32,int hi=-1,double W=1120,double h=88,double z=44){
 double dx=W/words.size();for(int j=0;j<words.size();j++){
 double u=t+j*step;if(T<u)continue;double x=640+(j-(words.size()-1)*.5)*dx;
 enter(x,y,u,0,1+.04*beat(u,.62));tile(0,0,words[j],dx-16,hi<0?accents[j%6]:hi==j?butter:white,h,z);end();}}
void linkTo(double a,double b,double y,double ht,double t,C c=butter,double width=8){
 double p=e(t,.69);if(p<=0)return;
 path(a,y);for(int j=1;j<=40;j++){double u=p*j/40;L(mix(a,b,u),y+4*ht*u*(1-u));}stroke(c,width);
 dot(mix(a,b,p),y+4*ht*p*(1-p),width+4,c,ink,3);}
void slide(string a,string b,string c,double t,C col=indigo){desk(col,1);split(a,b,c,t);}
void odds(string name,double x,double y,double p,double t,C c=butter,double w=680,double full=1,string val=""){
 txt(name,x-138,y,38,white,HEAVY,225);rr(x+w/2,y,w,55,11,ink);
 double r=ramp(t,1.2),v=w*p*r/full;if(v>6)rr(x+v/2,y,v,47,min(10.,v/2),c);
 if(T>=t)txt(val.empty()?to_string(int(round(100*p*r)))+"%":val,x+w+90,y,41,c,HEAVY,145);}
void weights(double x,double y,double s,double t,bool locked=false){
 push(x,y,s);label(0,0,465,265,18,dark,6,9);
 for(int j=0;j<7;j++){double a=j*57-171;rr(a,0,12,198,6,ink);double val=(jitter(j+1)-.5)*136;
 for(int n=0;n<5&&!locked;n++)val=mix(val,136*(jitter(11+n*8+j)-.5),e(t+.26+j*.12+1.4*n,.86));
 rr(a,val,46,35,6,accents[j%6],ink,4);line(a-12,val,a+12,val,ink,4);}
 end();}
void motor(double x,double y,double s,double t){
 push(x,y,s);label(0,0,394,286,36,sky,8,12);rr(0,0,345,240,22,dark,ink);
 cog(-61,-24,1.5,peach,T*40);cog(79,37,1.06,mint,-T*60);
 for(int i=-1;i<=1;i++){rr(i*108,-142-45*e(t+i*.16,1),66,55,9,cream,ink);rr(i*108,154,65,32,6,butter,ink);}end();}
void dial(double x,double y,double r,double a){
 push(x,y,r/120);dot(0,0,126,ink);dot(0,0,112,cream,ink,5);
 for(int i=0;i<13;i++){push(0,0,1,i*20-120);line(0,-92,0,-77,i>=10?russet:ink,6);end();}
 push(0,0,1,a*240-120);line(0,0,0,-80,coral,10);end();dot(0,0,14,ink);end();}
void tokenLine(string s,Words parts,double t,string subtitle,double delay=.9){
 desk(indigo);head(s,185,71);double w=min(1120.,parts.size()*284.);
 for(int i=0;i<parts.size();i++){double u=t+delay+i*.43,x=640+w*((i+.5)/parts.size()-.5);
 if(T>=u){enter(x,366,u);tile(0,0,parts[i],w/parts.size()-14,accents[i%6],120,54);end();}}
 band(subtitle,t+delay+parts.size()*.43+.08,mint);}
void net(double x,double y,double s,double t){
 push(x,y,s);for(int j=0;j<4;j++)for(int h=0;h<4;h++)for(int k=0;k<4;k++){
 double x1=j*105-210,y1=h*90-135,x2=x1+105,y2=k*90-135;
 line(x1,y1,x2,y2,smoke,3);double a=fmod(max(0.,T-t),3.)/.6-j;
 if(a>=0&&a<1)dot(mix(x1,x2,a),mix(y1,y2,a),6,cream);}
 for(int j=0;j<5;j++)for(int k=0;k<4;k++)dot(j*105-210,k*90-135,24,accents[j],ink,5);end();}
void scrolls(double x,double y,double s,double t){
 push(x,y,s);for(int j=0;j<6;j++)page(-119+j*42,30-13*j-36*beat(t+j*.32,1.65),1.32,accents[j],j*7-17);end();}
void panel(string h,Words a,Words b,double t,double u,double v,string foot=""){
 desk(ocean);head(h);row(a,313,t,.25);row(b,455,u,.26);if(foot!="")band(foot,v);}

