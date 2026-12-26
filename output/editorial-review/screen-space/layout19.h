void sliders19(double x,double y,double s,bool lock){
 push(x,y,s);
 label(0,0,518,276,22,ink,5,9);
 for(int j=0;j<2;j++){
  double p=lock?1:e(87.76+j*.75,1.24);
  double h=-57+114*j;
  rr(-70,h,285,14,7,smoke);
  double pos=j?mix(-10,-135,p):mix(-148,21,p);
  rr(pos,h,57,58,11,j?lav:mint,ink,4);line(pos,h-14,pos,h+14,ink,5);
  char text[20];snprintf(text,20,"%.2f",j?mix(-.12,-.37,p):mix(.12,.81,p));
  word(text,153,h,44,j?lav:mint,MONO);
 }
 end();
}
bool edited(int k,double t){
 if(k==8){
  desk(teal);head("2    Gather the data");scrolls(636,345,.9,t);
  chips({"Books & websites","Chats & code","Images, audio & video"},{36.9,39,40.7});
  return true;
 }
 if(k==10){
  desk(indigo);
  double p=e(61.86,.54);
  head("The training loop",358-132*p,76-11*p);
  row({"Guess","Check","Adjust"},334,62.4,.86,-1,1120,94,53);
  linkTo(1013,267,399,26,65.3);
  band("Different examples and feedback",66.4,butter,493);
  return true;
 }
 if(k==12){
  desk(indigo);head("Peanut butter and ___",156,61);
  if(T>76.9){enter(348,317,76.9);tile(0,0,"cloud",417,peach,132,65);end();word("Guess",348,435,42);}
  if(T>80.35){enter(929,317,80.35);tile(0,0,"jelly",417,mint,132,65);end();word("Example",929,435,42);}
  strike(348,317,226,83.19,russet);
  if(T>84.15)tick(1073,310,1.3);
  return true;
 }
 if(k==13||k==27||k==28){
  bool lock=k>=27;
  desk(lock?pine:ocean,2);word(lock?"Trained weights stay fixed":"Training adjusts the weights",640,lock?134:157,58);
  sliders19(332,lock?361:345,lock?.83:.98,lock);word("Two example weights",332,lock?514:531,36,cream,BOLD);
  if(lock){
   if(T>=180.33){enter(944,307,180.33);balloon(0,0,551,"My dog’s name is Spot.",blue,43);end();}
   if(T>=188.35){enter(922,441,188.35);balloon(0,0,505,"He loves the beach.",mint,43);end();}
   if(T>190.89)marker(930,486,325,190.89);
  }else{
   word("Peanut butter and",924,271,49,cream,HEAVY,564);
   double f=e(88.1,2);
   word("jelly",930,366,82,butter,SERIF);
   rr(928,464,427,36,14,ink);double w=82+333*f;rr(720+w/2,464,w,28,12,mint);
   if(T>89.35)word("More likely here",930,537,40,mint);
   if(T>93.8){double p=e(94.23,.9);if(p>0){path(931,584);Q(626,673,336,588);stroke(cream,5);arrow(374,600,-38,-12,cream,5);}}
  }return true;
 }
 if(k==26){
  desk(brick,1);balloon(640,248,692,"What is 7 × 8?",blue,70);
  if(T>=173.5){enter(640-295*e(175.35,.52),419,173.5);balloon(0,0,580,"The answer is 54.",cream,55);end();}
  strike(544,419,88,175.87,russet);
  if(T>=176.18){enter(946,419,176.18,-3);tile(0,0,"7 × 8 = 56",535,mint,124,72);end();}
  return true;
 }
 return false;
}
