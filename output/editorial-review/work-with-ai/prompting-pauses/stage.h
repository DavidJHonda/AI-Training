void heading(int n,string word){
 double z=min(62.,62*1067./tw(word,62,HEAVY)),w=tw(word,z,HEAVY);
 dot(640-w*.5-32,151,35,butter,ink,5);txt(to_string(n),640-w*.5-32,151,43,ink,HEAVY);
 title(word,682,151,z,cream,HEAVY);
}
// A prompt is revealed in meaningfully grouped lines. No scrolling.
void lines(vector<string> a,double x,double y,double w,double z,double dy,vector<double> times={},int green=100,C color=ink){
 for(auto s:a)z=min(z,z*w/tw(s,z,BOLD));
 for(int j=0;j<a.size();j++){
  double at=j<times.size()?times[j]:0;
  if(T<at)continue;
  push(x,y+dy*(j-(a.size()-1)*.5)+10*(1-e(at,.21)));alpha(e(at,.18));
  txt(a[j],0,0,z,j>=green?pine:color,BOLD,w);end();
 }
}
void situation(){
 desk(ocean);
 if(T<46.18){
  push(0,64);split("Don’t make","AI guess.","",36.5);end();
  paper(926,416,"The project",{"What are you doing?","Who are you?","Who’s it for?"},{39.88,42.37,43.09},555,35);
 }else{
  desk(indigo);
  bool improved=T>=50.74;
  double at=improved?50.74:46.18;
  if(improved){
   enter(212,410,50.83);cog(0,0,1.81,butter,-T*25);wrench(0,0,.96,27+17*sin(T*2.6));end();
  }else{
   enter(211,414,46.2,-6);page(0,0,1.67);end();stamp("?",253,455,48.1,russet,1.15);
  }
  enter(819,409,at,improved?-1:2);
  notebook(0,0,811,improved?363:220);
  if(improved)lines({"I’m a high school senior writing","my Common App essay about how","fixing cars with my dad taught","me patience.","What should the opening help","the reader understand about me?"},0,14,749,44,48,{0,0,50.74,50.74,56.86,56.86},4);
  else lines({"What should my essay","opening do?"},0,16,727,49,56);
  end();
 }
 heading(1,"Share your situation");
}
void materials(){
 if(T<68.2){
  desk(brick);push(0,61);split("Show the","actual work.","",60.9);end();
  folder(925,482,1.07,"My draft",63.74,mint);
 }else if(T<73.84){
  desk(grape);
  for(int j=0;j<3;j++){enter(275+j*365,405,68.1+j*.83,4*j-4);page(0,0,1.74);tag(vector<string>{"Rubric","Numbers","Sources"}[j],0,27,34,accents[j]);end();}
 }else if(T<78.42){
  desk(pine);monitor(636,406,1.13,"Help me improve","my essay intro.",74.89,cream);
  stamp("NO DRAFT",939,542,76.74,russet,.72);
 }else{
  desk(ocean);enter(317,322,78.4,-2);label(0,0,523,177,8,cream);
  lines({"“Working with Dad taught","me a valuable lesson I’ll","never forget.”"},0,1,475,37,43);end();
  enter(317,509,79.17,2);label(0,0,523,122,8,butter);
  lines({"When did you","learn patience?"},0,0,456,39,42);end();
  enter(907,406,79.77,1);rr(0,0,591,336,38,white,ink,6);
  lines({"Here is my opening","paragraph.","Here is the essay question","I’m answering.","What is unclear","or generic?"},0,0,551,41,48,{0,0,82.99,82.99,85.89,85.89},4);end();
  if(T>81.56){dot(555,223,23,mint,ink,4);tick(555,223,e(81.56,.23)*.82,pine);}
  if(T>84.76){dot(555,451,23,mint,ink,4);tick(555,451,e(84.76,.23)*.82,pine);}
 }
 heading(2,"Give it the material");
}
void describe(){
 if(T<100.34){
  desk(grape);
  if(T<95.38){
   push(0,61);split("Pick a","format.","",88.6);end();
   enter(907,408,88.69,3);label(0,0,478,315,8,white);
   double p=e(93.63,.57);
   for(int j=0;j<3;j++){
    double u=e(89.42+j*.37,.44);
    rr(-101-p*73,-50+j*68,(178-156*p)*u,42-p*20,6+p*4,teal);
    rr(101-69*p,-50+j*68,(178+123*p)*u,42,7,j==0?butter:lav);
   }
   txt(T<93.85?"Table":"List",0,-116,42,ink,HEAVY);end();
  }else{
   push(0,61);split("Length","and tone.","",95.36);end();
   enter(922,379,95.31,-4);note(0,0,"One sentence","Keep it casual.",mint,0,505);end();
   reveal("Give an example.",914,550,448,97.95,butter,2,36);
  }
 }else{
  desk(indigo);
  bool better=T>=108.15;
  double t=better?108.15:100.34;
  push(204,398,1,-6+sin(T*1.9)*1.8);label(0,0,302,353,2,white);
  rect(-137,-163,274,270,indigo);
  for(int j=0;j<21;j++){push(-119+fmod(j*63.,230.),-153+fmod(T*41+j*76.,249.),1,j*70+61*T);rect(-3,-7,6,14,accents[j%6]);end();}
  trophy(0,-27,.68,0);txt("LACROSSE",0,141,32,ink,HEAVY);end();
  enter(817,407,t,better?-.8:1.3);
  label(0,0,818,better?362:202,30,white,6,9);
  if(!better)lines({"Write a caption for our","lacrosse championship photo."},0,0,762,47,54);
  else lines({"Write a caption for our team’s","photo after the lacrosse state","championship.","One sentence. No hashtags,","no emojis, nothing corporate.","Sound like a senior wrote it,","not the school account."},0,0,765,43,46,{0,0,0,112.44,112.44,116.51,116.51},5);
  end();
 }
 heading(3,"Describe the answer you want");
}
void oneJob(){
 if(T<130.9){
  desk(teal);
  for(int j=0;j<3;j++){
   double at=120.98+2.04*j;double x=260+380*j;
   if(j)routeLine(x-237,395,84,0,at-.31,.36,butter);
   enter(x,395,at,(j-1)*4);page(0,0,1.57);tag(vector<string>{"Thesis","Review","Outline"}[j],0,26,31,accents[j]);end();
  }
  if(T>126.32){push(1018,395);alpha(.76*e(126.32,.22));rr(0,0,253,302,8,teal);end();
   stamp("WAIT",1018,394,126.35,russet,.9);ring(641,424,107,51,127.9,butter);}
 }else if(T<140.81){
  desk(brick);
  for(int j=0;j<5;j++){enter(165+43*j,367+j*21,131.1+j*1.22,8*j-15);page(0,0,1.46,white);end();}
  enter(842,409,131.72,1);label(0,0,731,312,8,cream);
  lines({"Write me a 5-page paper","on the Cold War with an","outline, thesis, research,","MLA citations, and a","conclusion."},0,0,660,45,51);end();
  stamp("ALL AT ONCE",247,486,137.62,russet,.79);
 }else{
  desk(ocean,1);
  for(int j=0;j<14;j++)dot(60+fmod(j*143.,312.),240+fmod(j*49.+T*54,325.),2+j%3,white);
  rocket(142.5);
  enter(822,414,141.08,-1);label(0,0,795,335,13,white);
  lines({"Help me shape a strong thesis","for a 5-page paper on how","the Space Race reflected","Cold War tensions.","Let’s work on the thesis first."},0,-4,738,44,52,{0,0,141.08,141.08,148.85},4);
  if(T>149.28)line(-298,134,-298+596*e(149.28,.58),134,gold,7);end();
 }
 heading(4,"One job at a time");
}
void scene(){
 // Preserve the last readable frame throughout each complete speech gap.
 double outTime=T;
 if(outTime>=121.58188)T-=41670./48000;
 else if(outTime>=120.58189)T=119.91;
 else if(outTime>=89.38131)T-=32162./48000;
 else if(outTime>=88.38131)T=88.269;
 else if(outTime>=61.23725)T-=5390./48000;
 else if(outTime>=60.23725)T=60.237;
 double now=T;
 push();
 if(T<36.4){
  int k=0;for(int i=1;i<7;i++)if(T>=starts[i])k=i;
  draw(k,starts[k]);
 }else if(T<61.385)situation();
 else if(T<88.9713)materials();
 else if(T<120.974)describe();
 else if(T<152.13)oneJob();
 else if(T<156.39){desk(teal);split("Quick fact?","Just ask.","",152.13);phone(931,366,1.12,"?","Ask",152.73);}
 else if(T<172.13){
  bool big=T>=164.69;
  desk(pine);split(big?"Big project?":"An essay?",big?"Break it up.":"Give details.","",big?164.7:156.4);
  paper(903,376,"Your prompt",{"Situation","Material","Answer format","One job at a time"},{158.19,160.83,162.35,166.49},538);
  if(big)ring(934,522,185,39,168.55);
 }else ending("A prompt is a briefing,","not magic words.","The more the result matters, the more you bring.",172.2);
 end();
 for(double at:{13.4,23.8,36.4,61.385,88.9713,120.974,152.13,172.13}){
  if(abs(now-at)<.26){
   push(-1160+3590*q((now-at+.26)/.52),360,1,12);
   rect(-918,-760,1818,1520,mint);rect(-804,-760,1623,1520,butter);rect(-770,-760,99,1520,coral);end();
  }
 }
}
