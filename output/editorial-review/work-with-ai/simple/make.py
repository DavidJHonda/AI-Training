from pathlib import Path
import sys,shutil,subprocess as sp,json,os
D=Path(__file__).resolve().parent
W=D.parent;S=W/'source'
sys.path.insert(0,str(S))
from build import films,source,dest,cuts,pauses,clock,stamp,V,spans,ranges,edit,F,av,np,R
B=R/'output/build-your-skills-animated'
def run(*args,**kw):return sp.run(list(map(str,args)),cwd=D,check=True,**kw)
def header(i):return (B if i==8 else V)/source(i).stem
def compile_(i):
 v=B if i==8 else V
 p=D/str(i);p.mkdir(exist_ok=True)
 main=(v/'film.cpp').read_text()
 studio=(v/'studio.h').read_text().replace('checks(649,36,ink,c==dark?grape:0x433a65);','')
 # Recenter the illustrated beats on the entire surface below the brand.
 stage=(v/'stage.h').read_text().replace('push();draw(k,t);','push(0,25);draw(k,t);')
 lesson=(header(i)/'lesson.h').read_text()
 if i==15:lesson=lesson.replace('531,1280,118','531,1280,195')
 if i==8:
  lesson=(D/'sandwich.h').read_text()+lesson[lesson.index('void camera'):]
  lesson=lesson.replace('band("A sandwich",39.42);','').replace('head("One subject");','head("Same subject");')
  lesson=lesson.replace('tag("=",640,355,43);','')
  lesson=lesson.replace('Where could AI help most in my work?', 'Where could AI help the most in my work?').replace('How do I get great answers?', 'How do I get great answers from AI?').replace('How can I make those answers even better?', 'What can I do to make those answers even better?')
  lesson=lesson.replace('It multiplies your thinking.', 'It doesn’t replace your thinking. It multiplies it.')
 render=(v/'render.h').read_text().replace('((r>>24)+(r>>16&255)-255)','(int((r>>24)+(r>>16&255))-255)').replace('"bar.png"','"'+str(i)+'.png"')
 for name,content in [('film.cpp',main),('lesson.h',lesson),('studio.h',studio),('stage.h',stage),('render.h',render)]:
  (p/name).write_text(content)
 cc(p/'film.cpp',v,p/'draw')
def cc(file,v,out):
 run('clang++','-O3','-std=c++17','-ffast-math','-I',v,'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation',file,'-o',out)
def custom():
 shutil.copyfile(S/'reel.cpp',D/'reel.cpp')
 cc(D/'reel.cpp',V,D/'reel')
if __name__=='__main__':
 for what in sys.argv[1:]:
  if what=='custom':custom()
  else:compile_(int(what))
