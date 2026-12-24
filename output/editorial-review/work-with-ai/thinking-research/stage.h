void scene(){
 if(T<24.96)opening();
 else if(T<37.29||(T>=42.5&&T<48.94))think();
 else if(T<42.5)checklist();
 else if(T<54.91)skillsScene();
 else if(T<73.78)team();
 else if(T<82.46)researchIntro();
 else if(T<93.32)mapScene();
 else if(T<105.91)comparison();
 else if(T<133.19)resources();
 else last();
 for(double z:{6.13,19.6,37.29,54.91,73.78,93.32,105.91,133.19}){
  double dt=T-z;if(abs(dt)>=.26)continue;
  push(-1160+3590*q((dt+.26)/.52),360,1,12);
  rect(-918,-760,1818,1520,mint);rect(-804,-760,1623,1520,butter);rect(-770,-760,99,1520,coral);end();
 }
}
