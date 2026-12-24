// Fixed left/right reference throughout the example, including the mistaken output.
// The lesson's own marked-up paper is displayed directly, without its surrounding slide.
CGImageRef originalMemo(){
 auto p=CGDataProviderCreateWithFilename("playlist.jpg");
 auto whole=CGImageCreateWithJPEGDataProvider(p,nullptr,false,kCGRenderingIntentDefault);
 CGDataProviderRelease(p);
 if(!whole||CGImageGetWidth(whole)!=1600||CGImageGetHeight(whole)!=747)abort();
 auto memo=CGImageCreateWithImageInRect(whole,CGRectMake(827,281,687,380));
 CGImageRelease(whole);
 return memo;
}
void markNote(double x,double y,double dx,double dy,double t,double angle,C c=butter){
 if(T<t)return;
 push(x,y,1,angle);CGContextSetBlendMode(g,kCGBlendModeMultiply);alpha(.73);
 double f=e(t,.54);
 line(-dx,0,-dx+2*dx*f,-1.8*f,c,dy);end();
}
void handwritten(){
 static auto memo=originalMemo();
 push(942,413);
 label(0,0,586,330,10,cream);
 push(0,0);CGContextScaleCTM(g,1,-1);CGContextSetInterpolationQuality(g,kCGInterpolationHigh);
 CGContextDrawImage(g,CGRectMake(-289,-160,578,320),memo);end();
 // Align the marks with the native coordinates of the lesson artwork.
 push(-289,-160,578./687);
 if(T>=164.1&&T<168.94)markNote(339,104,136,37,164.1,-6);
 if(T>=168.94&&T<208.64){
  markNote(615,70,50,30,169.12,-17);
  markNote(632,91,35,29,169.48,-13);
  markNote(609,293,54,30,171.3,-16);
  markNote(619,324,37,28,171.65,-10);
 }
 if(T>=207.6&&T<217.3){
  markNote(455,212,117,39,208.64,-7);
  ring(458,213,148,42,210.05,russet);
 }
 if(T>=220.25&&T<229.83){
  if(T<223)markNote(334,102,135,37,220.25,-6);
  if(T>=222.78){
   ring(589,74,87,51,222.81,teal,.51);
   ring(581,307,94,49,223.33,teal,.51);
   ring(456,211,141,41,224.1,russet,.51);
  }
 }
 if(T>=244.8){
  ring(457,212,146,42,245.25,russet,.5);
  if(T>=247.3)ring(581,307,94,49,247.4,teal,.6);
 }
 end();end();
}
void gridTable(){
 push(338,413);
 label(0,0,584,330,10,white);
 rr(0,-120,576,82,6,lav);
 double a[]={-178,36,214};
 // The erroneous result includes one extra record. No intended song disappears.
 double extra=e(241.35,.68),h=240/(3+extra);
 if(T>=149&&T<159.45){
  if(T<154.96)rr(0,-81+h*(.5+2*e(151.3,3)),574,h-4,4,butter);
  else{int j=min(2,int((T-154.96)/1.46));rr(a[j],0,j==2?140:204,320,6,butter);}
 }
 if(T>=169.6&&T<207.60){
  if(T<172.18)rr(0,-41,574,75,4,butter);
  else if(T<174.66)rr(0,119,574,74,4,butter);
 }
 if(T>=225.31&&T<229.83)rr(215,39,138,234,6,mint);
 if(extra>.001)rr(0,160-h*extra/2,574,(h-2)*extra,5,T>245.18?rose:white);
 for(int j=0;j<3;j++)txt(vector<string>{"Song","Artist","Play order"}[j],a[j],-121,28,ink,HEAVY,j==2?127:190);
 for(double z:{-70.,143.})line(z,-163,z,163,ink,3);
 for(int j=0;j<4;j++){
  if(j==3&&extra<.02)continue;
  double y=-80+h*(j+.5);
  line(-289,y-h*.5,289,y-h*.5,ink,3);
  if(j==3&&extra<.78)continue;
  push(0,y);if(j==3)alpha(e(241.76,.4));
  txt(songs[j],a[0],0,27,ink,BOLD,196);
  txt(j==3?"Taylor Swift":artist[j],a[1],0,27,ink,BOLD,194);
  txt(to_string(j+1),a[2],0,31,grape,HEAVY);
  end();
 }
 if(T>=245.28)ring(-178,130,99,25,245.286,russet,.45);
 end();
}
void comparison(){
 bg(sea,2);
 string titleLine="Same playlist. Different formats.";
 if(T>=212.43)titleLine="How does AI know to skip it?";
 if(T>=216.87)titleLine="Learned patterns";
 if(T>=220.25)titleLine="Clues in the handwriting";
 if(T>=225.31)titleLine="What did the writer mean?";
 if(T>=229.83)titleLine="What could go wrong?";
 if(T>=235.04)titleLine="Harder to predict and check";
 if(T>=241.26)titleLine="Check the generated playlist.";
 if(T>=250.49)titleLine="Looks good. Still wrong.";
 head(titleLine,132,49);
 double active=e(162.11,.5);
 for(int j=0;j<2;j++){
  double x=j?942:338;
  C color=j?mint:butter;
  bool focus=T<162.11?!j:T<225.31?j:T<229.83?!j:T<241.26?j:true;
  string s=j?"Unstructured data":"Structured data";
  txt(s,x,206,36,focus?color:white,HEAVY,531);
  if(focus){double z=j?163:142;double p=j?active:1;line(x-z*p,232,x+z*p,232,color,5);}
 }
 gridTable();handwritten();
 if(T>=241.26){
  string m=T<245.18?"Does every song belong?":T<248.5?"The AI included a song the writer crossed out.":"Check the order, too. Which song goes last?";
  txt(m,640,615,35,butter,HEAVY,1160);
 }
 if(T>=230&&T<241.26){
  tag("Password • Exact match",338,620,25,butter,0);
  if(T>233.18)tag("Handwriting • Learned patterns",942,620,25,mint,0);
 }
}
