if(T>=9.4 && T<25.24){
 bool later=T>=17.54;
 bg(later?0x124945:0x36296f,2);
 double tap=later?18.34:14.56;
 push(640,163,1,-1);label(0,0,1100,116,16,cream);txt("Which is farther, 2 miles or 3 km?",0,0,53,ink,HEAVY,1045);end();
 double key=beat(tap,.31);
 push(253,417+key*16,1,-4);
 rr(0,20-key*16,294,151,22,ink,ink);
 rr(0,0,294,151,22,key>.6?mint:butter,ink,6);
 txt("Enter",-30,0,54,ink,HEAVY);line(105,-20,105,12,ink,7);arrow(105,12,-47,0,ink,6);end();
 txt(later?"2026":"2023",252,591,62,later?mint:butter,HEAVY);
 if(!later){
 if(T>tap+.13){show(tap+.13);txt("2 miles",824,425,108,white,HEAVY);end();
 if(T<tap+1.85)line(1053,377,1053,473,butter,9);}
 else if(fmod(T,.95)<.55)line(603,395,603,463,butter,9);
 }else if(T<tap+.2){line(603,395,603,463,mint,9);}
 else{
 for(int k=0;k<2;k++){
 double st=18.55+1.18*k;
 if(T<st)continue;
 double y=350+116*k,dist=(k?510:475)*e(st,.94);
 txt(k?"2 mi ≈ 3.22 km":"3 km",k?700:579,y-44,42,k?mint:cream,HEAVY);
 line(522,y,522+dist,y,k?mint:cream,13);dot(522,y,15,k?mint:cream,ink,4);dot(522+dist,y,17,k?mint:cream,ink,4);}
 if(T>21.2){double pct=e(21.2,.44);line(997,311,997,311+193*pct,butter,5);}
 if(T>22.3){show(22.3);txt("2 miles",779,589,73,cream,HEAVY);path(942,590);L(962,610);L(1014,554);stroke(mint,14);end();}
 }
 return;
}
if(T>=73.55 && T<90.63){
 double t=T-73.61;
 bg(0x144a49,2);
 double track=360*t+120*t*t/(5+t);
 push(640,426,1,-3.5);
 rect(-850,-214,1700,428,0x302847);
 for(int s:{-1,1}){
 for(int j=-8;j<10;j++)rect(110*j-fmod(track,220.),s*221-10,111,21,j%2?cream:coral);
 for(int j=-6;j<7;j++){double x=j*168-fmod(track,168.);line(x,s*72,x+91,s*72,0x736788,6);}
 }
 for(int j=0;j<3;j++){
 double x=-395+j*172+(j==1?287:238)*sin(t*.91+1.86*j)+e(74,3.)*152;
 double y=(j-1)*143+5*sin(t*3+j);
 C c=accents[j];push(x,y,.98,1.2*sin(t*3+j));
 for(int k=-1;k<=1;k++){double d=56*fmod(t*2+j*.21+.33*k+1,1.);line(-143-d,k*23,-182-d-19*(k==0),k*23,c,4);}
 rr(7,7,220,86,31,ink);
 for(int s:{-1,1}){
 rr(-68,s*44,60,34,10,ink,ink);rr(67,s*44,47,28,8,ink,ink);
 line(-89,s*44,-49,s*44,0x5c536b,4);line(52,s*44,81,s*44,0x5c536b,4);}
 path(-92,-30);L(-40,-43);L(25,-41);L(65,-20);L(112,-12);L(112,12);L(65,20);L(25,41);L(-40,43);L(-92,30);paint(c,ink,5);
 rr(-100,0,23,108,5,c,ink,5);rr(104,0,21,95,5,c,ink,5);
 rr(-9,0,68,55,25,ink);dot(-17,0,20,cream);rr(-7,0,15,35,7,ink);
 line(32,0,87,0,cream,8);end();}
 end();
 if(t<9.9)txt("AI companies race to get ahead",640,134,49,cream,HEAVY,1080);
 else{int lap=min(2,int((t-9.9)/2.2));double start=73.61+9.9+lap*2.2;
 push(640,129+8*beat(start,.33),1,-1);
 label(0,0,524,88,12,accents[lap]);txt(Lines{"March","May","July"}[lap]+"  •  New model",0,0,40,ink,HEAVY);end();}
 return;
}
if(T>=90.63&&T<104.05){
 bg(0x36296f,2);
 auto sign=[](double x,double y,double z,bool fixed){
 push(x,y,z,-4);rr(4,67,26,162,7,cream,ink,5);rr(0,0,313,145,14,0x115a45,ink,8);
 rr(0,0,294,127,9,0x115a45,cream,4);
 txt(fixed?"PARK":"PRKA",0,0,77,cream,HEAVY);end();};
 double p=e(91.88,.68),dx=640-385*p;
 sign(dx,305+42*p,1.34-.34*p,T>=93.35);
 if(T>=93.35){push(dx+143,278,ramp(93.35,.28));dot(0,0,36,mint,ink,5);path(-17,0);L(-4,14);L(19,-15);stroke(ink,8);end();}
 txt("Capability",dx,573,52,cream,HEAVY);
 if(T>=95.1){double a=5.4*e(95.1,1.25)-pi/2;
 push(640,363,ramp(95.1,.25));rr(0,-147,43,52,6,butter,ink,6);rr(0,-168,68,25,5,butter,ink,6);
 dot(0,0,128,butter,ink,7);dot(0,0,106,cream,ink,5);
 for(int j=0;j<12;j++){double b=j*pi/6;line(82*cos(b),82*sin(b),94*cos(b),94*sin(b),ink,5);}
 line(0,0,77*cos(a),77*sin(a),coral,11);dot(0,0,12,ink);end();txt("Speed",640,573,52,cream,HEAVY);}
 if(T>=96.26){
 for(int k=0;k<5;k++){
 double p=k<2?0:e(96.55+(4-k)*.36,.46);
 push(1022+398*p,451-40*k-112*sin(pi*p),ramp(96.26,.20));
 rr(0,2,210,57,22,gold,ink,5);oval(0,-16,105,32,butter,ink,5);
 for(int i=-3;i<4;i++)line(i*24,14,i*24,22,ink,3);end();}
 txt("Cost to run",1022,573,52,cream,HEAVY);}
 return;
}
