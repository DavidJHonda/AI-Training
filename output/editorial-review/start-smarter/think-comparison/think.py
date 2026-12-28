"""Rebuild the two examples against the approved Start Smarter slim footer timeline."""
from pathlib import Path
import sys
N=Path(__file__).resolve().parent
sys.path.insert(0,str(N.parent/'footer'))
import produce as p
from produce import *
live=review(5)
assert sha(live)=='4035717932da3e775113cb417e7b8eabf72cb863ace912b8d847466b5978430c'
work=R/'tmp/think-comparison'
work.mkdir(parents=True,exist_ok=True)
p.K=work
p.X=N
p.bar=lambda i:X/'does-ai-think-footer.png'
p.dst=lambda i:live
make=p.prepare
def prepare_think(i):
 assert i==5
 make(i)
 w=work/'5'
 editorial=(w/'editorial.h').read_text()
 a=editorial.index(' bg(0xf4ead9);',editorial.index('void room()'))
 b=editorial.index('\n}\nvoid later',a)
 (w/'editorial.h').write_text(editorial[:a]+(N/'pizza.h').read_text()+editorial[b:])
 s=(editions[5]/'lesson.h').read_text()
 a=s.index(' bg(k==25?'); b=s.index(' double revealAt[]',a)
 s=s[:a]+(N/'overview.h').read_text()+s[b:]
 # Map the original animation clock to the voice. The table holds for the full introduction.
 s=s.replace('136.52,150.45,159.91,169.45','135.95,150.67,160.29,169.66').replace('81.06,98.48,131.28,169.45','81.06,98.48,131.28,169.66')
 s=s.replace('133.48,145.32,155.63,165.53','133.48,145.57,156.17,165.97')
 s=s.replace('t+1.55','t+(k==25?2.81:k==26?.76:1.53)')
 s=s.replace('label(x,405','label(x,426').replace('x,269,39','x,290,39').replace('240,313','240,334').replace('h,439-','h,460-').replace('enter(x,437','enter(x,458')
 s=s.replace('j&&T>158.26','j&&T>158.98')
 (w/'lesson.h').write_text(s)
 for mode in ['film','revision']:
  sp.run(['clang++','-std=c++17','-O3','-ffast-math','-I',str(editions[i]),'-I',str(V),'-I',str(A),'-framework','CoreText','-framework','CoreGraphics','-framework','CoreFoundation',str(w/(mode+'.cpp')),'-o',str(w/mode)],check=True)
p.prepare=prepare_think
def preview_frames():
 prepare_think(5)
 times=[87,93,96,98.4,101,106,110,113,127,139,148,150]
 im=Image.new('RGB',(1200,6*338))
 for j,data in enumerate(blocks(5,[round(t*30) for t in times],1280)):
  shot=Image.frombytes('RGB',(1280,720),data,'raw','BGRX').resize((600,338))
  im.paste(shot,(j%2*600,j//2*338))
 im.save(work/'preview.jpg',quality=94)
if __name__=='__main__':
 if 'preview' in sys.argv:preview_frames()
 else:p.render(5)
