from pathlib import Path
p=Path('motion.h');s=p.read_text()
start=s.index('  double ts[]={57.26');end=s.index(' }else{',start)
s=s[:start]+'''  // Reveal both lines of the request together, then the full constraints sentence.
  for(int j=0;j<5;j++){
   if(T<(j<2?57.60:60.40))continue;
   txt(s[j],832,232+65*j+15*(j>=2),44,ink,j<2?HEAVY:BOLD,690);
  }
'''+s[end:]
start=s.index(' double times[]={93.74');end=s.index(' }end();',start)
s=s[:start]+''' // The opening sentence spans two lines. Each comparison criterion then
 // arrives as a complete phrase and stays put through the sources request.
 const double times[]={94.0,94.0,98.13,99.76,101.90,104.17};
 for(int j=0;j<6;j++){
  if(T<times[j])continue;
  double y=-135+57*j+(j>=2?14:0)+(j==5?14:0);
  if(j==5)rect(-416,y-24,416,51,butter);
  txt(s[j],-397,y,42,ink,j==5?HEAVY:BOLD,816,0);
'''+s[end:]
p.write_text(s)
p=Path('film.py')
s=p.read_text().replace('when-you-need-more','thinking-and-research').replace("wav=root/'narration.wav'","original=W/'thinking-research'\nwav=original/'narration.wav'")
s=s.replace(' from retime import revise;revise()',""" assert live.read_bytes()==(original/movie.name).read_bytes()
 assert live.with_suffix('.en.vtt').read_bytes()==(original/side.name).read_bytes()
 shutil.copy2(original/side.name,side)
""")
s=s.replace(" print('Master ready',flush=True)", """ # Copy both original tracks directly. Only the animation changes.
 for_track=master.with_suffix('.mux.mp4')
 sp.run([F,'-v','error','-y','-i',str(master),'-i',str(original/movie.name),'-map','0:v:0','-map','1:a:0','-map','1:s:0','-c','copy','-movflags','+faststart',str(for_track)],check=True)
 for_track.replace(master)
 print('Master ready',flush=True)""")
p.write_text(s)
