from common import *
cuts={int(k):v for k,v in json.loads((S/'cuts.json').read_text()).items()}
cuts[19]=[[182.02,187.23,'It relies entirely on the final internal weights produced by that long three-phase process.']]
cuts[25]=[[72.08,84.38,'For naming your new dog, the question mark’s updated vector reflects the context of your whole question. For choosing your dinner, the exact same question mark now has a completely different updated vector, reflecting this different question.']]
pauses={21:[(92.02,2.5)],24:[(112.51,2.7)],26:[(73.04,2.5)]}
# Native edit clock. Every segment uses clean boundaries from its own storyboard.
scenes={
17:[(0,21.48),(33.95,54.65)],
18:[(120.88,152.75)],
19:[(70.2,100.9),(179.1,193.8)],
20:[(135.38,192.1)],
21:[(79.57,110.7),(113.68,168.31)],
22:[(136.5,205.7)],
23:[(76.69,129.22)],
24:[(73,135.4),(162,191.92)],
25:[(8.24,91.4),(110.99,209)],
26:[(34.4,94.45)]}
details={}
overrides={}
custom={}
def nframe(t):return round(t*30)
def changes(i):
 out=[]
 for a,b,p in cuts.get(i,[]):
  k=round(a*48000);d=nframe(b-a)
  out.append((k,k+d*1600,0))
 for a,d in pauses.get(i,[]):out.append((round(a*48000),round(a*48000),nframe(d)*1600))
 return sorted(out)
def mapped(i,t):
 n=t*48000
 return (n+sum(-(min(n,b)-a)+d for a,b,d in changes(i) if n>=a))/48000
def outputclock(i,n):
 return n+sum(-min(max(n-round(a/1600),0),round((b-a)/1600))+round(d/1600) for a,b,d in changes(i) if n>=round(a/1600))
def spans(i):
 return [(nframe(a),nframe(b)) for a,b in scenes[i]]
def transitions(i):
 return [(round(a/1600),round((b-a)/1600),round(d/1600)) for a,b,d in changes(i)]

cuts[22][0][:2]=111.4,115.06
overrides[(20,'That is three tokens. SP marks a leading\nspace.')]='That is three tokens.\nSP marks a leading space.'
overrides[(19,'When training ends, the model is ready to\nuse.')]='When training ends,\nthe model is ready to use.'
def omit(i,a,b,first,last):
 s=' '.join(w.replace('\n',' ')for _,_,w in rows(films[i]['vtt']))
 pos=s.index(first);p=s[pos:s.index(last,pos)+len(last)]
 cuts.setdefault(i,[]).append([a,b,p]);cuts[i].sort()
omit(28,115.04,128.28,'AI companies are working','as they were in 2024.')
omit(30,83.88,92.99,'Because of that omission,','the tournament exception.')
omit(31,45.0,48.07,'The chatbot only knows','the prompt box.')
cuts[32][2][0]=160.42;cuts[32][2][2]="If you don't, it will simply default to agreeing with you. "+cuts[32][2][2]
cuts[32][4][0]=229.05
cuts[33][0][1]=10.91
cuts[33][1][1]=75.87;cuts[33][1][2]+=' There are three specific jobs, venting, preparation, and danger.'
omit(33,143.17,160.77,'The AI responded exactly','what she was sharing.')
omit(33,169.32,176.91,'The machine kept life-saving','provided real help.')
pauses.update({27:[(43.31,2.4)],28:[(25.13,2.4)],29:[(96.24,3.1)],30:[(40.7,2.7),(83.84,2.6)],31:[(56.35,2.3)],32:[(40.82,2.3),(73.44,3.1)],33:[(65.98,2.6),(143.08,1.25),(169.17,1.4)],34:[(135.08,2.3)]})
scenes.update({27:[(31.45,88.88)],28:[(0,49.42),(136.81,171.09)],29:[(90.75,122.23)],30:[(31.1,57.4),(76.45,108.66),(135.76,149.77)],31:[(20.42,76.0)],32:[(23.22,80.3),(155.61,168.79)],33:[(10.8,25.71),(33.24,46.04),(65.6,76.41),(134.85,177.02)],34:[(14.95,47.46),(106.88,150.68),(167.36,191.91)]})
pauses[33].insert(0,(7.95,.3))
cuts[36][1][1]=114.94
cuts[40][0][:2]=191.28,194.18
omit(37,32.97,40.54,'The 2026 standard','sound and dialogue.')
omit(38,222.76,243.73,'The AI agents simply','the scoring software.')
omit(41,66.5,77.54,'Programmers used','phases autonomously.')
omit(43,0,11.13,'Think back to 25','your work was gone.')
pauses.update({36:[(97.18,2.6)],37:[(32.93,3.6),(163.44,1.6)],39:[(139.56,2.6)],42:[(226.53,4.1)]})
scenes.update({35:[(44.9,109.54)],36:[(22.9,103.35)],37:[(9.52,40.82),(155.88,214)],38:[(179.13,243.94)],39:[(28.7,80.25),(128.84,178.14)],40:[(0,84.35),(190.62,230.24)],41:[(6.46,59.34),(182.84,196.81)],42:[(178.85,234.42)],43:[(0,68.48),(95.87,130.68),(141.14,243.54)]})
omit(41,175.51,184.84,"If the check fails,","approach to try again.")
scenes[41][1]=(167.88,196.81)

