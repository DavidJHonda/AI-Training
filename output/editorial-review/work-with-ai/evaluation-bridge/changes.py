from pathlib import Path
p=Path('retime.py')
s=p.read_text().replace('202.28,202.536','202.27,202.537').replace('53.826,53.894),210','53.827,53.863),120').replace('54.883,57.395),225','54.850,57.248),110').replace('37.44','37.28').replace("side.write_text('\\n\\n'.join(cues)+'\\n')","side.write_text(('\\n\\n'.join(cues)+'\\n').replace('process to answer those\\nquestions.', 'process\\nto answer those questions.'))")
p.write_text(s)
p=Path('stage.h')
s=p.read_text().replace('void overview(){','void overview(double actual){').replace('head("Evaluate the answer",151,64);','''head("Three steps to check an answer",151,60);
 // Let the three markers appear together before the narrator starts the first step.
 double t=T; T=actual;
 double fold=e(36.70,.85);
 for(int j=0;j<3;j++){
  double at=34.81+.26*j;
  if(actual<at || t>=vector<double>{34.52,41.36,48.98}[j]+.41)continue;
  double x=253+386*j, y=mix(388,269,fold);
  if(j>0&&actual>35.57){
   double u=e(35.57+.25*(j-1),.38)*(1-e(36.65,.45));
   if(u>.001)arrow(x-292,y,192*u,0,cream,6);
  }
  enter(x,y,at,0,mix(1.64,1.,fold));
  dot(0,0,44,accents[j],ink,6);
  txt(to_string(j+1),0,0,48,ink,HEAVY);end();
 }
 T=t;''').replace('enter(x,397,at[j],j*4-4);','enter(x,397,at[j]);')
s=s.replace(' double now=T;',''' double actual=T;
 if(actual>=125.83)T+=185./30.-3.3-31533./48000.;
 else if(actual>=59.64)T=max(56.34,T-3.3-31533./48000.);
 else if(actual>=34.49)T=max(34.49,T-3.30);
 double now=T;''').replace('else if(T<54.16)overview();','else if(T<54.16)overview(actual);').replace('  if(abs(now-at)<.26){','''  double relative=at==34.49?actual-at:now-at;
  if(abs(relative)<.26){''').replace('q((now-at+.26)/.52)','q((relative+.26)/.52)')
# Carry the scale through to the wipe so that it doesn't jump between poses.
p.write_text(s)
p=Path('lesson.h');p.write_text(p.read_text().replace('+.16*e(147.2,1.5)-.14*e(149.7,1.8)',''))
p=Path('render.sh')
import re
def change(m):
 i=int(m[1]);return 'boundary '+str(i+(0 if i<=1035 else 99 if i<=1686 else 119 if i<=3356 else -66))+':'
p.write_text(re.sub('boundary ([0-9]+):',change,p.read_text()).replace('boundary 1785:word','boundary 1812:read'))
