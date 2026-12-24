void playlistReview(){
 const C panel=0x242445,bright=0x95efd2;
 bg(0x15162d);
 // Keep the generated list and original note visible throughout the check.
 rect(0,80,1280,86,panel);
 for(int k=0;k<5;k++){double h=10+24*(.5+.5*sin(T*5.1+2*k));rr(49+k*12,123,7,h,3,k%2?butter:bright);}
 left("Homecoming mix",135,122,41,white,HEAVY,630);
 txt(T<202.8?"CHECK THE DRAFT":T<209.2?"FIX THE QUEUE":"READY TO PLAY",1223,121,26,T<209.2?butter:bright,MONO,400,1);
 eyebrow("AI PLAYLIST",50,215,bright);
 eyebrow("ORIGINAL NOTE",684,215,cream);
 double rm=e(204.79,.67),swap=e(207.35,.78);
 txt(rm<.7?"4 tracks":"3 tracks",600,216,25,lav,BOLD,174,1);
 for(int k=0;k<4;k++){
  int j=vector<int>{0,2,1,3}[k];
  double y=293+k*85+(k==1?85*swap:k==2?-85*swap:0),x=325+(k==1?-24*beat(207.35,.78):k==2?25*beat(207.35,.78):0);
  if(j==3&&rm>=1)continue;
  push(x-(j==3?643*rm:0),y+17*(1-e(188.14+k*.19,.47)));
  alpha(e(188.14+k*.19,.47)*(j==3?1-rm:1));
  bool bad=j==3&&T>=202.44,move=j==2&&T>=205.6;
  C back=bad?0xffb79c:move?bright:panel,fore=bad||move?ink:white;
  rr(0,0,564,75,12,back);
  txt(to_string((swap>=.5&&k!=3?j:k)+1),-237,0,27,fore,MONO);
  push(-160,0,1,T*24);dot(0,0,26,0x070a18,accents[j],4);dot(0,0,11,accents[j]);dot(0,0,3,navy);line(-17,5,-17,12,white,2);end();
  left(songs[j],-103,0,35,fore,HEAVY,298);
  if(bad)cross(242,0,.83,rust);
  else if(move&&swap>=.99)tick(241,0,.86,teal);
  else for(int a=-1;a<=1;a++)line(226,a*8,251,a*8,fore,3);
  end();
 }
 if(T>205.4){push();alpha(e(205.4,.38));left(T<208.1?"Which song goes last?":"Three songs in the right order.",50,549,34,bright,HEAVY,560);end();}
 static CGImageRef memo=originalMemo();
 double z=1+.035*e(193.45,3);
 push(955,421,z,-1.4+1.4*e(193.45,3));rr(3,6,573,322,11,ink);rr(0,0,575,323,9,cream);
 push();CGContextScaleCTM(g,1,-1);CGContextSetInterpolationQuality(g,kCGInterpolationHigh);
 CGContextDrawImage(g,CGRectMake(-282,-156,564,312),memo);end();
 push(-282,-156,564./687.);
 if(T>=202.45){markNote(452,213,115,41,202.45,-6,0xffb2a1);ring(456,212,141,42,202.71,rust,.58);}
 if(T>=205.47){ring(582,306,94,50,205.58,teal,.62);}
 end();end();
 rr(640,651,1199,85,16,T>=208.9?bright:butter);
 string text=T<193.48?"The playlist looks finished. Would you play it?":T<196.9?"AI has to interpret handwriting, arrows and edits.":T<201?"A password rule checks for an exact match.":T<202.47?"Does every song belong?":T<205.48?"Remove the song the writer crossed out.":T<208.9?"The arrow says to play “As It Was” last.":"A polished answer can still contain mistakes.";
 txt(text,640,650,38,navy,HEAVY,1141);
}
void notebookBridge(){
 bg(0xece7fd);
 rect(0,80,1280,87,0x32285b);
 bound(70,125,.20,mint,"",0);left("Study notebook",117,124,34,white,HEAVY);
 line(440,103,440,144,0x938ab4,2);left("World history",478,124,29,lav,BOLD);
 txt("1450s   /   PRINTING",1224,125,23,cream,MONO,403,1);
 rr(638,415,1146,427,26,white,0xd6cdef,3);
 for(int j=0;j<4;j++){double t=.03+.14*j;push(500+j*93,311,ramp(t,.38));dot(0,0,34,accents[j],ink,3);txt(to_string(j+1),0,0,30,ink,HEAVY);end();}
 txt("Four moves for studying",640,429,63,ink,HEAVY,1050);
 accent(304,523,675,.78,mint,83);
 txt("with Gemini Notebook",640,522,56,ink,HEAVY,1026);
}
void detail(int i){if(i==3)playlistReview();else notebookBridge();}
