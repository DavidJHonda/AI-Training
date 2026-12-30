if(T<9.5)return classic(T);
if(T<25.24){
 bg(fog);mid("How does the answer begin?",154,49);
 for(int j=0;j<2;j++){int x=340+j*600;rr(x,389,563,308,18,j?jade2:pale);
 txt(j?"2026":"2023",x,292,38,navy,HEAVY);
 if(T>(j?17.55:9.56)){show(j?17.55:9.56);thoughtLines(j?Lines{"Some models can work","on a problem before","they start writing."}:Lines{"Many chatbots started","writing as soon as","you pressed Enter."},x,421,38,500,navy);end();}}
 mid("Capabilities depend on the model.",612,33,jade);return;}
if(T<36.86){
 bg(deep);mid("“Show a dog beside a PARK sign.”",118,43,cream,BOOK);
 static auto dogs=[](){auto p=CGDataProviderCreateWithFilename("dogs.png"); auto img=CGImageCreateWithPNGDataProvider(p,nullptr,false,kCGRenderingIntentDefault);CGDataProviderRelease(p);return img;}();
 for(int j=0;j<2;j++){
 if(j&&T<32.96)continue;
 double x=350+580*j;
 push(x,396);clip(-282,-217,564,434);CGContextScaleCTM(g,1,-1);CGContextDrawImage(g,CGRectMake(-282-564*j,-217,1128,434),dogs);end();
 rr(x-196,575,127,54,12,deep);txt(j?"2026":"2023",x-196,575,32,cream,HEAVY);
 }
 if(T<32.96)thoughtLines({"What looks","out of place?"},944,385,44,528,mint,BOOK);
 mid("Illustrations of the same prompt",653,28,muted);return;}
if(T<104.05){
 if((T>=68.73&&T<73.61)||(T>=90.63&&T<99.12)){
 bool acts=T<80;bg(acts?0x075049:0x36296f,2);mid(acts?"With the right tools":"What improves?",222,54,white);
 for(int j=0;j<3;j++){double t=acts?vector<double>{68.75,70.4,71.6}[j]:vector<double>{90.63,94.9,96.1}[j];
 if(T>=t){show(t);base::tile(250+j*390,426,acts?Lines{"Book a flight","Write code","Fix errors"}[j]:Lines{"Capability","Speed","Cost to run"}[j],354,accents[j]);end();}}return;}
 return classic(T+3.967);}
if(T<109.3){bg(0x36296f,2);mid("Why so fast?",172,53,cream);for(int j=0;j<3;j++){int y=302+113*j;pointNumber(j+1,298,y,35);lt(Lines{"Better training","More compute","AI helps build AI"}[j],369,y,50,cream,HEAVY);}return;}
if(T<158.2){
 int j=T<119.7?0:T<137.46?1:2;bg(j==0?0x075049:j==1?deep:0x36296f,2);numberedHeading(j+1,Lines{"Better training","More compute","AI helps build AI"}[j],155);
 if(j==0){for(int k=0;k<4;k++){push(235+58*k+8*sin(T+k),386-7*k,.8,k*7-10);rr(0,0,239,298,15,accents[k],ink,5);for(int r=0;r<5;r++)line(-82,-88+37*r,58+24*sin(r),-88+37*r,ink,7);end();}
 thoughtLines({"More examples and","better data can help","a model improve."},895,380,44,586);}
 if(j==1){for(int k=0;k<6;k++)rack(136+104*k,400,.70+.07*sin(T+k));thoughtLines({"Specialized chips","run the calculations","needed for training."},938,396,42,502);}
 if(j==2){labelrow({"Developer","AI coding help","Human review"},84,354,1112,126,38,T<142?0:T<146?1:2,white,mint);
 mid(T<150?"Developers use AI to write code for the next model.":"People still direct the work.",535,41,cream,BOOK);}
 return;}
if(T<209.1){
 bg(0x112943,2,muted);int j=T<176.2?0:T<189.6?1:T<198.9?2:3;
 mid("Possible futures",143,44,mint,HEAVY);
 if(j==3){for(int k=0;k<3;k++){double y=268+112*k;pill(Lines{"RSI","AGI","ASI"}[k],247,y,183,butter,ink,37);lt(Lines{"AI repeatedly improves itself.","Human ability across many kinds of work.","Beyond the best humans in most fields."}[k],388,y,38,cream,BOLD,826);}mid("None is guaranteed.",603,40,mint,BOOK);return;}
 if(T<162.86){thoughtLines({"What if the model could","run the loop itself?"},640,378,62,1112,white,BOOK);return;}
 mid(Lines{"Recursive self-improvement  (RSI)","Artificial general intelligence  (AGI)","Artificial superintelligence  (ASI)"}[j],253,52,cream,BOOK);
 if(!j){labelrow({"Model","Better model","Repeat"},103,392,1074,104,38,T<167?0:T<170?1:2,white,butter);path(1000,465);Q(640,589,280,465);stroke(mint,5);arrow(333,482,-52,-17,mint,5);
 mid("The loop runs with little or no human direction.",608,38,white);}
 else{double t=j==1?176.3:189.6;for(int k=0;k<5;k++){double x=314+k*164;double h=159*e(t+k*.43,2)*(j==2?1.07:.67);rr(x,487-h/2,92,max(.1,h),7,mint);}
 dash(158,381,1119,381,20,butter,4);mid(j==1?"Matches human ability across many kinds of work.":"Surpasses the best humans in nearly every cognitive field.",555,39,white);
 if(j==1&&T>184.8)mid("There’s no agreed definition or test.",627,34,mint);}
 return;}
closeLesson({"AI keeps getting faster","and more powerful."},{"Nobody is sure where it stops."},213.05);
