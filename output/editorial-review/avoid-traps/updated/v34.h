vector<double> transitions={};
void feed(double x,double y,double s,double t,bool calendar=false){
 push(x,y,s);label(0,0,518,405,33,white,6,9);
 principal(0,calendar?-57:-48,calendar?.63:.69,t);txt("“School is closed",0,101,40,ink,HEAVY);
 txt("next week.”",0,150,42,ink,HEAVY);end();}
// The student's questions and replies share one speech-bubble treatment.
void student(Words lines,C paper=butter,double size=62){
 desk(indigo);push(640,363,1,-1.4);
 label(0,0,1110,304,35,paper,6,10);
 path(-332,140);L(-381,219);L(-222,140);paint(ink);
 path(-327,134);L(-366,200);L(-234,134);paint(paper);
 copyLines(lines,0,0,size,1026,ink,HEAVY);end();
}
bool revise(int k,double t){
 if(k==1){desk(teal);thought({"Cheaply and","convincingly."},337,377,64,568);
  push(935,374,1,3);label(0,0,456,307,26,white);rr(0,-22,420,219,18,ink);
  beam(0,-22,.82,4.26);progressT(0,115,384,e(4.3,3.6),coral);end();return true;}
 if(T>=47.3&&T<55.15){
  desk(teal);head("The Fake Trap",171,67);double p=e(50.47,.56);
  duo("Believe it",{"“It looks real,","so it must be true.”"},640-293*p,423,cream,547,45);
  if(p>0){push();alpha(p);duo("Dismiss it",{"“It could be fake,","so it must be false.”"},930+90*(1-p),423,lav,547,45);end();}
  return true;}
 if(T>=55.15&&T<90.23){student({"Suspect a fake?"},butter,80);return true;}
 if(T>=106.56&&T<110.1){
  desk(indigo);thought({"Three ways to"},640,300,78,1130);thought({"check a clip"},640,441,103,1100,butter,SERIF);return true;}
 if(k==20){desk(ocean);head("What about AI detectors?",164,55);monitor(337,390,.86,"Detector","Likely real",101);thought({"A clue,","never a ruling."},931,401,54,514);return true;}
 if(T>=110.1&&T<129.18){
  int n=T<115.11?1:T<123.42?2:3;
  point(n,Words{"Source","Context","Corroboration"}[n-1],pine);
  if(n==1){verifyT(317,424,1.03,110.18);thought({"Who posted it?"},897,350,54,622);
   if(T>112.35)thought({"How would they know?"},897,481,48,623,mint);}
  if(n==2){
   // Pull back from the cropped excerpt to show the missing context.
   push(331,429,1,-3);double p=e(119.67,1.06);
   label(0,0,526,230,18,ink,4,8);
   for(int j=-7;j<=7;j++)for(int d:{-1,1})rr(j*34,d*92,18,16,3,cream);
   for(int j=-1;j<=1;j++){
    push(j*167,0);if(j!=0)alpha(.12+.88*p);
    rr(0,0,155,141,9,j==0?butter:mint);
    if(j==0){path(-15,-28);L(28,0);L(-15,28);paint(ink);}
    else txt(j<0?"Before":"After",0,0,32,ink,HEAVY,135);end();}
   end();
   thought({"When was it","recorded?"},914,348,53,578);
   if(T>120.06)copyLines({"What came before","and after the clip?"},914,524,44,599,mint,HEAVY);}
  if(n==3){
   push(328,421);
   for(int j=-1;j<=1;j++){
    double p=e(123.45+(j+1)*.27,.57);
    line(0,-59,j*180*p,-59+154*p,white,5);
    if(p>0){push(180*j,98,p);label(0,0,157,80,15,lav,4,5);txt("Repost",0,0,33,ink,HEAVY,142);end();}}
   label(0,-99,275,93,16,butter);txt("One post",0,-99,40,ink,HEAVY);end();
   thought({"A repost is the","same source."},909,350,50,594);
   if(T>125.47)copyLines({"Who can confirm this","independently?"},909,518,43,598,mint,HEAVY);}
  return true;}
 if(T>=129.18&&T<150.86){
  desk(indigo);
  if(T<141.09){
   // Anchor the relative date to the student's calendar, not the recording date.
   double p=e(132.86,.38);
   feed(339,385-63*p,.98,129.18,true);
   if(p>0){push();alpha(p);rr(339,586,511,104,17,butter,ink,5);
    txt("March 8–12",339,586,56,ink,HEAVY,451);end();}
  }else feed(339,385,.98,129.18);
  if(T<135.28){
   if(T<130.31){thought({"Let’s put this","into practice."},913,379,52,550);}
   else if(T<133.83){
    push(915,380,1,-2);label(0,0,538,242,28,mint,5,8);
    txt("Group chat",0,-65,40,ink,HEAVY);
    copyLines({"“Is school really","closed next week?”"},0,38,43,481,ink,BOOK);end();
   }else thought({"What do you tell","the group chat?"},923,379,56,554);
  }
  else if(T<141.09){
   if(T<140.69)thought({T<140.1?"Do the dates match?":"Different weeks."},928,163,48,556,T<140.1?cream:butter);
   else copyLines({"The caption could","still be wrong."},928,157,43,556,butter,HEAVY);
   label(928,447,526,383,17,cream);
   rr(928,309,520,104,14,teal);
   for(int x:{759,1097})rr(x,257,22,54,10,white,ink,4);
   txt("School website",928,313,46,white,HEAVY,488);
   txt("School closed",928,444,48,ink,BOOK,481);
   line(695,516,1161,516,ink,3);
   txt("March 1–5",928,586,56,ink,HEAVY,451);
   ring(339,586,212,46,138.05,russet,.55);
   ring(928,586,197,46,138.79,russet,.55);
  }else if(T<146.05){thought({"Call the school office."},920,282,49,547);slip({"Use a number","you already know."},927,466,544,mint,44,-2);}
  else{stamp("UNVERIFIED",922,344,146.11,russet,1.03);if(T>=147.04)txt("Wait for confirmation.",922,493,47,white,HEAVY,532);}
  return true;}
 if(T>=154&&T<154.37){student({"A fake about you?"},butter,77);return true;}
 if(T>=154.37&&T<160.25){
  desk(teal);handset(325,377,.92,"Profile",{"Your name","Wrong account"},154.46);
  thought({"A fake account","uses your name."},883,328,53,637);
  if(T>=158.52)thought({"Tell an adult you trust."},883,506,48,685,butter);return true;}
 if(T>=160.25&&T<160.50){
  student({"“Someone is pretending to be me online.","Can you help me report it?”"},mint,53);return true;}
 if(k==31||k==33){
  bg(0x15284a);bool safe=k==31;
  head(safe?"If it’s safe, write down":"Sexual images of anyone under 18",161,51);
  Words a=safe?Words{"The username","The link","The date"}:Words{"Don’t take a screenshot.","Don’t download it.","Don’t forward it."};
  for(int j=0;j<3;j++){double at=safe?vector<double>{160.32,163,164.34}[j]:vector<double>{173.61,175,176.31}[j];if(T>=at){
   double y=302+116*j;rr(640,y,1010,96,13,white);dot(198,y,12,safe?teal:russet);txt(a[j],252,y,43,ink,HEAVY,862,0);}}
  return true;}
 if(T>=187.67&&T<191.76){
  bg(0x15284a);txt("Take It Down",640,208,58,butter,HEAVY);
  copyLines({"Only for an image of you","already on your device."},640,321,43,1130,white);
  txt("CyberTipline",640,481,58,butter,HEAVY);txt("Report the image.",640,563,44,white,BOLD);return true;}
 if(T>=191.76){closeScene({"Seeing or hearing","isn’t proof anymore."},{"Check the source, not the pixels."},194.11);return true;}
 return false;}
