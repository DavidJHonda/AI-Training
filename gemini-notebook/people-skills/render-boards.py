"""Typeset two text-only NotebookLM references from the approved reading."""
from pathlib import Path
import re
from PIL import Image, ImageFont, ImageDraw

folder = Path(__file__).resolve().parent
page = (folder.parents[1] / 'index.html').read_text().split('function PeopleSkillsSection(')[1].split('closeBoard("peopleskills")')[0]
fonts = Path('/System/Library/Fonts/Supplemental')
title = ImageFont.truetype(str(fonts / 'Arial Bold.ttf'), 60)
heading = ImageFont.truetype(str(fonts / 'Arial Bold.ttf'), 42)
body = ImageFont.truetype(str(fonts / 'Arial.ttf'), 36)
ink = '#14244a'
for block in page.split('illustratedBoard("people-skills-')[1:]:
    key, label = re.match(r'([^"]+)", "([^"]+)"',block).groups()
    cards = re.findall(r'title: "([^"]+)", accent: "(#[a-f0-9]+)", art: .*?body: "([^"]+)"',block,re.S)
    assert len(cards) == {'matter-more':3,'four-ways':4}[key]
    w,h = (1600,1000) if len(cards)==3 else (1600,1461)
    image = Image.new('RGB',(w,h),'#f3f5fc')
    draw = ImageDraw.Draw(image)
    heading_size = min(60, int(60 * (w-132) / title.getlength(label)))
    draw.text((w//2,76),label,font=title.font_variant(size=heading_size),fill=ink,anchor='mm')
    step=(h-170)//len(cards)
    for i,(name,accent,copy) in enumerate(cards):
        y=146+i*step
        draw.rounded_rectangle((46,y,w-46,y+step-20),28,fill='white')
        lines=['']
        for word in copy.replace('\n', ' ').split():
            test=(lines[-1]+' '+word).strip()
            if body.getlength(test)>1290:
                lines.append(word)
            else:
                lines[-1]=test
        cy=y+(step-20-45*len(lines))//2
        assert cy-y>=35
        draw.ellipse((85,cy-32,149,cy+32),fill=accent)
        draw.text((117,cy),str(i+1),anchor='mm',font=heading,fill='white')
        draw.text((185,cy),name,anchor='lm',font=heading,fill=accent)
        for j,line in enumerate(lines):
            draw.text((185,cy+53+45*j),line,anchor='lm',font=body,fill=ink)
    image.save(folder/'assets'/f'people-skills-{key}-practice-reference.jpg',quality=95,subsampling=0)
