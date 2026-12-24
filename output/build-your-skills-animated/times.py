from project import *
for i,(a,b) in enumerate([(50.96,64.6),(0,8.42),(84.74,97.71),(155.16,166.69),(13.68,21.04),(20.55,32.39),(143.39,153.44),(0,10.5),(140.45,152.36)]):
 print(i,[(t,v,w)for t,v,w in json.load(open(slugs[i]+'/words.json')) if min(abs(t-a),abs(t-b))<1.18])
