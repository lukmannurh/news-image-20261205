#!/usr/bin/env python3
"""Render the news-image-20261205 entry: a one-page newspaper front page.

Every pixel is drawn with Pillow from the DejaVu fonts on the system.
No network, no downloaded assets, no image generator: all text is real
rendered text, so nothing can come out garbled.

Subject: the world news of Saturday 5 December 2026, as reported that
day. Seven stories: the F-16 down near the Strait of Hormuz leads, with
a schematic map of the strait; then the Fort Hood firing-squad
execution, the Reko Diq gold-mine attack in Pakistan, Russian strikes
on Ukraine, Gambia's presidential vote, Bitcoin's slide to $41,399,
and the MI6 chief's warning on AI.

Run:  python3 draw_news.py [output-path]
Default output is entry.png next to this script. The output is fully
deterministic: run it twice and the bytes are identical.
"""

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W = 1024
EDGE = 34
PAPER = (247, 243, 231)
INK = (18, 18, 18)
RED = (163, 18, 18)
GREY = (86, 86, 86)
TEXT = (42, 42, 42)
RULE = (122, 112, 96)
SEA = (198, 220, 232)
LAND = (232, 222, 196)

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")


def font(name, size):
    return ImageFont.truetype(str(FONT_DIR / name), size)


F = {
    "title": font("DejaVuSerif-Bold.ttf", 62),
    "dateline": font("DejaVuSans-Bold.ttf", 27),
    "strapline": font("DejaVuSans.ttf", 16),
    "tag": font("DejaVuSans-Bold.ttf", 17),
    "head": font("DejaVuSerif-Bold.ttf", 40),
    "deck": font("DejaVuSans.ttf", 21),
    "cell_tag": font("DejaVuSans-Bold.ttf", 16),
    "cell_head": font("DejaVuSerif-Bold.ttf", 24),
    "cell_body": font("DejaVuSans.ttf", 18),
    "map_tag": font("DejaVuSans-Bold.ttf", 14),
    "map_text": font("DejaVuSans-Bold.ttf", 16),
    "map_note": font("DejaVuSans.ttf", 13),
    "foot": font("DejaVuSans.ttf", 15),
}


def fit_lines(d, text, fnt, width):
    """Greedy word wrap: lines that fit inside width pixels."""
    out, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if d.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def paint_lines(d, lines, fnt, x, y, step, fill=INK, centre=False, span=0):
    """Paint wrapped lines top to bottom; returns y below the last line."""
    for line in lines:
        lx = x + (span - d.textlength(line, font=fnt)) // 2 if centre else x
        d.text((lx, y), line, font=fnt, fill=fill)
        y += step
    return y


def rule(d, y, weight=2, colour=INK):
    d.line([(EDGE, y), (W - EDGE, y)], fill=colour, width=weight)


LEAD = {
    "tag": "LEAD  \u2022  STRAIT OF HORMUZ",
    "head": "U.S. jet down off Hormuz",
    "deck": (
        "An F-16 crashes near the Strait of Hormuz and its pilot is "
        "rescued in good shape. Iran\u2019s Revolutionary Guard says five "
        "tankers were hit \u2014 a claim not verified \u2014 as the U.S. "
        "investigates what brought the jet down."
    ),
}

CELLS = [
    {
        "tag": "FORT HOOD, TEXAS",
        "head": "Army executes Fort Hood gunman by firing squad",
        "body": (
            "Nidal Hasan, who killed 13 people in 2009, is shot Saturday "
            "after the Supreme Court twice refuses a stay. The first U.S. "
            "military execution since 1945."
        ),
    },
    {
        "tag": "PAKISTAN",
        "head": "Eight killed, 30 taken hostage at gold mine",
        "body": (
            "Separatists storm Barrick\u2019s Reko Diq site in Balochistan. "
            "Australians and South Africans are among the dead; the "
            "Balochistan Liberation Front claims the attack."
        ),
    },
    {
        "tag": "UKRAINE",
        "head": "Russian strikes kill 12; dam targeted",
        "body": (
            "Attacks across Ukraine kill at least 12 people, Reuters "
            "reports, and a key dam on the Dnipro is hit as allies press "
            "Moscow to set a date for talks."
        ),
    },
    {
        "tag": "GAMBIA",
        "head": "Gambians vote, marbles in the drum",
        "body": (
            "Voters drop marbles into metal drums to choose their next "
            "president. Incumbent Adama Barrow seeks a third term."
        ),
    },
    {
        "tag": "MARKETS",
        "head": "Bitcoin slides to $41,399",
        "body": (
            "The coin falls about 14% in a day, near its lowest in three "
            "years, as AI and quantum fears shake crypto. The Nasdaq "
            "drops 2.4%."
        ),
    },
    {
        "tag": "LONDON",
        "head": "MI6 chief warns of \u2018catastrophic\u2019 AI risks",
        "body": (
            "Britain\u2019s spy chief warns artificial intelligence brings "
            "potentially catastrophic risks and calls for crisis hotlines "
            "with China."
        ),
    },
]


