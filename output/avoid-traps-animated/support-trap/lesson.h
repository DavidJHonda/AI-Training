void tray(double x,double y,double s,double a){
 push(x,y,s,a);label(0,0,263,177,19,sky,6,7);rr(-42,0,149,141,14,cream,ink,4);
 push(-42,0,.9,-10);rr(0,0,109,102,20,gold,ink);rr(0,-5,94,86,13,0xffdc95,ink,3);line(-37,-40,39,30,ink,4);end();
 rr(73,-39,72,63,11,white,ink,4);dot(73,-36,21,coral,ink,3);line(73,-58,79,-68,pine,5);rr(73,36,72,63,11,white,ink,4);for(int i=-1;i<=1;i++)line(73+16*i,17,73+16*i,53,peach,10);end();}
void quiet(string a,string b,string c,double t){
 bg(0x15284a);push();alpha(e(t-.05,.42));txt(a,640,213,38,mint,HEAVY,1062);txt(b,640,344,55,white,BOLD,1074);end();
 line(438,428,438+404*e(t+.22,1),428,butter,6);push();alpha(e(t+(t==150.34?6.5:t==161.24?4.1:t==128.04?2.95:t==143.4?3.72:1.03),.64));txt(c,640,517,43,cream,BOLD,1111);end();}
void lifeline(double t){
 bg(0x15284a);txt("In the United States",640,168,51,white,HEAVY,1015);
 for(int j=0;j<2;j++){double x=349+j*580;enter(x,375,t+.23*j);label(0,0,527,271,18,j?cream:mint);txt(j?"Immediate danger":"Crisis support",0,-83,40,ink,HEAVY);txt(j?"911":"988",0,0,94,ink,HEAVY);txt(j?"Call":"Call or text",0,91,35,ink,BOLD);end();}
 txt("Tell a trusted adult or school counselor now.",640,586,41,cream,BOLD,1110);}
