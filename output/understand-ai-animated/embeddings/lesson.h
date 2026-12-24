void cup(double x,double y,double s,int j){
 push(x,y,s,-3);if(!j){dot(92,0,53,peach,ink);dot(92,0,32,pine,ink);rr(0,0,182,176,36,cream,ink);oval(0,-72,91,28,0x4a292a,ink);for(int i=-1;i<=1;i++){double a=i*37;path(a,-119);Q(a+25*sin(T*3+i),-149,a,-178);stroke(white,7);}}
 else {rr(0,0,153,229,33,j==1?coral:blue,ink);for(int a:{-1,1})rr(0,107*a,133,16,6,white,ink);txt(j==1?"Coke":"Pepsi",0,0,48,white,SERIF,134);}
 end();}
void drinks(double t){desk(pine);for(int j=0;j<3;j++){enter(300+338*j,376,t+j*.54);cup(0,0,.99,j);end();}}
void table4(){
 desk(indigo);int v[][7]={{1,9,0,9,8,10,0},{9,1,10,2,3,8,1},{9,1,10,2,3,8,10}};
 head(T<67?"Rate each drink from 0 to 10":T<71.17?"Which drink scores 9, 1, 10?":T<79.6?"A vector is a row of numbers":T<92?"Can you tell the colas apart?":"One more dimension",152,53);
 double p=e(92.65,1);for(int j=0;j<3;j++){
 double y=319+91*j;bool hide=(j==1&&T>=67&&T<71.19)||(T>=87.5&&T<94&&j>0);
 if(j<2||T>=79.6)tile(189,y,hide?"?":Words{"Coffee","Coke","Pepsi"}[j],201,cream,75,39);}
 for(int i=0;i<7;i++){
 double x=385+(148-23*p)*i;if(i==6&&p<.7)continue;
 double u=vector<double>{50.9,52.2,53.5,54.1,54.7,55.5,95.4}[i];
 if(T>=u){enter(x,238,u);txt(Words{"Sweet","Bitter","Fizz","Heat","Caffeine","Dark","Citrus"}[i],0,0,31,i==6?butter:cream,HEAVY,120);end();}
 for(int j=0;j<3;j++){
 double y=319+j*91;if(j==2&&T<79.6)continue;
 double w=i==6?vector<double>{100.68,102.54,104.1}[j]:vector<double>{59.98,63.7,81.34}[j]+i*.32;
 bool hi=i==6||(j==1&&T>=67&&T<72&&i<3)||(j>0&&T>=84.3&&T<92)||(T>=75.9&&T<79.6&&i==2);
 rr(x,y,111,72,11,hi?butter:T<w?smoke:accents[j+1],ink,4);if(T>w){enter(x,y,w);txt(to_string(v[j][i]),0,0,40,ink,HEAVY);end();}}}
 if(T<51)band("A row for each drink",45.6,mint,596);if(T>=75.8&&T<79.6)band("Dimension = fizz     •     Value for Coke = 10",75.8,mint,596);
 if(T>84.4&&T<92)band("Six matching values",84.4,cream,596);
 if(T>105.9)band("Citrus separates the two profiles",106,mint,596);}
vector<double> starts={0,10.4,16.1,24,31.7,37.1,44.4,110.7,114,119.5,122.2,134,140.4,149.4,153.58,158.7,168.62,174.51,180.35},wipes={31.7,114,168.62};
void draw(int k,double t){switch(k){
case 0:{panel("Each token has an ID",{"un","belie","vable"},{"359","32898","24694"},t,4.6,8.8,"What does 359 mean?");}break;
case 1:{slide("An ID tells you","which one","What does it describe?",t,teal);note(926,359,"Student ID","004719",butter,-5,439);}break;
case 2:{desk(indigo);head("In the cafeteria");for(int i=0;i<4;i++){double x=236+268*i;enter(x,367,t+.77*i,i%2?4:-4);label(0,0,224,222,13,cream);rr(0,-75,61,13,5,ink);txt("ID",0,-22,39,teal,HEAVY);txt(to_string(4719+i),0,47,59,ink,MONO);end();}band("Who is who?",21.5);}break;
case 3:{desk(brick);head("What the numbers leave out");push(640,393,.80,-5);for(int i=-4;i<=4;i++)rr(i*24,-64-20*sin(i)-73*e(29.1,1.3)*(i==2),21,158,3,butter,ink,3);path(-133,-43);Q(0,17,133,-43);L(101,112);L(-101,112);paint(coral,ink);end();chips({"Who’s funny?","Who plays hockey?","Who took the fries?"},{25.6,27.6,28.7});}break;
case 4:{drinks(t);head("Can numbers capture meaning?");band("A taste test",35);}break;
case 5:{slide("How sweet","is it?","Rate from 0 to 10",t,pine);dial(937,340,139,.1+.8*e(39,3.6));reveal("More sweetness",933,554,448,40.4,mint,0,37);}break;
case 6:{table4();}break;
case 7:{drinks(t-2);head("A new dimension reveals a difference");band("1 vs. 10 for citrus",111.3);}break;
case 8:{slide("From drinks","to tokens","Learned numbers",t);net(913,357,1.05,t);}break;
case 9:{desk(ocean);head("Embedding");row({"0.27","−0.14","0.81","…"},345,119.66,.36);band("A learned vector for a token",120.5);}break;
case 10:{desk(grape);head("Taste test and AI");row({"Taste test","AI model"},290,122.2,.93);row({"One row per drink","One row per token"},452,126.3,3.1);band("Each gets a vector",130.65,mint);}break;
case 11:{desk(indigo);head("How many dimensions?");for(int j=0;j<2;j++){double x=335+j*604;title(j?"AI model":"Drinks",x,277,43);int n=j?90:7;for(int k=0;k<n;k++){if(T<(j?137.05+k*.019:134.65+.26*k))continue;rr(x-212+(j?k*4.8:k*70),386,j?3:55,113,1,j?mint:butter);}reveal(j?"Thousands":"6, then 7",x,547,409,j?137.4:135.6,cream);}}break;
case 12:{panel("Where do the values come from?",{"You give a rating","The model learns"},{"0 to 10","0.27    −0.14    0.81    …"},t,141.9,145.47,"Positive, negative and decimal values");}break;
case 13:{slide("Sweet, bitter,","fizzy…","You name the traits",t,pine);cup(933,371,1.4,1);}break;
case 14:{desk(indigo);head("Patterns in how tokens are used");net(641,356,.82,t);band("The model learns from examples",155.2);}break;
case 15:{desk(ocean);head("No human labels for each dimension");row({"0.27","−0.14","0.81","…"},354,t,.7);linkTo(1060,222,431,53,162.9);band("The values work together",164.12);}break;
case 16:{tokenLine("unbelievable",{"un","belie","vable"},t,"Each fragment gets its own row",1.9);}break;
case 17:{desk(grape);head("Example embeddings");for(int i=0;i<3;i++)field(640,291+121*i,993,Words{"un","belie","vable"}[i],Words{"0.27      −0.14      0.81      …","0.39        0.60    −0.22      …","−0.11        0.18      0.51      …"}[i],t+1.37*i,accents[i]);}break;
case 18:{ending("A token gets a vector.","The numbers work together.","Compare similarities and differences",181.95);}break;
}}
