from pathlib import Path
def edit(p,r):
 p=Path(p)
 s=p.read_text()
 for a,b in r:
  assert a in s,a
  s=s.replace(a,b)
 p.write_text(s)
edit('review.template',[('Avoid Traps','Build Your Skills'),('<h1>Build Your Skills</h1>','<div><h1>Build Your Skills</h1><p style="margin:.6em 0 0;color:#536077">Includes the Work With AI opener</p></div>'),("(i?'0'+i:'OPENER')","(i<2?'Opener':'0'+(i-1))")])
edit('verify-player.cjs',[('count(),8','count(),9'),('i<8','i<9'),('8 videos','9 videos')])
edit('review.py',[('Avoid-Traps','Build-Your-Skills'),('Avoid Traps','Build Your Skills'),('49.31,48.38,18.02,42.7,44.34,65.86,32.75,20.77','63.46,24.84,94.25,170.77,129.8,31.32,14.86,21.9,91.34')])
edit('sampler.py',[('Avoid-Traps','Build-Your-Skills'),('concat=n=8','concat=n=9'),('0,7,4,9,10,3,0,3','0,0,0,11,6,0,0,0,10'),('[(37.2,51.89),(44.24,54.25),(90.71,104.75),(31.49,42.99),(45.11,56.32),(172.58,181.74),(23.01,33.41),(37.58,47.09)]','[(50.96,64.5),(0,8.42),(84.74,97.66),(155.16,166.69),(13.68,20.92),(20.55,32.39),(143.39,153.44),(0,10.5),(140.45,152.36)]'),('cue=textwrap.fill(s,42)','''if i==0 and u<51:
    s="The other person takes a few extra seconds."
   cue=textwrap.fill(s,42)''')])