omit(44,35.82,48.42,'That physical dynamic','an active curiosity.')
omit(45,97.86,106.45,'Every flaw in the study','misleading headline.')
omit(49,125.37,130.34,'This guide outlines','better solutions.')
for edit in cuts[49]:
 if edit[2].startswith('on the bottom'):edit[0]=154.202
pauses.update({45:[(94.74,1.35)],46:[(159.24,4),(175.38,2.3)],47:[(96.08,4)],48:[(23.94,4),(126.82,3),(128.8,2.4)],49:[(139.43,3.7),(175.95,7.45),(180.27,3)],50:[(19.25,3.8)],51:[(177.28,5.5)]})
scenes.update({44:[(0,61.1)],45:[(11.6,35.11),(64.97,106.7)],46:[(155.28,175.55),(219.23,226.9)],47:[(64.8,141.65)],48:[(0,48.4),(111.33,129.09)],49:[(104.12,180.42)],50:[(0,23.52),(136.64,150.53)],51:[(140.54,178.1333)]})

pauses[49].insert(2,(154.201,.18))
def rowscut(i,a,b,k,l):
 rr=list(rows(films[i]['vtt']))
 cuts.setdefault(i,[]).append([a,b,' '.join(w.replace('\n',' ')for x,y,w in rr[k-1:l])]);cuts[i].sort()
for a,b,k,l in [(16.98,27.42,5,7),(38.0,52.89,11,14),(61.52,66.82,17,17),(78.18,89.95,21,22)]:rowscut(52,a,b,k,l)
omit(52,122.63,137.19,'Advancing the capabilities','This graphic shows how')
omit(52,197.928,199.415,'this corporate','timeline shows')
omit(52,212.55,235.3,'We map the progress','used by Claude.')
omit(52,246.53,247.034,'They simply','They')
omit(52,248.48,257.95,'Forget about adding','layer of marinara.')
for a,b,k,l in [(8.37,15.76,3,4),(83.63,87.32,21,21),(99.23,110.02,25,27),(120.87,125.43,31,31),(179.51,182.68,47,47),(188.14,205.04,49,52)]:rowscut(53,a,b,k,l)
omit(53,46.03,56.87,'The colonial authorities had','for disease.')
omit(53,72.52,75.85,'As this diagram','transaction was simple,')
omit(53,141.46,166.72,'The hunters were acting','local trade economy.')
omit(53,223.89,235.08,'This graphic shows the catastrophic','larger than before.')
scenes.update({52:[(0,7826/30)],53:[(0,268)]})
pauses[52]=[(259.43,5.6)]
pauses[53]=[(223.8,5.2),(264.3,5.5)]

pauses[52].insert(0,(212.32,1.1))
