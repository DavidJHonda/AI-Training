// All scene boundaries use the new audio clock.
vector<double> transitions={72.93,95.93,127.62,164.88};
void essay32(){
 desk(pine);
 if(T<33.42){
  bookT(931,383,1.09,"GATSBY",butter,6-4*e(26.4,5.8));
  thought({"Evaluate my","Gatsby introduction."},350,385,57,593);
  return;
 }
 // Keep the student's draft in one place during both replies.
 double p=e(42.95,.55),y=387-161*p;
 double z=41-3*p;
 double w=1160;
 label(640,y,w,243-23*p,15,white,5,8);
 for(int j=0;j<8;j++)dot(87,y-84+j*24,5,0xc6bdaa);
 line(110,y-117+11*p,110,y+117-11*p,0xe49e91,3);
 Words lines={"The American Dream is something that many people",
 "have thought about over the years. Some people",
 "achieve it and some don’t. In The Great Gatsby,",
 "Fitzgerald explores this idea."};
 for(int i=0;i<4;i++){
  double baseline=y+(i-1.5)*(z+9);
  double size=min(z,1058./tw(lines[i],1,BOOK));
  txt(lines[i],144,baseline,size,ink,BOOK,1058,0);
 }
 if(T<43.47)return;
 if(T<58.52){
  double a=1-e(58.26,.26);push(640,506+16*(1-e(43.47,.31)));alpha(a*e(43.47,.31));
  label(0,0,1160,237,21,cream,5,8);
  copyLines({"“Great start! You’ve clearly identified","the central theme.","This is a strong foundation.”"},0,0,46,1090,ink,BOLD);
  if(T>50.23)line(-288,91,-288+576*e(50.23,.62),91,russet,6);
  end();
 }else{
  double a=e(58.52,.24);push(640,506+14*(1-a));alpha(a);
  label(0,0,1160,257,21,mint,5,8);
  Words text={"“You’ve named your topic: the American Dream.",
   "But ‘Fitzgerald explores this idea’ leaves me wondering",
   "what you think he shows about it. What does Gatsby’s",
   "experience suggest about that dream?”"};
  double font=40;
  for(auto &part:text)font=min(font,1088./tw(part,1,BOLD));
  for(int j=0;j<4;j++)txt(text[j],-541,(j-1.5)*52,font,ink,BOLD,1088,0);
  // Move the reading cue through the feedback, keeping the draft unmarked.
  auto underline=[&](int j,string phrase,double start,double duration,double stop){
   double progress=e(start,duration),opacity=1-e(stop,.18);
   if(progress<=0||opacity<=0)return;
   auto run=typeset(text[j],BOLD);
   auto at=[&](size_t pos){
    string prefix=text[j].substr(0,pos);
    auto str=CFStringCreateWithCString(0,prefix.c_str(),kCFStringEncodingUTF8);
    double x=CTLineGetOffsetForStringIndex(run.l,CFStringGetLength(str),nullptr);
    CFRelease(str);return -541+(x-run.b.origin.x)*font/100.;
   };
   auto k=text[j].find(phrase);if(k==string::npos)return;
   double left=at(k)+1,right=at(k+phrase.size())-1,h=(j-1.5)*52+21;
   push();alpha(opacity);line(left,h,left+(right-left)*progress,h,0x8a2236,4.5);end();
  };
  underline(0,"named your topic",61.45,.58,63.03);
  underline(2,"what you think he shows about it",63.12,.83,67.68);
  underline(2,"What does Gatsby’s",67.83,.44,73);
  underline(3,"experience suggest about that dream?",68.27,.82,73);
  end();
 }
}
void sycophancy32(){
 if(T<76.50){
  desk(brick,1);
  title("Sycophancy",640,307,85,butter,HEAVY,1080);
  title("Excessive flattery or agreement",640,459,62,cream,SERIF,1140);
 }else if(T<83.5){
  desk(grape);
  head("April 2025",188);
  card(640,418,924,254,"A gag gift pitch",{"Poop on a stick"},77.16,cream,-2);
 }else {
  desk(indigo);head("ChatGPT’s response",165,57);
  double p=e(85.8,.23);
  if(p<1){push();alpha(1-p);for(int j=0;j<3;j++)dot(586+j*54,400+10*sin(5*T-1.3*j),13,cream);end();}
  if(T>85.82){enter(614,310,85.82,-1);tile(0,0,"“Honestly, this is absolutely brilliant.”",1070,butter,110,49);end();}
  if(T>91.5){enter(815,454,91.5,2);tile(0,0,"“It’s genius.”",540,mint,98,48);end();}
  if(T>93.68){enter(490,573,93.68,-2);tile(0,0,"“It’s performance art…”",704,peach,99,47);end();}
 }
}
void reason32(){
 if(T<99.48){
  desk(ocean,1);
  thought({"Why does the"},640,312,83,1140);
  title("Flattery Trap happen?",640,457,81,butter,SERIF,1140);
 }else if(T<119.11){
  bool reward=T>=115.04;
  desk(indigo);head(reward?"Praise can win":"Reviewers compare answers",178,55);
  duo("Reply A",{"“Great start!","Strong foundation.”"},347,416,cream);
  duo("Reply B",{"“What does Gatsby’s","money fail to buy?”"},930,416,mint);
  if(T>116.29)tick(529,325,1.8,teal);
  else cursor(993-459*e(113.18,2.6),564,.78);
 }else{
  desk(ocean);head("Training reinforces the pattern",178,55);
  thought({"Feedback can make","praise more likely."},343,426,49,556);weights(923,430,.96,119.1);
 }
}
bool revise(int k,double t){
 if(T<23.23)return false;
 if(T<26.47){
  desk(grape,1);push(640,380,1+.024*e(23.2,3),-1.6);
  title("Flattery Trap",0,-74,77,cream,HEAVY,1120);
  title("The praise feels good.",0,71,81,butter,SERIF,1110);end();
 }else if(T<72.93)essay32();
 else if(T<95.93)sycophancy32();
 else if(T<127.62)reason32();
 else if(T<130.66){
  desk(indigo,1);thought({"Three moves to fight"},640,308,74,1123);
  title("the Flattery Trap",640,465,88,butter,SERIF,1098);
 }else if(T<179.52){
  int n=T<144.27?1:T<164.88?2:3;
  point(n,Words{"Share your opinion last","Ask for the gaps","Use a rubric"}[n-1],n==1?pine:n==2?ocean:indigo);
  double start=n==1?139.0:n==2?150.75:169.98;
  if(T<start){string weak=Words{"I think this plan is good. Thoughts?","Is my essay good?","Grade this."}[n-1];slip({weak},640,403,1030,cream,51,-1);strike(640,404,tw(weak,51)+22,start-.91);}
  else if(n==1)slip({"Evaluate this plan before","I tell you what I think."},640,408,1007,mint,55);
  else if(n==2){double p=e(157.61,.68);slip({"What’s weak, what’s missing, and what","would someone who disagrees say?"},640,408-70*p,1110,mint,47);
   if(p>0){push();alpha(p);txt("A topic is clear. A thesis is missing.",640,543,47,white,HEAVY,1114);end();}}
  else slip({"Grade it against this rubric, quote the","evidence, and show how to move up one level."},640,408,1145,mint,46);
 }else closeScene({"Ask AI to improve the work"},{"rather than asking it to approve of you."},182.26,pine);
 return true;}
