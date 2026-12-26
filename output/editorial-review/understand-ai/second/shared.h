// Draw at the published project’s native 1280 x 720 coordinates.
void word(string s,double x,double y,double size,C c=cream,int face=HEAVY,double w=0){
 txt(s,x,y,size,c,face,w);
}
void plain(string s,double x,double y,double z,C c=ink,int face=BOLD,double w=0){
 txt(s,x,y,z,c,face,w,0);
}
void marker(double x,double y,double w,double t,C col=butter){
 if(T>=t)line(x-w/2,y,x-w/2+w*e(t,.38),y-4,col,8);
}
void dogFace(double x,double y,double size,double look=0){
 push(x,y,size,look);
 oval(0,0,88,85,cream,ink,6);oval(-32,-14,37,51,peach);
 for(int side:{-1,1}){
  push(77*side,-32,1,-21*side);oval(0,0,30,64,0x8D4D31,ink,6);end();
  dot(34*side,-10,10,ink);dot(34*side+3,-13,3,white);
 }
 oval(0,16,16,11,ink);path(-26,34);Q(-14,53,0,30);Q(14,53,26,34);stroke(ink,5);end();
}
void namePrompt(double y,double z=58){
 word("What should I name my new dog?",640,y,z,cream,HEAVY,1160);
}
void motionDot(double from,double to,double y,double time,double duration,C c){
 double p=e(time,duration);if(p>0&&p<1)dot(mix(from,to,p),y-20*sin(p*pi),10,c);
}
