void rackF(double x,double y,double s,double t){
push(x,y,s);for(int j=-1;j<=1;j++){push(143*j,0,1);label(0,0,133,322,11,ink,5,5);for(int i=0;i<8;i++){double y=i*38-132;rr(0,y,118,30,5,lav);line(-44,y,4,y,ink,7);dot(35,y,9,sin(T*4+j+i*9)>0?butter:teal,ink,2);}end();}end();}
void raceF(string h,double t,Words a,string cap){desk(indigo);head(h);for(int j=0;j<3;j++){double y=267+91*j;tile(259,y,a[j],328,cream,72,35);progressT(815,y,692,(.12+.86*e(t+.18*j,3+j))*(1-j*.07),accents[j]);}band(cap,t+3.4);}
void speedF(double t){dial(930,364,172,.12+.76*e(t,3)+.032*sin(T*6));}
void targetF(double x,double y,double s,double t){push(x,y,s);for(int i=5;i>0;i--)dot(0,0,i*34,i%2?coral:cream,ink,4);push(70*(1-e(t+.55)), -70*(1-e(t+.55)));line(0,0,158,-158,ink,13);path(117,-117);L(112,-165);L(164,-217);L(165,-163);L(217,-163);L(165,-112);paint(butter,ink,5);end();end();}