void lunch(double t){desk(pine);head("Tomorrow at lunch");label(638,373,1088,271,65,0xffd28b,6,6);tray(297,370,.98,3);tray(640,370,.98,-5);double p=e(t+.74,2.09);tray(970,827-455*p,.98,12-8*p);chips({"Your sister","Jess","You"},{t,t+.45,t+2.13},576,1031);}
vector<double> starts={0,4.6,8.2,15.1,20.13,25.71,33.58,41.99,46.04,54.12,58.73,66.38,71.6,76.06,83.36,90.03,96.27,103.66,111,115.61,119.73,122.71,128.04,134.85,143.4,150.34,161.24,169.54,177.02,183.41,189.16,200.45,206.02,211.31,221.1,226.5},wipes={33.58,76.06};
void draw(int k,double t){switch(k){
case 0:{slide("AI can sound","caring","What can it do?",2.2,pine);handset(931,369,.98,"Chat",{"I hear you.","That’s hard.","I’m sorry."},t+.45);}break;
case 1:{slide("When words","aren’t enough","At school",t);tray(931,365,1.42,7);}break;
case 2:{pairT("The same message", "Your older sister",{"You tell her","at home."},"A chatbot",{"You type it","in a chat."},9.27,12.36);}break;
case 3:{desk(teal);head("What you tell them");card(640,353,1037,259,"At school",{"I’ve been eating lunch alone for two weeks.","I don’t like it. I’m not sure what to do."},t,cream,-1,2.65);}break;
case 4:{desk(indigo);head("What happens next?");card(346,360,543,243,"Your sister",{"Come sit with me","and Jess tomorrow."},22.72,peach,-2);card(930,360,536,243,"Chatbot",{"…"},20.43,mint,2);}break;
case 5:{lunch(27.86);}break;
case 6:{pairT("What happens next?","Your sister",{"Come sit with me","and Jess tomorrow."},"Chatbot",{"I’m sorry. Eating alone","can feel isolating."},31,35.7,"Kind words can help.",39.7);}break;
case 7:{slide("Who can","sit with you?","Tomorrow at school",t,teal);tray(927,355,1.38,-5);}break;
case 8:{desk(indigo);head("What if you only told the chatbot?");handset(363,391,.82,"Chat",{"I feel a bit","better."},47.84);card(881,384,529,255,"Your sister",{"Still doesn’t know","you need a seat."},50.63,cream,2);}break;
case 9:{statement("Support Trap","Kind words can sound caring.","Who can show up and help?",t,pine);}break;
case 10:{pairT("What can a chatbot do?","In the chat",{"Name a feeling","Organize your thoughts"},"In your life",{"Someone can","make space for you."},t,62.36);}break;
case 11:{slide("What kind","of help?","Start with the situation",t);note(935,361,"Next step","Who needs to know?",mint,-3,477);}break;
case 12:{steps("Three different situations",{"Venting","Preparation","Danger"},{72.36,73.73,74.71},t,teal);}break;
case 13:{desk(ocean);head("1    Venting");card(637,364,992,256,"Private draft",{"I’m frustrated about that group project.","I need to cool down before I post."},76.62,cream,-1,3.4);band("Put feelings into words.",81.38);}break;
case 14:{slide("Pause","before posting","The draft can stay here",t,teal);handset(924,369,.98,"Draft",{"Take a breath.","Save for later."},84.78);}break;
case 15:{ask("2    Preparation",{"Help me practice telling my mom","about my grades."},t,"Rehearse the first sentence.",94.24);}break;
case 16:{desk(pine);head("Then have the conversation");balloon(630,344,984,"Mom, can we talk about my grades?",mint,47);band("She needs to hear it from you.",99.86);}break;
case 17:{quiet("3    Danger","If someone may be unsafe,","leave the chat and tell someone who can act.",t);}break;
case 18:{quiet("When safety is at stake","Get a person involved now.","Choose someone who can act.",t);}break;
case 19:{quiet("A useful role for AI","Practice what to say.","Then reach out to someone.",t);}break;
case 20:{bg(0x15284a);txt("Content note",640,283,46,mint,HEAVY);txt("The next story discusses suicide.",640,388,52,white,BOLD,1093);}break;
case 21:{quiet("A mother’s account • 2025","Laura Reiley wrote about","her daughter Sophie, age 29.",t);}break;
case 22:{quiet("Sophie’s family","They knew she was struggling.","They didn’t know how much she was hurting.",t);}break;
case 23:{quiet("For months","Sophie shared her distress","in conversations with ChatGPT.",t);}break;
case 24:{quiet("Inside the chat","The chatbot answered kindly.","Sometimes it encouraged her to get help.",t);}break;
case 25:{quiet("Outside the chat","Her family didn’t get a call.","Her therapist didn’t receive an alert.",t);}break;
case 26:{quiet("After Sophie died by suicide","Her family found the conversations.","Her mother described a “black box.”",t);}break;
case 27:{quiet("The people who could help","hadn’t seen what Sophie shared.","They didn’t know the full situation.",t);}break;
case 28:{quiet("If someone may be unsafe","Leave the chat.","Get help from someone who can act.",t);}break;
case 29:{listT("When someone may be in danger",{"Tell a trusted adult or school counselor.","Do it now.","Tell them even if you promised secrecy."},{184.18,185.64,187.14},0x15284a);}break;
case 30:{lifeline(189.16);}break;
case 31:{quiet("2    Do it now","Worried about a friend?","Start with one sentence.",t);}break;
case 32:{quiet("Tell a trusted adult","“I’m worried about my friend.","Can you help?”",t);}break;
case 33:{quiet("3    Tell someone anyway","Even if you promised to keep it secret.","Your friend’s safety comes first.",t);}break;
case 34:{lifeline(220.93);}break;
case 35:{quiet("AI can help you prepare.","In danger, leave the chat.","Reach someone who can act now.",t);}break;
}}
