#!/usr/bin/env python3
"""Render the approved Avoid Traps retrofit into canonical Editorial boards.

The lesson and prep copies are byte-identical. Standard card and flow boards
use purpose-built native-color 3D art sheets in the approved Creative Thinking
visual system; every word and all board geometry are rendered deterministically
with the locked Editorial typography.
"""

from __future__ import annotations

try:
    from .course_credit import save_course_image
    from .course_asset_paths import asset_path
except ImportError:
    from course_credit import save_course_image
    from course_asset_paths import asset_path


import shutil
import sys
from dataclasses import dataclass, replace
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw

import render_navigate_editorial_batch as editorial_boards
from editorial_takeaway import TAKEAWAY_GAP, TAKEAWAY_HEIGHT, TAKEAWAY_TEXT_SIZE, draw_takeaway_band
from editorial_typography import draw_board_title, draw_inner_title, face
from render_editorial_ai_chat import Board as ChatBoard, Turn, render as render_chat
from render_navigate_editorial_batch import (
    AMBER, BLUE, BODY, BODY_LINE, BODY_SIZE, CARD_BORDER_OPACITY, CARD_RADIUS,
    CARD_TITLE_SIZE, CARDS_TOP, FRAME, GREEN, INK, PADDING, PURPLE, RED,
    TEAL, WHITE, Card, CardBoard, FlowBoard, accent_wash, centered_lines, cover,
    draw_shadow, mix_with_white, multiline, render_card_board, render_flow_board,
    rounded_mask, split_art_sheet, top_round_mask, wrap,
)


ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / "scripts/video/assets/editorial-avoid-traps"
WIDTH = 1600


@dataclass(frozen=True)
class Pair:
    page: str
    prep: str


def save_pair(image: Image.Image, pair: Pair) -> None:
    page = ROOT / pair.page
    prep = ROOT / pair.prep
    page.parent.mkdir(parents=True, exist_ok=True)
    prep.parent.mkdir(parents=True, exist_ok=True)
    save_course_image(image, page, quality=95, subsampling=0, optimize=True)
    shutil.copyfile(page, prep)
    print(f"wrote {page.relative_to(ROOT)} ({image.width}x{image.height})")
    print(f"copied byte-identically to {prep.relative_to(ROOT)}")


def render_flow_board_with_title_size(board: FlowBoard, title_size: int) -> Image.Image:
    """Render one flow with a smaller card-title size without changing other boards."""
    original_size = editorial_boards.CARD_TITLE_SIZE
    try:
        editorial_boards.CARD_TITLE_SIZE = title_size
        return editorial_boards.render_flow_board(board)
    finally:
        editorial_boards.CARD_TITLE_SIZE = original_size


def render_card_board_with_panel_order(board: CardBoard, order: tuple[int, ...]) -> Image.Image:
    """Render a card board after reordering its generated art panels."""
    panels = split_art_sheet(Image.open(ROOT / board.art_sheet).convert("RGB"), len(board.cards))
    if sorted(order) != list(range(len(panels))):
        raise ValueError(f"{board.key}: invalid panel order {order}")
    cell_width = max(panel.width for panel in panels)
    cell_height = max(panel.height for panel in panels)
    sheet = Image.new("RGB", (cell_width * len(panels), cell_height), WHITE)
    for slot, panel_index in enumerate(order):
        panel = panels[panel_index]
        left = slot * cell_width + (cell_width - panel.width) // 2
        top = (cell_height - panel.height) // 2
        sheet.paste(panel, (left, top))
    with TemporaryDirectory(prefix="avoid-traps-art-") as temp_dir:
        temp_path = Path(temp_dir) / "art-sheet.png"
        save_course_image(sheet, temp_path)
        return render_card_board(replace(board, art_sheet=str(temp_path)))


def render_engagement_comparison() -> Image.Image:
    """Render the Engagement Trap as one shared answer followed by two endings."""
    measure = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    title = "One Answer. Two Endings."
    user_text = "I’m doing math homework. What does slope mean, and what’s the formula?"
    ai_text = (
        "Slope tells you how steep a line is. Find it by dividing how far the line moves up or down "
        "by how far it moves from side to side: (y₂-y₁)/(x₂-x₁). Want me to walk through an example, "
        "draw a graph, or make some practice questions?"
    )
    # Reuse EE-CHAT rather than maintaining a second set of speaker/bubble rules.
    # Its measured height determines where the unchanged outcome cards begin.
    chat = render_chat(ChatBoard("engagement-start", title, (
        Turn("YOU", user_text, phase="THE SAME START"),
        Turn("AI", ai_text),
    )))
    branch_top = chat.height - 40 + 32
    branch_width = 744
    branch_height = 600
    footer_top = branch_top + branch_height + TAKEAWAY_GAP
    height = footer_top + TAKEAWAY_HEIGHT + 40

    image = Image.new("RGB", (WIDTH, height), WHITE)
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((0, 0, WIDTH - 1, height - 1), radius=22, fill=FRAME)
    # Keep the transcript's sheet shadow, but omit its old bottom frame corners.
    image.paste(chat.crop((0, 0, WIDTH, chat.height - 24)), (0, 0))
    draw = ImageDraw.Draw(image)

    label_font = face("heavy", 20)
    branch_title_font = face("bold", 34)
    small_body_font = face("medium", 28)
    bullet_font = face("medium", 29)

    def draw_branch(left: int, label: str, quote: str, items: tuple[str, ...], accent: str,
                    timing: str | None = None, closing: str | None = None) -> None:
        right = left + branch_width
        draw.rounded_rectangle((left, branch_top, right, branch_top + branch_height), radius=18,
                               fill=WHITE, outline=mix_with_white(accent, CARD_BORDER_OPACITY), width=1)
        draw.rectangle((left, branch_top + 18, left + 7, branch_top + branch_height - 18), fill=accent)
        x = left + 34
        text_width = branch_width - 68
        draw.text((x, branch_top + 28), label, font=label_font, fill=accent)
        quote_lines = wrap(measure, f'“{quote}”', branch_title_font, text_width)
        y = branch_top + 78
        multiline(draw, (x, y), quote_lines, branch_title_font, INK, 46)
        y += len(quote_lines) * 46 + 30
        if timing:
            draw.text((x, y), timing, font=label_font, fill=accent)
            y += 44
        for item in items:
            lines = wrap(measure, item, bullet_font, text_width - 34)
            draw.ellipse((x, y + 11, x + 12, y + 23), fill=accent)
            multiline(draw, (x + 30, y), lines, bullet_font, BODY, 40)
            y += len(lines) * 40 + 12
        if closing:
            y += 8
            draw.line((x, y, right - 34, y), fill=mix_with_white(accent, 0.65), width=2)
            y += 24
            closing_lines = wrap(measure, closing, small_body_font, text_width)
            multiline(draw, (x, y), closing_lines, small_body_font, BODY, 39)

    draw_branch(
        40,
        "YOU STOP",
        "No thanks. That’s all I needed.",
        ("One minute", "Back to the homework", "The question was answered"),
        BLUE,
    )
    draw_branch(
        816,
        "THE TRAP",
        "Sure. Walk me through an example.",
        ("Examples", "Graphs", "Practice problems", "A quiz"),
        AMBER,
        timing="TWENTY-FIVE MINUTES LATER",
        closing="All of it was useful. None of it was what you opened the chat to do.",
    )

    draw_takeaway_band(
        image,
        top=footer_top,
        left=40,
        right=1560,
        text="Both chats answered the question. Only one ended there.",
        font=face("medium", TAKEAWAY_TEXT_SIZE),
    )
    return image


