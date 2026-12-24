void photo(string name,double x,double y,double w,double h){
 static map<string,CGImageRef> pics;
 if(!pics.count(name)){
 string filename=(name.find("history")==0?"":"../../../course-assets/where-will-ai-land/rat-story/")+name+".jpg";
 auto src=CGDataProviderCreateWithFilename(filename.c_str());
 pics[name]=CGImageCreateWithJPEGDataProvider(src,nullptr,false,kCGRenderingIntentDefault);CGDataProviderRelease(src);}
 push(x,y);CGContextScaleCTM(g,1,-1);CGContextDrawImage(g,CGRectMake(-w/2,-h/2,w,h),pics[name]);end();}
void rat(double x,double y,double s,int id,bool tail){
 push(x,y,s,1.75*sin(T*6+id));C fur=id%2?0xb09072:0x8b7465;
 if(tail){path(-29,0);B(-55,0,-75,-23,-109,-6+sin(T*3+id)*10);stroke(0xe0b098,4);}
 for(int k:{-1,1})line(24*k,5,27*k+6*sin(12*T+id+k),18,fur,6);
 oval(0,0,43,17,fur);path(18,-13);L(62,6);L(16,12);paint(fur);dot(25,-12,9,0xb8937e,ink,1.2);dot(40,-1,3,ink);dot(61,5,3,ink);end();}
void tailIcon(double x,double y,double s,C c=warn){
 push(x,y,s,-15);path(-46,1);B(-24,-40,27,46,53,-14);stroke(c,8);end();}
void coin(double x,double y,double s=1){
 push(x,y,s);dot(0,0,30,0xf6be50,0x94501d,4);dot(0,0,23,0xffdf89,0x99562d,2);rr(0,0,14,14,1,0x95532a);end();}
void street(double depth,double growth,double count,bool pay=false){
 bg(0x312632);
 double horizon=710-depth*391;
 push();clip(0,80,1280,horizon-80);photo("hanoi-street",640,horizon-298,1280,720);end();
 rect(0,horizon-9,1280,18,0x4b342a);
 if(depth>.01){
 push(0,horizon);clip(0,0,1280,423);
 for(int y=0;y<8;y++)for(int x=-1;x<14;x++)rect(x*102+(y%2)*51,y*41+10,97,36,0x744c3c);
 for(int k=0;k<4;k++){
 int x=155+324*k;dot(x,202,137,0x30242b,0xb28259,18);rect(x-137,202,274,134,0x30242b);
 for(int j=0;j<9;j++){push(x,202,1,180+j*22.5);line(117,0,151,0,0x503933,4);end();}}
 rect(0,255,1280,200,0x24444a);for(int j=0;j<40;j++){double x=jitter(j)*1300+24*sin(T*.9+j),y=272+42*jitter(j+68);line(x,y,x+35,y,0x528381,2);}
 rect(0,234,1280,25,0x967454);
 for(int k=0;k<3+int(growth*7);k++){
 double x=fmod(1631+439*k+T*(32+7*(k%3)),1530.)-110;
 rat(x,211+5*(k%3),.77+.14*(k%3),k,k!=0||growth<.2);}
 end();}
 if(pay){rr(639,278,700,149,13,paper,0x6b4226,3);tailIcon(398,275,1.7);arrow(511,277,245,0,navy,6);coin(840,278,1.47);}
 if(count>0){
 rr(1081,228,303,190,7,0xffefd0,0x80481d,3);txt("TAILS PAID FOR",1081,172,23,navy,MONO);
 for(int k=0;k<min(20,1+int(count*20));k++){int x=963+65*(k/5)+11*(k%5);if(k%5==4)line(x-47,265,x+5,215,warn,4);else line(x,218,x+5,263,warn,5);}txt("Illustrative tally",1081,299,19,navy);}
}
void hanoi(){
 double depth=e(3.1,4.8),g=e(52,21);street(depth,g,T>=37.6?sat((T-37.6)/35):0,T>=22&&T<37.6);
 pill("HANOI   /   1902",211,145,326,deep,cream,25);
 string s=T<17?"Rats thrive in the new sewers.":T<29?"The city pays for every tail turned in.":T<38?"Officials assume each tail means one fewer rat.":T<53?"The count rises. What happened below the street?":T<72?"Hunters could earn more by keeping rats alive.":"The city wanted fewer rats. It paid for more tails.";
 if(T>4)ribbon(s,0xffefd0,navy,32);}

