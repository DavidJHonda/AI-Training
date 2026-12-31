 // The three ideas have already been illustrated. Keep their order and let
 // the narrator's final qualification arrive after the reader has scanned them.
 bg(0x36296f,2);
 const Lines concepts={"RSI","AGI","ASI"};
 const Lines reminders={"AI repeatedly improves itself.","AI matches human ability.","AI surpasses the best humans."};
 for(int j=0;j<3;j++){
  const double y=195+j*132;
  pointNumber(j+1,172,y,37);
  lt(concepts[j],243,y,54,cream,HEAVY);
  lt(reminders[j],408,y,48,white,BOLD,793);
 }
 if(s>=197.96){
  push();alpha(move(197.96,.32));
  title("None is guaranteed.",640,611,56,butter,SERIF);end();
 }
 return;
}
