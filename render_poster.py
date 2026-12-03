#!/usr/bin/env python3
"""Render the 3 December 2026 world-news front page as a 1024x1024 poster.

Drawn fresh for v3: the v2 layout re-laid-out on a square canvas of exactly
1024x1024 pixels (v2 failed the dev gate on dimensions). All scenes are
original geometric drawings made with PIL primitives.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
M = 12                      # outer margin
IW = W - 2 * M              # 1000 inner width
FONT_DIR = "/usr/share/fonts/truetype/liberation/"

INK = (20, 20, 20)
PAPER = (250, 247, 238)
RED = (178, 34, 28)
BLUE = (24, 62, 110)
GREY = (110, 108, 100)
LIGHT = (232, 228, 218)
SKY = (196, 216, 232)
SEA = (168, 198, 224)

_cache = {}


def F(kind, size):
    key = (kind, size)
    if key not in _cache:
        names = {
            "serif": "LiberationSerif-Regular.ttf",
            "serifB": "LiberationSerif-Bold.ttf",
            "serifI": "LiberationSerif-Italic.ttf",
            "sans": "LiberationSans-Regular.ttf",
            "sansB": "LiberationSans-Bold.ttf",
        }
        _cache[key] = ImageFont.truetype(FONT_DIR + names[kind], size)
    return _cache[key]


def wrap(text, font, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if font.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, lines, font, fill=INK, leading=None, align="left", width=None):
    """Draw lines; returns y just below the last line."""
    lh = leading or int(font.size * 1.18)
    for ln in lines:
        if align == "center":
            d.text((x + (width - font.getlength(ln)) / 2, y), ln, font=font, fill=fill)
        elif align == "right":
            d.text((x + width - font.getlength(ln), y), ln, font=font, fill=fill)
        else:
            d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y


def rule(d, x, y, w, fill=INK, width=1):
    d.line([(x, y), (x + w, y)], fill=fill, width=width)


def section_head(d, x, y, w, title, right=None):
    d.text((x, y), title, font=F("sansB", 11), fill=RED)
    if right:
        d.text((x + w - F("sans", 9).getlength(right), y + 1), right,
               font=F("sans", 9), fill=GREY)
    rule(d, x, y + 14, w, fill=RED, width=2)
    return y + 18


def badge(d, cx, cy, n, r=7):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=(255, 255, 255))
    t = str(n)
    f = F("sansB", 9)
    d.text((cx - f.getlength(t) / 2, cy - 5), t, font=f, fill=(255, 255, 255))


# ---------------------------------------------------------------- scenes ----
def scene_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 214, 160))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(120, 116, 108))
    for i, (bx, bw, bh) in enumerate([(0.05, 0.16, 0.42), (0.26, 0.13, 0.55),
                                     (0.45, 0.18, 0.38), (0.68, 0.14, 0.50)]):
        d.rectangle([x + w * bx, y + h * (0.95 - bh), x + w * (bx + bw), y + h * 0.95],
                    fill=(70, 66, 60))
        for wy in range(3):
            d.rectangle([x + w * (bx + 0.03), y + h * (0.95 - bh) + 3 + wy * 6,
                         x + w * (bx + bw - 0.03), y + h * (0.95 - bh) + 6 + wy * 6],
                        fill=(250, 220, 120))
    cx, cy = x + w * 0.72, y + h * 0.30
    for ang in range(0, 360, 30):
        a = math.radians(ang)
        d.line([(cx, cy), (cx + 16 * math.cos(a), cy + 16 * math.sin(a))],
               fill=(230, 120, 20), width=3)
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(240, 90, 10))
    d.ellipse([x + w * 0.18 - 10, y + 4, x + w * 0.18 + 10, y + 14], fill=(200, 200, 200))


def scene_beijing(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 228, 240))
    d.rectangle([x + w * 0.1, y + h * 0.42, x + w * 0.9, y + h * 0.46], fill=(178, 34, 28))
    d.polygon([(x + w * 0.05, y + h * 0.44), (x + w * 0.5, y + h * 0.12),
               (x + w * 0.95, y + h * 0.44)], fill=(178, 34, 28))
    for px in (0.22, 0.38, 0.54, 0.70):
        d.rectangle([x + w * px, y + h * 0.46, x + w * (px + 0.05), y + h * 0.92],
                    fill=(150, 40, 30))
    d.rectangle([x + w * 0.1, y + h * 0.92, x + w * 0.9, y + h * 0.96], fill=(120, 110, 100))
    d.line([(x + w * 0.86, y + h * 0.10), (x + w * 0.86, y + h * 0.40)],
           fill=(60, 60, 60), width=2)
    d.polygon([(x + w * 0.86, y + h * 0.10), (x + w * 0.99, y + h * 0.16),
               (x + w * 0.86, y + h * 0.22)], fill=(200, 30, 30))


def scene_boat(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(190, 220, 240))
    d.ellipse([x + w * 0.72, y + 3, x + w * 0.72 + 14, y + 17], fill=(250, 210, 90))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(40, 90, 140))
    for wy in (0.70, 0.82, 0.93):
        d.arc([x + 4, y + h * wy - 3, x + w - 4, y + h * wy + 3], 0, 180, fill=(255, 255, 255))
    d.polygon([(x + w * 0.42, y + h * 0.60), (x + w * 0.42, y + h * 0.22),
               (x + w * 0.66, y + h * 0.60)], fill=(240, 240, 230))
    d.line([(x + w * 0.42, y + h * 0.20), (x + w * 0.42, y + h * 0.62)],
           fill=(80, 60, 40), width=2)
    d.polygon([(x + w * 0.22, y + h * 0.60), (x + w * 0.78, y + h * 0.60),
               (x + w * 0.70, y + h * 0.74), (x + w * 0.30, y + h * 0.74)],
              fill=(120, 70, 40))


def scene_climate(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(255, 238, 200))
    cx, cy = x + w * 0.22, y + h * 0.30
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        d.line([(cx + 12 * math.cos(a), cy + 12 * math.sin(a)),
                (cx + 18 * math.cos(a), cy + 18 * math.sin(a))], fill=(240, 160, 30), width=2)
    d.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=(250, 190, 60))
    tx = x + w * 0.58
    d.rounded_rectangle([tx - 4, y + h * 0.18, tx + 4, y + h * 0.82], radius=4,
                        fill=(255, 255, 255), outline=(150, 150, 150))
    d.ellipse([tx - 8, cy + 8, tx + 8, cy + 24], fill=(200, 40, 30))
    d.rectangle([tx - 2, cy + 4, tx + 2, cy + 16], fill=(200, 40, 30))
    d.polygon([(x + w * 0.80, y + h * 0.78), (x + w * 0.86, y + h * 0.66),
               (x + w * 0.92, y + h * 0.78)], fill=(200, 40, 30))
    d.line([(x + w * 0.80, y + h * 0.72), (x + w * 0.90, y + h * 0.30)],
           fill=(200, 40, 30), width=3)


def scene_seoul(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 232, 238))
    d.polygon([(x + w * 0.12, y + h * 0.42), (x + w * 0.5, y + h * 0.14),
               (x + w * 0.88, y + h * 0.42)], fill=(90, 90, 96))
    d.rectangle([x + w * 0.16, y + h * 0.42, x + w * 0.84, y + h * 0.48], fill=(90, 90, 96))
    for px in (0.22, 0.38, 0.54, 0.70):
        d.rectangle([x + w * px, y + h * 0.48, x + w * (px + 0.05), y + h * 0.88],
                    fill=(200, 196, 186))
    d.rectangle([x + w * 0.12, y + h * 0.88, x + w * 0.88, y + h * 0.93], fill=(120, 116, 108))
    d.line([(x + w * 0.60, y + h * 0.55), (x + w * 0.82, y + h * 0.40)],
           fill=(120, 80, 40), width=4)
    d.rectangle([x + w * 0.78, y + h * 0.30, x + w * 0.94, y + h * 0.42], fill=(120, 80, 40))


def scene_clipper(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(12, 18, 40))
    for sx, sy in [(0.12, 0.18), (0.3, 0.1), (0.55, 0.22), (0.8, 0.12), (0.92, 0.3),
                   (0.2, 0.42), (0.45, 0.38), (0.7, 0.45)]:
        d.ellipse([x + w * sx, y + h * sy, x + w * sx + 2, y + h * sy + 2],
                  fill=(255, 255, 255))
    d.ellipse([x - w * 0.2, y + h * 0.55, x + w * 0.45, y + h * 1.0], fill=(50, 110, 180))
    d.arc([x - w * 0.2, y + h * 0.55, x + w * 0.45, y + h * 1.0], 200, 330,
          fill=(120, 190, 240), width=2)
    cx, cy = x + w * 0.68, y + h * 0.30
    d.rectangle([cx - 14, cy - 3, cx - 4, cy + 3], fill=(200, 200, 210))
    d.rectangle([cx + 4, cy - 3, cx + 14, cy + 3], fill=(200, 200, 210))
    d.rectangle([cx - 4, cy - 5, cx + 4, cy + 5], fill=(230, 230, 235))
    d.polygon([(cx + 4, cy - 5), (cx + 10, cy), (cx + 4, cy + 5)], fill=(240, 180, 60))


def scene_riyadh(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 226, 200))
    for bx, bw, bh in [(0.08, 0.14, 0.62), (0.30, 0.12, 0.75), (0.52, 0.16, 0.55),
                       (0.74, 0.12, 0.68)]:
        d.rectangle([x + w * bx, y + h * (0.95 - bh), x + w * (bx + bw), y + h * 0.95],
                    fill=(150, 140, 125))
        for wy in range(4):
            d.rectangle([x + w * (bx + 0.02), y + h * (0.95 - bh) + 3 + wy * 6,
                         x + w * (bx + bw - 0.02), y + h * (0.95 - bh) + 5 + wy * 6],
                        fill=(250, 220, 140))
    d.line([(x + w * 0.10, y + h * 0.12), (x + w * 0.55, y + h * 0.55)],
           fill=(120, 120, 120), width=2)
    cx, cy = x + w * 0.60, y + h * 0.52
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        d.line([(cx, cy), (cx + 12 * math.cos(a), cy + 12 * math.sin(a))],
               fill=(240, 130, 20), width=3)
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(250, 100, 10))


def scene_capitol(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(222, 230, 238))
    d.rectangle([x + w * 0.10, y + h * 0.80, x + w * 0.90, y + h * 0.94], fill=(200, 196, 186))
    for px in (0.16, 0.32, 0.48, 0.64, 0.78):
        d.rectangle([x + w * px, y + h * 0.52, x + w * (px + 0.05), y + h * 0.80],
                    fill=(235, 232, 222))
    d.rectangle([x + w * 0.12, y + h * 0.46, x + w * 0.88, y + h * 0.52], fill=(235, 232, 222))
    d.pieslice([x + w * 0.38, y + h * 0.06, x + w * 0.62, y + h * 0.52], 180, 360,
               fill=(235, 232, 222))
    d.rectangle([x + w * 0.485, y + h * 0.02, x + w * 0.515, y + h * 0.10], fill=(120, 116, 108))


def scene_hormuz(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(170, 200, 226))
    d.rectangle([x, y + h * 0.60, x + w, y + h], fill=(40, 90, 140))
    d.rectangle([x + w * 0.14, y + h * 0.44, x + w * 0.86, y + h * 0.62], fill=(60, 60, 66))
    d.rectangle([x + w * 0.18, y + h * 0.36, x + w * 0.30, y + h * 0.44], fill=(200, 200, 200))
    for i, col in enumerate([(200, 60, 40), (40, 140, 90), (230, 180, 40)]):
        d.rectangle([x + w * (0.34 + i * 0.14), y + h * 0.34,
                     x + w * (0.34 + i * 0.14 + 0.12), y + h * 0.44], fill=col)
    mx, my = x + w * 0.80, y + h * 0.78
    d.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=(20, 20, 20))
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        d.line([(mx + 6 * math.cos(a), my + 6 * math.sin(a)),
                (mx + 11 * math.cos(a), my + 11 * math.sin(a))], fill=(20, 20, 20), width=2)


def scene_chip(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(210, 226, 210))
    cx, cy = x + w / 2, y + h / 2
    d.rectangle([cx - 16, cy - 16, cx + 16, cy + 16], fill=(40, 44, 52))
    d.rectangle([cx - 9, cy - 9, cx + 9, cy + 9], fill=(220, 180, 60))
    for i in range(4):
        px = cx - 12 + i * 8
        d.line([(px, cy - 16), (px, cy - 23)], fill=(180, 180, 180), width=2)
        d.line([(px, cy + 16), (px, cy + 23)], fill=(180, 180, 180), width=2)
        py = cy - 12 + i * 8
        d.line([(cx - 16, py), (cx - 23, py)], fill=(180, 180, 180), width=2)
        d.line([(cx + 16, py), (cx + 23, py)], fill=(180, 180, 180), width=2)


def scene_nepal(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 224, 240))
    d.polygon([(x, y + h), (x + w * 0.30, y + h * 0.18), (x + w * 0.62, y + h)],
              fill=(110, 120, 140))
    d.polygon([(x + w * 0.38, y + h), (x + w * 0.68, y + h * 0.30),
               (x + w * 0.98, y + h)], fill=(140, 148, 165))
    d.polygon([(x + w * 0.30, y + h * 0.18), (x + w * 0.22, y + h * 0.34),
               (x + w * 0.38, y + h * 0.34)], fill=(255, 255, 255))
    d.polygon([(x + w * 0.68, y + h * 0.30), (x + w * 0.60, y + h * 0.44),
               (x + w * 0.76, y + h * 0.44)], fill=(255, 255, 255))
    d.rectangle([x, y + h * 0.82, x + w, y + h], fill=(70, 130, 180))
    d.polygon([(x + w * 0.60, y + h * 0.82), (x + w * 0.68, y + h * 0.70),
               (x + w * 0.76, y + h * 0.82)], fill=(150, 90, 50))
    d.rectangle([x + w * 0.62, y + h * 0.82, x + w * 0.74, y + h * 0.94], fill=(180, 120, 70))


def scene_outpost(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 232, 214))
    d.ellipse([x + w * 0.74, y + 3, x + w * 0.74 + 13, y + 16], fill=(250, 210, 90))
    d.pieslice([x - w * 0.2, y + h * 0.45, x + w * 0.7, y + h * 1.3], 270, 360,
               fill=(110, 170, 90))
    d.pieslice([x + w * 0.4, y + h * 0.55, x + w * 1.2, y + h * 1.3], 270, 360,
               fill=(90, 150, 75))
    for hx, hy in [(0.22, 0.66), (0.40, 0.72), (0.62, 0.68)]:
        d.rectangle([x + w * hx, y + h * hy, x + w * (hx + 0.12), y + h * (hy + 0.16)],
                    fill=(240, 235, 220))
        d.polygon([(x + w * (hx - 0.01), y + h * hy), (x + w * (hx + 0.06), y + h * (hy - 0.09)),
                   (x + w * (hx + 0.13), y + h * hy)], fill=(178, 34, 28))
    d.line([(x + w * 0.10, y + h * 0.90), (x + w * 0.90, y + h * 0.55)],
           fill=(200, 40, 30), width=3)


def scene_estonia(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 230, 234))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(150, 150, 148))
    d.line([(x, y + h * 0.77), (x + w, y + h * 0.77)], fill=(255, 255, 255), width=2)
    for i in range(5):
        fx = x + w * (0.08 + i * 0.19)
        d.line([(fx, y + h * 0.30), (fx, y + h * 0.58)], fill=(90, 90, 90), width=3)
    d.line([(x + w * 0.05, y + h * 0.38), (x + w * 0.95, y + h * 0.38)],
           fill=(90, 90, 90), width=2)
    for i, col in enumerate([(200, 40, 30), (240, 240, 240), (200, 40, 30)]):
        bx = x + w * (0.30 + i * 0.13)
        d.rectangle([bx, y + h * 0.62, bx + w * 0.11, y + h * 0.80], fill=col,
                    outline=(60, 60, 60))


SCENES = {"kyiv": scene_kyiv, "beijing": scene_beijing, "boat": scene_boat,
          "climate": scene_climate, "seoul": scene_seoul, "clipper": scene_clipper,
          "riyadh": scene_riyadh, "capitol": scene_capitol, "hormuz": scene_hormuz,
          "chip": scene_chip, "nepal": scene_nepal, "outpost": scene_outpost,
          "estonia": scene_estonia}


# ---------------------------------------------------------------- content ----
UTC_ITEMS = [
    ("05:38", "Missile debris injures 4 in Riyadh"),
    ("08:30", "Mall strike hits Kyiv, 4 killed"),
    ("09:37", "Saudi lifts danger alerts"),
    ("11:55", "Tanker hits mine in Hormuz"),
    ("13:28", "US\u2013Iran fighting at peak"),
    ("20:14", "Clipper flies by Earth"),
]

NUMBERS = [
    ("24", "killed Wed across Ukraine (Interior Ministry)"),
    ("224", "dead as migrant boat sinks off Mauritania"),
    ("5", "years: Kim Keon Hee term upheld (9 in all)"),
    ("2.05\u00b0C", "November above pre-industrial, a first"),
    ("700,000", "Ford vehicles recalled over toxic gas leak"),
    ("5,366", "Nepal flood toll after 3,915 missing declared dead"),
]

TOP = [
    ("kyiv", 1, "UKRAINE \u00b7 KYIV", "Kyiv counts 24 dead \u2014 then a mall is hit",
     "WED 2 DEC: Russian strikes kill 24 across Ukraine, 10 in Kyiv, 90 hurt "
     "(Interior Ministry). THU 3 DEC: a missile hits the Oasis mall in Obolon "
     "\u2014 4 killed, 26 injured.", "CONFIRMED \u00b7 REUTERS, AP"),
    ("beijing", 2, "CHINA \u00b7 BEIJING", "Kim ends first state visit to China",
     "Kim Jong Un meets Xi Jinping in Beijing, pledging closer ties on his first "
     "state visit. He tours Tianjin and heads home by train.",
     "CONFIRMED \u00b7 AP, XINHUA"),
    ("boat", 3, "MAURITANIA \u00b7 ATLANTIC", "224 feared dead as migrant boat sinks",
     "A boat from Senegal runs aground off Mauritania: 395 aboard, 171 survive. "
     "One of the deadliest Atlantic crossings yet.", "CONFIRMED \u00b7 AP, REUTERS"),
]

SMALL = [
    ("climate", 4, "CLIMATE \u00b7 WORLD", "November first month above 2\u00b0C",
     "November averaged 2.05\u00b0C above pre-industrial \u2014 a first.",
     "CONFIRMED \u00b7 COPERNICUS"),
    ("seoul", 5, "SOUTH KOREA \u00b7 SEOUL", "Kim Keon Hee's 5-year term upheld",
     "Top court finalises the term; with a 4-year term she faces 9.",
     "CONFIRMED \u00b7 YONHAP"),
    ("clipper", 6, "SPACE \u00b7 EARTH", "Clipper flies by Earth tonight",
     "Swings past at 20:14 UTC, 3,200 km up, bound for Jupiter.",
     "OFFICIAL \u00b7 NASA"),
    ("riyadh", 7, "SAUDI ARABIA \u00b7 RIYADH", "Houthi missile debris injures 4 in Riyadh",
     "Debris hits a tower; four injured as defences intercept.",
     "CONFIRMED \u00b7 AL JAZEERA"),
    ("capitol", 8, "USA \u00b7 WASHINGTON", "Senate passes Epstein files bill",
     "The Senate passes the bill; it now goes to Trump.", "CONFIRMED \u00b7 AP"),
    ("hormuz", 9, "STRAIT OF HORMUZ", "Tanker hits mine as US\u2013Iran fight grows",
     "A tanker hits a mine; fighting in the strait peaks.", "REPORTED \u00b7 REUTERS"),
    ("chip", 10, "TECH \u00b7 USA", "Nvidia chief faces Senate over China chips",
     "Huang testifies as senators press him on China chips.",
     "CONFIRMED \u00b7 AL JAZEERA"),
    ("nepal", 11, "NEPAL \u00b7 FLOODS", "Nepal flood toll nearly doubles to 5,366",
     "3,915 missing from August's flood declared dead.", "CONFIRMED \u00b7 AP"),
    ("outpost", 12, "ISRAEL \u00b7 WEST BANK", "Israel dismantles 6 settler outposts",
     "Outposts removed after weeks of pressure.", "CONFIRMED \u00b7 AP"),
    ("estonia", 13, "ESTONIA \u00b7 BORDER", "Estonia shuts all crossings with Russia",
     "All crossings close for six months, citing sabotage.", "OFFICIAL \u00b7 REUTERS"),
]

PINS = [  # (scene no, lon, lat)
    (1, 30.5, 50.4), (2, 116.4, 39.9), (3, -17, 21), (5, 127, 37.5),
    (7, 46.7, 24.7), (8, -77, 38.9), (9, 56.5, 26.5), (10, -122, 37.4),
    (11, 85.3, 27.7), (12, 35.2, 31.9), (13, 25, 59),
]

REGIONS = [
    ("Western Europe", 4), ("Eastern Europe", 3), ("Middle East", 6),
    ("Gulf & Hormuz", 2), ("East Asia", 3), ("South Asia", 2),
    ("West Africa", 1), ("North America", 7), ("South America", 1),
    ("Climate", 1), ("Space", 1),
]

ALSO = [
    ("WESTERN EUROPE", "Norway \u2014 Governing party ousts Nobel Peace Prize chair (AP)"),
    ("WESTERN EUROPE", "Eurozone \u2014 Unemployment highest in 3 years (Reuters)"),
    ("WESTERN EUROPE", "UK \u2014 Inquiry into suspected AI cyberattack on pensions dept (BBC)"),
    ("WESTERN EUROPE", "EU \u2014 Nearly 9% cannot afford to heat their homes (Eurostat)"),
    ("EASTERN EUROPE", "Romania & Bulgaria \u2014 Strengthen Black Sea security (Reuters)"),
    ("MIDDLE EAST", "Yemen \u2014 UN envoy: hostilities worsening; 124 strikes in 24h (UN)"),
    ("MIDDLE EAST", "Saudi Arabia \u2014 Lifts danger alerts in Najran and Jazan (SPA)"),
    ("MIDDLE EAST", "Israel \u2014 Eisenkot seals coalition deals, closer to replacing Netanyahu (AP)"),
    ("MIDDLE EAST", "Saudi Arabia & Qatar \u2014 Seal defence pact (Reuters)"),
    ("GULF & HORMUZ", "Hormuz \u2014 LNG carrier with two Iranians aboard hit by projectile (Reuters)"),
    ("NORTH AMERICA", "Trump \u2014 US no longer seeks an Iran deal (AP)"),
    ("NORTH AMERICA", "USA \u2014 Appeals court rejects BBC request in $10bn lawsuit (AP)"),
    ("NORTH AMERICA", "USA \u2014 Google faces lawsuit over AI in education (Reuters)"),
    ("NORTH AMERICA", "USA \u2014 US arrests Russian journalist in Washington (AP)"),
    ("NORTH AMERICA", "Ford \u2014 Recalls over 700,000 vehicles over toxic gas leak risk (Reuters)"),
    ("EAST ASIA", "China \u2014 Central bank assesses AI impact, keeps policy supportive (Reuters)"),
    ("SOUTH ASIA", "Bangladesh \u2014 PM Tarique Rahman urges resistance to banned Awami League (AP)"),
    ("SOUTH AMERICA", "Venezuela \u2014 Signs $85 oil and gas deals with 16 countries (Reuters)"),
]

DATE_CHECK_1 = ("First reported BEFORE Thursday: Warren Buffett (96) and Sir Michael "
                "Caine (93) died Tue 1 Dec \u00b7 Kim Jong Un arrived in Beijing Tue 1 Dec "
                "\u00b7 Kyiv's 24 dead are from Wed 2 Dec strikes \u2014 Thursday's mall "
                "strike killed 4 \u00b7 China space-weapon test (Wed) \u00b7 West Bank church "
                "arson (Wed) \u00b7 UN Horn famine warning (Tue).")
DATE_CHECK_2 = ("Not yet known on Thursday: Gambia's marble vote (Sat 5 Dec) \u00b7 whether "
                "Trump signs the Epstein bill \u00b7 full Clipper flyby data (after 20:14 UTC).")

FOOTER = ("Sources: AP, Reuters, AFP, BBC, Yonhap, Al Jazeera, NASA, UN, Copernicus "
          "\u00b7 Original drawings \u00b7 All figures as reported 3 Dec 2026; where counts "
          "differ, both are shown.")


# ---------------------------------------------------------------- layout ----
def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 240, 248), outline=GREY)
    land = [(-168, -52, 15, 72), (-80, -35, -55, 12), (-10, 40, 36, 70),
            (-18, 51, -35, 37), (40, 180, 5, 77), (113, 154, -40, -10)]

    def px(lon, lat):
        return x + (lon + 180) / 360 * w, y + (85 - lat) / 145 * h

    lon = -180
    while lon <= 180:
        lat = -55
        while lat <= 83:
            if any(lo <= lon <= hi and la0 <= lat <= la1 for lo, hi, la0, la1 in land):
                cx, cy = px(lon, lat)
                d.ellipse([cx - 1.4, cy - 1.4, cx + 1.4, cy + 1.4], fill=(150, 170, 190))
            lat += 3
        lon += 4
    for n, lon, lat in PINS:
        cx, cy = px(lon, lat)
        d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=RED, outline=(255, 255, 255))
        t = str(n)
        f = F("sansB", 8)
        d.text((cx - f.getlength(t) / 2, cy - 4.5), t, font=f, fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    y = 8
    # --- masthead ---
    d.text((M, y), "THE WORLD ON ONE PAGE", font=F("sansB", 11), fill=RED)
    rk = "THURSDAY 3 DECEMBER 2026 \u00b7 ALL TIMES UTC"
    d.text((M + IW - F("sansB", 11).getlength(rk), y), rk, font=F("sansB", 11), fill=INK)
    y += 16
    title = "Thursday 3 December 2026"
    tf = F("serifB", 30)
    d.text((M + (IW - tf.getlength(title)) / 2, y), title, font=tf, fill=INK)
    y += 36
    sub = "THE DAY'S WORLD NEWS \u2014 WHAT HAPPENED, WHERE, AND WHY IT MATTERS"
    sf = F("sans", 10)
    d.text((M + (IW - sf.getlength(sub)) / 2, y), sub, font=sf, fill=GREY)
    y += 15
    rule(d, M, y, IW, width=2)
    y += 5
    # --- counts strip ---
    d.rectangle([M, y, M + IW, y + 17], fill=INK)
    strip = "31 DATED STORIES  \u00b7  11 REGIONS  \u00b7  13 DRAWN SCENES  \u00b7  EVERY DATE CHECKED"
    bf = F("sansB", 11)
    d.text((M + (IW - bf.getlength(strip)) / 2, y + 2), strip, font=bf, fill=(255, 255, 255))
    y += 22
    # --- UTC timeline: 3 cols x 2 rows ---
    y = section_head(d, M, y, IW, "THE DAY IN UTC")
    col_w = IW // 3
    for i, (t, txt) in enumerate(UTC_ITEMS):
        cx = M + (i % 3) * col_w
        cy = y + (i // 3) * 20
        d.text((cx, cy), t, font=F("sansB", 10), fill=RED)
        d.text((cx + 38, cy), txt, font=F("sans", 10), fill=INK)
    y += 42
    # --- numbers: 3 cols x 2 rows ---
    y = section_head(d, M, y, IW, "THE DAY IN NUMBERS")
    for i, (num, txt) in enumerate(NUMBERS):
        cx = M + (i % 3) * col_w
        cy = y + (i // 3) * 20
        nf = F("serifB", 15)
        d.text((cx, cy), num, font=nf, fill=RED)
        nw = nf.getlength(num)
        lines = wrap(txt, F("sans", 9), col_w - nw - 10)
        text_block(d, cx + nw + 6, cy + 2, lines[:2], F("sans", 9), leading=10)
    y += 42
    # --- top stories: 3 cards ---
    y = section_head(d, M, y, IW, "TOP STORIES")
    card_w = (IW - 2 * 10) // 3
    card_h = 132
    for i, (key, n, kick, head, body, src) in enumerate(TOP):
        cx = M + i * (card_w + 10)
        d.rectangle([cx, y, cx + card_w, y + card_h], outline=GREY)
        SCENES[key](d, cx + 1, y + 1, card_w - 2, 52)
        badge(d, cx + 14, y + 14, n)
        ty = y + 56
        d.text((cx + 6, ty), kick, font=F("sansB", 8), fill=RED)
        ty += 11
        ty = text_block(d, cx + 6, ty, wrap(head, F("serifB", 13), card_w - 12),
                        F("serifB", 13), leading=15)
        ty = text_block(d, cx + 6, ty + 1, wrap(body, F("sans", 9), card_w - 12),
                        F("sans", 9), leading=11)
        d.text((cx + 6, y + card_h - 12), src, font=F("sansB", 7), fill=GREY)
    y += card_h + 6
    # --- more of the day: 5 cols x 2 rows ---
    y = section_head(d, M, y, IW, "MORE OF THE DAY")
    sc_w = (IW - 4 * 8) // 5
    sc_h = 96
    for i, (key, n, kick, head, body, src) in enumerate(SMALL):
        cx = M + (i % 5) * (sc_w + 8)
        cy = y + (i // 5) * (sc_h + 6)
        d.rectangle([cx, cy, cx + sc_w, cy + sc_h], outline=GREY)
        SCENES[key](d, cx + 1, cy + 1, sc_w - 2, 32)
        badge(d, cx + 12, cy + 12, n, r=6)
        ty = cy + 35
        d.text((cx + 5, ty), kick, font=F("sansB", 7), fill=RED)
        ty += 10
        ty = text_block(d, cx + 5, ty, wrap(head, F("serifB", 10), sc_w - 10),
                        F("serifB", 10), leading=11)
        ty = text_block(d, cx + 5, ty, wrap(body, F("sans", 8), sc_w - 10),
                        F("sans", 8), leading=9)
        d.text((cx + 5, cy + sc_h - 10), src, font=F("sansB", 6), fill=GREY)
    y += 2 * sc_h + 6 + 6
    # --- map + regions ---
    y = section_head(d, M, y, IW, "WHERE IT HAPPENED")
    map_w, map_h = 640, 112
    draw_map(d, M, y, map_w, map_h)
    rx = M + map_w + 12
    rw = IW - map_w - 12
    d.text((rx, y), "11 REGIONS \u2014 31 STORIES", font=F("sansB", 10), fill=INK)
    half = rw // 2
    for i, (name, cnt) in enumerate(REGIONS):
        col = 0 if i < 6 else 1
        row = i if i < 6 else i - 6
        rx2 = rx + col * half
        ry2 = y + 15 + row * 15
        d.text((rx2, ry2), name, font=F("sans", 9), fill=INK)
        c = str(cnt)
        d.text((rx2 + half - 10 - F("sansB", 9).getlength(c), ry2), c,
               font=F("sansB", 9), fill=RED)
    d.text((rx, y + map_h - 12), "Numbered pins = the 13 scenes above.",
           font=F("sansI" if False else "serifI", 8), fill=GREY)
    y += map_h + 6
    # --- also on thursday: 2 cols x 9 ---
    y = section_head(d, M, y, IW, "ALSO ON THURSDAY")
    col_w2 = IW // 2
    for i, (grp, txt) in enumerate(ALSO):
        cx = M + (i // 9) * col_w2
        cy = y + (i % 9) * 17
        gf = F("sansB", 8)
        d.text((cx, cy), grp + " \u2014 ", font=gf, fill=RED)
        gw = gf.getlength(grp + " \u2014 ")
        lines = wrap(txt, F("sans", 8), col_w2 - gw - 8)
        text_block(d, cx + gw, cy, lines[:1], F("sans", 8), leading=10)
    y += 9 * 17 + 4
    # --- date check box ---
    box_h = 66
    d.rectangle([M, y, M + IW, y + box_h], fill=(255, 244, 214), outline=RED, width=2)
    d.text((M + 8, y + 4), "DATE CHECK \u2014 NOT 3 DECEMBER, SO NOT IN THE COUNT",
           font=F("sansB", 10), fill=RED)
    ty = text_block(d, M + 8, y + 19, wrap(DATE_CHECK_1, F("sans", 9), IW - 16),
                    F("sans", 9), leading=11)
    text_block(d, M + 8, ty + 2, wrap(DATE_CHECK_2, F("sans", 9), IW - 16),
               F("sans", 9), leading=11)
    y += box_h + 5
    # --- footer ---
    fl = wrap(FOOTER, F("sans", 8), IW)
    text_block(d, M, y, fl, F("sans", 8), fill=GREY, leading=10, align="center", width=IW)
    img.save("entry.png")
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
