// Draw a phase label only during that phase. The training loop and the
// comparison between phases have their own visual structure.
bool trainingExample(int k,double t){
 if(k<15||k==18||k>25)return false;
 int phase=k<18?1:k<23?2:3;
 auto heading=[&](){numberedHeading(phase,Words{"Pretraining","Instruction tuning","Preference tuning"}[phase-1],147);};
 if(k==17||k==20||k==22){
  // Keep the example and its feedback under a single heading.
  desk(k==22?teal:indigo,1);
  heading();
  bool human=k==20;
  double at=k==17?117.3:human?133.65:144.6;
  string response=k==17?"Studying is a skill you can develop.":human?"1. Quiz yourself.    2. Space out practice.":"1. Study.    2. Study some more.";
  string feedback=k==17?"Did it follow the request?":human?"Practice with human examples":"It followed the format. Is it useful?";
  balloon(900,299,562,"List two study tips.",blue,42);
  if(T<at){
   for(int j=0;j<3;j++)dot(175+j*31,434,9+2*sin(7*T-j),cream);
  }else{
   double w=min(1010.,tw(response,40,HEAVY)+96);
   enter(90+w/2,435,at);balloon(0,0,w,response,mint,40);end();
  }
  reveal(feedback,640,577,880,k==17?118.6:human?135.8:147,butter,-1,37);
  return true;
 }
 if(k==16){
  desk(indigo);heading();
  word("Patterns in language and code",640,257,45);
  row({"for","i","in","range","(3)",":"},368,109.5,.42);
  row({"One","two","three","four","five","…"},488,112,.48);
  band("Fluent text",114.4,butter,601);
  return true;
 }
 if(k==24){
  desk(ocean);heading();
  word(T<164.15?"Which answer helps you study?":"Clear, useful and accurate",640,263,48);
  field(634,382,1099,"A","Just study harder.",157.8,peach);
  field(634,534,1099,"B","Close the book. Try a practice question.",159.65,mint);
  if(T>=162.3)tick(1132,530,1.21);
  return true;
 }
 desk(k==15?ocean:k==19?teal:k==25?pine:indigo,1);heading();
 if(k==15){
  lead("Learn","patterns",318,382);
  if(T>=104.15)reveal("Over 1,000 lifetimes of text",330,557,541,105.2,butter,-2,36);
  scrolls(925,435,1.04,104.6);
 }else if(k==19){
  lead("Follow","a request",318,437);
  folder(920,437,1.04,"Q + A",t);
 }else if(k==23){
  lead("Learn from","comparisons",318,437);
  paper(913,445,"Feedback",{"Clear?","Useful?","Accurate?"},{152,153.8,155.8},458);
 }else{
  push(0,62);
  if(k==21)split("Move toward","the example","Adjust the weights",t);
  else split("Favor replies","like the winner","Adjust the weights",t);
  end();
  weights(923,436,1.06,t);
 }
 return true;
}
