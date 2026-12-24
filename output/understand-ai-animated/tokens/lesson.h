
vector<double> starts={0,3,9.2,13.8,23.2,31.57,46.2,51.2,55,62.4,67.1,72.6,79.2,85.45,91.25,96.25,102.7,105.8,109.4,114.2,120.7,126,135.7,142.2,148.65,157.9,164.8,171.55,181.8,192.1},wipes={23.2,46.2,114.2,135.7,157.9};
void draw(int k,double t){switch(k){
case 0:{slide("Computers","use numbers","Even for language",t);monitor(922,362,.99,"01001000","01101001",.7);}break;
case 1:{desk(teal);head("You see words");phone(355,418,.91,"Hi","Meet at 5?",4);monitor(877,390,.93,"Email","Game tonight?",6.25);}break;
case 2:{desk(grape);head("Behind the scenes");row({"H","i","!"},304,t,.41);row({"72","105","33"},462,10.37,.54);band("Example character codes",11.5);}break;
case 3:{desk(ocean);head("What about AI?");tile(310,355,"Words",367,cream,127,64);tile(970,355,"Numbers",367,mint,127,64);linkTo(491,788,313,-60,15);linkTo(788,491,402,69,18.44);band("How do we get back to words?",19.43);}break;
case 4:{slide("One number","per word?","A first idea",t);paper(924,375,"Word list",{"cat     001","dog    002","car     003"},{24.3,26.1,27.8},435,40);stamp("NEW WORD?",938,481,30,russet,.77);}break;
case 5:{desk(brick);head("What would the list miss?");chips({"New names","Slang","Typos"},{33.1,36,38.5},307);chips({"New words","Symbols","Code"},{35,39.36,40.5},448);band("Even a million entries fall short",42.2,mint);}break;
case 6:{desk(teal);head("Tokens");row({"re","us","able"},325,47.28,.6,-1,822);band("Reusable chunks of text",49.24);}break;
case 7:{desk(indigo);head("Building blocks");for(int j=0;j<3;j++){double x=640+(j-1)*(305-92*e(52.5,1.1));tile(x,374,Words{"un","belie","vable"}[j],205,accents[j],120,56);}band("One word",53.61);}break;
case 8:{tokenLine("unbelievable",{"un","belie","vable"},t,"1 word    •    3 tokens",1.35);}break;
case 9:{tokenLine("unusual",{"un","usual"},t,"2 tokens",1.5);}break;
case 10:{tokenLine("unmatchable",{"un","match","able"},t,"3 tokens",1.37);}break;
case 11:{desk(teal);head("Spot the shared chunk");for(int j=0;j<3;j++){double y=289+j*103;tile(389,y,"un",180,butter);tile(746,y,Words{"believable","usual","matchable"}[j],510,white);if(T>74+.68*j)ring(388,y,110,48,74+.68*j,coral);}band("Reuse the same token",76.54,mint,601);}break;
case 12:{tokenLine("basketball",{"basket","ball"},t,"2 tokens",2.75);}break;
case 13:{tokenLine("I  ♥  AI",{"I","SP  ♥","SP  AI"},t,"3 tokens",1.58);}break;
case 14:{desk(grape);head("Spaces count, too");row({"I","SP  ♥","SP  AI"},348,91.1,.21);linkTo(1013,640,413,53,92.53);band("SP marks a leading space",93.42);}break;
case 15:{tokenLine("https://www.quickbookstraining.com",{"https","://","www",".quick","book","str","aining",".com"},t,"8 tokens",1.26);}break;
case 16:{slide("One token","can be…","a word or part of one",t,teal);note(925,289,"cat","whole word");note(944,474,"un","part of a word",mint,3);}break;
case 17:{desk(indigo);head("Vocabulary");folder(639,363,.88,"All the tokens",t);band("A finite set of reusable chunks",107.3);}break;
case 18:{desk(pine);head("Mix and match");for(int j=0;j<3;j++){tile(390,302+j*116,"un",203,butter);reveal(Words{"usual","believable","matchable"}[j],770,302+j*116,495,t+.94*j,mint,0);}}break;
case 19:{slide("Build a","vocabulary","Analyze lots of text",t);scrolls(915,367,1.21,116.6);}break;
case 20:{panel("Assign each token an ID",{"un","belie","vable"},{"359","32898","24694"},t,122.7,124.7,"Token IDs");}break;
case 21:{slide("Think of a","street address","It identifies a location",t,pine);push(911,388);rr(0,23,329,230,3,cream,ink);path(-205,-83);L(0,-230);L(205,-83);paint(peach,ink);rr(0,66,89,144,3,teal,ink);tile(0,-42,"4719",151,butter,62,38);end();stamp("MEANING?",911,523,132.4,brick,.8);}break;
case 22:{desk(indigo);head("What happens when you read this?");reveal("cat",640,367,516,137.1,cream,-3,111);band("What comes to mind?",139.8);}break;
case 23:{desk(teal);head("Same word, different starting points");note(330,367,"You","Fur and whiskers",butter,-3,469);enter(943,366,145.1);note(0,0,"Tokenizer","Look up an ID",mint,3,471);end();}break;
case 24:{desk(grape);head("The tokenizer looks up “cat”");tile(330,352,"cat",383,white,148,79);arrow(575,352,127,0,butter);reveal("4719",940,351,364,151.46,mint,0,73);band("The ID tells us which token",154.1);}break;
case 25:{slide("1    Start","with text","Hit send",t,teal);phone(943,365,1.08,"Aa","unbelievable",160.8);cursor(993-59*e(162,2),528,.9);}break;
case 26:{tokenLine("2    Split into tokens",{"un","belie","vable"},t,"The tokenizer breaks up the text",1.29);}break;
case 27:{panel("3    Look up token IDs",{"un","belie","vable"},{"359","32898","24694"},t,174,.1+177.9,"Numbers the model can use");}break;
case 28:{panel("Turn the reply back into text",{"359","32898","24694"},{"un","belie","vable"},t,185.7,189.4,"unbelievable");}break;
case 29:{ending("Words become numbers.","Numbers become words.","Tokens connect the two",t);}break;
}}
