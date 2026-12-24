// A single heading stays in place while a question is reconsidered.
void heading(int n,string word){
 double w=tw(word,66,HEAVY);
 dot(640-w*.5-32,154,36,butter,ink,5);txt(to_string(n),640-w*.5-32,154,44,ink,HEAVY);
 title(word,682,154,66,cream,HEAVY);
}
void ask(vector<string> lines,double x,double y,double w,double start,int key,double next=0,double last=0){
 double z=46,dy=55;
 for(auto a:lines)z=min(z,46*w/tw(a,46,BOLD));
 for(int j=0;j<lines.size();j++){
  double a=(last&&j>=key)?last:(next&&j>=2)?next:start;
  double yy=y+dy*(j-(lines.size()-1)*.5);
  if(T<a)continue;
  push(x,yy+11*(1-e(a,.23)));alpha(e(a,.2));
  txt(lines[j],0,0,z,j>=key?pine:ink,BOLD,w);end();
 }
}
void debate(double t){
 push(241,428,1,-9+5*e(t,2));
 rr(0,87,25,133,9,butter,ink,7);rr(0,152,196,31,15,butter,ink,7);
 path(-108,-49);L(-108,-27);Q(-108,69,0,69);Q(108,69,108,-27);L(108,-49);stroke(ink,25);
 path(-108,-49);L(-108,-27);Q(-108,69,0,69);Q(108,69,108,-27);L(108,-49);stroke(mint,12);
 rr(0,-65,151,212,73,cream,ink,8);
 for(int j=-1;j<=1;j++)for(int d:{-1,1})line(d*26,j*26-78,d*67,j*26-78,ink,10);
 dot(0,-8,12,coral,ink,4);end();
 for(int i=-1;i<=1;i++){push(358,327,1,30*i-14);double p=17+8*sin(7*T+i*2);line(25,0,25+p,0,butter,10);end();}
}
void qualities(){
 if(T<92.12){
  desk(brick);
  if(T<81.95){
   push(0,58);split("Decided","already?","",73.3);end();
   enter(928,394,73.56,-6);note(0,0,"My answer","Prove it.",peach,0,458);end();stamp("BIASED",956,492,78.87);
  }else{
   bool better=T>=87.83;
   double a=better?87.83:81.95;
   enter(640,415,a,better?1:-2);label(0,0,977,277,6,better?cream:white,6,11);
   for(int j=-1;j<2;j++)line(-449,j*57+28,449,j*57+28,0xc4d4e8,2);
   if(better)ask({"What does the research","actually say about homework","and learning?"},0,0,840,a,0);
   else {
    ask({"Homework doesn’t help","students learn.","Can you help me prove it?"},0,0,847,a,3,85.12);
    strike(0,57,600,86.86);
   }
   tag(better?"Better":"First try",-335,-133,30,better?mint:peach);
   if(better){double p=e(89,.63);line(-167,91,-167+p*334,91,gold,7);pencil(-167+p*334,91,.72,78);}
   else pencil(391+15*sin(T*4),93,.85,25);
   end();
  }
  heading(1,"Open-minded");
 }else if(T<117.6){
  if(T<97.76){
   desk(ocean);push(0,62);split("Which","details?","",92.14);end();
   paper(928,419,"The situation",{"What do I do?","Where do I struggle?","What would help?"},{93.5,94.62,96.03},550);
  }else if(T<109.){
   desk(pine,1);line(55,583,432,583,white,7);
   double u=fmod((T-97.76)/1.12,1.),h=4*u*(1-u),x=244+55*sin((T-97.76)*1.47);
   rr(x,580,133-64*h,16,8,ink);
   ball(x,483-164*h,.84,(T-97.76)*62);
   bool better=T>=101.64;
   double a=better?101.64:97.76;
   enter(842,404,a,better?-1:2);notebook(0,0,742,354);
   if(better)ask({"I play basketball","as a point guard.","Sometimes I lose the ball","against pressure.","What drills fix that?"},0,17,671,a,4,105.25,107.1);
   else ask({"How do I get better","at sports?"},0,17,651,a,2);
   tag(better?"Better":"First try",201,-159,29,better?mint:peach);end();
  }else{
   desk(grape);enter(328,409,109,3);note(0,0,"Generic advice","Practice more.",peach,0,470);end();
   strike(328,443,323,112.88);enter(940,409,110.22,-3);note(0,0,"Targeted help","Pressure drills",mint,0,470);end();ring(943,445,183,49,114.75);
  }
  heading(2,"Specific");
 }else if(T<139.2){
  if(T<125.1){
   desk(indigo);push(0,60);split("Which","problem?","",117.7);end();
   for(int j=0;j<4;j++)dot(916,407,170-43*j,j%2==0?coral:cream,ink,4);
   routeLine(1144,217,-228,190,119.3,.85,butter);
   routeLine(709,570,98,-116,122.86,.68,lav);
  }else if(T<129.74){
   desk(brick);
   enter(405,407,125.1,-2);label(0,0,665,266,24,white);
   ask({"What energy drinks","work best for staying","awake in class?"},0,0,593,125.1,3);tag("First try",-182,-132,30,peach);end();
   for(int j=0;j<3;j++){enter(851+j*142,415,125.19+.32*j,-7+7*j);rr(0,0,119,262,22,accents[j],ink,6);rr(0,-127,113,19,9,white,ink);txt("?",0,0,86,ink,HEAVY);end();}
  }else{
   desk(teal);clockFace(231,404,1.17,7.7+.43*e(129.8,6));
   enter(824,404,129.74,-1);notebook(0,0,781,369);
   ask({"I keep falling asleep in","first period, even when","the class is interesting.","What could be making me so","tired and what can I change?"},0,17,716,129.74,3,0,135.36);
   tag("Better",232,-156,29,mint);end();
  }
  heading(3,"On target");
 }else{
  desk(ocean);
  if(T<146.25){
   push(0,57);split("Leave","room.","",139.3);end();
   note(936,367,"Yes or no?","",peach,4,435);strike(936,367,307,142.57);reveal("Tell me why.",936,531,419,143.9,mint);
  }else{
   debate(146.25);
   bool better=T>=150.23;
   double a=better?150.23:146.25;
   enter(830,415,a,better?-1:2);path(-355,20);L(-445,95);L(-355,83);paint(white,ink,8);
   rr(0,0,746,315,64,white,ink,7);
   if(better)ask({"What would joining debate","add to my week and what","would I have to give up for it?"},0,0,672,a,0);
   else ask({"Should I join the","debate team?"},0,0,663,a,2);
   tag(better?"Better":"First try",194,-155,30,better?mint:peach);
   if(better){double p=e(153.3,.7);line(-247,93,-247+494*p,93,gold,8);}end();
  }
  heading(4,"Open-ended");
 }
}