def paint_strait_map(d, x, y, w, h):
    """Schematic map of the Strait of Hormuz (labelled, not to scale).

    Sea fills the box; Iran is the land band across the top, Oman the
    land band along the bottom, and the strait is the narrow blue
    channel between them, with the shipping lane dashed in red.
    """
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    d.rectangle([x + 1, y + 1, x + w - 1, y + h - 1], fill=SEA)
    # Iran: land band across the top, dipping down around the strait.
    d.polygon([(x, y), (x + w, y), (x + w, y + 44),
               (x + 208, y + 44), (x + 192, y + 70), (x + 142, y + 70),
               (x + 126, y + 44), (x, y + 44)], fill=LAND)
    # Oman: land band along the bottom, rising up around the strait.
    d.polygon([(x, y + h), (x + w, y + h), (x + w, y + h - 40),
               (x + 222, y + h - 40), (x + 206, y + h - 66),
               (x + 158, y + h - 66), (x + 142, y + h - 40),
               (x, y + h - 40)], fill=LAND)
    # The strait channel between the two coasts.
    d.polygon([(x + 142, y + 70), (x + 192, y + 70),
               (x + 206, y + h - 66), (x + 158, y + h - 66)],
              fill=SEA, outline=(120, 160, 185))
    # Shipping lane through the strait, dashed red.
    for i in range(6):
        t0 = i / 6
        t1 = (i + 0.5) / 6
        ax = x + 168 + (186 - 168) * t0
        ay = y + 74 + (h - 70 - 74) * t0
        bx = x + 168 + (186 - 168) * t1
        by = y + 74 + (h - 70 - 74) * t1
        d.line([(ax, ay), (bx, by)], fill=RED, width=3)
    # Where the jet went down: a red X in the strait, labels to its right.
    cx, cy = x + 172, y + 108
    d.line([(cx - 9, cy - 9), (cx + 9, cy + 9)], fill=RED, width=4)
    d.line([(cx - 9, cy + 9), (cx + 9, cy - 9)], fill=RED, width=4)
    d.ellipse([cx - 15, cy - 15, cx + 15, cy + 15], outline=RED, width=2)
    tag = F["map_tag"]
    d.text((x + 10, y + 8), "SCHEMATIC MAP \u2014 NOT TO SCALE",
           font=tag, fill=RED)
    mt = F["map_text"]
    d.text((x + 12, y + 26), "IRAN", font=mt, fill=INK)
    d.text((x + w - 62, y + h - 34), "OMAN", font=mt, fill=INK)
    note = F["map_note"]
    d.text((x + 12, y + 88), "STRAIT OF", font=note, fill=INK)
    d.text((x + 12, y + 104), "HORMUZ", font=note, fill=INK)
    d.text((x + 194, y + 98), "F-16 DOWN", font=tag, fill=RED)
    d.text((x + 194, y + 114), "PILOT RESCUED", font=tag, fill=RED)


def paint_masthead(d):
    y = 26
    name = "THE WORLD TODAY"
    fnt = F["title"]
    d.text(((W - d.textlength(name, font=fnt)) // 2, y), name,
           font=fnt, fill=INK)
    y += 74
    rule(d, y, weight=3)
    y += 10
    day = "SATURDAY,  5  DECEMBER  2026"
    fnt = F["dateline"]
    d.text(((W - d.textlength(day, font=fnt)) // 2, y), day,
           font=fnt, fill=RED)
    y += 34
    strap = "SEVEN STORIES FROM AROUND THE WORLD  \u2022  ONE DAY IN FULL"
    fnt = F["strapline"]
    d.text(((W - d.textlength(strap, font=fnt)) // 2, y), strap,
           font=fnt, fill=GREY)
    y += 22
    rule(d, y, weight=3)
    return y


def paint_lead(d, top):
    y = top + 14
    start = y
    text_w = 600
    d.text((EDGE, y), LEAD["tag"], font=F["tag"], fill=RED)
    y += 24
    lines = fit_lines(d, LEAD["head"], F["head"], text_w)
    y = paint_lines(d, lines, F["head"], EDGE, y, 43)
    y += 4
    lines = fit_lines(d, LEAD["deck"], F["deck"], text_w)
    y = paint_lines(d, lines, F["deck"], EDGE, y, 26, fill=TEXT)
    bottom = max(y, start + 200)
    paint_strait_map(d, 668, start + 4, 322, 196)
    y = bottom + 14
    rule(d, y)
    return y


def paint_cells(d, top):
    y = top + 12
    first = y
    col_w = 466
    gap_x = 24
    row_h = 168
    gap_y = 10
    for i, cell in enumerate(CELLS):
        col, row = i % 2, i // 2
        cx = EDGE + col * (col_w + gap_x)
        cy = first + row * (row_h + gap_y)
        if col == 0:
            d.line([(cx, cy), (cx + col_w, cy)], fill=RULE, width=1)
        d.text((cx, cy + 8), cell["tag"], font=F["cell_tag"], fill=RED)
        lines = fit_lines(d, cell["head"], F["cell_head"], col_w)
        ly = paint_lines(d, lines, F["cell_head"], cx, cy + 32, 29)
        lines = fit_lines(d, cell["body"], F["cell_body"], col_w)
        paint_lines(d, lines, F["cell_body"], cx, ly + 4, 24, fill=TEXT)
    return first + 3 * row_h + 2 * gap_y


def paint_footer(d, y):
    y += 8
    rule(d, y)
    line = "All events reported on Saturday 5 December 2026  \u2022  Wire reports"
    fnt = F["foot"]
    d.text(((W - d.textlength(line, font=fnt)) // 2, y + 10), line,
           font=fnt, fill=GREY)


def build(out_path):
    img = Image.new("RGB", (W, W), PAPER)
    d = ImageDraw.Draw(img)

    # Double frame around the page.
    d.rectangle([10, 10, W - 11, W - 11], outline=INK, width=2)
    d.rectangle([16, 16, W - 17, W - 17], outline=INK, width=1)

    y = paint_masthead(d)
    y = paint_lead(d, y)
    y = paint_cells(d, y)
    paint_footer(d, y)

    out = Path(out_path)
    img.save(out, format="PNG")
    print(f"wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else "entry.png")
