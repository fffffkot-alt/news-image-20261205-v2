#!/usr/bin/env python3
"""Build source.png (1024x1024) for news-image-20261205.
Programmatic PIL drawing only - no AI-generated text, so no garbled text.
All facts verified by web search on 2026-12-06 ~04:10 CST; see BUILD_NOTE.md.
Design reuses the newspaper front-page layout of the sibling entry
news-image-20261206 (header, 2x3 grid, flat icons, footer); the content
(the six stories) is all different.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (245, 241, 230)
NAVY = (19, 35, 63)
WHITE = (255, 255, 255)
INK = (25, 25, 25)
GREY = (90, 90, 85)
RED = (178, 34, 34)
BORDER = (216, 210, 192)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)

F_TITLE = font("DejaVuSans-Bold.ttf", 52)
F_SUB = font("DejaVuSans-Bold.ttf", 27)
F_TAG = font("DejaVuSans-Bold.ttf", 17)
F_HEAD = font("DejaVuSans-Bold.ttf", 26)
F_CAP = font("DejaVuSans.ttf", 19)
F_FOOT = font("DejaVuSans.ttf", 16)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- header ----
d.rectangle([0, 0, W, 148], fill=NAVY)
d.text((28, 22), "SATURDAY 5 DECEMBER 2026", font=F_TITLE, fill=WHITE)
d.text((28, 92), "WORLD NEWS IN ONE IMAGE", font=F_SUB, fill=(255, 214, 90))
d.rectangle([0, 148, W, 156], fill=RED)

def wrap(text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

# ---- icons (flat, in a 96x96 box at x,y) ----
def icon_asteroid(x, y, c):
    # irregular grey rock with craters + a small sampling probe above it
    d.polygon([(x+14, y+52), (x+28, y+30), (x+52, y+22), (x+76, y+34),
               (x+88, y+56), (x+76, y+80), (x+48, y+90), (x+22, y+80)],
              fill=(120, 120, 125))
    d.ellipse([x+34, y+46, x+48, y+60], fill=(85, 85, 90))
    d.ellipse([x+58, y+58, x+70, y+70], fill=(85, 85, 90))
    d.ellipse([x+44, y+66, x+54, y+76], fill=(95, 95, 100))
    d.line([(x+48, y+22), (x+48, y+6)], fill=(60, 60, 60), width=4)
    d.ellipse([x+42, y+2, x+54, y+14], fill=(255, 200, 40))

def icon_car(x, y, c):
    # car in convoy, with a small stone bouncing off its roof
    d.rounded_rectangle([x+6, y+52, x+90, y+76], radius=8, fill=c)
    d.polygon([(x+24, y+52), (x+34, y+34), (x+62, y+34), (x+72, y+52)], fill=c)
    d.rectangle([x+38, y+40, x+58, y+50], fill=(200, 225, 240))
    d.ellipse([x+18, y+72, x+34, y+88], fill=(30, 30, 30))
    d.ellipse([x+62, y+72, x+78, y+88], fill=(30, 30, 30))
    d.ellipse([x+22, y+76, x+30, y+84], fill=(160, 160, 160))
    d.ellipse([x+66, y+76, x+74, y+84], fill=(160, 160, 160))
    d.ellipse([x+72, y+14, x+82, y+24], fill=(90, 90, 90))

def icon_village(x, y, c):
    # two houses, one with a broken roof line
    d.polygon([(x+6, y+50), (x+30, y+28), (x+54, y+50)], fill=(120, 70, 50))
    d.rectangle([x+12, y+50, x+48, y+90], fill=(200, 180, 140))
    d.rectangle([x+26, y+64, x+36, y+90], fill=(90, 60, 40))
    d.polygon([(x+48, y+58), (x+70, y+40), (x+92, y+58)], fill=(90, 55, 40))
    d.rectangle([x+54, y+58, x+86, y+90], fill=(170, 150, 115))
    d.rectangle([x+66, y+70, x+74, y+90], fill=(70, 45, 30))

def icon_blast(x, y, c):
    # starburst explosion on a dark disc
    d.ellipse([x+4, y+4, x+92, y+92], fill=(40, 40, 40))
    pts = []
    import math
    cx, cy = x + 48, y + 48
    for i in range(16):
        ang = math.pi * i / 8
        r = 40 if i % 2 == 0 else 18
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    d.polygon(pts, fill=(255, 140, 0))
    d.ellipse([x+36, y+36, x+60, y+60], fill=(255, 220, 60))

def icon_gavel(x, y, c):
    # judge's gavel, diagonal: single solid head, handle, sound block
    d.polygon([(x+14, y+30), (x+58, y+10), (x+68, y+28), (x+24, y+48)], fill=c)
    d.line([(x+42, y+40), (x+72, y+84)], fill=(120, 80, 40), width=7)
    d.rectangle([x+14, y+86, x+82, y+92], fill=c)

def icon_globe(x, y, c):
    # globe with meridians (Davos / world forum)
    d.ellipse([x+8, y+8, x+88, y+88], fill=(31, 111, 164))
    d.ellipse([x+38, y+8, x+58, y+88], outline=(255, 255, 255), width=3)
    d.line([(x+8, y+48), (x+88, y+48)], fill=(255, 255, 255), width=3)
    d.arc([x+18, y+18, x+78, y+78], 200, 340, fill=(255, 255, 255), width=3)
    d.arc([x+18, y+18, x+78, y+78], 20, 160, fill=(255, 255, 255), width=3)

STORIES = [
    ("SPACE", (31, 111, 164), icon_asteroid,
     "TIANWEN-2 SAMPLES ASTEROID",
     "China's probe touches Kamo'oalewa, a tiny rock near Earth, and grabs its first samples. They return in 2027."),
    ("VENEZUELA", (140, 60, 50), icon_car,
     "MACHADO CONVOY ATTACKED",
     "Stones and bottles thrown at opposition leader Maria Corina Machado's convoy in western Venezuela. No injuries."),
    ("NIGERIA", (126, 81, 9), icon_village,
     "30 KILLED IN PLATEAU ATTACKS",
     "Gunmen attack villages in central Nigeria's Plateau State, burning homes and churches. Toll reported by a youth group."),
    ("RUSSIA", (150, 40, 40), icon_blast,
     "BLAST AT NUCLEAR CENTRE",
     "Explosion at the Sarov nuclear research centre kills 5 workers. Officials say no radiation was released."),
    ("USA • JUSTICE", (44, 62, 80), icon_gavel,
     "BOLTON GETS 6 MONTHS",
     "Ex-national security adviser John Bolton is jailed for six months over classified notes shared with his family."),
    ("EUROPE", (20, 120, 110), icon_globe,
     "LAGARDE TO LEAD DAVOS FORUM",
     "World Economic Forum board picks outgoing ECB chief Christine Lagarde as its next chair, starting in March 2027."),
]

# ---- grid: 2 cols x 3 rows ----
MX, MY, GAP = 20, 172, 14
PW = (W - 2 * MX - GAP) // 2          # 485
PH = 262
for i, (tag, col, icon, head, cap) in enumerate(STORIES):
    r, cidx = divmod(i, 2)
    x = MX + cidx * (PW + GAP)
    y = MY + r * (PH + GAP)
    d.rounded_rectangle([x, y, x + PW, y + PH], radius=10, fill=WHITE, outline=BORDER, width=2)
    d.rectangle([x + 10, y + 10, x + PW - 10, y + 16], fill=col)
    d.text((x + 14, y + 26), tag, font=F_TAG, fill=col)
    # icon, left column
    icon(x + 14, y + 62, col)
    # text, right of icon
    tx, tw = x + 126, PW - 140
    lines = wrap(head, F_HEAD, tw)[:2]
    ly = y + 58
    for ln in lines:
        d.text((tx, ly), ln, font=F_HEAD, fill=INK)
        ly += 32
    clines = wrap(cap, F_CAP, tw)[:4]
    cy = ly + 6
    for ln in clines:
        d.text((tx, cy), ln, font=F_CAP, fill=(50, 50, 50))
        cy += 25

# ---- footer ----
d.text((20, 992), "News of 5 Dec 2026  •  Some items first reported 4 Dec (US)  •  Sources: CNSA, Reuters, WSJ, CNN, WEF",
       font=F_FOOT, fill=GREY)

img.save("source.png", optimize=True)
print("saved source.png", img.size)
