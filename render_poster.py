#!/usr/bin/env python3
"""Render the Thursday 3 December 2026 world-news front page (1024x1024 PNG).

Original artwork: flat pictograms drawn with PIL, no photos, no downloads.
All facts are the verified Dec 3 stories listed in the entry data below.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "entry.png")

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

PAPER = (247, 242, 231)
INK = (20, 33, 61)
RED = (185, 28, 28)
MUTED = (90, 90, 82)
RULE = (20, 33, 61)
BOX = (255, 255, 255)
CREAM2 = (239, 231, 211)
OCEAN = (198, 222, 235)
LAND = (232, 222, 196)


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, font, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def block(d, x, y, text, font, maxw, fill=INK, lh=None):
    """Draw wrapped text; return y just below the last line."""
    if lh is None:
        lh = int(font.size * 1.22)
    for ln in wrap(d, text, font, maxw):
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y


def centre(d, cx, y, text, font, fill=INK):
    d.text((cx - d.textlength(text, font=font) / 2, y), text, font=font, fill=fill)


def tag_colour(tag):
    if tag.startswith("CONFIRMED"):
        return (27, 94, 32)
    if tag.startswith("OFFICIAL"):
        return (21, 58, 120)
    return (146, 64, 14)


# ---------------------------------------------------------------- pictograms
def icon(d, kind, x, y, w, h):
    """One flat pictogram inside box (x, y, w, h)."""
    cx, cy = x + w / 2, y + h / 2
    if kind == "strikes":
        for bx, bw, bh in [(x + 4, 16, 34), (x + 22, 20, 46), (x + 44, 16, 28)]:
            d.rectangle([bx, y + h - bh, bx + bw, y + h - 4], fill=(52, 68, 96))
            for wy in range(3):
                d.rectangle([bx + 3, y + h - bh + 6 + wy * 10, bx + bw - 3,
                             y + h - bh + 10 + wy * 10], fill=(247, 201, 72))
        d.ellipse([cx - 12, y + 2, cx + 12, y + 26], fill=(247, 201, 72))
        for a, b in [(-14, -4), (14, -4), (0, -14), (-10, 8), (10, 8)]:
            d.line([cx, y + 14, cx + a, y + 14 + b], fill=(185, 28, 28), width=3)
    elif kind == "flags":
        d.rectangle([x + 6, y + 8, x + w - 6, y + h - 8], fill=(120, 40, 40))
        d.rectangle([x + 10, y + 12, x + 26, y + 24], fill=(247, 201, 72))
        d.rectangle([x + 30, y + 26, x + w - 10, y + 38], fill=(247, 242, 231))
        d.rectangle([x + 6, y + h - 12, x + w - 6, y + h - 6], fill=(52, 68, 96))
        d.ellipse([cx - 5, y + 14, cx + 5, y + 24], fill=(247, 201, 72))
    elif kind == "boat":
        d.polygon([(x + 10, y + h - 22), (x + w - 10, y + h - 22),
                   (x + w - 20, y + h - 8), (x + 20, y + h - 8)], fill=(120, 40, 40))
        d.rectangle([cx - 3, y + 8, cx + 3, y + h - 22], fill=(52, 68, 96))
        d.polygon([(cx + 3, y + 10), (cx + 22, y + 26), (cx + 3, y + 26)],
                  fill=(247, 242, 231))
        for wy in (y + h - 4, y + h - 1):
            d.arc([x + 2, wy - 4, x + w - 2, wy + 4], 0, 180, fill=(21, 58, 120), width=2)
    elif kind == "thermo":
        d.ellipse([cx - 11, y + h - 24, cx + 11, y + h - 2], fill=(185, 28, 28))
        d.rectangle([cx - 5, y + 10, cx + 5, y + h - 14], fill=(185, 28, 28))
        d.ellipse([cx - 7, y + h - 20, cx + 7, y + h - 6], fill=(247, 201, 72))
        d.ellipse([cx + 8, y + 4, cx + 20, y + 16], fill=(247, 201, 72))
        for a in range(8):
            import math
            x1 = cx + 14 + 9 * math.cos(a * 0.785)
            y1 = y + 10 + 9 * math.sin(a * 0.785)
            d.line([cx + 14, y + 10, x1, y1], fill=(247, 201, 72), width=2)
    elif kind == "gavel":
        d.rectangle([x + 8, y + 14, x + w - 8, y + 28], fill=(120, 82, 40))
        d.line([cx, y + 28, cx + 14, y + h - 14], fill=(120, 82, 40), width=6)
        d.rectangle([x + 12, y + h - 16, x + w - 12, y + h - 8], fill=(52, 68, 96))
    elif kind == "space":
        d.ellipse([x + 4, y + h - 26, x + 34, y + h - 2], fill=(21, 58, 120))
        d.arc([x + 4, y + h - 26, x + 34, y + h - 2], 0, 360, fill=(247, 242, 231), width=2)
        d.rectangle([cx - 4, y + 12, cx + 4, y + 30], fill=(247, 201, 72))
        d.rectangle([cx - 18, y + 16, cx - 6, y + 26], fill=(52, 68, 96))
        d.rectangle([cx + 6, y + 16, cx + 18, y + 26], fill=(52, 68, 96))
        d.ellipse([x + w - 14, y + 4, x + w - 6, y + 12], fill=(247, 242, 231))
    elif kind == "tower":
        d.rectangle([cx - 12, y + 6, cx + 12, y + h - 6], fill=(52, 68, 96))
        d.rectangle([cx - 18, y + 2, cx + 18, y + 8], fill=(185, 28, 28))
        for wy in range(4):
            d.rectangle([cx - 8, y + 14 + wy * 12, cx + 8, y + 20 + wy * 12],
                        fill=(247, 201, 72))
        for dx, dy in [(-12, 10), (11, 22), (-11, 30)]:
            d.ellipse([cx + dx - 3, y + dy, cx + dx + 3, y + dy + 6], fill=(185, 28, 28))
    elif kind == "capitol":
        d.polygon([(cx, y + 4), (cx + 14, y + 18), (cx - 14, y + 18)], fill=(52, 68, 96))
        d.rectangle([x + 8, y + 18, x + w - 8, y + 26], fill=(52, 68, 96))
        for bx in range(4):
            d.rectangle([x + 12 + bx * 13, y + 26, x + 20 + bx * 13, y + h - 8],
                        fill=(120, 40, 40))
        d.rectangle([x + 6, y + h - 8, x + w - 6, y + h - 2], fill=(52, 68, 96))
    elif kind == "tanker":
        d.polygon([(x + 6, y + h - 20), (x + w - 6, y + h - 20),
                   (x + w - 14, y + h - 8), (x + 14, y + h - 8)], fill=(21, 58, 120))
        d.rectangle([cx - 4, y + 10, cx + 4, y + h - 20], fill=(52, 68, 96))
        d.ellipse([cx + 8, y + 4, cx + 18, y + 14], fill=(52, 68, 96))
        for k in range(8):
            import math
            px, py = cx + 13, y + 9
            d.line([px, py, px + 5 * math.cos(k * 0.785), py + 5 * math.sin(k * 0.785)],
                   fill=(185, 28, 28), width=2)
        d.arc([x + 2, y + h - 6, x + w - 2, y + h + 2], 0, 180, fill=(21, 58, 120), width=2)
    elif kind == "chip":
        d.rectangle([cx - 14, cy - 14, cx + 14, cy + 14], fill=(21, 58, 120))
        d.rectangle([cx - 6, cy - 6, cx + 6, cy + 6], fill=(247, 201, 72))
        for k in range(3):
            for sx in (-1, 1):
                d.line([cx + sx * 14, cy - 8 + k * 8, cx + sx * 19, cy - 8 + k * 8],
                       fill=(52, 68, 96), width=3)
            d.line([cx - 8 + k * 8, cy - 14, cx - 8 + k * 8, cy - 22],
                   fill=(52, 68, 96), width=3)
            d.line([cx - 8 + k * 8, cy + 14, cx - 8 + k * 8, cy + 22],
                   fill=(52, 68, 96), width=3)
    elif kind == "flood":
        d.polygon([(cx - 18, y + 16), (cx, y + 4), (cx + 18, y + 16)], fill=(120, 40, 40))
        d.rectangle([cx - 14, y + 16, cx + 14, y + 34], fill=(52, 68, 96))
        for wy in (y + 38, y + 46):
            d.arc([x + 2, wy - 4, x + w - 2, wy + 4], 0, 180, fill=(21, 58, 120), width=3)
    elif kind == "church":
        d.rectangle([x + 14, y + 20, x + w - 14, y + h - 6], fill=(232, 222, 196),
                    outline=(52, 68, 96), width=2)
        d.polygon([(x + 10, y + 20), (cx, y + 6), (x + w - 10, y + 20)], fill=(120, 40, 40))
        d.polygon([(cx - 5, y + 22), (cx, y + 12), (cx + 5, y + 22)], fill=(247, 120, 30))
        d.ellipse([cx - 4, y + 18, cx + 4, y + 26], fill=(247, 120, 30))
    elif kind == "border":
        for bx in range(4):
            d.rectangle([x + 2 + bx * 8, y + 10, x + 9 + bx * 8, y + h - 14],
                        fill=(185, 28, 28) if bx % 2 == 0 else (247, 242, 231),
                        outline=(52, 68, 96))
        d.rectangle([x + 4, y + h - 14, x + w - 4, y + h - 8], fill=(52, 68, 96))
    else:  # charts
        for bx, bh in [(x + 8, 16), (x + 24, 26), (x + 40, 20), (x + 56, 34)]:
            d.rectangle([bx, y + h - 6 - bh, bx + 12, y + h - 6], fill=(21, 58, 120))
        d.line([(x + 6, y + 14), (x + w - 6, y + 6)], fill=(185, 28, 28), width=3)


# ------------------------------------------------------------------- content
HEROES = [
    ("UKRAINE · KYIV", "strikes",
     "Russian strikes kill 25 across Ukraine",
     "Drone and missile attacks kill at least 25 and damage the German "
     "embassy in Kyiv; a bus station strike kills 6.",
     "CONFIRMED · BBC, REUTERS"),
    ("CHINA · BEIJING", "flags",
     "Kim ends first state visit to China",
     "Kim Jong Un meets Xi Jinping in Beijing; the leaders pledge closer "
     "ties on his first state visit.",
     "CONFIRMED · AP, XINHUA"),
    ("MAURITANIA · ATLANTIC", "boat",
     "224 missing as migrant boat sinks",
     "A boat from Senegal runs aground off Mauritania; more than 100 are "
     "feared dead and about 224 are missing.",
     "CONFIRMED · AP, REUTERS"),
]

SMALL = [
    ("CLIMATE · WORLD", "thermo", "November first month above 2°C",
     "November passes 2°C above pre-industrial, a first.", "CONFIRMED · WMO"),
    ("SOUTH KOREA · SEOUL", "gavel", "Kim Keon Hee's 5-year term upheld",
     "Ex-first lady's five-year term upheld on appeal.",
     "CONFIRMED · YONHAP"),
    ("SPACE · EARTH", "space", "Clipper flies by Earth tonight",
     "Europa Clipper swings past Earth at 20:14 UTC.", "OFFICIAL · NASA"),
    ("SAUDI ARABIA · RIYADH", "tower", "Houthi missile debris injures 4 in Riyadh",
     "Missile debris hits a tower; four are hurt.",
     "CONFIRMED · AL JAZEERA"),
    ("USA · WASHINGTON", "capitol", "Senate passes Epstein files bill",
     "Senate passes the bill; it now goes to Trump.",
     "CONFIRMED · AP"),
    ("STRAIT OF HORMUZ", "tanker", "Tanker hits mine as US-Iran fight grows",
     "Tanker hits a mine; fighting in the strait peaks.",
     "REPORTED · REUTERS"),
    ("TECH · USA", "chip", "Nvidia chief faces Senate over China chips",
     "Jensen Huang testifies on chips reaching China.",
     "CONFIRMED · AL JAZEERA"),
    ("NEPAL · FLOODS", "flood", "Nepal flood toll nearly doubles to 5,366",
     "Flood toll revised to 5,366; missing declared dead.",
     "CONFIRMED · AP"),
    ("ISRAEL · WEST BANK", "church", "Israel dismantles 6 settler outposts",
     "Outposts removed after church arson draws rebuke.",
     "CONFIRMED · AP"),
    ("ESTONIA · BORDER", "border", "Estonia shuts all crossings with Russia",
     "All crossings close for six months, citing sabotage.",
     "OFFICIAL · REUTERS"),
]

TIMELINE = [
    ("Overnight", "Russian strikes hit Kyiv"),
    ("05:38", "Missile debris injures 4 in Riyadh"),
    ("09:37", "Saudi lifts danger alerts"),
    ("11:55", "Tanker hits mine in Hormuz"),
    ("13:28", "US-Iran fighting at peak"),
    ("20:14", "Clipper flies by Earth"),
]

NUMBERS = [
    ("25", "killed in strikes across Ukraine"),
    ("224", "missing off Mauritania"),
    ("5", "years: Kim Keon Hee term upheld"),
    ("2°C", "November, first month above"),
    ("700,000", "vehicles in Ford recall"),
    ("5,366", "Nepal flood death toll"),
]

# (group, place, text, source) — 28 one-liners
ALSO = [
    ("EUROPE", "Norway", "Governing party ousts Nobel Peace Prize chair", "AP"),
    ("EUROPE", "Eurozone", "Unemployment highest in 3 years", "Reuters"),
    ("EUROPE", "UK", "Inquiry into suspected AI cyberattack on pensions dept", "BBC"),
    ("EUROPE", "EU", "Nearly 9% cannot afford to heat their homes", "Eurostat"),
    ("EUROPE", "Romania & Bulgaria", "Strengthen Black Sea security", "Reuters"),
    ("MIDDLE EAST", "Yemen", "UN envoy: hostilities worsening; 124 strikes in 24h", "UN"),
    ("MIDDLE EAST", "Saudi Arabia", "Lifts danger alerts in Najran and Jazan", "SPA"),
    ("MIDDLE EAST", "Israel", "Eisenkot seals coalition deals, closer to replacing Netanyahu", "AP"),
    ("MIDDLE EAST", "Saudi Arabia & Qatar", "Seal defence pact", "Reuters"),
    ("MIDDLE EAST", "Hormuz", "LNG carrier with two Indians aboard hit by projectile", "Reuters"),
    ("MIDDLE EAST", "Trump", "US no longer seeks an Iran deal", "AP"),
    ("ASIA", "China", "Central bank assesses AI impact, keeps policy supportive", "Reuters"),
    ("ASIA", "Bangladesh", "PM Tarique Rahman urges resistance to banned Awami League", "AP"),
    ("AFRICA", "Ethiopia/Eritrea", "Abiy warns returning 100,000 Eritreans could cause chaos “without firing a shot”", "Reuters"),
    ("AFRICA", "Gambia", "Votes with marbles in Saturday's presidential election", "AP"),
    ("NORTH AMERICA", "USA", "Appeals court rejects BBC request in $10bn lawsuit", "AP"),
    ("NORTH AMERICA", "USA", "Google faces lawsuit over AI in education", "Reuters"),
    ("NORTH AMERICA", "USA", "US arrests Russian journalist in Washington", "AP"),
    ("NORTH AMERICA", "Canada", "Export-permit system offline after AI-driven cyberattack", "CBC"),
    ("NORTH AMERICA", "USA", "Supreme Court appears divided over state assault-weapons bans", "AP"),
    ("NORTH AMERICA", "Ford", "Recalls over 700,000 vehicles over toxic gas leak risk", "Reuters"),
    ("SOUTH AMERICA", "Venezuela", "Signs 85 oil and gas deals with 16 countries", "Reuters"),
    ("WORLD · TECH · CULTURE", "Google", "Launches Gemini 4 Live, real-time AI three times faster", "Google"),
    ("WORLD · TECH · CULTURE", "Spotify", "Wrapped crowns Bad Bunny most-streamed artist for a record fifth time", "Spotify"),
    ("WORLD · TECH · CULTURE", "Salesforce", "AI bet shows cracks as Agentforce grows but outlook disappoints", "Reuters"),
    ("WORLD · TECH · CULTURE", "China", "AI labs race to distill Google's newest Gemini models", "Reuters"),
    ("WORLD · TECH · CULTURE", "CISA", "Orders federal agencies to patch critical file-server flaw", "CISA"),
    ("WORLD · TECH · CULTURE", "UN", "International Day of Persons with Disabilities, 20 years of the rights convention", "UN"),
]

REGIONS = [
    ("Western Europe", 4), ("Eastern Europe", 3), ("Middle East", 9),
    ("East Asia", 4), ("South Asia", 2), ("West Africa", 2),
    ("East Africa", 1), ("North America", 9), ("South America", 1),
    ("World", 3), ("Tech & culture", 3),
]

# numbered pins on the map: (label no., x fraction, y fraction of map box)
PINS = [
    (1, 0.55, 0.26), (2, 0.80, 0.28), (3, 0.40, 0.52),
    (4, 0.88, 0.38), (5, 0.585, 0.50), (6, 0.20, 0.34),
    (7, 0.65, 0.42), (8, 0.76, 0.44), (9, 0.55, 0.36),
    (10, 0.50, 0.12), (11, 0.33, 0.62), (12, 0.90, 0.10),
    (13, 0.13, 0.42),
]


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    X, WW = 22, 980

    f_top = F(SANS_B, 11)
    f_mast = F(SERIF_B, 42)
    f_sub = F(SANS_B, 11)
    f_sec = F(SANS_B, 12)
    f_time = F(SANS_B, 13)
    f_tl = F(SANS, 10)
    f_num = F(SERIF_B, 21)
    f_numl = F(SANS, 10)
    f_kick = F(SANS_B, 10)
    f_hhead = F(SERIF_B, 15)
    f_hsum = F(SANS, 10)
    f_tag = F(SANS_B, 9)
    f_shead = F(SANS_B, 10)
    f_ssum = F(SANS, 9)
    f_stag = F(SANS_B, 8)
    f_also = F(SANS, 10)
    f_also_b = F(SANS_B, 10)
    f_grp = F(SANS_B, 10)
    f_map = F(SANS, 10)
    f_date = F(SANS, 10)
    f_foot = F(SANS, 9)

    # ---- top line
    d.text((X, 10), "THE WORLD ON ONE PAGE", font=f_top, fill=RED)
    r = "41 STORIES · 11 REGIONS · 13 SCENES · EVERY ONE FROM THIS THURSDAY"
    d.text((X + WW - d.textlength(r, font=f_top), 10), r, font=f_top, fill=INK)
    d.line([(X, 28), (X + WW, 28)], fill=RULE, width=2)

    # ---- masthead
    centre(d, 512, 32, "Thursday 3 December 2026", f_mast, INK)
    centre(d, 512, 76, "THE DAY'S WORLD NEWS — WHAT HAPPENED, WHERE, AND WHAT IT MEANS",
           f_sub, MUTED)
    d.line([(X, 92), (X + WW, 92)], fill=RULE, width=1)

    # ---- timeline strip
    y = 98
    d.text((X, y), "THE DAY IN UTC", font=f_sec, fill=RED)
    y += 16
    cw = WW / 6
    for i, (t, ev) in enumerate(TIMELINE):
        cx0 = X + i * cw
        d.rectangle([cx0 + 2, y, cx0 + cw - 2, y + 44], fill=BOX,
                    outline=(200, 190, 165))
        d.text((cx0 + 8, y + 3), t, font=f_time, fill=RED)
        block(d, cx0 + 8, y + 19, ev, f_tl, cw - 14, lh=11)
    y += 50

    # ---- numbers strip
    d.text((X, y), "THE DAY IN NUMBERS", font=f_sec, fill=RED)
    y += 16
    for i, (n, lab) in enumerate(NUMBERS):
        cx0 = X + i * cw
        d.rectangle([cx0 + 2, y, cx0 + cw - 2, y + 48], fill=CREAM2,
                    outline=(200, 190, 165))
        centre(d, cx0 + cw / 2, y + 2, n, f_num, INK)
        block(d, cx0 + 8, y + 25, lab, f_numl, cw - 16, lh=11)
    y += 54

    # ---- heroes
    d.text((X, y), "TOP STORIES", font=f_sec, fill=RED)
    y += 15
    hy, hh = y, 142
    hw = 320
    for i, (kick, kind, head, summ, tag) in enumerate(HEROES):
        hx = X + i * (hw + 10)
        d.rectangle([hx, hy, hx + hw, hy + hh], fill=BOX, outline=(200, 190, 165))
        d.rectangle([hx + 1, hy + 1, hx + hw - 1, hy + 46], fill=(214, 228, 240))
        icon(d, kind, hx + hw / 2 - 36, hy + 2, 72, 42)
        d.text((hx + 10, hy + 50), kick, font=f_kick, fill=RED)
        yy = block(d, hx + 10, hy + 62, head, f_hhead, hw - 20, lh=18)
        yy = block(d, hx + 10, yy + 2, summ, f_hsum, hw - 20, lh=12)
        d.text((hx + 10, hy + hh - 14), tag, font=f_tag, fill=tag_colour(tag))
    y = hy + hh + 8

    # ---- small scenes, 2 rows x 5
    d.text((X, y), "MORE OF THE DAY", font=f_sec, fill=RED)
    y += 15
    sw, sh = 192, 70
    for row in range(2):
        for col in range(5):
            k = row * 5 + col
            kick, kind, head, summ, tag = SMALL[k]
            sx = X + col * (sw + 5)
            sy = y + row * (sh + 5)
            d.rectangle([sx, sy, sx + sw, sy + sh], fill=BOX,
                        outline=(200, 190, 165))
            d.rectangle([sx + 1, sy + 1, sx + 40, sy + sh - 1], fill=(214, 228, 240))
            icon(d, kind, sx + 3, sy + 10, 34, 48)
            tx = sx + 44
            d.text((tx, sy + 3), kick, font=F(SANS_B, 8), fill=RED)
            yy = block(d, tx, sy + 13, head, f_shead, sw - 48, lh=12)
            yy = block(d, tx, yy, summ, f_ssum, sw - 48, lh=11)
            d.text((tx, sy + sh - 9), tag, font=f_stag, fill=tag_colour(tag))
    y = y + 2 * sh + 5 + 8

    # ---- bottom: map (left) + also list (right)
    by = y
    bh = 1024 - 104 - by  # reserves the date-check box and footer below
    mx, mw = X, 300
    d.rectangle([mx, by, mx + mw, by + bh], fill=BOX, outline=(200, 190, 165))
    d.text((mx + 10, by + 8), "WHERE IT HAPPENED", font=f_sec, fill=RED)
    d.text((mx + 10, by + 26), "Numbered pins = the 13 scenes above",
           font=f_map, fill=MUTED)
    mapx, mapy, mapw, maph = mx + 10, by + 46, mw - 20, 150
    d.rectangle([mapx, mapy, mapx + mapw, mapy + maph], fill=OCEAN)
    # rough continents
    d.ellipse([mapx + 8, mapy + 18, mapx + 82, mapy + 62], fill=LAND)      # N America
    d.ellipse([mapx + 42, mapy + 68, mapx + 82, mapy + 122], fill=LAND)     # S America
    d.ellipse([mapx + 118, mapy + 62, mapx + 152, mapy + 118], fill=LAND)   # Africa
    d.ellipse([mapx + 128, mapy + 8, mapx + 168, mapy + 46], fill=LAND)     # Europe
    d.polygon([(mapx + 168, mapy + 12), (mapx + 268, mapy + 8),
               (mapx + 272, mapy + 78), (mapx + 200, mapy + 86),
               (mapx + 172, mapy + 52)], fill=LAND)                        # Asia
    d.ellipse([mapx + 228, mapy + 128, mapx + 262, mapy + 152], fill=LAND)  # Oceania
    d.ellipse([mapx + 232, mapy + 158, mapx + 262, mapy + 172], fill=LAND)
    for n, fx, fy in PINS:
        px, py = mapx + fx * mapw, mapy + fy * maph
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=(255, 255, 255))
        t = str(n)
        d.text((px - d.textlength(t, font=F(SANS_B, 9)) / 2, py - 6), t,
               font=F(SANS_B, 9), fill=(255, 255, 255))
    ry = mapy + maph + 12
    d.text((mx + 10, ry), "11 REGIONS — 41 STORIES", font=f_sec, fill=INK)
    ry += 18
    for name, cnt in REGIONS:
        d.text((mx + 10, ry), name, font=f_map, fill=INK)
        c = str(cnt)
        d.text((mx + mw - 12 - d.textlength(c, font=F(SANS_B, 10)), ry), c,
               font=F(SANS_B, 10), fill=INK)
        ry += 11

    ax, aw = X + 312, WW - 312
    d.rectangle([ax, by, ax + aw, by + bh], fill=BOX, outline=(200, 190, 165))
    d.text((ax + 10, by + 8), "ALSO ON THURSDAY 3 DECEMBER", font=f_sec, fill=RED)
    ay = by + 30
    prev_grp = None
    for grp, place, text, src in ALSO:
        line_y = ay
        xcur = ax + 10
        if grp != prev_grp:
            d.text((xcur, line_y), grp + " · ", font=f_grp, fill=RED)
            xcur += d.textlength(grp + " · ", font=f_grp)
            prev_grp = grp
        d.text((xcur, line_y), place + " — ", font=f_also_b, fill=INK)
        xcur += d.textlength(place + " — ", font=f_also_b)
        d.text((xcur, line_y), text + " ", font=f_also, fill=INK)
        xcur += d.textlength(text + " ", font=f_also)
        d.text((xcur, line_y), "(" + src + ")", font=f_also, fill=MUTED)
        ay += 11

    # ---- date check
    dy = by + bh + 8
    d.rectangle([X, dy, X + WW, dy + 56], fill=CREAM2, outline=(200, 190, 165))
    d.text((X + 10, dy + 6), "DATE CHECK — LEFT OUT ON PURPOSE", font=f_sec, fill=RED)
    block(d, X + 10, dy + 22,
          "First reported BEFORE Thursday: China space-weapon test (Wed) · "
          "West Bank church arson (Wed) · UN Horn famine warning (Tue) · "
          "Rubio: Ukraine war could spread (Tue).",
          f_date, WW - 20, lh=13)
    d.text((X + 10, dy + 40),
           "Not yet known: Gambia's marble vote (Sat) · the Epstein bill's signing · "
           "Clipper flyby data (after 20:14 UTC).",
           font=f_date, fill=INK)

    # ---- footer
    fy = dy + 64
    d.line([(X, fy), (X + WW, fy)], fill=RULE, width=1)
    d.text((X, fy + 5),
           "All stories first reported Thu 3 Dec 2026.",
           font=f_foot, fill=INK)
    leg = ("CONFIRMED = 2+ outlets · OFFICIAL = on the record · REPORTED = one outlet")
    d.text((X + WW - d.textlength(leg, font=f_foot), fy + 5), leg,
           font=f_foot, fill=MUTED)
    srcs = "Sources: AP, Reuters, AFP, BBC, Yonhap, Al Jazeera, NASA, UN · Original drawings."
    centre(d, 512, fy + 18, srcs, f_foot, MUTED)
    return img


if __name__ == "__main__":
    poster = render()
    poster.save(OUT, format="PNG", optimize=True)
    print("saved", OUT, poster.size, os.path.getsize(OUT), "bytes")
