from pathlib import Path
def change(name,*pairs):
 p=Path(name+'.h');s=(Path('../simple')/p).read_text()
 for a,b in pairs:
  assert a in s,a
  s=s.replace(a,b)
 p.write_text(s)
change('artwork',('void revision(int i){','#include "fresh.h"\nvoid revision(int i){\n if(T>=500){T-=500;fresh(i);return;}'),('bool same=T>=173.63;txt(k&&!same?"$52":"$42"','bool same=true;txt("$42"'),('same?"Same answer":k?"Check Saturday":"Which day?"','"Same answer"'),('((T>=170.2&&T<173.6)||T>=176)','T>=174.45'),('T<173.6?170.2:176','174.45'),('if(T>170.85&&T<173.6)tick(725,320,.8);',''),('if(T>170.85&&T<173.63)txt("Saturday costs $52. App A gave Friday’s fare.",640,582,37,jade,HEAVY);',''),('176.27','175.18'),('show(165.6)','show(173.47)'))
change('strengths',('23.56:19.58','24.58:19.9'),('lt(Lines{"1450s"','if(k)lt(Lines{"1450s"'),('line(382,304,512,304,jade,4);line(680,409,762,409,jade,4);','double p=e(64.3,1.16);line(382,304,512,304,jade,4);double x=447+278*p,y=282+106*p-53*sin(pi*p);rr(x,y,126,46,7,mark);txt("1450s",x,y,31,navy,HEAVY);'),('125.3','126.2'))
change('context',('89.5,91.6,96,98,99.5','90.1,91.6,98.1,99.7,100.6'),('if(j<2)line(556,y,700,y,col,5);else for(int n=0;n<6;n++)line(555+n*24,y,567+n*24,y,col,5);','if(active){line(556,y,700,y,col,5);'),('stroke(col,5);end();','stroke(col,5);}end();'),('Nate’s chat','One long chat'),('I love pickup","I graduate','I prefer","I graduate'),('limited.","I like trucks.','limited.","pickups.'),('"Remember,"','"I prefer"'),('{"trucks."','{"pickups."'),('Remember, I like trucks.','I prefer pickups.'),('209.3','211.4'),('211.09','212.5'))
change('evaluate',('30.33','30.51'))
change('project',('if(better){show(83);pill("Opening paragraph",272,405,387,pale,penblue);pill("Essay question",679,405,356,pale,penblue);end();}', '''if(better){show(81.17);small("OPENING PARAGRAPH",80,382);small("ESSAY QUESTION",799,382);
 lines({"“Working with Dad taught me a valuable","lesson I’ll never forget.”"},79,426,678,30,navy,BOOK);
 lines({"When did you learn","patience?"},798,426,410,30,navy,BOOK);end();}'''),('better?467:355','better?503:355'),('160.68,58','160.58,58'),('128.6','128.8'))
change('more',('I’ll bike to nearby homes, use the customer’s","mower and work weekday afternoons.","I’ll charge by lawn size.","Find a weakness and ask me about it.','I’ll serve homes within biking distance, use the","customer’s mower, work weekday afternoons,","and charge by lawn size. Help me find","weaknesses in the plan and improve it.'),('201.16,35,799,32','201.16,35,815,31'),('line(66,444,66+579*e(211.47),444,penblue,5);',''),('say(false,499,T<218.51?Lines{"How will you quote lawn sizes?"}:Lines{"How will you quote lawn sizes?","What happens when it rains?"},214.42,35,799,32);','say(false,474,{"Let’s pressure test it.","How will you quote lawn sizes?"},214.714,35,815,31);'))
