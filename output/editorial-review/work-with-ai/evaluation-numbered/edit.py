from pathlib import Path
import re
def fix(name,*edits):
 p=Path(name);s=p.read_text()
 for a,b in edits:
  assert a in s,a
  s=s.replace(a,b)
 p.write_text(s)
fix('retime.py',(' ins=blend(ins,room(round(1.7*r)-len(ins)+3*f),f)', ''' # "Follow a" comes from one intact phrase in the earlier take.
 donor=R/'Prompts/evaluation-matters-2-legacy-1.mp4'
 raw=sp.check_output([F,'-v','error','-ss','226','-i',str(donor),'-t','1.5','-vn','-f','f32le','-ar','48000','-ac','1','-'])
 follow=np.frombuffer(raw,np.float32)[round(.425*r):round(.873*r)]
 phrase=blend(np.repeat(follow[:,None],2,axis=1)*.93,cut(54.839,56.012),288)
 ins=blend(blend(ins,room(round(.235*r)+2*f),f),phrase,f)
 ins=blend(ins,room(round(3.60*r)-len(ins)+3*f),f)'''),("cue(34.66,35.92,'To answer those questions,')","cue(34.66,37.80,'To answer those questions, follow a three-step process.')"),('  if x==34.582:body=body.replace("Step 1","step 1")\n',''),('dt=(1.7','dt=(3.6'),("join(cues)+'\\n'","join(cues).replace('questions, follow a\\nthree-step process.', 'questions,\\nfollow a three-step process.')+'\\n'"))
fix('film.py',('6054','6111'),("Hear the original phrase leading into step 1',1.26","Hear the three-step introduction',3.14"),('57.89','59.79'),('124.23','126.13'))
fix('validate.py',('6153','6210'),('58.882','60.782'),('To answer those questions, step 1 is doing','To answer those questions, follow a three-step process. Step 1 is doing'))
fix('stage.h',('actual>=123.65','actual>=125.55'),('actual>=58.04','actual>=59.94'),('T-1.70','T-3.60'),('-1.7-31533','-3.6-31533'),('35.66,.47','37.54,.57'),('34.62+.17*j','34.81+.36*j'),('actual>35.02','actual>36.15'),('35.02+.17*(j-1),.23','36.15+.33*(j-1),.34'),('35.65,.27','37.46,.35'),('stageHeading(1,"Quick review",54.22,56.02)','stageHeading(1,"Quick review")'),('stageHeading(3,"Make your move",172.02,176.19)','stageHeading(3,"Make your move")'))
p=Path('lesson.h')
s=p.read_text()
s=s[:s.index('void stageBadge')]+'''// Number and title share one lifetime, including the examples under that title.
void stageBadge(int n,double x,double y){
 dot(x,y,44,accents[n-1],ink,6);txt(to_string(n),x,y,48,ink,HEAVY);
}
void stageHeading(int n,string name){
 const double x=695;
 stageBadge(n,x-tw(name,63,HEAVY)/2-67,155);
 title(name,x,155,63,cream,HEAVY);
}
'''+s[s.index('void draw(int k'):]
p.write_text(s.replace('stageBadge(2,327,214,pop(t+.08,.36))','stageBadge(2,327,214)'))
p=Path('render.sh');p.write_text(re.sub('boundary ([0-9]+):',lambda m:'boundary '+str(int(m[1])+57*(int(m[1])>1035))+':',p.read_text()))
