void pennant(double x,double y,string name,C c,double angle,double t){
 push(x,y,1,angle);rr(-231,31,15,277,5,cream,ink,4);dot(-231,-111,16,butter,ink);path(-225,-98);Q(-39,-89+20*sin(T),227,-9);L(-225,97);paint(c,ink,6);txt(name,-73,-10,41,c==brick?white:ink,HEAVY,261);end();}
void choose4(double t){desk(pine);head("Which college should I choose?");pennant(357,363,"Michigan",butter,-6,t);pennant(929,363,"Indiana",brick,3,t);band("The same question, twice",13.56);}
void dinner(double x,double y,double s){
 push(x,y,s,4);label(0,0,488,352,21,peach,5,9);dot(0,0,142,white,ink);dot(0,0,112,ice,ink,3);for(int j=-1;j<=1;j++)line(-181+13*j,-110,-181+13*j,-40,ink,7);rr(-181,-40,31,13,5,ink);line(-181,-40,-181,108,ink,10);rr(175,16,14,188,6,ink);rr(185,-55,23,121,8,cream,ink);end();}
void mom4(double t){
 desk(indigo);head("Michigan or Indiana?",165,58);card(352,361,544,258,"Mom • Indiana",{"You seemed comfortable.","You go quiet when stuck."},23.3,peach,-1.4,3.54);
 if(T<37.9){handset(930,389,.86,"Chatbot",{"Michigan or","Indiana?","…"},21.5,mint,4);if(T>29.63)reveal("Where will you ask for help?",363,563,587,29.68,mint,-1,35);}
 else{card(928,361,543,258,"Chatbot • Michigan",{"World-class academics.","A vibrant campus."},37.95,mint,1.33,2.74);band("Which response sounds personal?",42.07);}
}
vector<double> starts={0,6.09,9.98,17.34,20.43,23.14,33.58,37.92,45.12,48.15,54.37,58.37,65.56,70.85,76.16,84.05,91.31,95.11,99.42,104.49,108.05,117.72,128.6,134.36,139.55},wipes={45.12,76.16,108.05};
void draw(int k,double t){switch(k){
case 0:{desk(ocean);head("AI is…");row({"Amazing","Fantastic","___"},343,t+.72,1.46);band("Fill in the blank.",4);}break;
case 1:{slide("How far","do you trust it?","A big decision",t);dial(922,361,167,.86-.52*e(6.52,2.79));}break;
case 2:{choose4(t);}break;
case 3:{desk(teal);head("Two places to ask");dinner(347,378,.78);handset(931,363,.74,"Chatbot",{"Ask me","a question"},18.66,mint,4);chips({"Dinner table","Chat window"},{17.56,18.95},581);}break;
case 4:{choose4(t);}break;
case 5:{mom4(t);}break;
case 6:{slide("She knows","your habits","And cares what happens",t,pine);dinner(914,374,.9);reveal("Indiana",913,363,213,34.68,butter,4,34);}break;
case 7:{mom4(t);}break;
case 8:{chat("What the chatbot received","Should I choose Michigan or Indiana?","Michigan could be an excellent fit.",t,46.5,"That’s all you typed.",47.22,teal);}break;
case 9:{listT("What’s missing from the prompt?",{"How you act when you’re stuck","What helps you ask for support","A personal stake in the outcome"},{48.49,50.25,52.67});}break;
case 10:{desk(pine);head("Which one would you trust?");pennant(350,365,"Michigan",butter,-5,t);pennant(929,365,"Indiana",brick,4,t);band("What does each answer draw on?",56.45);}break;
case 11:{desk(indigo);head("Read it closely");card(635,355,974,248,"The chatbot’s recommendation",{"World-class academics. A vibrant campus.","It could be an excellent fit for you."},58.43,cream,-1,1.47);band("Which detail is specific to you?",62.28,peach);}break;
case 12:{desk(teal);head("Could the same answer fit someone else?");for(int j=0;j<3;j++){double u=t+.98*j;enter(264+j*375,366,u);tile(0,0,Words{"Student A","Student B","Student C"}[j],331,accents[j],79,40);end();reveal("Excellent fit!",264+j*375,492,335,u+.42,white,0,35);}}break;
case 13:{statement("Trust Trap","It sounds like a person.","How much does it know about you?",t);}break;
case 14:{pairT("Why does a chat feel so personal?","The words",{"The reply sounds","like conversation."},"Your reaction",{"You imagine","someone replying."},77,80.74,"Two effects work together",82.39);}break;
case 15:{desk(ocean);head("1    AI sounds like a person");handset(344,397,.86,"AI assistant",{"I think…","I feel…"},87.18);reveal("I think…",867,310,438,88.76,butter,-2,51);reveal("I feel…",950,448,401,90,mint,3,51);}break;
case 16:{slide("You hear","a human voice","Generated words",93.73);beam(916,358,1,t);}break;
case 17:{desk(pine);head("What the words tell you");tile(642,347,"I feel…",597,cream,138,76);band("A phrase can be generated without feelings.",96.34);}break;
case 18:{slide("2    We look for","a person","Who wrote that?",t);handset(928,369,1,"Chat",{"I understand.","I’m here.","I think…"},100.55);}break;
case 19:{desk(grape);head("Who’s behind the reply?");balloon(646,336,683,"That sounds like a tough choice.",mint);glass(457+385*e(t+.18,2.51),411,.65);band("It’s easy to imagine someone.",105.87,cream);}break;
case 20:{listT("Useful jobs for AI",{"Gather facts you can check","Organize your options","Challenge your assumptions"},{108.84,111.34,113.71},teal);}break;
case 21:{pairT("Two different kinds of help","AI",{"Processes what","you provide"},"A mentor",{"Knows your history","and shares the stakes"},t,121.52,"Who knows the full story?",124.78);}break;
case 22:{desk(indigo);head("Use AI for research");card(350,362,531,250,"Pros",{"Programs I like","Support on campus"},129.42,mint,-2);card(924,362,525,250,"Cons",{"Travel time","Total cost"},131.81,peach,2);band("Verify the details",133.06);}break;
case 23:{slide("Before you","decide","Talk it through",135.6,pine);dinner(917,389,.97);}break;
case 24:{ending("Sounding human","doesn’t make AI human.","Talk to people who know you.",141.43);}break;
}}
