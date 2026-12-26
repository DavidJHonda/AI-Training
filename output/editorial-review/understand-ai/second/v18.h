bool edited(int k,double t){
 if(k==12){
  // Carry the evidence into the count rather than relying on the footer.
  toss(91,true);
  if(T>=104){rr(640,167,1175,101,14,teal);
   word(T<108?"Heads first leaves two outcomes.":"Only one of the two is double heads.",640,166,56,cream,HEAVY,1120);}
  return true;
 }
 if(k==15){
  desk(teal,1);namePrompt(194,56);
  if(T>128.28){enter(601,336,128.28);balloon(0,0,855,"You could name him ___",mint,54);end();}
  if(T>131.9){marker(522,367,586,131.9,teal);}
  return true;
 }
 if(k!=16&&k!=17)return false;
 desk(indigo);
 bool next=T>=144.7;
 double f=e(142.85,1.33);
 const string phrase="You could name him";
 word(phrase,506-60*e(144.48,.22),165,57,cream,HEAVY,710);
 double x=961-82*e(144.48,.22);
 if(T<144.48)line(851,211,1071,211,cream,6);
 if(next) {word("Spot",879,165,57,butter);line(990,198,1120,198,white,6);}
 Words l=next?Words{"Period","Exclamation","or","All other tokens"}:Words{"Spot","Max","Buddy","All other tokens"};
 double start=next?144.7:134.99;
 push();if(!next)alpha(1-e(142.86,.22));
 word("Example odds",661,233,31,mint,HEAVY,294);
 for(int j=0;j<4;j++){
  double u=next?start+.31*j:vector<double>{135,138,140,141}[j];
  double y=290+65*j;
  double total=next?vector<double>{62,14,6,18}[j]:vector<double>{22,17,14,47}[j];
  if(T<u)continue;
  double w=total*7.6*ramp(u,.64);
  word(l[j],202,y,42,accents[j],HEAVY,346);
  rr(660,y,483,38,13,ink);
  if(w>1)rr(421+w*.5,y,w,35,9,accents[j]);
  word(to_string(int(total))+"%",1080,y,42,white);
 }
 end();
 if(T>=142.85&&!next){
  push(mix(202,x,q(f/.72)),mix(290,166,q((f-.62)/.38)),.75+.25*f,-4*sin(pi*f));
  tile(0,0,"Spot",197,butter,80,52);end();
 }
 if(T>=146.75)marker(877,211,138,146.75);

 return true;
}
