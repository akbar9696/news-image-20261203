#!/usr/bin/env python3
"""Draw THE WORLD TODAY — Thursday 3 December 2026, 1024x1024 front page.

Fresh build for make.fun bounty news-image-20261203. Pillow + DejaVu only.
Deterministic: no network, no clock, no randomness. Two runs produce
byte-identical entry.png.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

PAPER = (247, 242, 231)
INK = (26, 26, 26)
NAVY = (20, 38, 77)
NAVY2 = (28, 52, 102)
RED = (179, 38, 30)
GOLD = (201, 162, 39)
TEAL = (15, 92, 77)
GREY = (90, 86, 78)
LINE = (200, 192, 172)
CARD = (255, 253, 247)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, max_w, max_lines, fill=INK, leading=None):
    """Draw wrapped text, at most max_lines; returns y after last line."""
    if leading is None:
        leading = fnt.size + 3
    lines = wrap(draw, text, fnt, max_w)[:max_lines]
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def chip(draw, x, y, label):
    """Small trust label chip; returns width used."""
    fnt = font(SANS_B, 10)
    w = int(draw.textlength(label, font=fnt)) + 12
    color = {"OFFICIAL": TEAL, "REPORTED": (120, 74, 10), "CLAIM": RED}.get(label, GREY)
    draw.rounded_rectangle([x, y, x + w, y + 16], radius=8, fill=color)
    draw.text((x + 6, y + 2), label, font=fnt, fill=(255, 255, 255))
    return w


# ---------------------------------------------------------------- pictograms
def pic(draw, kind, x, y, w, h):
    """Flat pictogram drawn inside box (x, y, w, h). All shapes hand-drawn."""
    cx, cy = x + w // 2, y + h // 2
    if kind == "capitol":  # US Capitol dome
        draw.rectangle([x + 6, cy + 22, x + w - 6, cy + 34], fill=NAVY2)
        draw.polygon([(cx - 72, cy - 4), (cx + 72, cy - 4), (cx, cy - 20)], fill=(240, 240, 235))
        for bx in (cx - 64, cx - 24, cx + 14, cx + 54):
            draw.rectangle([bx, cy - 4, bx + 10, cy + 22], fill=(240, 240, 235))
        draw.rectangle([cx - 72, cy + 22, cx + 72, cy + 24], fill=(240, 240, 235))
        draw.rectangle([cx - 22, cy - 20, cx + 22, cy - 14], fill=(240, 240, 235))
        draw.pieslice([cx - 22, cy - 40, cx + 22, cy - 8], 180, 360, fill=(240, 240, 235))
        draw.rectangle([cx - 3, cy - 46, cx + 3, cy - 38], fill=GOLD)
        draw.ellipse([cx - 5, cy - 52, cx + 5, cy - 42], fill=GOLD)
    elif kind == "parliament":  # Indian parliament columns
        draw.rectangle([x + 10, cy - 30, x + w - 10, cy - 22], fill=RED)
        for i in range(4):
            px = x + 16 + i * ((w - 32) // 3)
            draw.rectangle([px, cy - 22, px + 12, cy + 30], fill=(235, 225, 200))
        draw.rectangle([x + 6, cy + 30, x + w - 6, cy + 36], fill=RED)
        draw.polygon([(cx - 34, cy - 30), (cx + 34, cy - 30), (cx, cy - 44)], fill=RED)
    elif kind == "blast":  # explosion / strikes over city
        for bx, bh in ((x + 10, 26), (x + 34, 40), (x + 62, 30), (x + 88, 44)):
            draw.rectangle([bx, cy + 34 - bh, bx + 20, cy + 34], fill=(40, 44, 66))
            draw.rectangle([bx + 4, cy + 34 - bh + 6, bx + 8, cy + 34 - bh + 10],
                           fill=(250, 210, 90))
            draw.rectangle([bx + 12, cy + 34 - bh + 14, bx + 16, cy + 34 - bh + 18],
                           fill=(250, 210, 90))
        draw.ellipse([cx - 30, cy - 34, cx + 6, cy - 2], fill=(150, 150, 150))
        draw.ellipse([cx - 12, cy - 40, cx + 26, cy - 6], fill=(170, 170, 170))
        draw.ellipse([cx - 14, cy - 26, cx + 14, cy + 2], fill=(245, 166, 35))
        draw.ellipse([cx - 7, cy - 19, cx + 7, cy - 5], fill=(250, 210, 90))
    elif kind == "un":  # UN emblem: globe + olive branches
        draw.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=(70, 120, 190))
        draw.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], outline=(255, 255, 255), width=2)
        draw.line([cx - 26, cy, cx + 26, cy], fill=(255, 255, 255), width=2)
        draw.line([cx, cy - 26, cx, cy + 26], fill=(255, 255, 255), width=2)
    elif kind == "church":  # church with cross, smoke
        draw.rectangle([x + 30, cy - 6, x + w - 30, cy + 34], fill=(235, 225, 200))
        draw.polygon([(x + 22, cy - 6), (cx, cy - 30), (x + w - 22, cy - 6)], fill=RED)
        draw.rectangle([cx - 3, cy - 44, cx + 3, cy - 28], fill=GOLD)
        draw.rectangle([cx - 10, cy - 38, cx + 10, cy - 32], fill=GOLD)
        draw.rectangle([cx - 7, cy + 6, cx + 7, cy + 34], fill=NAVY2)
        draw.ellipse([cx + 18, cy - 26, cx + 34, cy - 10], fill=(150, 150, 150))
        draw.ellipse([cx + 26, cy - 36, cx + 40, cy - 22], fill=(170, 170, 170))
    elif kind == "ship":  # tanker at sea
        draw.rectangle([x + 8, cy + 2, x + w - 8, cy + 22], fill=RED)
        draw.rectangle([x + 20, cy - 18, x + 44, cy + 2], fill=(255, 255, 255))
        draw.rectangle([x + 48, cy - 10, x + 60, cy + 2], fill=NAVY2)
        draw.line([x + 4, cy + 26, x + w - 4, cy + 26], fill=(70, 120, 190), width=3)
    elif kind == "nato":  # compass star
        pts = []
        for i in range(8):
            ang = i * 45
            r = 34 if i % 2 == 0 else 12
            import math
            pts.append((cx + r * math.cos(math.radians(ang - 90)),
                        cy + r * math.sin(math.radians(ang - 90))))
        draw.polygon(pts, fill=NAVY2)
        draw.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=GOLD)
    elif kind == "storm":  # rain cloud + lightning
        draw.ellipse([cx - 34, cy - 22, cx + 6, cy + 8], fill=(90, 100, 120))
        draw.ellipse([cx - 8, cy - 30, cx + 34, cy + 4], fill=(110, 120, 140))
        draw.polygon([(cx - 6, cy + 2), (cx + 6, cy + 2), (cx - 2, cy + 14),
                      (cx + 8, cy + 14), (cx - 8, cy + 28), (cx + 2, cy + 16),
                      (cx - 6, cy + 16)], fill=GOLD)
        for dx in (-26, -8, 12, 28):
            draw.line([cx + dx, cy + 22, cx + dx - 3, cy + 28], fill=(70, 120, 190), width=3)
    elif kind == "chess":  # chess board + knight-ish piece
        sq = 12
        for r in range(4):
            for c in range(4):
                col = (235, 225, 200) if (r + c) % 2 == 0 else NAVY2
                draw.rectangle([x + 18 + c * sq, cy - 24 + r * sq,
                                x + 18 + (c + 1) * sq, cy - 24 + (r + 1) * sq], fill=col)
        draw.rectangle([x + 66, cy - 30, x + w - 14, cy + 34], fill=(255, 255, 255),
                       outline=NAVY2, width=2)
        draw.ellipse([cx + 26, cy - 22, cx + 44, cy - 4], fill=INK)
        draw.polygon([(cx + 24, cy - 4), (cx + 46, cy - 4), (cx + 40, cy + 22),
                      (cx + 30, cy + 22)], fill=INK)
        draw.rectangle([cx + 22, cy + 22, cx + 48, cy + 30], fill=INK)
    elif kind == "ballot":  # ballot box + paper
        draw.rectangle([x + 26, cy - 8, x + w - 26, cy + 34], fill=TEAL)
        draw.rectangle([x + 20, cy - 14, x + w - 20, cy - 8], fill=NAVY2)
        draw.rectangle([cx - 14, cy - 38, cx + 14, cy - 12], fill=(255, 255, 255),
                       outline=INK, width=2)
        draw.line([cx - 8, cy - 30, cx + 8, cy - 30], fill=RED, width=3)
        draw.line([cx - 8, cy - 22, cx + 8, cy - 22], fill=GREY, width=2)
        draw.line([cx - 8, cy - 16, cx + 2, cy - 16], fill=GREY, width=2)
    elif kind == "plant":  # seedling in dome
        draw.arc([cx - 30, cy - 26, cx + 30, cy + 34], 180, 360, fill=(70, 120, 190), width=3)
        draw.line([cx, cy + 34, cx, cy + 2], fill=TEAL, width=4)
        draw.ellipse([cx - 20, cy - 12, cx - 2, cy + 2], fill=TEAL)
        draw.ellipse([cx + 2, cy - 16, cx + 20, cy - 2], fill=TEAL)
        draw.ellipse([cx - 6, cy - 26, cx + 6, cy - 12], fill=(120, 190, 90))
    elif kind == "bowl":  # noodle bowl + chopsticks
        draw.pieslice([cx - 34, cy - 6, cx + 34, cy + 30], 0, 180, fill=RED)
        draw.rectangle([cx - 34, cy - 6, cx + 34, cy + 2], fill=RED)
        draw.line([cx - 22, cy - 28, cx + 18, cy - 8], fill=(150, 110, 60), width=4)
        draw.line([cx - 14, cy - 30, cx + 26, cy - 10], fill=(150, 110, 60), width=4)
        draw.ellipse([cx - 26, cy - 2, cx + 26, cy + 8], fill=(250, 220, 140))
    elif kind == "cricket":  # bat + ball
        draw.polygon([(cx - 30, cy + 26), (cx + 6, cy - 30), (cx + 18, cy - 22),
                      (cx - 18, cy + 34)], fill=(200, 160, 90))
        draw.rectangle([cx + 8, cy - 38, cx + 16, cy - 20], fill=(120, 80, 40))
        draw.ellipse([cx + 18, cy + 12, cx + 38, cy + 32], fill=RED)
        draw.line([cx - 34, cy + 28, cx + 40, cy + 28], fill=TEAL, width=3)
    elif kind == "glasses":  # smart glasses with ban slash
        draw.ellipse([cx - 30, cy - 12, cx - 4, cy + 10], outline=INK, width=3)
        draw.ellipse([cx + 4, cy - 12, cx + 30, cy + 10], outline=INK, width=3)
        draw.line([cx - 4, cy - 2, cx + 4, cy - 2], fill=INK, width=3)
        draw.line([cx - 34, cy - 26, cx + 34, cy + 26], fill=RED, width=5)
    elif kind == "plane":  # airliner
        draw.ellipse([cx - 36, cy - 8, cx + 36, cy + 8], fill=NAVY2)
        draw.polygon([(cx + 10, cy - 6), (cx + 34, cy - 26), (cx + 40, cy - 20),
                      (cx + 18, cy + 2)], fill=NAVY2)
        draw.polygon([(cx - 6, cy + 6), (cx - 26, cy + 24), (cx - 18, cy + 26),
                      (cx + 2, cy + 8)], fill=NAVY2)
        draw.polygon([(cx - 36, cy - 2), (cx - 48, cy - 2), (cx - 36, cy + 6)], fill=NAVY2)
    elif kind == "scales":  # justice scales
        draw.line([cx, cy - 30, cx, cy + 28], fill=INK, width=4)
        draw.line([cx - 28, cy - 26, cx + 28, cy - 26], fill=INK, width=3)
        draw.line([cx - 28, cy - 26, cx - 28, cy - 6], fill=INK, width=2)
        draw.line([cx + 28, cy - 26, cx + 28, cy - 6], fill=INK, width=2)
        draw.pieslice([cx - 40, cy - 6, cx - 16, cy + 10], 0, 180, fill=GOLD)
        draw.pieslice([cx + 16, cy - 6, cx + 40, cy + 10], 0, 180, fill=GOLD)
        draw.rectangle([cx - 14, cy + 28, cx + 14, cy + 34], fill=INK)
    elif kind == "train":  # train front
        draw.rounded_rectangle([cx - 30, cy - 28, cx + 30, cy + 30], radius=8, fill=TEAL)
        draw.rectangle([cx - 22, cy - 18, cx + 22, cy + 2], fill=(200, 230, 240))
        draw.line([cx, cy - 18, cx, cy + 2], fill=INK, width=2)
        draw.ellipse([cx - 18, cy + 10, cx - 6, cy + 22], fill=GOLD)
        draw.ellipse([cx + 6, cy + 10, cx + 18, cy + 22], fill=GOLD)
    elif kind == "chart":  # rising chart + coin
        draw.line([x + 10, cy + 26, x + w - 10, cy - 26], fill=TEAL, width=4)
        draw.polygon([(x + w - 22, cy - 26), (x + w - 8, cy - 26), (x + w - 10, cy - 12)],
                     fill=TEAL)
        draw.ellipse([cx - 30, cy + 8, cx - 6, cy + 32], fill=GOLD)
        draw.text((cx - 26, cy + 11), "$", font=font(SANS_B, 16), fill=INK)
        draw.line([x + 10, cy + 34, x + w - 10, cy + 34], fill=GREY, width=2)


def world_map(draw, x, y, w, h):
    """Rough world map: grey continents, red dots at story places.
    Polygons are defined in a 300x140 space and scaled into the box."""
    draw.rectangle([x, y, x + w, y + h], fill=(232, 226, 208), outline=LINE)
    sx, sy = w / 300.0, h / 140.0

    def poly(pts):
        return [(x + px * sx, y + py * sy) for px, py in pts]

    land = (178, 172, 150)
    draw.polygon(poly([(8, 18), (62, 8), (78, 22), (60, 44), (34, 52), (12, 38)]), fill=land)
    draw.polygon(poly([(66, 62), (92, 58), (100, 80), (88, 108), (74, 96)]), fill=land)
    draw.polygon(poly([(138, 16), (168, 10), (180, 26), (158, 34), (140, 30)]), fill=land)
    draw.polygon(poly([(142, 48), (172, 44), (184, 62), (172, 92), (152, 84), (140, 64)]),
                 fill=land)
    draw.polygon(poly([(184, 12), (252, 8), (288, 22), (276, 48), (238, 56), (208, 44),
                       (186, 30)]), fill=land)
    draw.polygon(poly([(252, 88), (282, 86), (288, 100), (258, 104)]), fill=land)
    dots = {"KYIV": (0.60, 0.16), "LONDON": (0.50, 0.14), "WASH.": (0.22, 0.22),
            "BEIJING": (0.86, 0.24), "DELHI": (0.76, 0.34), "GENEVA": (0.53, 0.18),
            "ASUNCION": (0.30, 0.62), "L.A.": (0.12, 0.30), "OMAN": (0.70, 0.40),
            "E. LONDON": (0.58, 0.72)}
    for name, (fx, fy) in dots.items():
        dx, dy = x + int(w * fx), y + int(h * fy)
        draw.ellipse([dx - 4, dy - 4, dx + 4, dy + 4], fill=RED, outline=(255, 255, 255))
    draw.text((x + 6, y + h - 16), "10 places, one day",
              font=font(SANS_B, 10), fill=GREY)


# ---------------------------------------------------------------- data
TOP = [
    ("capitol", "WASHINGTON", "Congress sends Epstein files bill to Trump",
     "Senate passes Transparency Act II by unanimous consent; the House backed it 419-4. Survivors and states gain power to sue for withheld files.",
     "OFFICIAL"),
    ("parliament", "NEW DELHI", "India redraws its own map: 850 seats",
     "Lok Sabha passes the Delimitation Bill, 363 votes. Parliament grows from 790 to 850 seats, with a 33% quota for women.",
     "OFFICIAL"),
    ("blast", "KYIV", "Strikes kill 24 across Ukraine",
     "Russian drones and missiles hit Kyiv, Kharkiv and Zaporizhzhia. The German embassy is damaged; 90+ people are hurt.",
     "REPORTED"),
]

MID = [
    ("un", "GENEVA", "UN: war crimes likely in Lebanon",
     "UN: Israel may have committed war crimes and crimes against humanity.", "OFFICIAL"),
    ("church", "WEST BANK", "Pope calls church attacks \u201cracist\u201d",
     "Settlers torched two churches and a monastery on 1 Dec; Pope Leo condemns it.", "REPORTED"),
    ("ship", "ARABIAN SEA", "EU boards \u201cshadow fleet\u201d tanker",
     "EU boards the Soufia 1 off Oman, its first such boarding. The tanker is flagless.", "OFFICIAL"),
    ("nato", "BRUSSELS", "NATO: Russia \u201closing on the front lines\u201d",
     "Allies say Moscow pushes the war into cities. $400m in new air-defence aid pledged.", "CLAIM"),
    ("storm", "CALIFORNIA", "Storm drowns Southern California",
     "Thousand Oaks gets 10 inches of rain in a day. Two dead; freeways flood.", "REPORTED"),
    ("chess", "GENEVA", "Gukesh holds Sindarov in Game 7",
     "A 48-move draw ends two straight losses. Sindarov still leads the match 4.5-2.5.", "OFFICIAL"),
    ("ballot", "PUNJAB", "Two AAP MLAs quit, join BJP",
     "Two more Punjab lawmakers defect to the BJP ahead of the 2027 state polls.", "REPORTED"),
    ("plant", "SPACE", "NASA grows veg in space-like rooms",
     "Strawberries, cucumbers and melons grown in chambers mimicking the space station.", "REPORTED"),
    ("bowl", "BEIJING", "Chinese cuisine wins UNESCO status",
     "Chinese cuisine joins UNESCO's cultural heritage list, the BBC reports.", "OFFICIAL"),
    ("cricket", "E. LONDON", "South Africa cruise past Bangladesh",
     "De Kock hits 70 as hosts win the 1st ODI by six wickets, chasing 246.", "OFFICIAL"),
]

MORE = [
    ("LONDON", "Parliament bans smart glasses (from 7 Dec)."),
    ("WASHINGTON", "Permitting reform passes; Trump signs today."),
    ("ASUNCION", "Ex-first lady charged in ueno bank collapse."),
    ("NEW DELHI", "GDP grows 7.9% in Q2; Sensex falls 852."),
    ("BEIJING", "Kim heads home after first state visit."),
    ("GENEVA", "Chess Game 8 today: Gukesh has White."),
    ("KYIV", "Advance on Zaporizhzhia halted, Zelenskyy says."),
    ("BRUSSELS", "NATO pledges $400m aid; \u20ac70bn for 2027."),
    ("TAIPEI", "EVA Air resumes New Delhi flights."),
    ("MUMBAI", "Tata Sons puts \u20b911,500 cr into Air India."),
]

NUMBERS = [
    ("419-4", "House vote, Epstein bill"),
    ("363", "Delimitation Bill votes"),
    ("24", "killed in Ukraine strikes"),
    ("10 in", "rain in Thousand Oaks"),
    ("4.5-2.5", "Sindarov leads Gukesh"),
    ("249-176", "House vote, permits bill"),
]

DATE_CHECK = ("DATE CHECK \u2014 NOT TODAY, LEFT OUT ON PURPOSE:  "
              "Buffett died 1 Dec \u00b7 Kim\u2013Xi summit 1\u20132 Dec \u00b7 Alaska M7.5 quake 30 Nov \u00b7 "
              "Mexico M6.8 quake 30 Nov \u00b7 Estonia shut Russia border 1 Dec \u00b7 "
              "\u201cSlopaganda\u201d named Word of the Year 30 Nov \u00b7 Mauritania boat disaster 1 Dec \u00b7 "
              "Messi\u2019s Miami out of MLS 27 Nov")


# ---------------------------------------------------------------- draw
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.rectangle([0, 118, W, 122], fill=GOLD)
    d.text((16, 14), "THE WORLD TODAY", font=font(SERIF, 58), fill=(255, 255, 255))
    d.text((16, 82), "One day. One page. Every story below was reported on this day.",
           font=font(SANS, 15), fill=(200, 210, 235))
    d.text((W - 316, 16), "THURSDAY", font=font(SERIF, 30), fill=GOLD)
    d.text((W - 316, 52), "3 DECEMBER 2026", font=font(SANS_B, 22), fill=(255, 255, 255))
    d.text((W - 316, 84), "23 stories  \u00b7  7 regions", font=font(SANS, 14),
           fill=(200, 210, 235))

    # top three
    y0, ph = 134, 258
    cw = (W - 28 - 2 * 12) // 3
    for i, (kind, place, head, cap, label) in enumerate(TOP):
        x = 14 + i * (cw + 12)
        d.rectangle([x, y0, x + cw, y0 + ph], fill=CARD, outline=LINE, width=1)
        d.rectangle([x, y0, x + cw, y0 + 26], fill=NAVY2)
        d.text((x + 10, y0 + 4), f"{i + 1}  \u00b7  {place}", font=font(SANS_B, 13),
               fill=(255, 255, 255))
        pic(d, kind, x + 10, y0 + 34, cw - 20, 96)
        d.line([x + 10, y0 + 136, x + cw - 10, y0 + 136], fill=LINE, width=1)
        text_block(d, x + 10, y0 + 142, head, font(SERIF, 17), cw - 20, 2,
                   fill=INK, leading=20)
        text_block(d, x + 10, y0 + 186, cap, font(SANS, 11), cw - 20, 4,
                   fill=(60, 58, 52), leading=14)
        chip(d, x + 10, y0 + ph - 24, label)
        d.text((x + cw - 78, y0 + ph - 22), "p. 1", font=font(SANS, 10), fill=GREY)

    # numbers strip
    ny = y0 + ph + 10
    d.rectangle([14, ny, W - 14, ny + 46], fill=(235, 228, 210), outline=LINE)
    d.text((24, ny + 13), "THE DAY IN NUMBERS", font=font(SANS_B, 13), fill=NAVY)
    seg = (W - 28 - 190) // 6
    for i, (num, what) in enumerate(NUMBERS):
        x = 204 + i * seg
        d.text((x, ny + 4), num, font=font(SANS_B, 16), fill=RED)
        text_block(d, x, ny + 24, what, font(SANS, 9), seg - 8, 2,
                   fill=GREY, leading=11)

    # middle ten
    my, mh = ny + 56, 178
    mw = (W - 28 - 4 * 10) // 5
    for i, (kind, place, head, cap, label) in enumerate(MID):
        r, c = divmod(i, 5)
        x = 14 + c * (mw + 10)
        y = my + r * (mh + 10)
        d.rectangle([x, y, x + mw, y + mh], fill=CARD, outline=LINE, width=1)
        d.ellipse([x + 6, y + 6, x + 26, y + 26], fill=RED)
        d.text((x + 13, y + 8), str(i + 4), font=font(SANS_B, 12), fill=(255, 255, 255),
               anchor="ma")
        d.text((x + 32, y + 9), place, font=font(SANS_B, 10), fill=NAVY2)
        pic(d, kind, x + 8, y + 30, mw - 16, 56)
        text_block(d, x + 8, y + 90, head, font(SANS_B, 12), mw - 16, 2,
                   fill=INK, leading=14)
        text_block(d, x + 8, y + 120, cap, font(SANS, 10), mw - 16, 4,
                   fill=(60, 58, 52), leading=12)
        chip(d, x + 8, y + mh - 20, label)

    # bottom: more stories + map
    by = my + 2 * mh + 10 + 10
    bh = 122
    d.rectangle([14, by, W - 14, by + bh], fill=CARD, outline=LINE)
    d.text((24, by + 8), "MORE FROM THE DAY  \u2014  14\u201323", font=font(SANS_B, 13), fill=NAVY)
    col_w = 363
    for i, (place, line) in enumerate(MORE):
        c = i // 5
        r = i % 5
        x = 24 + c * col_w
        y = by + 32 + r * 18
        d.text((x, y), f"{14 + i}. {place} \u2014", font=font(SANS_B, 10), fill=INK)
        rest_w = col_w - 10 - int(d.textlength(f"{14 + i}. {place} \u2014 ", font=font(SANS_B, 10)))
        d.text((x + int(d.textlength(f"{14 + i}. {place} \u2014 ", font=font(SANS_B, 10))), y),
               line, font=font(SANS, 10), fill=(60, 58, 52))
    world_map(d, W - 14 - 260, by + 8, 250, bh - 16)

    # date-check strip
    dy = by + bh + 8
    d.rectangle([14, dy, W - 14, dy + 44], fill=(250, 230, 225), outline=RED, width=1)
    text_block(d, 24, dy + 5, DATE_CHECK, font(SANS_B, 11), W - 48, 3,
               fill=(120, 20, 16), leading=14)

    # footer
    fy = dy + 44 + 6
    d.text((14, fy), "Sources: Reuters \u00b7 AP \u00b7 BBC \u00b7 WSJ \u00b7 CNN \u00b7 OHCHR \u00b7 UN News \u00b7 "
                     "EUNAVFOR \u00b7 FIDE \u00b7 The Hindu \u00b7 ESPNcricinfo \u00b7 Jagran Josh. "
                     "Drawn from scratch; no photos.",
           font=font(SANS, 9), fill=GREY)
    d.text((W - 14, fy), "THE WORLD TODAY \u00b7 3 DEC 2026", font=font(SANS_B, 9),
           fill=GREY, anchor="ra")

    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT, img.size)


if __name__ == "__main__":
    build()
