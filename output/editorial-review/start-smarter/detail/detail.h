void playlistReview(){
 const C panel=0x292a4a,bright=0x95efd2;
 bg(0x15162d);
 txt(T<209.2?"AI playlist":"Corrected playlist",328,157,48,bright,HEAVY,566);
 txt("Original note",951,157,48,cream,HEAVY,566);

 // Keep the positions fixed while the songs change, just as in a queue.
 const double remove=e(204.55,.72),lift=e(206.78,.47),rise=e(207.25,.76),land=e(208.01,.54);
 const int draft[]={0,2,1,3};
 for(int k=0;k<4;k++){
  double arrive=e(188.2+k*.88,.54);
  if(arrive==0||(k==3&&remove>=1))continue;
  double y=278+k*100+50*remove;
  push(328-(k==3?630*remove:0),y+18*(1-arrive));
  alpha(arrive*(k==3?1-remove:1));
  rr(0,0,566,86,13,panel);
  txt(to_string(k+1),-235,0,34,lav,MONO);
  end();
 }
 for(int k=0;k<4;k++){
  int j=draft[k];
  double arrive=e(188.2+k*.88,.54);
  if(arrive==0||(k==3&&remove>=1))continue;
  bool bad=j==3&&T>=202.75,move=j==2&&T>=205.65&&T<209.2;
  // Lift “As It Was” out, close the gap, then put it in the last slot.
  double y=278+k*100+50*remove+(j==1?-100*rise:j==2&&lift>=1?100:0);
  double offset=j==3?630*remove:j==2?94*(lift-land):0;
  push(328-offset,y+18*(1-arrive));
  alpha(arrive*(j==3?1-remove:j==2?1-lift+land:1));
  if(bad||move)rr(37,0,492,86,13,bad?0xffb79c:bright);
  left(songs[j],-179,0,42,bad||move?ink:white,HEAVY,434);
  if(bad)line(-184,3,-184+268*e(203.32,.53),-3,rust,6);
  end();
 }

 // Trace just the mark the narrator is explaining on the original paper.
 static CGImageRef memo=originalMemo();
 push(951,428,1.04);
 rr(0,0,575,323,9,cream);
 push();CGContextScaleCTM(g,1,-1);CGContextSetInterpolationQuality(g,kCGInterpolationHigh);
 CGContextDrawImage(g,CGRectMake(-282,-156,564,312),memo);end();
 push(-282,-156,564./687.);
 if(T>=202.45&&T<205.42){
  markNote(452,213,115,41,202.45,-6,0xffb2a1);
  ring(456,212,141,42,202.71,rust,.58);
 }
 if(T>=205.47&&T<209.2)ring(582,306,94,50,205.5,teal,.62);
 end();end();
}
void notebookBridge(){
 bg(0xece7fd);
 rr(640,388,1146,460,26,white,0xd6cdef,3);
 for(int j=0;j<4;j++){double t=.03+.14*j;push(490+j*100,264,ramp(t,.38));pointNumber(j+1,0,0,38);end();}
 txt("Four moves for studying",640,388,65,ink,HEAVY,1050);
 accent(299,499,682,.78,mint,86);
 txt("with Gemini Notebook",640,499,56,ink,HEAVY,1026);
}
void detail(int i){if(i==3)playlistReview();else notebookBridge();}
