"""Scene changes applied to scratch copies only."""
def revise(i,layout,lesson,studio,change):
 if i==17:
  raw=layout.read_text()
  start=raw.index(' if(k==10){')
  # Same stage offset, question marks and listT card geometry as the Work With AI opener.
  change(layout,raw[start:raw.index(' return false;',start)],''' if(k==10){
  desk(pine);
  push(0,25);
  if(T<58.5){
   head("Three questions",192,60);
   for(int j=0;j<3;j++){
    enter(380+260*j,418,t+.22*j,6*j-6);
    balloon(0,0,202,"?",accents[j],70);end();
   }
  }else{
   head("Understand AI",165,54);
   Words a={"Where does AI get all that knowledge?","How does AI seem to understand what I ask?","How does AI come up with its answers?"};
   const double times[]={58.5,60.77,63.88};
   for(int j=0;j<3;j++)lineUp(640,300+j*117,1064,times[j],a[j],j+1,accents[j]);
  }
  end();return true;}
''')
 elif i==19:
  old=layout.read_text()
  start=old.index('bool edited(int k,double t){')
  change(layout,old[start:old.index(' if(k==10)',start)],'#include "training.h"\nbool edited(int k,double t){\n if(trainingExample(k,t))return true;\n')
  # Preserve the independent Prepare / Train / Use card sequence as designed.
  change(studio,'void steps(string h,','void sequenceCards(string h,')
  change(lesson,'steps("Three training phases"','sequenceCards("Three training phases"')
  raw=studio.read_text()
  standalone=raw[raw.index('void sequenceCards('):raw.index('void chat(')]
 elif i==20:
  change(layout.parent/'tokens-detail.h','157.9','157.0',2)
  change(layout,' if(k==25){',''' if(k==25 && T<160.9){
  desk(teal,1);
  head("When You Hit Send",194,71);
  const char *labels[][2]={{"Start with","text"},{"Split into","tokens"},{"Look up","token IDs"}};
  for(int j=0;j<3;j++){
   double x=223+417*j, at=157.08+.26*j;
   if(T<at)continue;
   if(j){
    double p=e(at,.22);
    if(p>0)arrow(x-237,425,55*p,0,cream,7*p);
   }
   enter(x,425,at);
   label(0,0,332,196,18,white,5,7);
   pointNumber(j+1,-110,0,37);
   for(int l=0;l<2;l++)txt(labels[j][l],44,-27+54*l,46,ink,HEAVY,205);
   end();
  }
  return true;
 }
 if(k==25){''')
  change(layout,'head("1   Start with text",132,58);','numberedHeading(1,"Start with text",147);')
  change(layout,'head(reply?"From IDs back to words":k==26?"2   Split into tokens":"3   Look up token IDs",132,58);','if(reply)head("When AI Responds",147,58);else numberedHeading(k-24,k==26?"Split into tokens":"Look up token IDs",147);')
  # Keep the sentence, cursor and tokens aligned as the same prompt breaks apart.
  change(layout,'balloon(640,380-','push(0,52);balloon(640,380-')
  change(layout,'510-35*e(163,.94),.72);}', '510-35*e(163,.94),.72);}end();')
  # cl100k_base, the same vocabulary as cat (4719). Preserve spaces for
  # token identity while keeping the earlier SP lesson out of the walkthrough.
  raw=layout.read_text()
  change(layout,raw[raw.index(' Words a=reply?'):raw.index(' int n=a.size();')],''' Words a=reply?Words{"You"," could"," name"," him"," Spot","."}:Words{"What"," should"," I"," name"," my"," new"," dog","?"};
 Words b=reply?Words{"2675","1436","836","1461","24178","13"}:Words{"3923","1288","358","836","856","502","5679","30"};
''')
  change(layout,'tile(0,0,a[j],step-9,white,85,47);', "tile(0,0,a[j].substr(a[j][0]==' '?1:0),step-9,white,85,47);" )
  change(layout,'double step=1216./n;', 'push(0,52);double step=1216./n;')
  change(layout,raw[raw.index('  if(!reply||T>186.4)'):raw.index(' }else{\n  head("The reply"')],'  end();\n')
  change(layout,'head("The reply",132,58);balloon(640,391,','head("When AI Responds",147,58);balloon(640,410,')
 elif i==25:
  change(layout,'head(i<4?to_string(i+1)+"   "+heads[i]:heads[i],133,56);','if(i<4)numberedHeading(i+1,heads[i],133);else head(heads[i],133,56);')
 elif i==22:
  # The two questions return after the mechanism. Keep their visual identity on both backgrounds.
  change(layout,'bool edited(int k,double t){','''void problemNotes(){
   for(int j=0;j<2;j++){
    push(j?942:333,382,1,j?4:-4);
    label(0,0,482,190,6,j?mint:cream,4,8);
    push(0,-94,1,2);alpha(.75);rect(-58,-13,116,30,cream);end();
    pointNumber(j+1,-181,0,35);
    txt(j?"Pronouns":"Same word",36,-30,46,ink,HEAVY,339);
    txt(j?"it":"light",36,37,40,ink,SERIF,335);
    end();
   }
  }
  bool edited(int k,double t){''')
  change(layout,'note(333,382,"1    Same word","light",butter,-4,466);note(942,382,"2    Pronouns","it",mint,4,466);','problemNotes();',2)
  change(layout,'word(pron?"What does “it” refer to?":"Two meanings of “light”",640,133,59,ink);','''string question=pron?"What does “it” refer to?":"Which “light” do you mean?";
  pointNumber(pron?2:1,640-tw(question,55,HEAVY)/2-16,133,39);
  word(question,695,133,55,ink);''')
  change(lesson,'head("Which “light” do you mean?");','numberedHeading(1,"Which “light” do you mean?",133);')
  change(layout,'head(T<63.78?"Which one does “it” point to?":"Look at the rest of the sentence",134,55);','numberedHeading(2,"What does “it” refer to?",133);if(T>=63.78)word("Look at the rest of the sentence",640,548,40,butter,BOLD);')
  change(layout,'word(T<151.67?"1   Attention":"2   Transformation",316,stepY,49,mint,HEAVY,541);','''bool attention=T<151.67;
  string labelText=attention?"Attention":"Transformation";
  pointNumber(attention?1:2,316-tw(labelText,49,HEAVY)/2-14,stepY,35);
  word(labelText,365,stepY,49,mint,HEAVY,474);''')
  # Mint position numbers remain data, distinct from the two yellow heading sequences.
  change(layout,'y-54,at);dot(0,0,29,mint,ink);txt(to_string(n+1),0,0,34,ink,HEAVY);','y-79,at);txt(to_string(n+1),0,0,41,mint,HEAVY);')
  change(layout,'pos?338+145*j','pos?330+191*j')
 elif i==26:
  change(lesson,'slide("1    Model","and thinking time","Which model runs?",t);','''desk(indigo,1);push(325,346,1+.035*e(t,5),-3);
  numberedHeading(1,"Model",-52,0,518);title("and thinking time",0,36,72,butter,SERIF,520);end();
  reveal("Which model runs?",335,528,497,t+.9,butter,-2,34);''')
  change(lesson,'slide("2    Input","What does it see?","Prompt + context",t,pine);','''desk(pine,1);push(325,346,1+.035*e(t,5),-3);
  numberedHeading(2,"Input",-52,0,518);title("What does it see?",0,36,72,butter,SERIF,520);end();
  reveal("Prompt + context",335,528,497,t+.9,butter,-2,34);''')
  change(layout,'head("3    How a token is chosen",134,54);dial(642,351,92,','numberedHeading(3,"Token choice",134);dial(642,385,103,')
  change(layout,'{31.4,32.8},496','{31.4,32.8},562')
  # The original early return for k=5 made this second branch unreachable.
  a=layout.read_text()
  change(layout,a[a.index(' if(k==5&&T<29.24)'):a.index(' if(k==6){')],'')
  # Start a separate pair only after the three influences have left the screen.
  change(layout,'desk(teal,1);word("You could name him ___",640,355-90*e(40.17,.53)',
         'desk(teal,1);numberedHeading(1,"Sampling",143);word("You could name him ___",640,369-63*e(40.17,.53)')
  change(layout,'marker(1040,318,135,40.72);word("Which token comes next?",640,439',
         'marker(1040,359,135,40.72);word("Which token comes next?",640,478')
  # Keep the split-screen cards aligned with the earlier Model and Input shots.
  for n,name,subtitle,label,color in [(1,'Sampling','Draw one token','Keep the odds fixed','teal'),
                                      (2,'Temperature','behind the scenes','A model setting','indigo')]:
   arg=','+color if n==1 else ''
   change(lesson,f'slide("{name}","{subtitle}","{label}",t{arg});',
          f'''desk({color},1);push(325,346,1+.035*e(t,5),-3);
  numberedHeading({n},"{name}",-52,0,518);title("{subtitle}",0,36,72,butter,SERIF,520);end();
  reveal("{label}",335,528,497,t+.9,butter,-2,34);''')
  # The badge and definition enter and move as one unit.
  change(layout,'bool edited(int k,double t){','''void pairedChoice(int n,double y,string name,string job,double at,C accent){
 if(T<at)return;
 enter(640,y,at);
 pointNumber(n,-536,0,38);
 label(53,0,1040,115,14,white);
 rr(-309,0,282,87,9,accent,ink,3);
 txt(name,-309,0,35,ink,HEAVY,260);
 txt(job,202,0,39,ink,BOLD,690);
 end();
}
bool edited(int k,double t){''')
  change(layout,'field(640,385-66*e(126.1,.58),1097,"Sampling","Chooses a token using the odds",123.7);field(640,458,1097,"Temperature","Changes the odds",126.68,mint);',
         '''pairedChoice(1,385-66*e(126.1,.58),"Sampling","Chooses a token using the odds",123.7,butter);
  pairedChoice(2,458,"Temperature","Changes the odds",126.68,mint);''')
 if i in (19,26):
  change(studio,'dot(0,-110,48,accents[j],ink,5);txt(to_string(j+1),0,-110,49,ink,HEAVY);','pointNumber(j+1,-120,0,34);')
  change(studio,'txt(a[j],0,12,43,ink,HEAVY,1140/a.size()-65);end();','''if(a[j]=="Instruction tuning"||a[j]=="Preference tuning"||a[j]=="Token choice"){
   txt(a[j].substr(0,a[j].find(" ")),42,-24,40,ink,HEAVY,232);
   txt(a[j].substr(a[j].find(" ")+1),42,20,40,ink,HEAVY,232);
  }else txt(a[j],42,0,43,ink,HEAVY,232);end();''')
  change(studio,'x-80,452,x-80+p*160,452','x-38,452,x-38+p*160,452')
  if i==19:
   change(studio,'void chat(',standalone.replace('void sequenceCards(','void steps(')+'void chat(')
