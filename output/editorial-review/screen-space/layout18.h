bool edited(int k,double t){
 if(k==12){
  // Carry the evidence into the count rather than relying on the footer.
  toss(91,true);
  if(T>=104){rr(640,167,1175,101,14,teal);
   word(T<108?"Heads first leaves two outcomes.":"Only one of the two is double heads.",640,166,56,cream,HEAVY,1120);}
  return true;
 }
 if(k==15){
  desk(teal,1);namePrompt(355-111*e(127.79,.49),63);
  if(T>128.28){enter(640,410,128.28);balloon(0,0,948,"You could name him ___",mint,62);end();}
  if(T>131.9){marker(549,449,661,131.9,teal);}
  return true;
 }
 if(k!=16&&k!=17)return false;
 desk(indigo);
 bool next=T>=144.7;
 double f=e(142.85,1.33);
 const string phrase="You could name him";
 word(phrase,620-38*e(144.48,.22),145,56,cream,HEAVY,710);
 double x=1075-82*e(144.48,.22);
 if(T<144.48)line(965,178,1185,178,cream,6);
 if(next) {word("Spot",993,145,56,butter);line(1104,178,1234,178,white,6);}
 Words l=next?Words{"Period","Exclamation","or","All other tokens"}:Words{"Spot","Max","Buddy","All other tokens"};
 double start=next?144.7:134.99;
 push();if(!next)alpha(1-e(142.86,.22));
 word("Example odds",142,145,30,mint,HEAVY,294);
 for(int j=0;j<4;j++){
  double u=next?start+.31*j:vector<double>{135,138,140,141}[j];
  double y=312+62.5*j;
  double total=next?vector<double>{62,14,6,18}[j]:vector<double>{22,17,14,47}[j];
  if(T<u)continue;
  double w=total*8.4*ramp(u,.64);
  word(l[j],207,y,48,accents[j],HEAVY,370);
  rr(680,y,532,45,13,ink);
  if(w>1)rr(418+w*.5,y,w,39,9,accents[j]);
  word(to_string(int(total))+"%",1106,y,48,white);
 }
 end();
 if(T>=142.85&&!next){
  push(mix(207,x,q(f/.72)),mix(312,145,q((f-.62)/.38)),.75+.25*f,-4*sin(pi*f));
  tile(0,0,"Spot",197,butter,80,52);end();
 }
 if(T>=146.75)marker(993,184,138,146.75);

 return true;
}
