const C deep=0x10223a,deep2=0x1b3656,aqua=0x58e1cf,muted=0xabc2d6,paper=0xf7f1df,pink=0xff9b98;
void mid(string s,double y,double z=40,C c=navy,int face=HEAVY,double w=1160){txt(s,640,y,z,c,face,w);}
void centerLines(Lines l,double x,double y,double w,double z=34,C c=navy,int face=BOLD,double gap=1.26){for(auto &s:l){txt(s,x,y,z,c,face,w);y+=z*gap;}}
void cap(string a,double x,double y,double w=450,C c=jade){lt(a,x,y,22,c,MONO,w);}
void stage(string a,string b,C back=deep){
 bg(back,2,deep2==back?sky:muted);rect(0,80,1280,72,back);lt(a,54,116,27,aqua,MONO,734);txt(b,1220,116,23,cream,MONO,440,1);line(54,151,1226,151,muted,1);}
void rule(double x,double y,double w,C c=0xbbc5d2){line(x,y,x+w,y,c,2);}
void fade(double start,double dur=.38){push();alpha(e(start,dur));}
void halo(double x,double y,double w,double h,C c=butter){rr(x,y,w,h,12,c);}
void labelrow(Lines l,double x,double y,double width,double h,double size,int focus=-1,C c=white,C sel=butter,C fg=navy){
 double dx=width/l.size();for(int k=0;k<l.size();k++){double a=x+(k+.5)*dx;rr(a,y,dx-9,h,10,k==focus?sel:c);txt(l[k],a,y,size,fg,BOLD,dx-24);}}
void sweep(double x,double y,double a,double b,double t,C col=teal,double width=5,double d=.6){
 if(T<t)return;double p=e(t,d);line(x,y,mix(x,a,p),mix(y,b,p),col,width);dot(mix(x,a,p),mix(y,b,p),width*1.36,col);}
void underMark(double x,double y,double w,double t,C c=teal){if(T>t)line(x,y,x+w*ramp(t),y,c,5);}
void timer(double x,double y,double w,double frac,C c=teal){rr(x+w/2,y,w,7,3,muted);if(frac>0)rr(x+w*sat(frac)/2,y,w*sat(frac),7,3,c);}
void ribbon(string text,C c=navy,C fg=white,int z=34){rr(640,648,1178,90,16,c);txt(text,640,648,z,fg,BOLD,1126);}
void doc(string a,string b,C background=paper){bg(background);lt(a,62,134,26,jade,MONO,745);txt(b,1216,134,23,grey,MONO,443,1);rule(62,173,1154,navy);}
void phoneFrame(double x,double y,double w,double h,C color=white){rr(x,y,w+18,h+18,48,ink);rr(x,y,w,h,41,color);rr(x,y-h/2+20,w*.25,14,7,ink);}
void dash(double x,double y,double a,double b,double d,C c=navy,double width=4){double len=hypot(a-x,b-y);for(double j=0;j<len;j+=d){double k=min(len,j+d*.5);line(mix(x,a,j/len),mix(y,b,j/len),mix(x,a,k/len),mix(y,b,k/len),c,width);}}

