// Translate the two cuts back to the approved course animation clock.
// Center the wipe on the new app introduction so neither cut leaks a frame.
void scene(){
 double now=T;
 if(now>=166.-1.e-7)T+=223./30;
 else if(now>=68.1-1.e-7)T+=101./30;
 int k=0;
 for(int i=1;i<starts.size();i++)if(T+1e-7>=starts[i])k=i;
 if(now>=166 && k==29) k=30;
 push();draw(k,starts[k]);end();
 for(double z:wipes){
  double at=z==68.27?68.1:z-(z>173?223.:z>71?101.:0.)/30.;
  if(abs(now-at)<.26){
   push(-1160+3590*q((now-at+.26)/.52),360,1,12);
   rect(-918,-760,1818,1520,mint);rect(-804,-760,1623,1520,butter);rect(-770,-760,99,1520,coral);end();
  }
 }
}
