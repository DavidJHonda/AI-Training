"""Typeset the two Hallucination diagrams from the phone lesson's card copy."""
import hashlib
import json
from pathlib import Path
from PIL import Image, ImageDraw
from course_credit import save_course_image
from editorial_typography import draw_board_title, draw_inner_title, face
from render_editorial_flow import arrow, wrap, FRAME, INK, BODY, WHITE, PURPLE, BLUE, TEAL

ROOT = Path(__file__).resolve().parents[2]
DEST = ROOT / 'course-assets/hallucination'
GOLD = '#ffcf49'
RED = '#b8323e'


def diagram(d, x, index, accent):
    """Draw the evidence in each illustration at the same scale on phones."""
    def box(u, v, w, h, fill=WHITE, outline=INK):
        d.rounded_rectangle((x+u-w//2, v-h//2, x+u+w//2, v+h//2), 12,
                            fill, outline, 4)
    def word(u, v, s, size, color=INK):
        font = face('heavy', size)
        assert d.textlength(s, font=font) <= 406
        d.text((x+u, v), s, fill=color, font=font, anchor='mm')
    d.rounded_rectangle((x-215,176,x+215,418), 16, ['#ece7ff','#e5efff','#d8f5ef'][index%3])
    if index == 0:
        for j, label in enumerate(('Facts', 'Jokes', 'Mistakes')):
            u, v = -60+60*j, 236+60*j
            box(u,v,217,60)
            word(u,v-2,label,30,RED if j==2 else accent)
    elif index == 1:
        word(0,245,'Recall improved by',33)
        for u, w, label in [(-52,107,'18'),(62,87,'%')]:
            box(u,337,w,83,GOLD)
            word(u,333,label,46)
    elif index == 2:
        box(-39,244,292,80)
        word(-39,241,'Any studies?',33)
        box(36,346,324,84,accent)
        word(36,343,'A study found…',32,WHITE)
    elif index == 3:
        word(0,241,'Better recall by',34)
        word(0,326,'18%',72)
        d.ellipse((x-115,275,x+115,392),outline=RED,width=6)
    elif index == 4:
        box(0,296,352,148)
        word(0,266,'Can you link to',32)
        word(0,316,'the study?',35,accent)
        d.line((x-90,343,x+90,343),fill=accent,width=3)
        d.polygon([(x+75,330),(x+138,365),(x+109,369),(x+95,394)],fill=INK)
    else:
        box(-30,296,220,194)
        for j in range(5):
            y=237+j*30
            d.line((x-110,y,x+48,y), fill=accent if j==2 else '#9fb8c8', width=9)
        d.line((x+99,338,x+151,388), fill=INK,width=19)
        d.ellipse((x-19,220,x+123,362),fill=WHITE,outline=INK,width=8)
        word(52,284,'18%?',36,RED)


def render(key, filename, offset):
    html = (ROOT/'index.html').read_text()
    board = json.loads(html.split('  '+key+': ',1)[1].splitlines()[0].rstrip(','))
    height = board['height']
    image = Image.new('RGB',(1600,height),WHITE)
    d = ImageDraw.Draw(image)
    d.rounded_rectangle((0,0,1599,height-1),22,FRAME)
    draw_board_title(d,board['title'])
    bottom = height-50
    d.rounded_rectangle((40,127,1560,bottom),14,WHITE)
    for j, card in enumerate(board['cards']):
        x=285+j*515
        assert card['art']==[x-215,176,430,242]
        accent=card['accent']
        diagram(d,x,j+offset,accent)
        if j and offset:
            arrow(d,(x-288,297),(x-228,297),INK,5)
        d.ellipse((x-25,439,x+25,489),fill=accent)
        d.text((x,461),str(j+1),fill=WHITE,font=face('heavy',29),anchor='mm')
        size=38
        while d.textlength(card['title'],font=face('bold',size))>464:
            size-=1
        draw_inner_title(d,(x,501),card['title'],anchor='ma',size=size,fill=INK)
        font=face('medium',29)
        lines=wrap(d,card['body'],font,441)
        if not offset and j==2:
            lines=['AI is trained to be helpful.', 'Sometimes it gives an answer', 'when it should say', '“I don’t know.”']
            assert ' '.join(lines)==card['body']
        for n,line in enumerate(lines):
            y=(597 if not offset else 583)+n*39
            assert y+24 < bottom-9,(key,lines)
            d.text((x,y),line,font=font,fill=BODY,anchor='mm')
    path=DEST/filename
    if offset:
        d.text((1560,height-10),'besmarterthanthetool.com',font=face('medium',20),fill='#625c7a',anchor='rd')
    save_course_image(image,path,quality=96,subsampling=0)
    print(filename,path.stat().st_size,hashlib.sha256(path.read_bytes()).hexdigest())


if __name__=='__main__':
    render('hallucinationWhy','hallucination-why-ai-makes-things-up.jpg',0)
    render('hallucinationCheck','hallucination-suspect.jpg',3)
