void scene(){
 double now=T;
 // Reuse motion on the original clock, with no jumps within a wipe.
 if(now<359./30)T=now;
 else if(now<560./30)T=now+74./30;
 else if(now<1301./30)T=now+97./30;
 else if(now<2426./30)T=now+202./30;
 else if(now<3257./30)T=now+394./30;
 else if(now<3735./30)T=now+474./30;
 else T=now+722./30;
 int k=0;
 for(int i=1;i<starts.size();i++)if(T+1e-7>=starts[i])k=i;
 double t=starts[k];push();draw(k,t);end();
 for(double z:{359./30,1301./30,57.6-202./30,75.3-202./30,2426./30,109.9-394./30,130.25-474./30,4208./30})if(abs(now-z)<.26){
  push(-1160+3590*q((now-z+.26)/.52),360,1,12);rect(-918,-760,1818,1520,mint);rect(-804,-760,1623,1520,butter);rect(-770,-760,99,1520,coral);end();
 }
}
