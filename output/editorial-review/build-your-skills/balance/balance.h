// Scene coordinates use the studio's 56..720 teaching space above the footer.
constexpr C dusk=0x332262, grass=0x0b6556;
void rim(double x,double y,double deg){
 push(x,y,1,deg);
 for(int j=0;j<12;j++){push(0,0,1,j*30);line(0,0,0,91,ink,4);line(0,0,0,90,cream,2);end();}
 for(int j=0;j<3;j++){double r=96-j*7;path(r,0);CGContextAddArc(g,0,0,r,0,2*pi,0);stroke(j==1?cream:ink,j==0?18:6);}
 rr(0,64,11,22,4,butter,ink,3);dot(0,0,13,butter,ink,4);end();
}
void cycle(double x,double y,double z,bool kid,double wheel,double wobble){
 push(x,y,z,wobble);
 C body=kid?coral:mint;
 rim(-160,-105,wheel);rim(160,-105,wheel);
 // The stays, chain, cranks and front fork share the same hubs.
 for(int i=0;i<2;i++){
 C c=i?body:ink;double k=i?12:22;
 path(-160,-105);L(-84,-242);L(-37,-94);L(-160,-105);stroke(c,k);
 path(-84,-242);if(kid)Q(-15,-105,112,-233);else L(112,-233);L(-37,-94);stroke(c,k+3);
 path(160,-105);Q(135,-132,103,-261);L(95,-298);L(133,-307);stroke(c,k);
 line(-96,-277,-84,-242,c,k);
 }
 path(-159,-115);L(-38,-128);Q(12,-120,-7,-78);Q(-15,-57,-39,-60);L(-162,-94);Q(-179,-100,-159,-115);paint(ink);
 line(-155,-110,-37,-120,cream,3);dot(-160,-105,7,cream);dot(160,-105,7,cream);
 dot(-37,-94,26,butter);dot(-37,-94,17,ink);
 push(-37,-94,1,.53*wheel);line(0,0,43,0,cream,8);push(43,0,1,-.53*wheel);rr(0,0,37,13,5,butter,ink,4);end();end();dot(-37,-94,6,cream);
 path(-139,-293);Q(-118,-291,-61,-288);Q(-39,-284,-58,-272);L(-93,-269);Q(-143,-252,-139,-293);paint(ink);line(-125,-285,-91,-282,butter,5);
 path(134,-307);Q(95,-301,80,-305);L(61,-307);stroke(ink,18);line(58,-307,84,-305,butter,9);
 dot(105,-320,11,butter,ink,4);rr(111,-257,31,24,7,butter,ink,5);
 if(kid){path(-155,-218);L(-179,-359);stroke(ink,6);path(-179,-359);L(-261,-326);L(-169,-311);paint(butter,ink,5);}
 end();
}
void gleam(double x,double y,double z,C c=cream){
 push(x,y,z);path(0,-35);Q(4,-5,26,0);Q(4,4,0,35);Q(-4,4,-26,0);Q(-4,-5,0,-35);paint(c);end();
}
void rink(double x,double y,double z,double a){
 push(x,y,z,a);
 // Rocker, steel runner, heel and toe supports.
 path(-173,-31);Q(-176,5,-131,1);L(170,1);Q(213,0,227,-44);L(213,-50);Q(194,-15,164,-15);L(-131,-15);Q(-149,-15,-157,-37);paint(ice,ink,6);
 for(int i:{-100,107}){push(i,-24);path(-55,6);Q(-19,-8,-43,-55);L(50,-55);Q(17,-16,55,6);paint(mint,ink,7);end();}
 path(-169,-78);L(-166,-105);L(195,-100);L(202,-67);Q(158,-41,1,-67);L(-62,-80);L(-64,-60);L(-162,-60);paint(ink);
 path(-161,-94);Q(-185,-135,-153,-215);L(-169,-336);Q(-158,-357,-114,-332);Q(-64,-300,-12,-324);L(13,-319);L(47,-194);Q(85,-155,163,-143);Q(215,-134,199,-86);Q(160,-49,10,-84);Q(-74,-102,-161,-94);paint(cream,ink,9);
 path(-161,-111);Q(-145,-188,-116,-197);L(-102,-271);Q(-53,-244,-19,-255);Q(-60,-184,25,-127);L(-55,-150);L(-86,-112);paint(0x97c6dc,ink,5);
 path(-160,-308);Q(-107,-272,-12,-294);stroke(coral,14);
 for(int i=0;i<7;i++){push(-22+i*7+i*i*1.7,-273+21*i,1,-11-i*3);dot(0,0,10,ink);line(0,0,50,0,ink,13);line(0,0,50,0,butter,6);end();}
 path(-154,-101);Q(-70,-118,0,-99);Q(144,-63,196,-96);stroke(ink,5);
 end();
}
void balance(){
 double h=595;
 if(T<3.88){
 bg(0x84d9eb,1,white);dot(1027-T*31,216,107,butter);
 for(int j=0;j<5;j++){
 double x=fmod(1700+376*j-T*49,1740)-204,y=144+72*(j%2);
 rr(x,y,196,25,12,white);oval(x-30,y-14,38,24,white);oval(x+18,y-18,34,33,white);}
 for(int i=0;i<2;i++)for(int j=0;j<6;j++){double x=500-fmod(570+T*(87+118*i)+j*441,2646)+1280;oval(x,617,383,246-82*i+45*sin(j*3.8),i?grass:0x43af92);}
 rect(0,h,1280,160,ink);
 for(int i=0;i<8;i++)rr(1440-fmod(T*386+i*216,1728),664,111,8,4,0x857494);
 double x=520+T*62+700*e(3.05,.86),b=sin(T*7.6)*3.2;
 oval(x,h+9,331,17,0x13112a);
 cycle(x,h-8,1.10,true,(T*448+700*e(3.05,.86))*.49,b);
 }else{
 bg(dusk,2,lav);
 double settle=e(4.55,2.23);
 double phase=T*3.3;
 path(-16,h);
 for(int i=-16;i<=1296;i+=4)L(i,h+(1-settle)*sin(phase+i/65.)*31);
 stroke(butter,9);
 if(T<7.85){
 double p=1-e(6.22,.38);double y=342-55*e(7.33,.46);
 if(p>0){push();alpha(p);title("But did you outgrow",640,272,76,cream);title("your balance?",640,402,102,butter,SERIF);end();}
 if(T>=6.3){show(6.3);alpha(e(6.3,.32)*(1-e(7.42,.42)));title("That skill stayed with you.",640,y,70,mint,HEAVY,1120);end();}
 }
 if(T>=7.42&&T<10.49){
 double x=-415+940*e(7.42,1.02)+(T-8.43)*107+915*e(9.52,.97);
 cycle(x,h-5,1.34,false,(x+416)*.407,0);
 }
 if(T>=10.05&&T<13.12){
 double x=-368+900*e(10.05,1.12)+122*(T-11.17)+840*e(12.22,.9);
 for(int j=0;j<9;j++){
 double k=fmod(T*1.75+j/9.,1.);gleam(x-190-432*k,h-25-(55+152*jitter(j))*sin(k*pi),.7*sin(pi*k),j%2?sky:cream);}
 rink(x,h-4,1.23,2.6*cos(T*4));}
 if(T>=12.97){
 double up=e(14.61,.38);
 show(12.97);title("Nobody could give you balance.",640,362-75*up,67,cream,HEAVY,1130);end();
 if(T>=14.96){show(14.96);title("You had to build it.",640,442,89,butter,SERIF,1100);end();}
 }
 }
}
void pencil44(double x,double y,double size=1,double angle=-47){
 push(x,y,size,angle);path(0,0);L(48,-16);L(206,-16);Q(225,0,206,16);L(48,16);paint(peach,ink,5);
 path(0,0);L(19,-7);L(19,7);paint(ink);rect(47,-14,133,28,butter);
 rect(48,4,127,9,gold);line(48,-14,48,14,ink,4);rr(180,0,21,33,2,mint,ink,4);end();
}
void under44(double x,double y,double len,double t){
 if(T<t)return;
 double d=ramp(t,.59),xx=x+d*len,yy=y-6*d;
 path(x,y);Q(x+len*d*.45,yy-4*d,xx,yy);stroke(coral,8);
 if(T<t+.9){push();alpha(1-e(t+.61,.25));pencil44(xx,yy,.88,-61+10*d);end();}
}
void essay(){
 bg(dusk,2,lav);
 if(T<19.06){
 title("The same idea",640,295,89,cream);
 title("applies to AI.",640,439,104,mint,SERIF);
 double p=e(16.5,.67);
 line(362*p,595-66*p,1280-362*p,595-66*p,butter,9);pencil44(1280-362*p,595-66*p,1.1);
 return;
 }
 if(T<30.28){
 double lift=e(20.6,.62),leave=e(27.17,.68);
 double y=377-lift*143+leave*133;
 // The student's sheet stays in place while the conversation comes and goes.
 label(640,y,1136,236,18,white);
 line(108,y-29,1172,y-29,0xbac9dc,3);lt("My history essay",112,y-70,34,teal,HEAVY);
 if(T<27.37){
 string s="The printing press helped everyone.";
 double f=min(56.,1036./tw(s,1.,BOOK)),x=640+tw(s,f,BOOK)*.5;
 push();alpha(1-e(27.1,.27));mid(s,y+33,f,ink,BOOK);
 under44(x-tw("everyone.",f,BOOK),y+78,tw("everyone.",f,BOOK),25.22);end();
 }else{
 show(27.37);mid("The printing press made books",y+17,47,ink,BOOK);
 mid("less expensive to produce.",y+74,47,ink,BOOK);end();
 }
 if(T>=21.12&&T<27.34){
 push(0,24*leave);alpha(1-e(26.94,.38));CGContextBeginTransparencyLayer(g,nullptr);
 show(21.12);label(770,431,904,121,32,lav,5,5);
 lt("You",353,431,38,ink,HEAVY);lines({"Challenge my argument.","What am I overlooking?"},473,406,698,39,ink,BOLD);end();
 if(T>=23.92){show(23.92);label(504,573,904,119,32,mint,5,5);
 lt("AI",96,573,38,ink,HEAVY);
 lines({"Does the evidence support","such a broad claim?"},207,547,709,40,ink,BOLD);end();}
 CGContextEndTransparencyLayer(g);end();}
 if(T>=27.9){show(27.90);pencil44(1013,476,1.1,-57);end();}
 return;
 }
 bg(grass,2,mint);
 double shift=e(31.41,.58);
 double y=384-123*shift;
 push(640,y,1,-1.3);label(0,0,1110,260,9,white);lt("My next essay",-510,-79,37,teal,HEAVY);line(-510,-37,510,-37,0xbac9dc,3);
 txt("Social media makes everyone lonely.",0,30,55,ink,BOOK,1020);
 double f=min(55.,1020./tw("Social media makes everyone lonely.",1.,BOOK));
 double x=-tw("Social media makes everyone lonely.",f,BOOK)*.5+tw("Social media makes",f,BOOK)+10;
 under44(x,74,tw("everyone",f,BOOK),33.55);end();
 if(T>=31.90){
 show(31.9);title("Does the evidence support",640,493,60,cream,HEAVY,1120);
 title("such a broad claim?",640,582,73,butter,SERIF);end();}
}
void magnifier44(double x,double y,double k){
 push(x,y,k);line(47,46,125,124,ink,37);line(64,64,124,124,coral,24);
 dot(0,0,72,ink);dot(0,0,63,sky);dot(0,0,55,ice,ink,4);path(-40,5);Q(-39,-34,-9,-39);stroke(white,11);end();
}
void skill44(int i,double t){
 push(0,0,1);
 if(i==0){
 push(615,313,1.07,-6);
 label(0,0,356,243,8,white);
 for(int j=0;j<5;j++)line(-131,j*38-80,123-60*(j==4),j*38-80,ink,10);
 double p=e(t+.48,1.64);
 magnifier44(-84+p*160,-42+59*p,.99);
 txt("?",-84+p*160,-42+59*p,74,teal,HEAVY);end();
 }else if(i==1){
 for(int k=0;k<2;k++){
 push(640+(k?1:-1)*(84+65*(1-ramp(t+.08*k,.46))),320+(k?36:-36));if(k)CGContextScaleCTM(g,-1,1);
 path(-121,-94);L(85,-94);Q(123,-94,123,-56);L(123,23);Q(123,60,85,60);L(-38,60);L(-98,107);L(-98,60);Q(-157,60,-157,23);L(-157,-56);Q(-157,-94,-121,-94);paint(k?mint:cream,ink,8);
 for(int j=0;j<3;j++)dot(-62+42*j,-17-10*beat(t+.13*j+.15*k),11,ink);
 end();}
 }else if(i==2){
 push(640,305,1,6*sin((T-t)*6));
 for(int j=0;j<9;j++){push(0,0,1,j*30-120);line(0,-128,0,-137-32*ramp(t,.39),butter,12);end();}
 path(-39,99);Q(-44,71,-75,37);B(-143,-43,-65,-103,0,-103);B(70,-103,140,-33,74,39);Q(45,74,39,99);paint(butter,ink,9);
 path(-15,99);L(-32,-14);Q(0,8,32,-14);L(15,99);stroke(ink,7);
 for(int j=0;j<3;j++)rr(0,97+j*18,86-j*11,19,8,ice,ink,5);end();
 }else{
 push(640,306,1,6*sin((T-t)*4));title("?",0,0,300,butter,BOOK);
 for(int j:{-1,1}){gleam(j*159,-57*j,.8+.4*sin(T*5+j),mint);gleam(j*129,82*j,.6,lav);}end();}
 end();
}
void carry44(int j,double a){
 push(640,315,1,5*beat(a,.46));
 if(j==0){
 rr(0,-98,111,81,38,lav,ink,14);rr(0,6,261,267,62,mint,ink,10);
 rr(0,60,211,114,23,teal,ink,7);line(-102,39,102,39,cream,6);rr(52,52,16,31,5,butter,ink,4);rr(0,-60,89,39,6,cream,ink,6);
 }else if(j==1){
 rr(0,107,320,32,15,ink);label(0,-15,358,239,13,cream,9,1);rr(0,-15,318,193,6,navy);
 for(int k=0;k<3;k++)rr(k*68-66,53-(50+44*k)*.5,44,50+44*k,6,k?mint:butter);
 rr(0,110,433,24,12,cream,ink,6);
 }else{
 push(0,15,.81,-6);
 for(int k:{-1,1}){push(k*55,-125,.76,k*22);rr(0,0,123,146,25,k<0?butter:lav,ink,9);line(-41,-33,41,-33,ink,11);end();}
 path(-176,-49);L(-143,145);Q(-140,168,-113,168);L(113,168);Q(140,168,143,145);L(176,-49);paint(mint,ink,10);rr(0,-53,398,42,9,teal,ink,9);
 for(int k=-2;k<=2;k++)line(k*52,0,k*47,117,teal,15);
 path(-111,-55);L(-9,-181);Q(0,-193,9,-181);L(111,-55);stroke(ink,30);
 path(-111,-55);L(-9,-181);Q(0,-193,9,-181);L(111,-55);stroke(cream,14);end();}
 end();
}
void questions44(){
 bg(0x095648,2,mint);
 double p=e(62.32,.84);
 title("Build Your Skills",640,284-p*93,57+22*(1-p),cream,HEAVY);
 double times[]={63.26,68.14,72.44};C colors[]={butter,mint,lav};
 for(int j=0;j<3;j++){
 double f=j==0?p:e(62.32,.84),x=mix(640+175*(j-1),155,f),y=mix(470,319+115*j+(j==2?14:0),f);
 if(T>=times[j]){
 show(times[j]);label(640,y,1066,j==2?126:88,15,white,4,6);
 if(j==2)lines({"How can I use AI effectively and responsibly","in my future work?"},205,y-25,921,38,ink,HEAVY,1.27);
 else lt(j?"What skills should I start building now?":"What will set me apart in a world with AI?",205,y,38,ink,HEAVY,918);
 end();}
 if(T>=59.67+j*.50){double k=ramp(59.67+j*.5,.32);push(x,y,max(.01,k)*(1.82-.82*f));
 dot(0,0,29,colors[j],ink,4);txt(to_string(j+1),0,0,37,ink,HEAVY);end();}
 }
}
void scene(){
 if(T<16.5)return balance();
 if(T<36.21)return essay();
 if(T<43.87){
 double times[]={36.21,39.61,40.86,42.19};string skills[]={"Thinking carefully","Working with others","Finding new ideas","Staying curious"};
 int i=(T>=39.61)+(T>=40.86)+(T>=42.19);bg(i%2?0x15514e:dusk,2,lav);
 skill44(i,times[i]);title(skills[i],640,568,69,cream,HEAVY,1112);return;
 }
 if(T<59.54){
 int j=(T>=46.27)+(T>=47.19);bg(0x26327a,1,lav);
 carry44(j,j==0?43.87:j==1?46.27:47.19);
 title(j==0?"At school":j==1?"At work":"In everyday life",640,562,71,cream,HEAVY);return;
 }
 if(T<76.68)return questions44();
 closeLesson({"The tools will change."},{"The skills are yours to keep."},78.36);
}
