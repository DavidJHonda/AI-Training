
vector<double> starts={0,5.6,10,16.8,21.2,26.2,34,37.7,41.5,49.2,54.94,66.5},wipes={21.2,54.94};
void draw(int k,double t){switch(k){
case 0:{chat("One AI assistant","Find the slope of y = 3x² at x = 2.","6x at x = 2 gives 12.",t,1.9,"Expert help",3.2);}break;
case 1:{chat("Same assistant","What is 8 + 7?","14",t,6.8,"Check it again.    8 + 7 = 15",8.3,teal);}break;
case 2:{desk(indigo);head("How can it do both?");motor(640,390,.76,t);chips({"Magic?","A person?","Ordinary software?"},{12.5,13.4,14.6});for(int j=0;j<3;j++)strike(263+j*377,559,293,13.1+j);}break;
case 3:{slide("Where are","the blind spots?","Look inside",t,teal);net(923,367,1,t);glass(835+144*e(18,2),345,.95);}break;
case 4:{slide("You can","drive a car","without lifting the hood",t);dial(925,366,193,.18+.46*e(22,3.7));}break;
case 5:{desk(ocean);head("Under the hood");motor(356,417,.90,t);dial(903,354,136,.42+.48*e(28,3));stamp("CHECK ENGINE",891,551,31,russet,.87);}break;
case 6:{slide("What about","AI?","Look inside the model",t,pine);weights(929,375,1.05,t);}break;
case 7:{ending("Understand the tool.","Use it better.","What happens inside?",t);}break;
case 8:{desk(grape);head("One piece at a time");for(int j=0;j<4;j++){double x=223+279*j;enter(x,417-26*j,t+j*1.43);cog(0,0,1.41,accents[j],T*(j%2?24:-24));txt(Words{"Tokens","Numbers","Context","Prediction"}[j],0,163,35,cream,HEAVY,255);end();}}break;
case 9:{desk(teal);head("Follow the path");net(637,375,.82,t);row({"Your words","Inside the model","An answer"},561,50.8,1.25);}break;
case 10:{desk(indigo);head("Three questions");paper(638,412,"Inside the machine",{"Where does its knowledge come from?","How does it interpret my question?","How does it build an answer?"},{58.5,60.83,63.92},956,40,-1);}break;
case 11:{ending("Take it","one piece at a time.","Understand AI",t);}break;
}}
