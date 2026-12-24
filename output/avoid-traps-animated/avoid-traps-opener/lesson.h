void surf(double t){
 bg(0x16789a);rect(0,405,1280,198,0x299da3);rect(0,501,1280,200,0x51bdba);
 double u=e(43.6,2.1);push();alpha(.45+.46*u);path(472,586);Q(538,441,411,93);L(885,93);Q(742,354,806,586);paint(0x15567a);end();
 for(int i=0;i<10;i++){double y=88+fmod(T*36+i*73,598.);
 for(int side:{0,1}){push(638+side*1300-650,0,1,0,1);if(side){end();push(1296,0);CGContextScaleCTM(g,-1,1);}
 double w=449+36*sin(i+T*.51);push();alpha(.73);path(-32,y);for(int j=-31;j<w;j+=5)L(j,y+8*sin(j*.038+i)+5*sin(j*.012-T*.4));stroke(ice,9);end();
 for(int j=0;j<52;j++){double x=w*j/52+6*sin(T+j);dot(x,y+8*sin(x*.038+i)+5*sin(x*.012-T*.4)-13*jitter(j+19*i),2+5*jitter(53+j),white);}end();}}
 for(int i=0;i<97;i++){double y=550-fmod((T*22+max(0.,T-45)*81)+i*37,448.);double x=507+273*jitter(i)+11*sin(T+i);push();alpha(.11+.47*u);line(x,y,x+1,y-11*u,sky,3);end();}
 path(-10,585);for(int x=-10;x<1300;x+=10)L(x,574+7*sin(x*.024+T));L(1300,745);L(-10,740);paint(0xffd590,white,12);
 txt("SHORE",637,646,39,ink,HEAVY);
 if(T<43.5){tile(641,171,"Which spot looks calm?",659,cream);if(T>37.4)ring(638,382,141,145,37.68,butter);}
 else{tile(640,166,"Rip current",440,butter);for(int j=0;j<3;j++){double p=e(45+j*.3,1.6);if(p>.04)arrow(548+j*92,513,0,-260*p,butter,9);}
 if(T>=50.9){double y=516-277*e(52.4,5.1);dot(640,y,39,coral,ink,5);dot(640,y,23,white,ink,3);dot(640,y,12,ocean,ink,2);}
 if(T>58.1){reveal("Look before you enter",640,520,647,59.3,cream,0,41);}}
}
vector<double> starts={0,5.5,16.27,20.45,25.23,31.76,58,65.44,73.63,79.3,89.17,104.24},wipes={31.76,65.44,89.17};
void draw(int k,double t){switch(k){
case 0:{slide("What makes","AI so capable?","Generating language",2.64);motor(919,392,1.03,t);}break;
case 1:{desk(pine);head("The same machinery");net(640,378,.99,t);reveal("A useful reply",219,353,338,6.1,mint,0,36);reveal("A mistake",1059,353,316,9,peach,0,36);band("Failures follow patterns",12.3);}break;
case 2:{slide("What tells you","it went wrong?","Look at the answer",t,brick);caution(917,376,1.08,t);}break;
case 3:{desk(indigo);head("A hallucination can look ordinary",156,54);row({"Flashing light","Error code"},340,t,.7,1);strike(358,340,456,22.4);strike(921,340,411,23.8);band("No automatic warning",23.86);}break;
case 4:{desk(teal);head("An invented statistic");card(635,365,922,242,"Example AI reply",{"The improvement was exactly 18%."},t);stamp("MADE UP",803,511,28.2);}break;
case 5:{surf(t);}break;
case 6:{surf(t);}break;
case 7:{slide("A trained eye","spots the gap","Read the water",t,pine);push(931,357,.89);for(int j:{-1,1}){push(j*104,0,1,j*6);rr(0,-91,125,145,20,butter,ink);dot(0,13,108,cream,ink,8);dot(0,13,82,ocean,ink);dot(0,13,57,dark,ink);dot(-19+12*sin(T),-7,17,sky);end();}end();}break;
case 8:{slide("Use the","same skill","Watch for patterns",t);verifyT(921,357,1.14,t);}break;
case 9:{desk(teal);head("What looks safe at first?");card(348,365,514,243,"An answer",{"A precise statistic","A confident tone"},t,cream,-2);card(934,365,511,243,"A video",{"A familiar voice","A convincing image"},81.37,cream,2);band("Pause before you trust it",84.21);}break;
case 10:{if(T<92.25){desk(teal);head("Three questions to keep in mind");row({"01","02","03"},367,t,.58);}else listT("Three questions to keep in mind",{"How can AI sound sure and still be wrong?","When am I trusting AI too much?","What should I check before I believe a clip?"},{92.22,95.91,98.4},teal);}break;
case 11:{ending("When AI fails,","nothing looks broken.","Learn to read the water",t);}break;
}}

