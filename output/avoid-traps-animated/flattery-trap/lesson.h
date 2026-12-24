void essay5(double t,bool mark){
 desk(pine);head("The Great Gatsby • Essay introduction",150,51);label(638,370,1138,309,19,cream);
 Words a={"The American Dream is something that many people","have thought about over the years. Some people","achieve it and some don’t. In The Great Gatsby,","Fitzgerald explores this idea."};
 for(int j=0;j<4;j++)writeIn(a[j],640,272+j*64,39,1077,t+1.35*j,1.64,ink,BOLD);
 if(mark){line(367,492,367+549*e(63.1,1.08),492,russet,7);band("What does Fitzgerald show about the dream?",64.5,butter,596);}
 else band("What’s the writer’s argument?",38.36,butter,596);}
void reviews5(double t,bool reward){
 desk(indigo);head(reward?"2    Which one gets rewarded?":"1    Reviewers compare two replies",163,52);
 card(349,365,521,236,"A",{"Great job!","Strong start."},100.74,peach,-2);card(924,365,521,236,"B",{"You need a thesis.","What’s your claim?"},102.48,mint,2);
 if(reward){stamp("PREFERRED",348,470,109.88,brick,.71);band("Useful criticism may lose out",113.98,cream);}
 else band("Which do you prefer?",104.59);}
void rate5(double t){
 desk(teal);head("Make the standard visible");card(637,348,1031,222,"Rubric • Thesis",{"Names a topic     →     Makes a specific claim"},t);if(T>=210.6)ring(360,387,210,52,210.72,brick);
 band("Quote evidence. Explain how to move up.",212.39);}