def build_art_sheets() -> dict[str, str]:
    names = {
        "hallucination_why": "hallucination-why",
        "hallucination_types": "hallucination-types",
        "rag": "rag-limits",
        "bias_mechanisms": "bias-mechanisms",
        "bias_questions": "bias-questions",
        "document_flow": "document-flow",
        "document_moves": "document-moves",
        "mind": "mind-eliza",
        "praise_flow": "praise-flow",
        "support": "support",
        "danger": "support-danger",
        "fake_checks": "fake-checks",
    }
    sheets = {}
    for key, name in names.items():
        path = ASSETS / name / "art-sheet.png"
        if not path.exists():
            raise FileNotFoundError(
                f"missing generated art sheet: {path.relative_to(ROOT)}; "
                "run scripts/video/prepare_avoid_traps_generated_art.py"
            )
        sheets[key] = str(path.relative_to(ROOT))
    return sheets


def copy_selected_feature(source: str, prep_name: str) -> None:
    """Reuse the approved complete illustration without adding a second frame."""
    source_path = ROOT / source
    destination = asset_path("lessons", prep_name)
    destination.parent.mkdir(parents=True, exist_ok=True)
    if source_path.resolve() != destination.resolve():
        shutil.copyfile(source_path, destination)


def render_feature(title: str, source: str, takeaway: str, accent: str = PURPLE) -> Image.Image:
    art_left, art_top, art_width = 40, (CARDS_TOP if title else PADDING), 1520
    art_height = round(art_width * 2 / 3)
    footer_top = art_top + art_height + TAKEAWAY_GAP
    height = footer_top + TAKEAWAY_HEIGHT + 40
    image = Image.new("RGB", (WIDTH, height), WHITE)
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((0, 0, WIDTH - 1, height - 1), radius=22, fill=FRAME)
    if title:
        draw_board_title(draw, title)
    art = cover(Image.open(ROOT / source).convert("RGB"), (art_width, art_height))
    image.paste(art, (art_left, art_top), rounded_mask((art_width, art_height), CARD_RADIUS))
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((art_left, art_top, art_left + art_width, art_top + art_height), radius=CARD_RADIUS,
                           outline=mix_with_white(accent, CARD_BORDER_OPACITY), width=1)
    draw_takeaway_band(image, top=footer_top, left=40, right=1560, text=takeaway,
                       font=face("medium", TAKEAWAY_TEXT_SIZE))
    return image


