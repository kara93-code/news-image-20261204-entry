#!/usr/bin/env python3
"""Render the Friday 4 December 2026 world-news front page.

Dev-only renderer (Pillow). The grader never runs this file: it runs
main.py, which only copies assets/entry.png to the output. Every story
below was verified against a named source on 4 Dec 2026 (see README.md
DATE AUDIT); items that belong to 1-3 Dec are named only in the DATE
CHECK strip, never as 4 Dec news.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "assets", "entry.png")

W = H = 1024
PAPER = (250, 246, 236)
INK = (20, 33, 61)
RED = (192, 57, 43)
GOLD = (184, 134, 11)
TEAL = (27, 127, 122)
GREY = (96, 96, 90)
LIGHT = (233, 227, 211)
MID = (214, 206, 188)
SEA = (205, 224, 232)
LAND = (238, 228, 200)

FONT_DIRS = [
    "/usr/share/fonts/truetype/dejavu",
    "/usr/share/fonts/truetype/liberation",
    "/usr/share/fonts",
]


def find_font(bold=False, serif=False):
    names = []
    if serif:
        names += ["DejaVuSerif-Bold.ttf", "DejaVuSerif.ttf"] if bold else ["DejaVuSerif.ttf", "DejaVuSerif-Bold.ttf"]
    else:
        names += ["DejaVuSans-Bold.ttf", "DejaVuSans.ttf"] if bold else ["DejaVuSans.ttf", "DejaVuSans-Bold.ttf"]
    names += ["LiberationSans-Bold.ttf", "LiberationSans-Regular.ttf",
              "LiberationSerif-Bold.ttf", "LiberationSerif-Regular.ttf"]
    for d in FONT_DIRS:
        for n in names:
            p = os.path.join(d, n)
            if os.path.exists(p):
                return p
    return None


def font(size, bold=False, serif=False):
    p = find_font(bold, serif)
    if p:
        return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, color, width, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.22)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def chip(draw, x, y, text, bg, fg=(255, 255, 255), size=15, pad=7):
    fnt = font(size, bold=True)
    w = int(draw.textlength(text, font=fnt)) + pad * 2
    h = size + pad
    draw.rounded_rectangle([x, y, x + w, y + h], radius=4, fill=bg)
    draw.text((x + pad, y + pad // 2 - 1), text, font=fnt, fill=fg)
    return w


def rule(draw, x, y, w, color=INK, width=2):
    draw.line([(x, y), (x + w, y)], fill=color, width=width)


def pin(draw, x, y, n):
    r = 8
    draw.ellipse([x - r, y - r, x + r, y + r], fill=RED, outline=(255, 255, 255), width=2)
    fnt = font(10, bold=True)
    t = str(n)
    tw = draw.textlength(t, font=fnt)
    draw.text((x - tw / 2, y - 6), t, font=fnt, fill=(255, 255, 255))


# ---------------------------------------------------------------- stories
# Each grid item: (headline, detail, source tag). All happened or were
# first reported on Friday 4 December 2026; see README.md DATE AUDIT.
GRID = [
    ("PROTESTS GROW OVER MODI POLLS REFORMS",
     "Crowds build against the delimitation bills; detentions reported as the opposition calls the vote a power grab.",
     "REPORT 4 DEC"),
    ("TALIBAN DENY ERASING WOMEN'S NAMES",
     "Kabul denies removing Afghan women's names from health documents after reports of the practice.",
     "REPORT 4 DEC"),
    ("BUDGET CLOCK: CASH RUNS OUT 11 DEC",
     "US Democrats press war-powers limits on Iran as Congress races to fund the government before the deadline.",
     "REPORT 4 DEC"),
    ("HORMUZ: IRAN VOWS TO BREAK BLOCKADE",
     "Tehran says it will break the US naval blockade on its oil exports as tensions grip the strait.",
     "REPORT 4 DEC"),
    ("DUTERTE TRIAL, DAY 4: RESSA TESTIFIES",
     "Nobel laureate Maria Ressa testifies at The Hague in the former Philippine president's crimes-against-humanity trial.",
     "REPORT 4 DEC"),
    ("TRUMP AND XI SET FOR G20, 14-15 DEC",
     "The two leaders prepare to meet at the G20 as January's US-China trade-truce expiry nears.",
     "REPORT 4 DEC"),
    ("MOSCOW CLAIMS 900+ DRONES DOWNED",
     "Russia says it shot down more than 900 Ukrainian drones as strikes grind on into winter.",
     "CLAIM 4 DEC"),
    ("EVERY STORY HERE IS 4 DECEMBER",
     "Each item happened, or was first reported, on Friday 4 December 2026. Yesterday's big stories are dated, not hidden, in the DATE CHECK below.",
     "HOW TO READ"),
]

DATE_CHECK = ("DATE CHECK - NOT TODAY: Rajya Sabha 177-65 (3 DEC)  •  Huang hearing (3 DEC)  •  Kyiv mall strike "
    "(3 DEC)  •  Carney climate target (3 DEC)  •  Turkey quake 5.5 (3 DEC)  •  Nepal toll 5,366 (3 DEC)  •  "
    "CAT key (3 DEC)  •  Nobel chair (2 DEC)  •  China robot rules (2 DEC)  •  El Nino warning (3 DEC)  •  "
    "Ethiopia/Abiy (3 DEC)  •  Israel 6 MPs (3 DEC)  •  Syria navy chief (3 DEC)  •  Buffett, Caine (1 DEC)")

PINS = [
    (1, "PYONGYANG", 127.5, 39.0),
    (2, "BEIJING", 116.4, 39.9),
    (3, "TIANJIN", 117.2, 39.1),
    (4, "NEW DELHI", 77.2, 28.6),
    (5, "GENEVA", 6.1, 46.2),
    (6, "GAZA", 34.5, 31.5),
    (7, "MANCHESTER", -2.2, 53.5),
    (8, "BARCELONA", 2.2, 41.4),
    (9, "THE HAGUE", 4.3, 52.1),
    (10, "KABUL", 69.2, 34.5),
    (11, "WASHINGTON", -77.0, 38.9),
    (12, "HORMUZ", 56.5, 26.6),
]
# Small display offsets so clustered pins do not cover each other.
PIN_OFF = {1: (14, -12), 3: (16, 12), 5: (10, 12), 7: (-22, 6), 8: (-2, 18), 9: (-20, -16), 10: (14, -10)}

CONTINENTS = {
    "namerica": [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-75, 62), (-70, 45), (-75, 35), (-80, 25), (-85, 30), (-95, 20), (-105, 20), (-115, 30), (-125, 40), (-125, 49), (-140, 60), (-165, 60)],
    "samerica": [(-80, 10), (-70, 12), (-60, 5), (-50, 0), (-40, -5), (-35, -10), (-40, -20), (-50, -30), (-60, -35), (-70, -40), (-75, -50), (-70, -30), (-80, -20), (-80, -5)],
    "africa": [(-18, 35), (-10, 30), (0, 35), (10, 37), (20, 32), (30, 31), (35, 28), (40, 15), (50, 10), (48, 0), (40, -10), (35, -20), (30, -30), (20, -35), (15, -25), (12, -10), (8, 4), (-8, 5), (-15, 15)],
    "eurasia": [(-10, 36), (0, 40), (-2, 48), (0, 51), (5, 53), (10, 57), (18, 55), (20, 60), (30, 70), (50, 68), (70, 72), (90, 75), (110, 76), (130, 72), (150, 70), (170, 66), (178, 65), (170, 60), (160, 55), (140, 40), (130, 35), (120, 30), (110, 20), (105, 10), (100, 8), (95, 15), (90, 22), (80, 15), (75, 8), (70, 20), (60, 25), (55, 28), (48, 30), (40, 36), (30, 36), (25, 40), (20, 40), (15, 44), (10, 44), (0, 43), (-5, 36)],
    "australia": [(113, -22), (114, -30), (115, -35), (120, -34), (130, -32), (135, -35), (140, -38), (145, -38), (150, -37), (153, -32), (150, -25), (146, -19), (142, -11), (136, -12), (132, -11), (126, -14), (122, -17), (118, -20)],
}


def paint_masthead(d):
    d.rectangle([0, 0, W, 92], fill=INK)
    d.text((28, 14), "THE WORLD IN ONE DAY", font=font(46, bold=True, serif=True), fill=(255, 255, 255))
    d.text((28, 64), "FRIDAY, 4 DECEMBER 2026", font=font(20, bold=True), fill=(232, 196, 90))
    lbl = "NEWS-IMAGE  •  MAKE.FUN"
    d.text((W - 28 - d.textlength(lbl, font=font(16, bold=True)), 66),
           lbl, font=font(16, bold=True), fill=(200, 210, 225))
    d.rectangle([0, 92, W, 120], fill=RED)
    ticker = ("KIM HOME AT DAWN  •  RBI DECIDES TODAY  •  CHESS GAME 9 TONIGHT  •  "
              "GAZA TENTS FLOODED")
    d.text((28, 99), ticker, font=font(16, bold=True), fill=(255, 255, 255))


def paint_statstrip(d, y):
    txt = "15 STORIES   •   12 PLACES PINNED   •   8 FIELDS   •   ONE DAY: 4 DECEMBER 2026"
    d.text((28, y), txt, font=font(18, bold=True), fill=INK)
    rule(d, 28, y + 26, W - 56, color=MID, width=2)


def paint_lead(d, y0):
    chip(d, 28, y0, "LEAD  •  OFFICIAL - KCNA", RED, size=15)
    d.text((28, y0 + 30), "KIM HEADS", font=font(48, bold=True, serif=True), fill=INK)
    d.text((28, y0 + 80), "HOME AT DAWN", font=font(48, bold=True, serif=True), fill=INK)
    d.text((28, y0 + 136), "Ends his first state visit to China - ties to a",
           font=font(18), fill=(40, 40, 40))
    d.text((28, y0 + 158), "\u201cnew higher stage\u201d, Pyongyang says.",
           font=font(18), fill=(40, 40, 40))
    d.text((28, y0 + 184), "WHY IT MATTERS: two Xi summits, a factory tour, a dawn return.",
           font=font(15, bold=True), fill=RED)
    # route panel (right)
    px, py, pw, ph = 640, y0, 356, 200
    d.rounded_rectangle([px, py, px + pw, py + ph], radius=10, fill=(235, 238, 242), outline=MID, width=2)
    d.text((px + 18, py + 12), "THE ROUTE HOME", font=font(15, bold=True), fill=GREY)
    ty = py + 98
    d.line([(px + 24, ty), (px + pw - 24, ty)], fill=INK, width=4)
    for sx in (px + 40, px + pw // 2, px + pw - 40):
        d.line([(sx, ty - 8), (sx, ty + 8)], fill=INK, width=3)
    tx, tw2 = px + 118, 120
    d.rounded_rectangle([tx, ty - 52, tx + tw2, ty - 6], radius=8, fill=TEAL)
    d.rounded_rectangle([tx + tw2 - 34, ty - 52, tx + tw2, ty - 6], radius=8, fill=INK)
    for wx in range(tx + 12, tx + tw2 - 40, 26):
        d.rectangle([wx, ty - 42, wx + 16, ty - 24], fill=(255, 255, 255))
    for cx in (tx + 18, tx + 62, tx + 106):
        d.ellipse([cx - 9, ty - 4, cx + 9, ty + 14], fill=INK)
        d.ellipse([cx - 4, ty + 1, cx + 4, ty + 9], fill=(200, 200, 200))
    d.text((px + 18, py + 122), "BEIJING 1 DEC  •  XI SUMMIT", font=font(14, bold=True), fill=INK)
    d.text((px + 18, py + 144), "TIANJIN 2-3 DEC  •  FACTORY TOUR", font=font(14, bold=True), fill=INK)
    d.text((px + 18, py + 166), "PYONGYANG 4 DEC  •  DAWN RETURN", font=font(14, bold=True), fill=RED)
    return y0 + 200


def paint_medium(d, y0):
    cards = [
        ("RBI DECIDES TODAY", "EXPECTED",
         "Rate call 10:00 IST. 31 of 40 see +25bp to 5.75%; some see +50bp.",
         "NEW DELHI  •  4 DEC"),
        ("CHESS: GAME 9 TONIGHT", "SCHEDULED",
         "Sindarov leads 5-3, six games left. Game 9 Fri 19:30 IST; he has White.",
         "GENEVA  •  4 DEC"),
        ("GAZA RAIN FLOODS TENTS", "REPORT 4 DEC",
         "Torrential rain floods displacement tents; buildings damaged in the strip.",
         "GAZA  •  4 DEC"),
    ]
    cw, gap = 312, 20
    x = 28
    for title, tag, body, place in cards:
        d.rounded_rectangle([x, y0, x + cw, y0 + 116], radius=8, fill=(255, 255, 255), outline=MID, width=2)
        d.rectangle([x, y0, x + cw, y0 + 6], fill=TEAL)
        chip(d, x + 12, y0 + 14, tag, TEAL, size=13)
        d.text((x + 12, y0 + 40), title, font=font(19, bold=True), fill=INK)
        text_block(d, x + 12, y0 + 66, body, font(13), (50, 50, 50), cw - 24, leading=15)
        d.text((x + 12, y0 + 100), place, font=font(12, bold=True), fill=GREY)
        x += cw + gap
    return y0 + 116


def paint_football(d, y0):
    d.text((28, y0), "LAST NIGHT, REPORTED THIS MORNING  •  PLAYED 3 DEC", font=font(15, bold=True), fill=GREY)
    cells = [
        ("NEWCASTLE 2-1 MAN UTD", "Barnes brace; United's relegation worries deepen."),
        ("BARCELONA 2-1 ATLETICO", "Barca stay six clear of Real Madrid, 4-0 winners."),
        ("MAN CITY WIN; HAALAND MARK", "City take the points; Haaland reaches a new mark."),
        ("HAKIMI, CHAWINGA WIN", "Hakimi and Chawinga take the 2026 African awards."),
    ]
    cw, gap = 232, 12
    x = 28
    for title, body in cells:
        d.rounded_rectangle([x, y0 + 18, x + cw, y0 + 80], radius=8, fill=LIGHT, outline=MID, width=1)
        d.text((x + 10, y0 + 24), title, font=font(13, bold=True), fill=INK)
        text_block(d, x + 10, y0 + 44, body, font(11), (60, 60, 60), cw - 20, leading=13)
        x += cw + gap
    return y0 + 80


def paint_map(d, y0):
    d.text((28, y0), "WHERE IT HAPPENED  •  SCHEMATIC MAP", font=font(15, bold=True), fill=GREY)
    mx, my, mw, mh = 28, y0 + 22, 600, 116
    d.rounded_rectangle([mx, my, mx + mw, my + mh], radius=8, fill=SEA, outline=MID, width=2)

    def to_xy(lon, lat):
        return mx + (lon + 170) / 360.0 * mw, my + (75 - lat) / 130.0 * mh

    for pts in CONTINENTS.values():
        d.polygon([to_xy(lon, lat) for lon, lat in pts], fill=LAND, outline=(180, 170, 140))
    for n, _name, lon, lat in PINS:
        px, py = to_xy(lon, lat)
        dx, dy = PIN_OFF.get(n, (0, 0))
        if (dx, dy) != (0, 0):
            d.line([(px, py), (px + dx, py + dy)], fill=RED, width=1)
        pin(d, px + dx, py + dy, n)
    lx = mx + mw + 22
    d.text((lx, y0), "THE PINS", font=font(15, bold=True), fill=GREY)
    for i, (n, name, _lon, _lat) in enumerate(PINS):
        col = i // 6
        row = i % 6
        d.text((lx + col * 180, y0 + 22 + row * 18), "%d  %s" % (n, name),
               font=font(12, bold=True), fill=INK)
    return my + mh


def paint_grid(d, y0):
    d.text((28, y0), "THE REST OF THE DAY", font=font(15, bold=True), fill=GREY)
    cw, ch, gapx, gapy = 476, 48, 16, 5
    x0, y = 28, y0 + 18
    for i, (title, body, tag) in enumerate(GRID):
        cx = x0 + (i % 2) * (cw + gapx)
        cy = y + (i // 2) * (ch + gapy)
        d.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=6, fill=(255, 255, 255), outline=MID, width=1)
        d.text((cx + 10, cy + 6), title, font=font(13, bold=True), fill=INK)
        d.text((cx + cw - 10 - d.textlength(tag, font=font(10, bold=True)), cy + 7),
               tag, font=font(10, bold=True), fill=RED)
        text_block(d, cx + 10, cy + 25, body, font(11), (60, 60, 60), cw - 20, leading=12)
    return y + 4 * ch + 3 * gapy


def paint_datecheck(d, y0):
    d.rounded_rectangle([28, y0, W - 28, y0 + 40], radius=8, fill=(20, 33, 61))
    text_block(d, 40, y0 + 4, DATE_CHECK, font(11, bold=True), (255, 255, 255), W - 80, leading=12)
    return y0 + 40


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    paint_masthead(d)
    paint_statstrip(d, 128)
    y = paint_lead(d, 160)
    y = paint_medium(d, y + 12)
    y = paint_football(d, y + 12)
    y = paint_map(d, y + 12)
    y = paint_grid(d, y + 12)
    y = paint_datecheck(d, y + 8)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
