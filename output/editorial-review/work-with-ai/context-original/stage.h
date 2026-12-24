void scene(){
 double now=T;
 push();
 if(now>=12.85&&now<53)garage();
 else if(now>=70.45&&now<80.55)definition();
 else if(now>=80.55&&now<100.133)sourceTray();
 else if(now>=107.54&&now<115.83)prefs();
 else if(now>=150.38&&now<166.17)laptop();
 else if(now>=166.17&&now<175.58)newThread();
 else if(now>=179.63&&now<199.48)chatWindow();
 else{
  if(now>=100.133)T+=482./30;
  int k=0;
  for(int i=1;i<starts.size();i++)if(T>=starts[i])k=i;
  if(now>=100.133&&now<107.54)k=20;
  if(now>=115.83&&now<124.69)k=22;
  if(now>=175.58&&now<179.63)k=30;
  if(now>=199.48&&now<204.19)k=34;
  draw(k,starts[k]);
 }
 end();T=now;
 for(double at:{12.85,53.,66.36,80.55,100.133,115.83,131.0333,150.38,166.17,179.63,204.19}){
  if(abs(now-at)<.26){
   push(-1160+3590*q((now-at+.26)/.52),360,1,12);
   rect(-918,-760,1818,1520,mint);rect(-804,-760,1623,1520,butter);rect(-770,-760,99,1520,coral);end();
  }
 }
}
