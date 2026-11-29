#!/usr/bin/env python3
# make_og.py — og.png 1200x630 for Shine Theory (Brooklyn MI salon). Built 2026-11-29.
# Radiance design: espresso-plum field, gold starburst rays confined above the wordmark
# band (hard overlap gate, same doctrine as wisteria raceme gate), ivory serif wordmark,
# gold hairline, service line + tagline.
import os, math, random
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public", "og.png")
W, H = 1200, 630

INK = (29, 20, 24)      # espresso
INK2 = (47, 31, 38)     # plum
GOLD = (199, 154, 59)
GOLD2 = (223, 183, 104)
CREAM = (247, 241, 234)
CREAM2 = (226, 209, 192)

SERIF_CANDS = [
    "/System/Library/Fonts/Supplemental/Didot.ttc",
    "/System/Library/Fonts/Supplemental/Times New Roman.ttf",
    "/System/Library/Fonts/Supplemental/Palatino.ttc",
    "/System/Library/Fonts/Supplemental/Georgia.ttf",
]
ITAL_CANDS = [
    "/System/Library/Fonts/Supplemental/Times New Roman Italic.ttf",
    "/System/Library/Fonts/Supplemental/Georgia Italic.ttf",
]
SANS_CANDS = [
    "/System/Library/Fonts/Supplemental/GillSans.ttc",
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "/System/Library/Fonts/Helvetica.ttc",
]

def find(cands, size):
    for c in cands:
        try:
            return ImageFont.truetype(c, size)
        except OSError:
            continue
    return ImageFont.load_default()

def SERIF(s): return find(SERIF_CANDS, s)
def ITAL(s): return find(ITAL_CANDS, s)
def SANS(s): return find(SANS_CANDS, s)

img = Image.new("RGB", (W, H), INK2)
dr = ImageDraw.Draw(img)

# vertical espresso->plum gradient
for y in range(H):
    t = y / max(1, H - 1)
    r = int(INK2[0] + (INK[0] - INK2[0]) * t)
    g = int(INK2[1] + (INK[1] - INK2[1]) * t)
    b = int(INK2[2] + (INK[2] - INK2[2]) * t)
    dr.line([(0, y), (W, y)], fill=(r, g, b))

# starburst rays from top center — tips HARD-CONFINED to end above the wordmark glyph band.
# Wordmark glyph top = WM_TOP (=238). Ray origin (600, 30). Gate: every tip y <= WM_TOP - 12.
WM_TOP = 238
CX, CY = 600, 30
random.seed(20261129)
RAY_BOTTOM = WM_TOP - 12
tips = []
for i in range(31):
    a = math.radians(15 + i * 5)          # 15deg..165deg
    s = math.sin(a)
    max_len = (RAY_BOTTOM - CY) / s
    L = min(max_len, 470 * (0.82 + 0.18 * math.sin(i * 1.7)))
    L = max(L, 60)
    x2 = CX + L * math.cos(a)
    y2 = CY + L * s
    shade = GOLD2 if i % 4 == 0 else GOLD
    wdt = 2 if i % 2 == 0 else 1
    dr.line([(CX, CY), (x2, y2)], fill=shade, width=wdt)
    tips.append((x2, y2))

# wordmark, centered hard-fit
wm = "Shine Theory"
size = 130
while True:
    f = SERIF(size)
    box = dr.textbbox((0, 0), wm, font=f)
    tw = box[2] - box[0]
    if tw <= 980 or size < 50:
        break
    size -= 4
assert tw <= 980, f"wordmark {tw}px hard-fits 980"
gx = (W - tw) / 2 - box[0]
dr.text((gx, WM_TOP), wm, font=f, fill=CREAM)
assert 50 <= size <= 138, f"wordmark size band {size}"

# permanent gate: no ray tip may enter the wordmark glyph band (with 8px breathing room)
gb = (gx + box[0] - 8, WM_TOP + box[1] - 8, gx + box[2] + 8, WM_TOP + box[3] + 8)
for (x2, y2) in tips:
    if gb[0] - 6 <= x2 <= gb[2] + 6 and y2 >= gb[1] - 4:
        raise AssertionError(f"ray tip ({x2:.0f},{y2:.0f}) encroaches wordmark band {gb}")

# hairline + short echo rule
dr.line([(110, 442), (1090, 442)], fill=GOLD, width=2)
dr.line([(560, 456), (640, 456)], fill=GOLD2, width=1)

# service line, caps sans
sl = "SUITE-BASED SALON  ·  HAIR  ·  MASSAGE  ·  SKIN & NAIL CARE"
f = SANS(25)
box = dr.textbbox((0, 0), sl, font=f)
tw2 = box[2] - box[0]
assert tw2 <= 1080, f"service line {tw2}px exceeds 1080"
dr.text(((W - tw2) / 2 - box[0], 474), sl, font=f, fill=CREAM2)

# tagline italic serif, gold
tl = "\u201cWe don\u2019t shine if you don\u2019t shine.\u201d"
size = 42
while True:
    f = ITAL(size)
    box = dr.textbbox((0, 0), tl, font=f)
    tw3 = box[2] - box[0]
    if tw3 <= 1020 or size < 22:
        break
    size -= 2
dr.text(((W - tw3) / 2 - box[0], 528), tl, font=f, fill=GOLD2)
assert 20 <= size <= 46, f"tagline size band {size}"

# city line
cl = "317 S. MAIN STREET  ·  BROOKLYN, MICHIGAN"
f = SANS(21)
box = dr.textbbox((0, 0), cl, font=f)
tw4 = box[2] - box[0]
assert tw4 <= 1080, f"cityline {tw4}px exceeds 1080"
dr.text(((W - tw4) / 2 - box[0], 582), cl, font=f, fill=(168, 126, 46))

img.save(OUT, "PNG", optimize=True)
sz = os.path.getsize(OUT)
print(f"wrote og.png hard-fit wordmark {size if size < 138 else size}px field, {W}x{H}, {sz:,} B")
assert sz < 400_000, f"og.png {sz} exceeds 400 KB"
