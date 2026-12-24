void boat(double x,double y,double s){push(x,y+8*sin(T*2),s,sin(T*2)*4);path(-140,13);L(148,13);L(94,70);L(-90,70);paint(peach,ink,6);line(0,10,0,-156,ink,8);path(11,-151);L(11,-2);L(117,-2);paint(cream,ink,5);path(-12,-114);L(-12,-2);L(-102,-2);paint(butter,ink,5);for(int i=-1;i<=1;i++)dot(i*54,41,11,sky,ink,4);end();}
void seaMap(string h,double t,int mode){desk(indigo);head(h);label(640,400,1110,335,18,sky);push(0,0);clip(90,238,1100,324);for(int i=0;i<12;i++)line(90+i*100,237,90+i*100,562,0x70c6ea,3);for(int j=0;j<4;j++)line(90,240+100*j,1190,240+100*j,0x70c6ea,3);path(88,230);L(403,230);L(350,301);L(385,357);L(291,421);L(337,469);L(279,563);L(88,563);paint(mint,ink,5);for(int j=0;j<26;j++){double x=396+j%7*117+12*sin(T+j),y=280+j/7*82+18*cos(T+j);path(x,y);Q(x+13,y+11,x+28,y);Q(x+40,y+12,x+56,y);stroke(cream,4);}if(mode==1){for(int j=0;j<3;j++){double x=621+j*123,y=453+25*sin(j+T*2);path(x,y);Q(x+50,y-188,x+104,y);stroke(ink,43);path(x,y);Q(x+50,y-188,x+104,y);stroke(teal,32);}path(988,453);Q(1088,267,968,337);stroke(ink,44);path(988,453);Q(1088,267,968,337);stroke(teal,32);oval(961,337,52,26,teal,ink);dot(978,331,7,butter); }else if(mode==2)title("?",863,397,172,ink,HEAVY,190);else if(mode==3){oval(975,412,146*e(t,2),61*e(t,2),butter,ink,4);if(T>t+1)reveal("Land?",957,355,235,t+1);}boat(480+(mode==0?498:93)*e(t,6),426,.8);end();}
vector<double> starts={0,6.8,10.86,16,24.68,33.94,39,45.2,53.94,60.42,65.72,70.18,75.33,83.78,92.15,96.26,105.24,109.54,114.4,131.8},wipes={45.2,96.26,114.4};
void draw(int k,double t){switch(k){
case 0:{slide("You know","the mechanics.","How to use AI",t);motor(922,384,.95,t);}break;
case 1:{slide("Even the","weird stuff.","Patterns under the hood",t,teal);net(920,367,.86,t);}break;
case 2:{statement("You’re smarter","than the tool.","So what’s next?",t);}break;
case 3:{slide("Where does","AI land?","Predictions everywhere",t,grape);beam(928,373,1,t);}break;
case 4:{desk(teal);head("The optimist");row({"Amazing","Fantastic","Life-changing"},365,t,2);band("Smooth sailing ahead?",31);}break;
case 5:{slide("The","worrier","What could go wrong?",t,grape);caution(927,365,1.2,t);}break;
case 6:{statement("Who knows for sure?","Nobody.","Even the people building AI",41,dark);}break;
case 7:{seaMap("Imagine drawing a map",t,2);}break;
case 8:{seaMap("Fill the gap with a guess",t,1);}break;
case 9:{seaMap("The future of AI",t,2);}break;
case 10:{seaMap("What worriers imagine",t,1);}break;
case 11:{desk(grape);head("Fears about AI");row({"Lost jobs","Hacked systems","Loss of control"},370,71.5,1.1);}break;
case 12:{seaMap("What optimists imagine",t,0);}break;
case 13:{seaMap("What did sailors actually find?",t,0);}break;
case 14:{seaMap("Something unexpected",t,3);}break;
case 15:{pairT("One map, two views","The monsters",{"Real risks"},"Open water",{"Real benefits"},97,101.7,"Take both seriously",103);}break;
case 16:{slide("AI is here","to stay.","One thing we know",t);boat(930,408,1.37);}break;
case 17:{statement("Will AI keep improving","forever?","That’s still an open question.",t,teal);}break;
case 18:{listT("Three questions for the journey",{"Why do predictions differ?","What could go right or wrong?","How might my life and work change?"},{116.75,122.22,126.38});}break;
case 19:{seaMap("You’re ready to sail.",t,0);}break;
}}
