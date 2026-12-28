"""Numbered teaching points on the shipped Start Smarter animation clocks."""
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'footer'))
import produce as p
from PIL import Image,ImageDraw
p.K=p.R/'tmp/ss-numbers'
p.K.mkdir(exist_ok=True)
guide={
 1:('Two kinds of AI and five everyday uses now have separate numbered headings. Each phone example replaces the icon strip with the current point.',
    [(48,'Two kinds'),(51,'Recommendation AI'),(68,'Generative AI'),(86.6,'Song recap'),(90.3,'Everyday uses'),(91,'Recommendations'),(99,'Navigation'),(105,'Face recognition'),(112,'Voice assistants'),(119,'Chatbots')],
    [50,55,73,86.6,90.3,94,102,108,115,124]),
 2:('At 1:07 the posters and decision fill the scene without the studio header. Your time, Move faster and Good habits carry the same numbers from the overview through the examples. Checkmarks identify supporting actions.',
    [(42,'Practice'),(67,'Poster comparison'),(72,'Your edit'),(75,'Design decision'),(81,'Three reasons'),(83,'Your time'),(93,'Move faster'),(102,'Good habits')],[43,67,72,75,82,90,99,109]),
 3:('At 2:12 the enlarged spreadsheet appears on its own. At 2:26 it moves left to make room for the handwritten note. “Same playlist. Different formats.” appears once both are visible. The numbered examples, full cooking counter and corrections beside the original note are still in place.',
    [(20,'Two differences'),(22,'Unstructured data'),(79,'Learn patterns'),(90,'Recipe'),(104,'Same result'),(120,'Chef example'),(132,'Structured data'),(146,'Reveal the note'),(148,'Two formats'),(150.2,'Unstructured playlist'),(182,'Check the playlist'),(197,'Crossed-out song'),(200,'Play it last'),(203,'Corrected order')],
    [20.6,25,84,96,106,120,128,135,145,148,153,186,197.8,200.6,204]),
 6:('At 1:10 the market research example shows the survey and orders without the disclaimer. At 0:46 a centered numbered heading replaces the bottle launch bar. Sales projections, Customer email and Market research keep the same numbers as the launch plan and recap. Knowledge and Skills start a fresh pair.',
    [(42,'Launch plan'),(46,'Sales projections'),(57,'Profit comparison'),(59,'Customer email'),(69,'Revised subject'),(70.4,'Market research'),(82,'Compare sources'),(85,'Launch review'),(129,'Two pillars'),(132,'Knowledge'),(142,'Skills')],[44,46,57,59,69,71,76,82,91,130,135,144,154]),
 7:('The four notebook moves use centered numbered headings without a title bar. The complete quiz prompt appears together. The question, answer and citation stay in view as the class handout opens, without the extra quiz labels and buttons.',
    [(58,'Two paths'),(60,'Study tool'),(77,'Learning coach'),(130.9,'Four moves'),(134,'Organize'),(143,'Materials'),(152,'Active recall'),(158,'Quiz prompt'),(165,'Trace it back'),(169,'Open the citation'),(172,'Class handout')],[58,65,81,132,140,149,155,158,164,165,168,173])
}
def base(i):
 path=p.review(i)
 f=p.records((p.E/'index.html').read_text())['films'][i-1]
 if f.get('numberReview') and f.get('spaceInstalled'):
  # Keep the archived footer cut available as the baseline after a partial release.
  rec=next(r for r in p.json.loads((HERE/'manifest.json').read_text()) if r['id']==i)
  assert p.sha(path)==rec['prior'] and p.sha(HERE/path.name)==rec['sha256']
 else:
  assert p.sha(path)==f['installedSha256']==p.sha(p.E/f['published'])
 assert path.with_suffix('.en.vtt').read_text().strip()==f['vtt'].strip()
 return path
def preview(i):
 p.prepare(i)
 times=guide[i][2]
 sheet=Image.new('RGB',(1200,244*((len(times)+2)//3)))
 for k,data in enumerate(p.blocks(i,[round(t*30) for t in times],1280)):
  img=Image.frombytes('RGB',(1280,720),data,'raw','BGRX').resize((400,225),Image.Resampling.LANCZOS)
  x=k%3*400;y=k//3*244
  sheet.paste(img,(x,y));ImageDraw.Draw(sheet).text((x+5,y+226),str(times[k]))
 sheet.save(p.K/f'{i}.jpg',quality=95)
def render(i):
 f=p.records((p.E/'index.html').read_text())['films'][i-1]
 if f.get('numberReview') and f.get('spaceInstalled'):
  print('Skipping installed review',i)
  return
 p.render(i,HERE,base(i))
if __name__=='__main__':
 op={'preview':preview,'render':render}[sys.argv[1]]
 with p.cf.ThreadPoolExecutor(2) as pool:list(pool.map(op,[int(s) for s in sys.argv[2:]] or guide))