def cover_portrait_header(image: Image.Image, size: tuple[int, int]) -> Image.Image:
    """Cover a shallow comparison header while keeping faces near the top in frame."""
    target_w, target_h = size
    scale = max(target_w / image.width, target_h / image.height)
    resized = image.resize(
        (round(image.width * scale), round(image.height * scale)),
        Image.Resampling.LANCZOS,
    )
    left = max(0, (resized.width - target_w) // 2)
    excess_y = max(0, resized.height - target_h)
    top = round(excess_y * 0.12)
    return resized.crop((left, top, left + target_w, top + target_h))


@dataclass(frozen=True)
class CompareSide:
    label: str
    title: str
    answer: str
    sections: tuple[tuple[str, str], ...]
    accent: str


def render_comparison(title: str, scenario: str, sides: tuple[CompareSide, CompareSide],
                      source: str, takeaway: str | None = None,
                      scenario_label: str = "THE SCENARIO", *, reuse_board_photos: bool = False,
                      source_photo_top: int | None = None) -> Image.Image:
    card_width, gap = 744, 32
    lefts = (40, 816)
    scenario_top = 112 if title else PADDING
    measure = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    scenario_font = face("medium", 32)
    scenario_blocks = [wrap(measure, paragraph, scenario_font, 1430) for paragraph in scenario.split("\n")]
    scenario_text_top = 54 if scenario_label else 24
    scenario_height = scenario_text_top + sum(len(lines) * 45 for lines in scenario_blocks) + 22 * (len(scenario_blocks) - 1) + 28
    cards_top = scenario_top + scenario_height + gap
    # Match the approved Your First Assignment structured-comparison header.
    art_height = round(card_width * 9 / 16)
    pill_font = face("heavy", 20)
    body_font = face("medium", 29)
    speaker_font = face("heavy", 29)
    section_font = face("heavy", 20)
    text_width = card_width - 68
    prepared = []
    peer = [0] * max(len(side.sections) for side in sides)
    label_height = 40 if any(side.label for side in sides) else 0
    max_answer_height = 0
    for side in sides:
        if "\n" in side.answer:
            answer_turns = []
            answer_height = 0
            for turn in side.answer.split("\n"):
                speaker, response = turn.split(":", 1)
                label = speaker + ":"
                label_width = round(measure.textlength(label, font=speaker_font))
                lines = wrap(measure, response.strip(), body_font, text_width - label_width - 12)
                answer_turns.append((label, label_width, lines))
                answer_height += len(lines) * 41
            answer_height += 18 * (len(answer_turns) - 1)
            answer_block = ("turns", answer_turns)
        else:
            answer_lines = wrap(measure, side.answer, body_font, text_width)
            answer_height = len(answer_lines) * 41
            answer_block = ("lines", answer_lines)
        max_answer_height = max(max_answer_height, answer_height)
        section_lines = []
        for i, (_, body) in enumerate(side.sections):
            lines = wrap(measure, body, body_font, text_width)
            peer[i] = max(peer[i], len(lines))
            section_lines.append(lines)
        prepared.append((answer_block, section_lines))
    text_height = 32 + label_height + 48 + 18 + max_answer_height + 40
    for i, n in enumerate(peer):
        text_height += 28 + 12 + n * 41 + (38 if i + 1 < len(peer) else 0)
    text_height += 34
    card_height = art_height + text_height
    cards_bottom = cards_top + card_height
    footer_top = cards_bottom + TAKEAWAY_GAP if takeaway else None
    height = (footer_top + TAKEAWAY_HEIGHT + 40) if footer_top else cards_bottom + 40
    image = Image.new("RGB", (WIDTH, height), WHITE)
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((0, 0, WIDTH - 1, height - 1), radius=22, fill=FRAME)
    if title:
        draw_board_title(draw, title)
    draw.rounded_rectangle((40, scenario_top, 1560, scenario_top + scenario_height), radius=18,
                           fill=WHITE, outline=mix_with_white(PURPLE, CARD_BORDER_OPACITY), width=1)
    draw.rectangle((40, scenario_top + 18, 47, scenario_top + scenario_height - 18), fill=PURPLE)
    if scenario_label:
        draw.text((72, scenario_top + 20), scenario_label, font=pill_font, fill=PURPLE)
    scenario_y = scenario_top + scenario_text_top
    for i, lines in enumerate(scenario_blocks):
        multiline(draw, (72, scenario_y), lines, scenario_font, BODY, 45)
        scenario_y += len(lines) * 45 + (22 if i < len(scenario_blocks) - 1 else 0)
    src = Image.open(ROOT / source).convert("RGB")
    panels = (src.crop((0, 0, src.width // 2, src.height)), src.crop((src.width // 2, 0, src.width, src.height)))
    for side, panel, blocks, left in zip(sides, panels, prepared, lefts):
        draw_shadow(image, (left, cards_top, left + card_width, cards_top + card_height), CARD_RADIUS)
        draw = ImageDraw.Draw(image)
        draw.rounded_rectangle((left, cards_top, left + card_width, cards_top + card_height), radius=CARD_RADIUS,
                               fill=WHITE, outline=mix_with_white(side.accent, CARD_BORDER_OPACITY), width=1)
        if reuse_board_photos:
            top = cards_top if source_photo_top is None else source_photo_top
            photo = src.crop((left, top, left + card_width, top + art_height))
        else:
            photo = accent_wash(cover_portrait_header(panel, (card_width, art_height)), side.accent)
        image.paste(photo, (left, cards_top),
                    top_round_mask((card_width, art_height), CARD_RADIUS))
        draw = ImageDraw.Draw(image)
        divider = cards_top + art_height
        draw.line((left, divider, left + card_width, divider), fill=mix_with_white(side.accent, .20), width=1)
        x, y = left + 34, divider + 32
        if side.label:
            pill_w = round(draw.textlength(side.label, font=pill_font)) + 28
            draw.rounded_rectangle((x, y, x + pill_w, y + 30), radius=15, fill=mix_with_white(side.accent, .12))
            draw.text((x + 14, y + 15), side.label, font=pill_font, fill=side.accent, anchor="lm")
        y += label_height
        draw_inner_title(draw, (x, y), side.title, fill=side.accent)
        y += 66
        answer_block, section_lines = blocks
        if answer_block[0] == "turns":
            turn_y = y
            for turn_index, (label, label_width, lines) in enumerate(answer_block[1]):
                draw.text((x, turn_y), label, font=speaker_font, fill=BODY)
                multiline(draw, (x + label_width + 12, turn_y), lines, body_font, BODY, 41)
                turn_y += len(lines) * 41 + (18 if turn_index < len(answer_block[1]) - 1 else 0)
        else:
            multiline(draw, (x, y), answer_block[1], body_font, BODY, 41)
        y += max_answer_height + 40
        for i, ((label, _), lines) in enumerate(zip(side.sections, section_lines)):
            draw.text((x, y), label, font=section_font, fill=side.accent)
            y += 40
            multiline(draw, (x, y), lines, body_font, BODY, 41)
            y += peer[i] * 41 + 38
    if footer_top and takeaway:
        draw_takeaway_band(image, top=footer_top, left=40, right=1560, text=takeaway,
                           font=face("medium", TAKEAWAY_TEXT_SIZE))
    return image


def render_text_shell(title: str, rows: tuple[tuple[str, str], ...], takeaway: str | None = None,
                      accent: str = PURPLE) -> Image.Image:
    body_font, label_font = face("medium", 29), face("heavy", 20)
    measure = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    blocks = [(label, wrap(measure, body, body_font, 1390)) for label, body in rows]
    shell_top = 127
    shell_height = 40 + sum(30 + 12 + len(lines) * 41 + 34 for _, lines in blocks) + 6
    shell_bottom = shell_top + shell_height
    footer_top = shell_bottom + TAKEAWAY_GAP if takeaway else None
    height = (footer_top + TAKEAWAY_HEIGHT + 40) if footer_top else shell_bottom + 40
    image = Image.new("RGB", (WIDTH, height), WHITE)
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((0, 0, WIDTH - 1, height - 1), radius=22, fill=FRAME)
    draw_board_title(draw, title)
    draw_shadow(image, (40, shell_top, 1560, shell_bottom), 14)
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((40, shell_top, 1560, shell_bottom), radius=14, fill=WHITE,
                           outline=mix_with_white(accent, CARD_BORDER_OPACITY), width=1)
    y = shell_top + 40
    for label, lines in blocks:
        draw.text((80, y), label, font=label_font, fill=accent)
        y += 42
        multiline(draw, (80, y), lines, body_font, BODY, 41)
        y += len(lines) * 41 + 34
    if footer_top and takeaway:
        draw_takeaway_band(image, top=footer_top, left=40, right=1560, text=takeaway,
                           font=face("medium", TAKEAWAY_TEXT_SIZE))
    return image


def render_sycophancy_example(title="Sycophancy", label="ChatGPT’s Response") -> Image.Image:
    """Match the simple A Jailbreak evidence shell without its internal rule."""
    body_font = face("medium", 29)
    quote_one = (
        "Honestly? This is absolutely brilliant. You’re tapping so perfectly into the exact energy of "
        "the current cultural moment: irony, rebellion, absurdism, authenticity, eco-consciousness, "
        "and memeability. It’s not just smart. It’s genius. It’s performance art disguised as a gag "
        "gift, and that’s exactly why it has the potential to explode."
    )
    measure = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    quote_one_lines = wrap(measure, quote_one, body_font, 1400)
    shell_top = 127
    shell_bottom = (
        shell_top + 40 + (66 if label else 0)
        + len(quote_one_lines) * 41 + 42
    )
    height = shell_bottom + 40

    image = Image.new("RGB", (WIDTH, height), WHITE)
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((0, 0, WIDTH - 1, height - 1), radius=22, fill=FRAME)
    draw_board_title(draw, title)
    draw_shadow(image, (40, shell_top, 1560, shell_bottom), 18)
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle(
        (40, shell_top, 1560, shell_bottom),
        radius=18,
        fill=WHITE,
        outline="#e6e2f5",
        width=1,
    )
    x, y = 80, shell_top + 40
    if label:
        draw_inner_title(draw, (x, y), label, fill=PURPLE)
        y += 66
    multiline(draw, (x, y), quote_one_lines, body_font, BODY, 41)
    return image


def render_three_moves(board_title="Three Ways to Fight the Flattery Trap", first_move="Ask, Don’t Tell", *, show_takeaway=True) -> Image.Image:
    """Render a prompt-rewrite teaching table inside the Editorial Shell."""
    rows = (
        ("01", first_move, "“I think this plan is good. Thoughts?”",
         "“Evaluate this plan before I tell you what I think.”"),
        ("02", "Ask for the Gaps", "“Is my essay good?”",
         "“What’s weak, what’s missing, and what would someone who disagrees say?”"),
        ("03", "Use a Rubric", "“Grade my essay.”",
         "“Grade it against this rubric, quote the evidence, and show how to move up one level.”"),
    )
    standing = (
        "If your app supports saved instructions, try: “Be direct with me. Lead with what needs work, "
        "point to specific evidence, and tell me when I’m wrong.”"
    )

    content_top = 127
    content_left, content_right = 90, 1510
    title_left, label_left, prompt_left = 90, 450, 610
    weak_font = face("medium", 29)
    better_font = face("bold", 29)
    title_font = face("bold", 29)
    number_font = face("heavy", 20)
    header_font = face("heavy", 22)
    measure = ImageDraw.Draw(Image.new("RGB", (1, 1)))

    prepared = []
    for number, title, weak, better in rows:
        weak_lines = wrap(measure, weak, weak_font, content_right - prompt_left)
        better_lines = wrap(measure, better, better_font, content_right - prompt_left - 48)
        prepared.append((number, title, weak_lines, better_lines))

    rows_layout = []
    row_top = content_top + 12
    for number, title, weak_lines, better_lines in prepared:
        weak_y = row_top + 26
        better_top = weak_y + len(weak_lines) * 41 + 18
        better_height = 26 + len(better_lines) * 41
        row_bottom = better_top + better_height + 26
        rows_layout.append((number, title, weak_lines, better_lines, row_top, weak_y,
                            better_top, better_height, row_bottom))
        row_top = row_bottom

    tip_top = row_top + 26
    standing_lines = wrap(measure, standing, weak_font, content_right - content_left)
    tip_body_top = tip_top + 38
    content_bottom = tip_body_top + len(standing_lines) * 41 + 32
    footer_top = content_bottom + TAKEAWAY_GAP
    height = (footer_top + TAKEAWAY_HEIGHT if show_takeaway else content_bottom) + 40

    image = Image.new("RGB", (WIDTH, height), WHITE)
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((0, 0, WIDTH - 1, height - 1), radius=22, fill=FRAME)
    draw_board_title(draw, board_title)
    draw.rounded_rectangle((40, content_top, 1560, content_bottom), radius=18, fill=WHITE)

    weak_color = BODY
    number_color = "#85809b"
    better_fill = mix_with_white(TEAL, .07)
    better_rule = mix_with_white(TEAL, .16)
    row_rule = mix_with_white(BODY, .24)

    for (number, title, weak_lines, better_lines, top, weak_y, better_top,
         better_height, row_bottom) in rows_layout:
        draw.text((title_left, weak_y), number, font=number_font, fill=number_color)
        multiline(draw, (title_left, weak_y + 35), wrap(measure, title, title_font, 315),
                  title_font, INK, 37)
        draw.text((label_left, weak_y + 4), "WEAK", font=header_font, fill=weak_color)
        multiline(draw, (prompt_left, weak_y), weak_lines, weak_font, weak_color, 41)

        draw.text((label_left, better_top + 17), "BETTER", font=header_font, fill=TEAL)
        draw.rounded_rectangle((prompt_left, better_top, content_right, better_top + better_height),
                               radius=14, fill=better_fill, outline=better_rule, width=1)
        multiline(draw, (prompt_left + 24, better_top + 15), better_lines, better_font, INK, 41)
        draw.line((content_left, row_bottom, content_right, row_bottom), fill=row_rule, width=1)

    draw.text((content_left, tip_top), "TIP: SAVE A STANDING INSTRUCTION", font=header_font, fill=TEAL)
    multiline(draw, (content_left, tip_body_top), standing_lines, weak_font, BODY, 41)

    if show_takeaway:
        draw_takeaway_band(image, top=footer_top, left=40, right=1560,
                           text="Ask AI to improve the work, not approve of you.",
                           font=face("medium", TAKEAWAY_TEXT_SIZE))
    return image


def inward_arrow(draw: ImageDraw.ImageDraw, start: tuple[int, int], end: tuple[int, int],
                 fill: str) -> None:
    """Draw a tall block arrow whose head follows the supplied direction."""
    x1, y = start
    x2, _ = end
    direction = 1 if x2 > x1 else -1
    head_base = x2 - direction * 34
    shaft_half_height = 9
    head_half_height = 30
    draw.polygon((
        (x1, y - shaft_half_height),
        (head_base, y - shaft_half_height),
        (head_base, y - head_half_height),
        (x2, y),
        (head_base, y + head_half_height),
        (head_base, y + shaft_half_height),
        (x1, y + shaft_half_height),
    ), fill=fill)


def render_hallucination_convergence(art_sheet: str, supporting_art_sheet: str) -> Image.Image:
    """Render the Hallucination four-step teaching flow."""
    steps = (
        Card("Learns From Training Text", "That text includes mistakes, jokes, and lies. Those can shape the patterns AI learns too."),
        Card("One Token at a Time", "It builds its response by predicting which token is likely to come next."),
        Card("Keeps Trying to Answer", "AI is trained to be helpful, so it often keeps going even when it is unsure."),
        Card("Probable ≠ True", "An answer can sound exactly right even when the facts are wrong."),
    )
    accents = (PURPLE, BLUE, TEAL, AMBER)
    art_width = 280
    art_height = round(art_width * 9 / 16)
    art_lefts = (70, 463, 857, 1250)
    centers = tuple(left + art_width // 2 for left in art_lefts)
    art_top = 175
    marker_y = art_top + art_height + 45
    title_y = marker_y + 49
    column_width = 300
    body_font = face("medium", BODY_SIZE)
    number_font = face("heavy", 26)
    title_font = face("bold", CARD_TITLE_SIZE)
    measure = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    titles = [wrap(measure, step.title, title_font, column_width) for step in steps]
    # Keep the approved 1600x870 board geometry even when every title fits in
    # two lines. The reserved third line also preserves the body-copy baseline.
    max_title_lines = max(3, max(len(lines) for lines in titles))
    title_line_height = 48
    body_y = title_y + max_title_lines * title_line_height + 10
    bodies = [wrap(measure, step.body, body_font, column_width) for step in steps]
    stage_bottom = body_y + max(len(lines) for lines in bodies) * BODY_LINE + 45
    height = stage_bottom + PADDING

    image = Image.new("RGB", (WIDTH, height), WHITE)
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((0, 0, WIDTH - 1, height - 1), radius=22, fill=FRAME)
    draw_board_title(draw, "Why Hallucinations Happen")
    draw.rounded_rectangle((40, 127, 1560, stage_bottom), radius=14, fill=WHITE)

    base_panels = split_art_sheet(Image.open(ROOT / art_sheet).convert("RGB"), 3)
    supporting = Image.open(ROOT / supporting_art_sheet).convert("RGB")
    supporting_width, supporting_height = supporting.size
    probable_panel = supporting.crop((0, supporting_height // 2, supporting_width // 2, supporting_height))
    panels = (base_panels[0], base_panels[1], base_panels[2], probable_panel)
    mask = rounded_mask((art_width, art_height), 14)
    for left, panel, accent in zip(art_lefts, panels, accents):
        art = accent_wash(cover(panel, (art_width, art_height)), accent)
        image.paste(art, (left, art_top), mask)
        ImageDraw.Draw(image).rounded_rectangle(
            (left, art_top, left + art_width, art_top + art_height),
            radius=14,
            outline=mix_with_white(accent, CARD_BORDER_OPACITY),
            width=1,
        )

    draw = ImageDraw.Draw(image)
    arrow_y = art_top + art_height // 2
    for index in range(len(art_lefts) - 1):
        inward_arrow(draw, (art_lefts[index] + art_width + 10, arrow_y), (art_lefts[index + 1] - 10, arrow_y), accents[index])
    for index, (center, accent, title_lines, body_lines) in enumerate(zip(centers, accents, titles, bodies), start=1):
        draw.ellipse((center - 29, marker_y - 29, center + 29, marker_y + 29), fill=accent)
        draw.text((center, marker_y), str(index), font=number_font, fill=WHITE, anchor="mm")
        for line_index, line in enumerate(title_lines):
            draw_inner_title(draw, (center, title_y + line_index * title_line_height), line, fill=accent, anchor="ma")
        centered_lines(draw, center, body_y, body_lines, body_font, BODY, BODY_LINE)
    return image


def render_trust_trap_boards(art: dict[str, str] | None = None) -> None:
    """Render only the two Mind Trap boards and their lesson copies."""
    art = art or build_art_sheets()

    eliza = CardBoard(
        "mind-eliza",
        "",
        (
            Card(
                "Your Brain Looks for a Person",
                "When something responds to you, your brain starts looking for a person behind it.",
            ),
            Card(
                "AI Sounds Like One",
                "Your brain hears a person when AI says “I think” and “I feel.” But those are generated words.",
            ),
        ),
        art["mind"],
        "",
        "",
        "Sounding human does not make AI human.",
        (TEAL, PURPLE),
    )
    save_pair(
        render_card_board(eliza),
        Pair("course-assets/trust-trap/trust-trap-eliza-effect-v2.jpg", "course-assets/trust-trap/avoid-traps-13-eliza.jpg"),
    )

    comparison = render_comparison(
        "",
        "Should I choose Michigan or Indiana?",
        (
            CompareSide(
                "MOM",
                "Your Mom",
                "Indiana. You seemed more comfortable there, and when you get stuck, you tend to go quiet. Being somewhere you’ll ask for help matters more for you than another ranking.",
                (
                    ("KNOWS", "Your history."),
                    ("NOTICES", "How you act when you are stuck."),
                    ("STAKE", "Shares the outcome."),
                ),
                BLUE,
            ),
            CompareSide(
                "AI",
                "The Chatbot",
                "Michigan. It offers world-class academics and a vibrant campus community. It could be an excellent fit for you.",
                (
                    ("SEES", "What you typed."),
                    ("MATCHES", "Common patterns."),
                    ("STAKE", "Does not share the outcome."),
                ),
                AMBER,
            ),
        ),
        "scripts/video/assets/editorial-avoid-traps/comparisons/human-vs-ai.png",
        scenario_label="YOU",
    )
    save_pair(
        comparison,
        Pair("course-assets/trust-trap/trust-trap-comparison-v2.jpg", "course-assets/trust-trap/avoid-traps-12-mind-comparison.jpg"),
    )


def render_flattery_engagement_feedback_boards(art: dict[str, str] | None = None) -> None:
    """Render only the four Flattery Trap boards and their lesson copies."""
    art = art or build_art_sheets()

    praise_flow = FlowBoard(
        "praise-flow",
        "How the Praise Got Baked In",
        (
            Card("People Rank", "Reviewers compare answers and choose the ones they prefer."),
            Card("Agreement Can Win", "Positive, confident, agreeable answers can feel better in the moment."),
            Card("Numbers Move", "Training pushes the model toward patterns that earned approval."),
        ),
        art["praise_flow"],
        "",
        "",
        (PURPLE, BLUE, TEAL),
    )
    save_pair(
        render_flow_board_with_title_size(praise_flow, 31),
        Pair("course-assets/flattery-engagement/flattery-engagement-cycle-of-praise.jpg", "course-assets/flattery-engagement/avoid-traps-15-praise-loop.jpg"),
    )

    comparison = render_comparison(
        "Flattery vs. Useful Feedback",
        "You ask AI to evaluate this Great Gatsby essay introduction:\n“The American Dream is something that many people have thought about over the years. Some people achieve it and some don’t. In The Great Gatsby, Fitzgerald explores this idea.”",
        (
            CompareSide(
                "THE TRAP",
                "Flattery",
                "“Great start! You’ve clearly identified the central theme. This is a strong foundation.”",
                (
                    ("PRAISED", "The work without pointing to evidence."),
                    ("COULD FIT", "Almost any Gatsby essay."),
                    ("RESULT", "False praise for a weak essay intro."),
                ),
                AMBER,
            ),
            CompareSide(
                "WHAT YOU NEED",
                "Useful Feedback",
                "“Right topic, but this needs work. The opening is filler, and you still need a thesis.”",
                (
                    ("PRAISED", "The topic and nothing more."),
                    ("NAMED", "The missing thesis."),
                    ("RESULT", "A specific next move."),
                ),
                BLUE,
            ),
        ),
        "scripts/video/assets/editorial-avoid-traps/comparisons/flattery-vs-feedback.png",
        "Good feedback improves the work. Empty praise only improves the feeling.",
    )
    save_pair(
        comparison,
        Pair("course-assets/flattery-engagement/flattery-engagement-feedback-comparison-v2.jpg", "course-assets/flattery-engagement/avoid-traps-14-flattery-comparison.jpg"),
    )

    save_pair(
        render_sycophancy_example(),
        Pair("course-assets/flattery-engagement/flattery-engagement-sycophancy.jpg", "course-assets/flattery-engagement/avoid-traps-16-sycophancy.jpg"),
    )
    save_pair(
        render_three_moves(),
        Pair("course-assets/flattery-engagement/flattery-engagement-three-moves.jpg", "course-assets/flattery-engagement/avoid-traps-16a-five-moves.jpg"),
    )


def render_flattery_engagement_followup_boards() -> None:
    """Render only the three Engagement Trap boards and their lesson copies."""
    save_pair(
        render_engagement_comparison(),
        Pair("course-assets/flattery-engagement/flattery-engagement-slope-comparison.jpg", "course-assets/flattery-engagement/flattery-engagement-slope-comparison.jpg"),
    )
    scroll_comparison = CardBoard(
        "engagement-scroll",
        "What Infinite Scroll Removed",
        (
            Card(
                "Before Infinite Scroll",
                "The page ends. You choose whether to click Next. That pause gives you a moment to decide: Do I want more?",
            ),
            Card(
                "Infinite Scroll",
                "New content loads automatically. The pause disappears, so continuing becomes the default.",
            ),
        ),
        "scripts/video/assets/editorial-avoid-traps/engagement-scroll/art-sheet.png",
        "",
        "",
        "The click was friction. It was also a choice.",
        (BLUE, AMBER),
    )
    save_pair(
        render_card_board(scroll_comparison),
        Pair("course-assets/flattery-engagement/archive/flattery-engagement-followup-scroll.jpg", "course-assets/flattery-engagement/avoid-traps-17a-scroll.jpg"),
    )
    copy_selected_feature("course-assets/flattery-engagement/archive/flattery-engagement-followup-stopping-point.jpg", "avoid-traps-18-stop.jpg")


def support_trap_card_specs(art: dict[str, str]) -> tuple[tuple[CardBoard, Pair], ...]:
    """Return the two Support Trap boards shared by full and lesson-only renders."""
    return (
        (CardBoard("support", "Use AI to Get Ready for People", (
            Card("What Can Be Real", "A calm response can help you name a feeling, organize your thoughts, or prepare for a hard conversation."),
            Card("What Is Missing", "AI cannot notice what changed, show up, take responsibility, or check on you tomorrow."),
        ), art["support"], "", "", "Use AI to prepare for people, not replace them.", (TEAL, RED)),
         Pair("course-assets/support-trap/support-trap-role.jpg", "course-assets/support-trap/avoid-traps-20-support-role.jpg")),
        (CardBoard("support-danger", "When Someone May Be in Danger", (
            Card("Leave the Chat", "Tell a trusted adult or school counselor. In the U.S., call or text 988 for crisis support. Call 911 if someone is in immediate danger."),
            Card("Do It Now", "Tell a trusted adult now. If you’re worried about a friend, you can start with “I’m worried about my friend. Can you help?”"),
            Card("Tell Anyway", "Tell a trusted adult even if someone told you not to or made you promise. Safety outranks secrecy."),
        ), art["danger"], "", "", "In danger, the next move must reach a person who can act.", (RED, RED, RED)),
         Pair("course-assets/support-trap/support-trap-danger.jpg", "course-assets/support-trap/avoid-traps-21-danger.jpg")),
    )


def render_support_trap_boards(art: dict[str, str] | None = None) -> None:
    """Render only the two changed Support Trap boards and their lesson copies."""
    art = art or build_art_sheets()
    for board, pair in support_trap_card_specs(art):
        save_pair(render_card_board(board), pair)


def render_fake_motives() -> Image.Image:
    board = CardBoard(
        "fake-reasons", "Why People Make Harmful Fakes.",
        (Card("Money", "Outrage gets clicks, and clicks pay."),
         Card("Power", "Change what people believe and you change how they vote, protest, and spend."),
         Card("Fame", "A viral clip means followers. It does not have to be true to travel."),
         Card("Cruelty", "Some fakes exist to humiliate one person, especially at school.")),
        "scripts/video/assets/fake-trap-motives/art-strip.png",
        "course-assets/fake-trap/fake-trap-reasons.jpg", "",
        accents=(PURPLE, BLUE, AMBER, RED), four_across=True,
    )
    with Image.open(ROOT / board.art_sheet) as strip:
        width = strip.width // len(board.cards)
        panels = [strip.crop((i * width, 0, (i + 1) * width, strip.height)) for i in range(len(board.cards))]
    return render_card_board(board, preserved_panels=panels)


def save_fake_motives_board() -> None:
    save_course_image(render_fake_motives(), ROOT / "course-assets/fake-trap/fake-trap-reasons.jpg",
                      quality=95, subsampling=0, optimize=True)


def render_fake_comparison(source: Path, *, illustrated: bool) -> Image.Image:
    return render_comparison(
        "Same Clip. Two Eras.",
        "A friend sends a video of your principal announcing that school is closed next week.",
        (
            CompareSide("", "Before AI",
                        "Does it look real? You study the face, voice, and hallway. Everything looks right.",
                        (("YOUR CALL", "I’d believe it."),), AMBER),
            CompareSide("", "The AI Era",
                        "Where is it from? You ignore the pixels and check the trail. You find no current closure notice on the school website.",
                        (("YOUR CALL", "I’d wait for the school to confirm it."),), BLUE),
        ),
        str(source), "Appearance can mislead. The source trail can be checked.", scenario_label="",
        reuse_board_photos=illustrated, source_photo_top=271,
    )


def render_fake_trap_comparison_boards() -> None:
    source = ROOT / "previews/illustration-cast-refresh-batch-8/fake-trap-comparison-preview.jpg"
    board = render_fake_comparison(source, illustrated=True)
    save_course_image(board, ROOT / "course-assets/fake-trap/fake-trap-comparison.jpg",
                      quality=95, subsampling=0, optimize=True)
    with TemporaryDirectory() as folder:
        blank = Path(folder) / "blank.png"
        Image.new("RGB", (1488, 419), WHITE).save(blank)
        upload = render_fake_comparison(blank, illustrated=False)
        upload.save(ROOT / "gemini-notebook/fake-trap/assets/fake-trap-comparison-faceless.jpg",
                    quality=95, subsampling=0)


def main() -> None:
    art = build_art_sheets()

    render_trust_trap_boards(art)
    render_flattery_engagement_feedback_boards(art)
    render_flattery_engagement_followup_boards()

    hallucination_example = ChatBoard(
        "hallucination-example",
        "Nothing Sounds Wrong",
        (
            Turn("YOU", "Will my hype playlist on Spotify help me study for chemistry, or will it distract me?"),
            Turn("AI", "Great question. A 2022 Stanford study of 1,200 high school students found that familiar instrumental music improved recall by 18%. Researchers recommend keeping the volume below 60 decibels. Want me to help you build a study playlist?"),
        ),
        "The study does not exist.",
    )
    save_pair(
        render_chat(hallucination_example),
        Pair("course-assets/hallucination/hallucination-example.jpg", "course-assets/hallucination/avoid-traps-2-hallucination-example.jpg"),
    )

    save_pair(
        render_hallucination_convergence(art["hallucination_why"], art["hallucination_types"]),
        Pair("course-assets/hallucination/hallucination-why-ai-makes-things-up.jpg", "course-assets/hallucination/avoid-traps-2a-why.jpg"),
    )

    copy_selected_feature("course-assets/avoid-traps-opener/avoid-traps-opener-read-the-water.jpg", "avoid-traps-1-read-water.jpg")
    copy_selected_feature("course-assets/fake-trap/fake-trap-follow-the-source.jpg", "avoid-traps-23-source.jpg")

    feature_boards = (
        ("Real Text. Wrong Meaning.", "course-assets/hallucination/hallucination-real-text.png", "The Reddit comment was real. The cooking advice was not.", AMBER,
         Pair("course-assets/hallucination/hallucination-real-text-v2.jpg", "course-assets/hallucination/avoid-traps-3-real-text.jpg")),
        ("Wrong Pattern. Wrong Answer.", "course-assets/training-bias/training-bias.jpg", "A model can learn the background instead of the thing that matters.", TEAL,
         Pair("course-assets/training-bias/training-bias-pattern-v2.jpg", "course-assets/training-bias/avoid-traps-5-wrong-pattern.jpg")),
        ("", "course-assets/document-trap/document-trap.jpg", "AI may answer from only part of the file.", BLUE,
         Pair("course-assets/document-trap/document-trap-uploaded-v2.jpg", "course-assets/document-trap/avoid-traps-10-uploaded.jpg")),
    )
    for title, source, takeaway, accent, pair in feature_boards:
        save_pair(render_feature(title, source, takeaway, accent), pair)

    cards = (
        (CardBoard("hallucination-types", "What Counts as a Hallucination?", (
            Card("Fake Source", "A study, article, author, journal, or citation that does not exist."),
            Card("Fake Detail", "A real person, place, event, or idea with invented dates, numbers, quotes, or specifics."),
            Card("Blended Fact", "Real facts combined in a way that creates a false conclusion."),
            Card("Misread Source", "The source is real, but the model read it wrong."),
        ), art["hallucination_types"], "", "", "Not every wrong answer is a hallucination.", (PURPLE, BLUE, AMBER, TEAL)),
         Pair("course-assets/hallucination/hallucination-types-v2.jpg", "course-assets/hallucination/avoid-traps-3-hallucination-types.jpg")),
        (CardBoard("rag-limits", "How RAG Works", (
            Card("Retrieve", "The system finds information connected to your question."),
            Card("Add to Context", "The retrieved material joins the information AI can use."),
            Card("Generate", "The model uses that material while it writes the answer."),
        ), art["rag"], "", "", "RAG gives AI more to read. It does not guarantee truth.", (PURPLE, BLUE, TEAL)),
         Pair("course-assets/training-bias/training-bias-rag.jpg", "course-assets/training-bias/avoid-traps-8a-rag.jpg")),
        (CardBoard("bias-mechanisms", "How Skewed Data Distorts the Picture", (
            Card("Defaults", "Common cases appear often, so the model treats them as the standard answer."),
            Card("Blind Spots", "Rare cases barely appear, so the model learns less about them."),
            Card("Wrong Patterns", "A clue works during training, so the model learns the clue instead of the concept."),
        ), art["bias_mechanisms"], "", "", "The model repeats the shape of its data.", (PURPLE, BLUE, AMBER)),
         Pair("course-assets/training-bias/training-bias-how-bias-happens.jpg", "course-assets/training-bias/avoid-traps-6-bias-mechanisms.jpg")),
        (CardBoard("bias-questions", "Three Questions That Reveal Bias", (
            Card("Ask What’s Missing", "“What’s missing from this answer?”"),
            Card("Ask for Exceptions", "“Show me examples that don’t fit the pattern you just gave.”"),
            Card("Remove the Famous", "“Answer again, leaving out the most famous examples.”"),
        ), art["bias_questions"], "", "", "The model often has the rest of the picture. It just doesn’t lead with it.", (PURPLE, BLUE, AMBER)),
         Pair("course-assets/training-bias/training-bias-questions-to-ask.jpg", "course-assets/training-bias/avoid-traps-7-bias-questions.jpg")),
        (CardBoard("document-moves", "", (
            Card("Name the Section", "Use the document’s own headings and keywords."),
            Card("Ask One Thing", "Give retrieval one clear target at a time."),
            Card("Share What Matters", "Paste the exact passage or upload only the relevant section."),
            Card("Ask for the Quote", "Ask AI to quote the exact passage, then compare it with the original."),
        ), art["document_moves"], "", "", "Make the right passages easier to find.", (PURPLE, BLUE, TEAL, AMBER)),
         Pair("course-assets/document-trap/document-trap-moves-v2.jpg", "course-assets/document-trap/avoid-traps-11-document-moves.jpg")),
        *support_trap_card_specs(art),
        (CardBoard("fake-checks", "Three Ways to Check a Clip.", (
            Card("Source", "Who posted it? Do they have a reason and a way to know?"),
            Card("Context", "When was this recorded? What did the speaker say before and after this part?"),
            Card("Corroboration", "Can an independent source confirm the same event or claim?"),
        ), art["fake_checks"], "", "", "Verify somewhere the sender does not control.", (PURPLE, BLUE, TEAL)),
         Pair("course-assets/fake-trap/fake-trap-checks.jpg", "course-assets/fake-trap/avoid-traps-25-fake-checks.jpg")),
    )
    for board, pair in cards:
        rendered = (
            render_card_board_with_panel_order(board, (0, 2, 1))
            if board.key == "rag-limits"
            else render_card_board(board)
        )
        save_pair(rendered, pair)

    flows = (
        (FlowBoard("document-flow", "", (
            Card("Split", "Break the long document into smaller pieces."),
            Card("Search", "Look for pieces that match the question by keywords and meaning."),
            Card("Load", "Put the selected pieces into the context window for AI to use."),
        ), art["document_flow"], "", "", (PURPLE, BLUE, TEAL), takeaway="Search decides which parts reach the answer."),
         Pair("course-assets/document-trap/document-trap-flow-v2.jpg", "course-assets/document-trap/avoid-traps-9-document-flow.jpg")),
    )
    for board, pair in flows:
        save_pair(render_flow_board(board), pair)

    stale = ChatBoard("stale", "Stale Information in Real Life", (
        Turn("YOU", "What about “Cooper Flagg is an amazing basketball player for the Dallas Mavericks”?"),
        Turn("AI", "One flag: is Cooper Flagg actually on the Mavericks? I believe he was drafted by a different team. You should verify that."),
        Turn("YOU", "Search the web and check the date. Was he the first pick in the 2025 NBA draft?"),
        Turn("AI", "Yes. Dallas selected Cooper Flagg with the first pick in 2025. My earlier answer relied on older information."),
    ), "When the date matters, verify with a current source.")
    save_pair(render_chat(stale), Pair("course-assets/training-bias/training-bias-stale.jpg", "course-assets/training-bias/avoid-traps-8-stale.jpg"))

    comparisons = (
        ("Supportive Words versus Support", "“I’ve been eating lunch alone for like two weeks.”", (
            CompareSide("PERSON", "Your Older Sister", "“Come sit with me and Jess tomorrow. We’re at the table by the windows.”",
                        (("HEARD YOU", "And did something."), ("TOMORROW", "She will look for you."), ("CHANGED", "Tomorrow’s lunch.")), BLUE),
            CompareSide("AI", "The Chatbot", "“I’m sorry. Eating alone can feel isolating. Would you like strategies for connecting with classmates?”",
                        (("FOUND", "Caring words."), ("TOMORROW", "It cannot show up."), ("CHANGED", "Nothing outside the chat.")), AMBER),
        ), "scripts/video/assets/editorial-avoid-traps/comparisons/support-words-vs-action.png", "Supportive language is not the same as support.",
         Pair("course-assets/support-trap/support-trap-comparison-v2.jpg", "course-assets/support-trap/avoid-traps-19-support-comparison.jpg")),
    )
    render_fake_trap_comparison_boards()
    save_fake_motives_board()
    for title, scenario, sides, source, takeaway, pair in comparisons:
        save_pair(render_comparison(title, scenario, sides, source, takeaway), pair)

if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "support-trap":
        render_support_trap_boards()
    elif sys.argv[1:] == ["fake-comparison"]:
        render_fake_trap_comparison_boards()
    elif sys.argv[1:] == ["fake-motives"]:
        save_fake_motives_board()
    else:
        main()
