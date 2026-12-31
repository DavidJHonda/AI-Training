"""Typeset the two-example NotebookLM reference with the course's board template."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "scripts/video"))
from render_navigate_editorial_batch import Card, CardBoard, PURPLE, AMBER, render_card_board

ART = 'scripts/video/assets/where-will-ai-land-two-examples'
board = CardBoard(
    key='where-will-ai-land-video-examples', title='Beyond the Plan',
    cards=(
        Card('Text Messaging', 'Phone companies used early text messages for alerts like “You have a new voicemail.”',
             result='Young people helped turn texting into an everyday conversation. “Meet at four?” “Sure. Where?”'),
        Card('Wider Highways', 'Houston’s Katy Freeway was widened to ease traffic. The project cost $2.8 billion. At first, trips got faster.',
             result='After the widening, one commute grew 30% longer in the morning and 55% longer in the afternoon from 2011 to 2014. Extra lanes can encourage more driving.'),
    ),
    art_sheet='', page_output='', prep_output='', accents=(PURPLE, AMBER),
    art_files=(f'{ART}/text-messaging.png', f'{ART}/wider-highways.png')
)
if __name__ == '__main__':
    target = HERE / 'assets' / (board.key + '.jpg')
    target.parent.mkdir(exist_ok=True)
    render_card_board(board).save(target, quality=95, subsampling=0, optimize=True)
