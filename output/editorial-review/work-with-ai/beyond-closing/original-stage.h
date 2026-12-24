void originalScene(){
 // Map each cut directly back to the original project's animation clock.
 int f=lround(T*30);
 for(auto cut:vector<pair<int,int>>{{933,431},{1288,38},{2898,64},{3360,109},{3922,47},{5349,44}})
  if(f>=cut.first)T+=cut.second/30.;
 int k=0;
 for(int i=1;i<starts.size();i++)if(T+1e-7>=starts[i])k=i;
 if(f>=933&&k<10)k=10;
 if(f>=1288&&k<12)k=12;
 if(f>=2898&&k<21)k=21;
 if(f>=3360&&k<25)k=25;
 if(f>=3922&&k<28)k=28;
 if(f>=5349&&k<36)k=36;
 if(T>=173.45&&k<32)k=32;
 if(T>=220.06)k=39;else if(k==39)k=38;
 double t=starts[k];push();draw(k,t);end();
 // A single wipe spans each splice using the new output clock.
 for(double z:{8.70,22.70,31.10,42.9333,72.8867,85.8167,96.60,112.,130.7333,150.4833,166.0333,178.30,195.6267}){
  double dt=f/30.-z;if(abs(dt)>=.26)continue;
  push(-1160+3590*q((dt+.26)/.52),360,1,12);rect(-918,-760,1818,1520,mint);rect(-804,-760,1623,1520,butter);rect(-770,-760,99,1520,coral);end();
 }
}
