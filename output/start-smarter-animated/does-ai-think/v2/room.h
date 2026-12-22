// The edge of the door divides the two workspaces. Only the paper crosses it.
void reach(double x,double y,double scale,bool right){
 push(x,y,scale);if(right)CGContextScaleCTM(g,-1,1);
 C skin=right?0xb76b42:0xf4b680,sh=right?0x854128:0xd68158;
 // Back of hand, index extended, other fingers tucked back.
 path(-240,-25);L(-168,-35);Q(-130,-48,-101,-36);L(-15,-28);
 B(8,-26,8,-1,-13,0);L(-94,-3);
 Q(-69,-3,-70,13);Q(-70,22,-83,26);
 Q(-78,41,-96,48);Q(-99,66,-121,66);
 Q(-139,72,-157,65);L(-191,49);L(-240,55);paint(skin,ink,5);
 path(-94,-3);L(-124,-5);Q(-141,-3,-133,12);L(-112,24);L(-83,26);stroke(ink,4);
 path(-112,24);Q(-130,34,-109,45);L(-96,48);stroke(ink,4);
 path(-190,48);L(-148,53);Q(-134,57,-118,63);L(-140,66);L(-155,62);paint(sh);
 path(-171,-34);Q(-146,-73,-105,-63);L(-71,-53);Q(-58,-47,-69,-33);L(-108,-38);Q(-134,-42,-171,-34);paint(skin,ink,5);
 path(-29,-21);Q(-8,-25,-10,-14);Q(-9,-6,-29,-9);stroke(sh,3);
 rr(-231,12,52,102,6,white,ink,5);dot(-226,42,6,ink);
 rr(-557,10,631,127,10,right?lav:0x3557ca,ink,6);line(-268,-49,-268,68,ink,4);end();
}
void door(){
 rr(641,249,84,351,3,ink);
 rect(601,80,70,334,0xb8562c);rect(622,80,34,334,0xe98748);
 for(int y:{120,347}){rr(666,y,22,62,6,butter,ink,4);line(663,y-25,663,y+25,cream,3);}
 rr(597,268,31,107,5,butter,ink,5);rr(567,244,55,20,4,gold,ink,4);dot(543,244,27,butter,ink,5);
 line(531,234,537,230,white,4);dot(594,292,6,ink);line(594,292,594,304,ink,5);
}
void rulebook(double x,double y,double s){
 push(x,y,s,-6);label(0,0,253,175,8,ink,4,6);rr(2,1,237,163,5,cream,ink,3);
 rr(0,-12,253,160,7,berry,ink,5);line(-98,-90,-98,64,ink,5);
 line(-72,-61,99,-61,butter,3);line(-72,40,99,40,butter,3);
 txt("RULEBOOK",13,-13,29,white,BOOK,175);
 path(61,70);L(61,111);L(75,99);L(89,111);L(89,70);paint(butter,ink,3);end();
}
void wall(bool reply){
 bg(blue,2);rect(640,80,640,640,sea);
 for(int i=0;i<8;i++)line(694+80*i,82,694+80*i,432,0x0c7167,2);
 rect(0,420,1280,300,0xe8b381);rect(0,395,1280,25,cream);
 line(0,395,1280,395,ink,5);line(0,420,1280,420,ink,5);
 for(int i=-3;i<4;i++)line(640+192*i,424,640+301*i,720,0xd59864,3);
 line(0,619,1280,619,0xd59864,3);door();
 tag("OUTSIDE",271,147,26,butter,-1);tag("INSIDE",984,147,26,mint,1);
 rulebook(981,299,.93);
 if(T<51.52){
  txt("Can’t read Chinese",973,512,41,ink,HEAVY,522);
  double p=e(45.4,1.6);if(p>0)line(783,550,783+392*p,550,russet,6);
 }
 double t=reply?74.59:52.53, travel=reply?2.16:2.8;
 double p=e(t,travel),x=reply?971-661*p:292+678*p;
 if(!reply)x-=488*(1-e(43.49,1.48));
 double w=reply?192:162;
 noteCN(x,507,reply?.87:.95,reply,false,(reply?-1:1)*(2-4*p));
 double release=e(t+travel*.41,.66);
 double leadin=reply?1-e(t-.64,.48):0;
 if(release<1)reach(x+(reply?1:-1)*(w-9+435*release+170*leadin),522,.91,reply);
 if(!reply&&T>55.61)reveal("How are you?",274,277,405,55.61,cream,-2,40);
 if(reply&&T>77.24)reveal("I’m fine, thank you!",271,273,470,77.24,mint,-2,38);
}
void inspectNote(){
 bg(blue,2);
 head("Inside the room",151,52);
 double p=e(58.21,1.1);noteCN(877-237*p,364+6*p,1.05+.49*p,false,false,-5+4*p);
 reach(877-237*p+(1.05+.49*p)*159,388,1.21,true);
 reveal("Can’t read the note",640,545,571,60.51,butter,-1,40);
}
void snapshots(double x,double y){
 for(int j=0;j<2;j++){
  push(x+(j?29:-29),y+(j?6:-6),1,j?7:-13);
  label(0,0,205,155,4,white,4,4);rect(-89,-63,178,102,j?sky:peach);
  dot(43,-35,17,butter);path(-89,15);L(-44,-33);L(24,39);L(-89,39);paint(grape);
  path(-89,36);L(-8,-19);L(33,9);L(89,-11);L(89,39);L(-89,39);paint(teal);
  line(-75,56,-12,56,ink,4);end();
 }
}
