vector<double> transitions={};
void calmPoint(int n,string name,Words words){
 bg(0x15284a);numberedHeading(n,name,202);copyLines(words,640,423,53,1130,white,BOLD,1.48);}
#include "support_story.h"
bool revise(int k,double t){
 if(k==2){desk(teal);head("You tell them the same thing",176);tray(331,403,1.04,-7);handset(923,381,.76,"Chatbot",{"I’m here."},11.51);txt("Your older sister",331,560,44,cream,HEAVY);return true;}
 if(k==3){desk(indigo);slip({"“At school, I’ve been eating lunch alone for","like two weeks. I don’t like it, and I’m not","sure what to do.”"},640,372,1133,white,46,-1);return true;}
 if(k>=4&&k<=7){
  desk(pine);
  if(k==4||k==6){
   head("What happens next?",159,54);duo("Your sister",T<23.07?Words{"…"}:Words{"“Come sit with me","and Jess tomorrow.”"},347,405,cream);
   duo("Chatbot",T<36.5?Words{"…"}:Words{"“I’m sorry. Eating alone","can feel isolating.”"},931,405,mint,537,38);
  }else{
   head("Tomorrow at lunch",154,52);label(638,385,1118,284,60,0xffd28b,5,7);
   double p=k==5?e(27.45,2.57):1;tray(449-151*p,381,.92,4);tray(823-186*p,388,.91,-5);
   if(p>0){push();alpha(p);tray(982,795-414*p,.92,17-13*p);end();}
   if(k==5)chips({"Your sister","Jess","You"},{29.37,29.71,30.03},592,1030);
   else txt("A chatbot can’t join you at the table.",640,584,44,white,HEAVY,1103);
  }return true;}
 if(k==9){desk(pine);head("Support Trap",212,64);thought({"Mistaking supportive words","for actual support."},640,431,61,1145,butter,SERIF);return true;}
 if(T>=65.95&&T<76.12){support::situations();return true;}
 if(k==13){say(1,"Venting",{"I’m frustrated about that group project.","I need to cool down before I post."},ocean);return true;}
 if(k==14){point(1,"Venting",ocean);thought({"Pause before","posting."},351,407,60,502);handset(927,416,.81,"Draft",{"Take a breath.","Save for later."},84.58);return true;}
 if(k==15&&T<95.24){say(2,"Preparation",{"Help me practice telling my mom","about my grades."},pine);return true;}
 if(T>=95.24&&T<103.66){
  point(2,"Preparation",pine);
  slip({"“Mom, I’m nervous about telling you this.","My grades have slipped, and I’d like your","help figuring out how to get back on track.”"},640,385,1138,mint,46);
  if(T>101.1)txt("She needs to hear it from you.",640,593,46,cream,BOLD);
  return true;}
 if(k==17||k==18){calmPoint(3,"Danger",{"If someone may be unsafe,","leave the chat and tell someone","who can act immediately."});return true;}
 if(k==19){bg(support::navy);copyLines({"Use AI to prepare for people,","not to replace them."},640,380,61,1130,white,BOLD,1.39);return true;}
 if(k>=21&&T<169.14){support::account();return true;}
 if(T>=169.14&&T<189.16){bg(0x15284a);copyLines({"If someone may be in danger,","get help now."},640,385,59,1110,white,HEAVY);return true;}
 if(k>=30&&k<=34){support::help(T<200.45?1:T<210.1?2:3);return true;}
 if(k==35){bg(0x15284a);copyLines({"AI can help you get ready for people."},640,266,54,1140,mint,HEAVY);
 if(T>=229.4)copyLines({"But in danger, leave the chat and","bring in someone who can act."},640,461,53,1126,white,BOLD);
 return true;}
 return false;}