vector<double> starts={0,6.08,10.46,15.9,23.23,27.68,32.02,41,51.42,58.35,62.46,66.62,73.7,80.3,87.37,94.48,98.4,106.77,117.92,122.73,126.75,131.18,138.69,149.62,155.6,163.9,168.79,172.57,177.08,182.1,188.98,195.6,202.71,207.96,213.8,216.64,220.53,229.39,238.14,245.13,250.87},wipes={27.68,73.7,117.92,163.9,202.71,229.39};
void draw(int k,double t){switch(k){
case 0:{slide("Friendly?","Encouraging?","That can help.",t);handset(925,366,.94,"AI assistant",{"Good idea!","Let’s try it.","What else?"},.77);}break;
case 1:{desk(pine);head("Brainstorming");for(int j=0;j<3;j++){enter(263+374*j,349,t+j*.96);note(0,0,"Idea "+to_string(j+1),Words{"An interview","A debate","A review"}[j],accents[j],j*4-4,334);end();}band("Keep the ideas coming",8.33);}break;
case 2:{slide("But what if","you need critique?","Check my work",t,brick);verifyT(905,369,1.08,t);}break;
case 3:{desk(indigo);head("Does praise count as evaluation?");tile(313,350,"“Great work!”",452,butter,125,50);txt("=",636,346,84,white,HEAVY);tile(959,350,"Evidence?",447,mint,125,50);line(598,396,598+80*e(18.85),396-98*e(18.85),coral,9);band("What specifically works?",19.88);}break;
case 4:{statement("Flattery Trap","The praise feels good.","Does it help you revise?",t);}break;
case 5:{slide("Evaluate","my introduction","An English assignment",t,pine);bookT(927,365,1.14,"GATSBY",butter,5);}break;
case 6:{essay5(33.58,false);}break;
case 7:{desk(ocean);head("Two kinds of feedback");card(348,369,527,263,"Empty praise",{"Great start!","You found the theme.","A strong foundation."},42.86,peach,-2,1.85);card(933,369,521,263,"Useful feedback",{"What would help","you improve?"},43.37,cream,2);band("Which line earned that praise?",49.63);}break;
case 8:{desk(brick);head("Could it fit any Gatsby essay?");for(int j=0;j<3;j++){double x=314+322*j;page(x,342,1.07,cream,j*6-6);stamp("GREAT!",x,362,52.54+j*.88,brick,.69);}band("No specific evidence",55.32,cream);}break;
case 9:{pairT("Two kinds of feedback","Empty praise",{"Great start!","Strong foundation."},"Useful feedback",{"You named a topic.","What’s your position?"},t,59,"A topic still needs a claim.",61.2);}break;
case 10:{essay5(33,true);}break;
case 11:{ask("Make a specific argument",{"What does Fitzgerald suggest","about the American Dream?"},t,"Write your own thesis",69.92,teal);}break;
case 12:{pairT("After hours of work, which feels better?","A compliment",{"You nailed it!"},"A question",{"What evidence","supports your claim?"},74.19,76.65,"People often prefer praise",78.2);}break;
case 13:{slide("Human","preferences","Can shape the model",t);weights(921,365,1.01,t);}break;
case 14:{desk(ocean);head("A training method");reveal("RLHF",639,318,533,88.62,butter,-3,91);writeIn("Reinforcement learning from human feedback",640,484,44,1132,89.86,3.18,white,HEAVY);}break;
case 15:{slide("How can praise","get rewarded?","Follow the feedback",t,pine);net(939,369,.91,t);}break;
case 16:{reviews5(t,false);}break;
case 17:{reviews5(t,true);}break;
case 18:{slide("3    Reinforce","the pattern","Training adjusts weights",t);weights(921,368,1.04,t);}break;
case 19:{chat("Another task","What do you think of my draft?","It’s brilliant!",t,124.12,"The pattern can carry over",125);}break;
case 20:{statement("Sycophancy","Excessive agreement","Even an absurd idea can get praise.",t,brick);}break;
case 21:{desk(grape);head("April 2025 • A test for ChatGPT");card(639,347,960,238,"A gag gift pitch",{"Poop on a stick"},132.59,cream,-2);band("What did the chatbot say?",136.15);}break;
case 22:{desk(indigo);head("The chatbot’s response");reveal("“This is absolutely brilliant.”",561,281,929,140.85,butter,-1);reveal("“It’s genius.”",819,405,645,144.35,mint,2);reveal("“It’s performance art…”",551,525,759,146.89,peach,-2);}break;
case 23:{slide("Testing for","sycophancy","Flattery can still happen",152,teal);verifyT(934,368,1.06,t);}break;
case 24:{pairT("Give the model a clearer job","The task",{"Evaluate the draft."},"The standard",{"Use this rubric."},156.31,158.74,"Give it something concrete to check.",160.55);}break;
case 25:{steps("Three ways to get better feedback",{"Opinion last","Ask for gaps","Use a rubric"},{164.11,165.62,166.83},t);}break;
case 26:{slide("1    Share your","opinion last","Get its read first",t);handset(934,375,.95,"Draft",{"My opinion","comes later."},169.74);}break;
case 27:{ask("This gives away your opinion",{"I think this plan is good. Thoughts?"},t,"What answer does that invite?",174.64,brick);}break;
case 28:{ask("Try this instead",{"Evaluate this plan before","I tell you what I think."},t,"Give it room to disagree.",179.76,pine);}break;
case 29:{desk(ocean);head("2    Ask for gaps");tile(638,341,"Is my essay good?",816,cream,123,59);strike(642,348,586,186.87);band("That asks for approval.",187.17);}break;
case 30:{listT("Ask for specific criticism",{"What’s weak?","What’s missing?","What would someone who disagrees say?"},{189.41,191.76,193.24},teal);}break;
case 31:{slide("Find a gap.","Then revise.","A specific next step",t);paper(926,387,"Revision",{"State a claim","Add evidence","Test objections"},{196.2,197.77,199.46},477,33,-2);}break;
case 32:{desk(grape);head("3    Use a rubric");reveal("Grade this.",640,329,683,204.27,cream,-2,59);strike(642,329,369,206.08);band("Against which standard?",206.16);}break;
case 33:{rate5(t);}break;
case 34:{pairT("What moves the essay up one level?","Now",{"Names a topic"},"Next",{"Defend a specific","interpretation"},t,214.67);}break;
case 35:{slide("Save the","instruction","If your app allows it",t,teal);cog(928,366,1.85,mint,14*T);}break;
case 36:{listT("Standing instruction",{"Be direct with me.","Lead with what needs work.","Tell me when I’m wrong."},{221.3,224.49,226.76},indigo);}break;
case 37:{desk(pine);head("What do you want from feedback?");tile(645,316,"Approve of me",724,peach,101,53);strike(647,320,483,232.91);reveal("Improve the work",641,486,769,233.63,mint,-2,55);}break;
case 38:{slide("Watch for","easy praise","Push for evidence",t);handset(921,367,.98,"Feedback",{"So good!","What works?","Which line?"},240.25);}break;
case 39:{desk(teal);head("Steer the feedback");dial(638,350,123,.09+.82*e(246.6,3.5));chips({"Flattery","Useful criticism"},{245.75,247.72},558);strike(358,557,288,248.7);}break;
case 40:{ending("Ask for criticism","you can use.","Improve the work.",t-.43);}break;
}}
