"""Render the Thursday 3 December 2026 world-news poster (v2).

Draws one clean front page with PIL: a masthead, a UTC timeline, a
numbers strip, 3 large lead scenes, 10 small scenes, a dotted world map
with numbered pins, an 18-item 'Also on Thursday' list (31 stories in
all, across 11 regions), and a DATE CHECK box. Saves entry.png.
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))

W, H = 2400, 3800
M = 70
CW = W - 2 * M

PAPER = (247, 243, 234)
INK = (26, 26, 46)
RED = (176, 30, 36)
BLUE = (31, 78, 121)
GREEN = (30, 107, 52)
SKY = (220, 233, 245)
SKY2 = (203, 224, 238)
TAN = (232, 222, 196)
CARD = (255, 255, 255)
LINE = (26, 26, 46)
SOFT = (120, 116, 108)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit in width."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill=INK, leading=None, align="left",
               width=None):
    """Draw lines; return the y just below the last line."""
    if leading is None:
        leading = int(fnt.size * 1.22)
    for line in lines:
        if align == "center":
            lx = x + (width - draw.textlength(line, font=fnt)) / 2
        else:
            lx = x
        draw.text((lx, y), line, font=fnt, fill=fill)
        y += leading
    return y


def section_head(draw, x, y, label, width=None):
    fnt = font(SANS_B, 34)
    draw.text((x, y), label, font=fnt, fill=RED)
    return y + 46


def badge(draw, x, y, num, r=26):
    """Red circle with a white scene number."""
    draw.ellipse([x, y, x + 2 * r, y + 2 * r], fill=RED,
                 outline=(255, 255, 255), width=3)
    fnt = font(SANS_B, 30)
    s = str(num)
    tw = draw.textlength(s, font=fnt)
    draw.text((x + r - tw / 2, y + r - 17), s, font=fnt, fill=(255, 255, 255))


def card(draw, x, y, w, h, fill=CARD):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=fill,
                           outline=LINE, width=2)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- top kicker -------------------------------------------------
    y = 34
    f_kick = font(SANS_B, 30)
    d.text((M, y), "THE WORLD ON ONE PAGE", font=f_kick, fill=RED)
    right = "THURSDAY 3 DECEMBER 2026  ·  ALL TIMES UTC"
    d.text((W - M - d.textlength(right, font=f_kick), y), right,
           font=f_kick, fill=INK)
    d.line([(M, 78), (W - M, 78)], fill=INK, width=4)

    # ---- masthead ---------------------------------------------------
    f_mast = font(SERIF_B, 150)
    title = "Thursday 3 December 2026"
    tw = d.textlength(title, font=f_mast)
    d.text(((W - tw) / 2, 92), title, font=f_mast, fill=INK)
    f_sub = font(SANS, 34)
    sub = "THE DAY'S WORLD NEWS — WHAT HAPPENED, WHERE, AND WHY IT MATTERS"
    tw = d.textlength(sub, font=f_sub)
    d.text(((W - tw) / 2, 262), sub, font=f_sub, fill=INK)

    # ---- counts strip ----------------------------------------------
    y = 322
    d.line([(M, y), (W - M, y)], fill=INK, width=3)
    f_cnt = font(SANS_B, 40)
    counts = "31 DATED STORIES  ·  11 REGIONS  ·  13 DRAWN SCENES  ·  EVERY DATE CHECKED"
    tw = d.textlength(counts, font=f_cnt)
    d.text(((W - tw) / 2, y + 12), counts, font=f_cnt, fill=INK)
    d.line([(M, y + 66), (W - M, y + 66)], fill=INK, width=3)

    # ---- the day in UTC --------------------------------------------
    y = section_head(d, M, 410, "THE DAY IN UTC")
    timeline = [
        ("05:38", "Missile debris injures 4 in Riyadh"),
        ("08:30", "Mall strike hits Kyiv, 4 killed"),
        ("09:37", "Saudi lifts danger alerts"),
        ("11:55", "Tanker hits mine in Hormuz"),
        ("13:28", "US–Iran fighting at peak"),
        ("20:14", "Clipper flies by Earth"),
    ]
    bw = (CW - 5 * 14) // 6
    f_time = font(SANS_B, 40)
    f_tl = font(SANS, 29)
    for i, (t, txt) in enumerate(timeline):
        x = M + i * (bw + 14)
        card(d, x, y, bw, 158)
        d.text((x + 16, y + 12), t, font=f_time, fill=RED)
        text_block(d, x + 16, y + 66, wrap(d, txt, f_tl, bw - 32), f_tl,
                   leading=36)

    # ---- the day in numbers ----------------------------------------
    y = section_head(d, M, 622, "THE DAY IN NUMBERS")
    numbers = [
        ("24", "killed Wed across Ukraine (Interior Ministry)"),
        ("224", "dead as migrant boat sinks off Mauritania"),
        ("5", "years: Kim Keon Hee term upheld (9 in all)"),
        ("2.05°C", "November above pre-industrial — a first"),
        ("700,000", "Ford vehicles recalled over toxic gas leak"),
        ("5,366", "Nepal flood toll after 3,915 missing declared dead"),
    ]
    f_num = font(SERIF_B, 76)
    f_nlab = font(SANS, 28)
    for i, (n, lab) in enumerate(numbers):
        x = M + i * (bw + 14)
        card(d, x, y, bw, 168)
        d.text((x + 16, y + 10), n, font=f_num, fill=INK)
        text_block(d, x + 16, y + 96, wrap(d, lab, f_nlab, bw - 32), f_nlab,
                   leading=34)

    # ---- top stories ------------------------------------------------
    y = section_head(d, M, 836, "TOP STORIES")
    cw3 = (CW - 2 * 20) // 3
    f_kick = font(SANS_B, 30)
    f_head = font(SERIF_B, 54)
    f_body = font(SANS, 30)
    f_src = font(SANS_B, 26)
    for i, (kind, kick, head, body, src) in enumerate(LEADS):
        x = M + i * (cw3 + 20)
        card(d, x, y, cw3, 700)
        draw_scene(img, d, x + 2, y + 2, cw3 - 4, 300, kind, i + 1)
        d.text((x + 20, y + 322), kick, font=f_kick, fill=RED)
        yy = text_block(d, x + 20, y + 360,
                        wrap(d, head, f_head, cw3 - 40), f_head, leading=62)
        yy = text_block(d, x + 20, yy + 10,
                        wrap(d, body, f_body, cw3 - 40), f_body, leading=38)
        d.text((x + 20, y + 700 - 44), src, font=f_src, fill=GREEN)

    # ---- more of the day --------------------------------------------
    y = section_head(d, M, 1590, "MORE OF THE DAY")
    cw5 = (CW - 4 * 16) // 5
    f_kick2 = font(SANS_B, 24)
    f_head2 = font(SERIF_B, 33)
    f_body2 = font(SANS, 26)
    f_src2 = font(SANS_B, 22)
    for i, (kind, kick, head, body, src) in enumerate(SMALL):
        row, col = divmod(i, 5)
        x = M + col * (cw5 + 16)
        yy0 = y + row * 376
        card(d, x, yy0, cw5, 360)
        draw_scene(img, d, x + 2, yy0 + 2, cw5 - 4, 140, kind, i + 4)
        d.text((x + 14, yy0 + 152), kick, font=f_kick2, fill=RED)
        yy = text_block(d, x + 14, yy0 + 182,
                        wrap(d, head, f_head2, cw5 - 28), f_head2, leading=38)
        yy = text_block(d, x + 14, yy + 4,
                        wrap(d, body, f_body2, cw5 - 28), f_body2, leading=31)
        d.text((x + 14, yy0 + 360 - 30), src, font=f_src2, fill=GREEN)

    return img, d


# ------------------------------------------------------------- map data
# Coarse continent outlines in (lon, lat); drawn as a stylised map.
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 76),
     (-75, 73), (-65, 60), (-55, 52), (-60, 46), (-70, 42), (-75, 35),
     (-80, 26), (-85, 30), (-90, 21), (-97, 16), (-105, 20), (-115, 28),
     (-125, 40), (-125, 49), (-140, 60), (-155, 58), (-168, 66)],
    [(-80, 10), (-75, 5), (-60, 8), (-50, 0), (-35, -8), (-40, -20),
     (-48, -28), (-58, -38), (-65, -45), (-70, -54), (-73, -40),
     (-70, -20), (-80, -5), (-80, 10)],
    [(-45, 60), (-30, 68), (-20, 70), (-25, 76), (-45, 80), (-58, 76),
     (-55, 70), (-45, 60)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 58), (10, 59), (18, 56),
     (21, 55), (24, 60), (30, 70), (40, 68), (45, 60), (40, 55), (35, 50),
     (30, 46), (28, 41), (23, 40), (19, 42), (12, 44), (8, 44), (3, 42),
     (-2, 37), (-10, 36)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28),
     (40, 15), (43, 11), (48, 11), (51, 10), (45, 0), (40, -10), (35, -20),
     (32, -28), (28, -33), (20, -35), (15, -28), (12, -18), (13, -10),
     (9, 4), (4, 6), (-8, 5), (-13, 8), (-17, 15)],
    [(40, 68), (60, 70), (80, 73), (100, 76), (120, 73), (140, 72),
     (160, 70), (178, 66), (170, 60), (160, 55), (145, 60), (140, 40),
     (130, 35), (127, 40), (120, 30), (110, 20), (105, 10), (100, 8),
     (95, 15), (90, 22), (85, 20), (80, 8), (77, 8), (75, 20), (70, 25),
     (65, 25), (60, 25), (55, 26), (50, 28), (48, 30), (45, 35), (42, 40),
     (40, 55), (40, 68)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (130, -32), (137, -35),
     (140, -38), (145, -38), (150, -37), (153, -27), (146, -19), (142, -11),
     (136, -12), (132, -11), (126, -14), (122, -17), (113, -22)],
]

# (lon, lat) of the 13 drawn scenes, in scene order. A few pins are nudged
# a few degrees so neighbouring pins do not overlap on the small map.
PINS = [(34.0, 47.0), (112.0, 43.0), (-17.0, 21.0), (0.0, 0.0),
        (130.0, 33.0), (-30.0, 8.0), (43.0, 22.0), (-77.0, 38.9),
        (59.0, 28.0), (-122.0, 37.4), (85.3, 27.7), (35.2, 31.9),
        (19.0, 63.0)]

REGIONS = [
    ("Western Europe", 4), ("Eastern Europe", 3), ("Middle East", 6),
    ("Gulf & Hormuz", 2), ("East Asia", 3), ("South Asia", 2),
    ("West Africa", 1), ("North America", 7), ("South America", 1),
    ("Climate", 1), ("Space", 1),
]

ALSO = [
    ("WESTERN EUROPE", [
        ("Norway", "Governing party ousts Nobel Peace Prize chair (AP)"),
        ("Eurozone", "Unemployment highest in 3 years (Reuters)"),
        ("UK", "Inquiry into suspected AI cyberattack on pensions dept (BBC)"),
        ("EU", "Nearly 9% cannot afford to heat their homes (Eurostat)"),
    ]),
    ("EASTERN EUROPE", [
        ("Romania & Bulgaria", "Strengthen Black Sea security (Reuters)"),
    ]),
    ("MIDDLE EAST", [
        ("Yemen", "UN envoy: hostilities worsening; 124 strikes in 24h (UN)"),
        ("Saudi Arabia", "Lifts danger alerts in Najran and Jazan (SPA)"),
        ("Israel", "Eisenkot seals coalition deals, closer to replacing Netanyahu (AP)"),
        ("Saudi Arabia & Qatar", "Seal defence pact (Reuters)"),
    ]),
    ("GULF & HORMUZ", [
        ("Hormuz", "LNG carrier with two Iranians aboard hit by projectile (Reuters)"),
    ]),
    ("NORTH AMERICA", [
        ("Trump", "US no longer seeks an Iran deal (AP)"),
        ("USA", "Appeals court rejects BBC request in $10bn lawsuit (AP)"),
        ("USA", "Google faces lawsuit over AI in education (Reuters)"),
        ("USA", "US arrests Russian journalist in Washington (AP)"),
        ("Ford", "Recalls over 700,000 vehicles over toxic gas leak risk (Reuters)"),
    ]),
    ("EAST ASIA", [
        ("China", "Central bank assesses AI impact, keeps policy supportive (Reuters)"),
    ]),
    ("SOUTH ASIA", [
        ("Bangladesh", "PM Tarique Rahman urges resistance to banned Awami League (AP)"),
    ]),
    ("SOUTH AMERICA", [
        ("Venezuela", "Signs $85 oil and gas deals with 16 countries (Reuters)"),
    ]),
]


def draw_map(d, x, y, w, h):
    """Stylised world map with numbered pins for the 13 scenes."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 230, 242))
    d.rectangle([x, y, x + w, y + h], outline=LINE, width=2)

    def px(lon, lat):
        return (x + (lon + 180) / 360 * w,
                y + (90 - lat) / 150 * h)

    for poly in CONTINENTS:
        d.polygon([px(lon, lat) for lon, lat in poly], fill=TAN,
                  outline=(180, 168, 140))
    for i, (lon, lat) in enumerate(PINS):
        cx, cy = px(lon, lat)
        r = 15
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED,
                  outline=(255, 255, 255), width=2)
        fnt = font(SANS_B, 20)
        s = str(i + 1)
        tw = d.textlength(s, font=fnt)
        d.text((cx - tw / 2, cy - 12), s, font=fnt, fill=(255, 255, 255))


def finish_page(img, d):
    """Bottom half: map + regions, 'Also on Thursday', DATE CHECK, footer."""
    y = section_head(d, M, 2396, "WHERE IT HAPPENED")
    map_x, map_y, map_w, map_h = M, 2442, 1080, 430
    draw_map(d, map_x, map_y, map_w, map_h)
    f_cap = font(SERIF_I, 28)
    d.text((map_x, map_y + map_h + 10),
           "Numbered pins = the 13 scenes above.",
           font=f_cap, fill=SOFT)

    # regions list under the map, in two columns
    ry = map_y + map_h + 52
    f_reg = font(SANS, 30)
    f_regb = font(SANS_B, 30)
    d.text((map_x, ry), "11 REGIONS — 31 STORIES", font=f_regb, fill=INK)
    ry += 44
    col2_x = map_x + 560
    for i, (name, n) in enumerate(REGIONS):
        cx = map_x if i < 6 else col2_x
        cy = ry + (i if i < 6 else i - 6) * 38
        d.text((cx, cy), name, font=f_reg, fill=INK)
        s = str(n)
        d.text((cx + 500 - d.textlength(s, font=f_regb), cy), s,
               font=f_regb, fill=INK)
    regions_end = ry + 6 * 38

    # also on thursday (right column)
    ax = 1210
    aw = W - M - ax
    d.text((ax, 2396), "ALSO ON THURSDAY", font=font(SANS_B, 34), fill=RED)
    yy = 2442
    f_grp = font(SANS_B, 27)
    f_it = font(SANS, 27)
    for group, items in ALSO:
        d.text((ax, yy), group, font=f_grp, fill=BLUE)
        yy += 36
        for place, txt in items:
            line = place + " — " + txt
            yy = text_block(d, ax, yy, wrap(d, line, f_it, aw), f_it,
                            leading=33)
            yy += 4
        yy += 8
    also_end = yy

    # ---- date check -------------------------------------------------
    y = max(also_end, regions_end) + 28
    d.rectangle([M, y, W - M, y + 210], fill=(238, 230, 205),
                outline=LINE, width=2)
    d.text((M + 24, y + 12), "DATE CHECK — NOT 3 DECEMBER, SO NOT IN THE COUNT",
           font=font(SANS_B, 32), fill=RED)
    f_dc = font(SANS, 29)
    dc1 = ("First reported BEFORE Thursday: Warren Buffett (96) and Sir Michael "
           "Caine (93) died Tue 1 Dec · Kim Jong Un arrived in Beijing Tue 1 Dec · "
           "Kyiv's 24 dead are from Wed 2 Dec strikes — Thursday's mall strike "
           "killed 4 · China space-weapon test (Wed) · West Bank church arson (Wed) · "
           "UN Horn famine warning (Tue).")
    yy = text_block(d, M + 24, y + 56, wrap(d, dc1, f_dc, CW - 48), f_dc,
                    leading=37)
    dc2 = ("Not yet known on Thursday: Gambia's marble vote (Sat 5 Dec) · whether "
           "Trump signs the Epstein bill · full Clipper flyby data (after 20:14 UTC).")
    text_block(d, M + 24, yy + 6, wrap(d, dc2, f_dc, CW - 48), f_dc,
               leading=37)

    # ---- footer -----------------------------------------------------
    f_ft = font(SANS, 26)
    foot = ("Sources: AP, Reuters, AFP, BBC, Yonhap, Al Jazeera, NASA, UN, Copernicus · "
            "Original drawings · All figures as reported 3 Dec 2026; where counts "
            "differ, both are shown.")
    text_block(d, M, y + 228, wrap(d, foot, f_ft, CW), f_ft, leading=32)
    print("ALSO_END", also_end, "REGIONS_END", regions_end,
          "DATECHECK_Y", y)
    return img


def build_poster():
    img, d = build()
    img = finish_page(img, d)
    out = os.path.join(HERE, "entry.png")
    img.save(out)
    return out


if __name__ == "__main__":
    print(build_poster())



# ---------------------------------------------------------------- scenes
def _sky(d, x, y, w, h, top=SKY, bottom=(238, 240, 244)):
    d.rectangle([x, y, x + w, y + h], fill=top)


def _sun(d, x, y, r=26, fill=(245, 180, 60)):
    d.ellipse([x - r, y - r, x + r, y + r], fill=fill)
    for a in range(0, 360, 45):
        import math
        x1 = x + int((r + 6) * math.cos(math.radians(a)))
        y1 = y + int((r + 6) * math.sin(math.radians(a)))
        x2 = x + int((r + 20) * math.cos(math.radians(a)))
        y2 = y + int((r + 20) * math.sin(math.radians(a)))
        d.line([(x1, y1), (x2, y2)], fill=fill, width=5)


def _building(d, x, y, w, h, fill=(52, 68, 96)):
    d.rectangle([x, y, x + w, y + h], fill=fill)
    for wy in range(y + 14, y + h - 10, 26):
        for wx in range(x + 10, x + w - 12, 24):
            d.rectangle([wx, wy, wx + 10, wy + 12], fill=(250, 214, 110))


def _burst(d, cx, cy, r, fill=(240, 120, 30)):
    import math
    pts = []
    for i in range(16):
        ang = math.radians(i * 22.5)
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=fill)
    d.ellipse([cx - r * 0.4, cy - r * 0.4, cx + r * 0.4, cy + r * 0.4],
              fill=(250, 200, 60))


def _scene_art(d, x, y, w, h, kind):
    """One small original drawing inside the box (x, y, w, h)."""
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    if kind == "kyiv":
        _building(d, x + 30, y + h - 150, 90, 150)
        _building(d, x + 140, y + h - 190, 110, 190, fill=(38, 52, 80))
        _building(d, x + 270, y + h - 130, 80, 130)
        _burst(d, x + w - 140, y + 80, 82)
        d.ellipse([x + w - 230, y + 30, x + w - 160, y + 90],
                  fill=(90, 90, 95))
        d.ellipse([x + w - 270, y + 60, x + w - 210, y + 115],
                  fill=(70, 70, 75))
    elif kind == "beijing":
        d.rectangle([x, y + h - 70, x + w, y + h], fill=(120, 140, 110))
        # Great Hall: columns and roof
        d.polygon([(x + 40, y + 90), (x + w - 40, y + 90),
                   (x + w - 80, y + 60), (x + 80, y + 60)], fill=RED)
        for i in range(6):
            cx = x + 90 + i * 95
            d.rectangle([cx, y + 92, cx + 34, y + h - 70], fill=(245, 240, 225))
        # flag
        d.rectangle([x + w - 120, y + 30, x + w - 112, y + 150],
                    fill=(60, 60, 60))
        d.rectangle([x + w - 112, y + 30, x + w - 40, y + 78], fill=RED)
        d.ellipse([x + w - 100, y + 40, x + w - 84, y + 56],
                  fill=(250, 214, 110))
    elif kind == "boat":
        d.rectangle([x, y + h - 110, x + w, y + h], fill=(46, 110, 170))
        _sun(d, x + w - 90, y + 70, 30)
        d.polygon([(x + 60, y + h - 110), (x + 220, y + h - 110),
                   (x + 190, y + h - 55), (x + 95, y + h - 55)],
                  fill=(120, 72, 40))
        d.polygon([(x + 140, y + h - 200), (x + 140, y + h - 110),
                   (x + 215, y + h - 110)], fill=(255, 255, 255))
        d.rectangle([x + 136, y + h - 215, x + 144, y + h - 100],
                    fill=(70, 50, 30))
        for wx in range(x + 10, x + w - 10, 60):
            d.arc([wx, y + h - 70, wx + 55, y + h - 30], 0, 180,
                  fill=(255, 255, 255), width=5)
    elif kind == "climate":
        _sun(d, x + 90, y + 80, 34)
        d.rectangle([x + w - 150, y + 40, x + w - 110, y + h - 60],
                    fill=(255, 255, 255), outline=INK, width=4)
        d.rectangle([x + w - 142, y + 110, x + w - 118, y + h - 70],
                    fill=(220, 40, 40))
        d.ellipse([x + w - 165, y + h - 95, x + w - 95, y + h - 25],
                  fill=(220, 40, 40))
        d.line([(x + 60, y + h - 60), (x + w - 220, y + 90)],
               fill=RED, width=12)
        d.polygon([(x + w - 220, y + 90), (x + w - 250, y + 100),
                   (x + w - 235, y + 125)], fill=RED)
    elif kind == "seoul":
        d.rectangle([x, y + h - 60, x + w, y + h], fill=(120, 140, 110))
        d.polygon([(x + 40, y + 80), (x + w - 40, y + 80),
                   (x + w - 90, y + 45), (x + 90, y + 45)], fill=(70, 80, 100))
        for i in range(5):
            cx = x + 100 + i * 105
            d.rectangle([cx, y + 82, cx + 36, y + h - 60],
                        fill=(245, 240, 225))
        # gavel
        d.rectangle([x + w - 190, y + 150, x + w - 60, y + 178],
                    fill=(120, 72, 40))
        d.rectangle([x + w - 205, y + 120, x + w - 165, y + 185],
                    fill=(90, 55, 30))
    elif kind == "clipper":
        d.rectangle([x, y, x + w, y + h], fill=(16, 24, 54))
        for sx, sy in [(40, 40), (120, 90), (300, 50), (420, 110),
                       (60, 150), (380, 30), (200, 60)]:
            d.ellipse([x + sx, y + sy, x + sx + 7, y + sy + 7],
                      fill=(255, 255, 255))
        d.ellipse([x - 120, y + h - 60, x + w + 120, y + h + 260],
                  fill=(46, 110, 170))
        d.ellipse([x - 60, y + h - 20, x + w + 60, y + h + 200],
                  fill=(120, 190, 120))
        cx, cy = x + w // 2, y + 110
        d.rectangle([cx - 130, cy - 18, cx - 36, cy + 18],
                    fill=(40, 90, 160))
        d.rectangle([cx + 36, cy - 18, cx + 130, cy + 18],
                    fill=(40, 90, 160))
        d.rectangle([cx - 36, cy - 28, cx + 36, cy + 28],
                    fill=(230, 180, 60))
    elif kind == "riyadh":
        _building(d, x + 60, y + h - 210, 110, 210)
        _building(d, x + 200, y + h - 160, 90, 160, fill=(38, 52, 80))
        d.line([(x + w - 60, y + 20), (x + 240, y + h - 140)],
               fill=(240, 120, 30), width=8)
        _burst(d, x + 240, y + h - 140, 46)
        for dx, dy in [(330, 120), (380, 180), (300, 210)]:
            d.ellipse([x + dx, y + dy, x + dx + 16, y + dy + 16],
                      fill=(60, 60, 60))
    elif kind == "capitol":
        d.rectangle([x, y + h - 60, x + w, y + h], fill=(120, 140, 110))
        d.pieslice([x + w // 2 - 90, y + 30, x + w // 2 + 90, y + 210],
                   180, 360, fill=(245, 240, 225))
        d.rectangle([x + w // 2 - 130, y + 140, x + w // 2 + 130, y + h - 60],
                    fill=(245, 240, 225))
        for i in range(5):
            cx = x + w // 2 - 110 + i * 48
            d.rectangle([cx, y + 150, cx + 20, y + h - 60], fill=(200, 195, 180))
        d.rectangle([x + w // 2 - 4, y + 8, x + w // 2 + 4, y + 40],
                    fill=(60, 60, 60))
    elif kind == "hormuz":
        d.rectangle([x, y + h - 100, x + w, y + h], fill=(46, 110, 170))
        d.rectangle([x + 50, y + h - 150, x + w - 50, y + h - 95],
                    fill=(40, 40, 50))
        for i in range(4):
            cx = x + 90 + i * 85
            d.rectangle([cx, y + h - 195, cx + 60, y + h - 150],
                        fill=[(200, 60, 50), (230, 170, 60),
                              (60, 140, 90), (200, 120, 40)][i])
        d.ellipse([x + w - 110, y + h - 90, x + w - 60, y + h - 40],
                  fill=(20, 20, 20))
        for a in range(0, 360, 45):
            import math
            x1 = x + w - 85 + int(26 * math.cos(math.radians(a)))
            y1 = y + h - 65 + int(26 * math.sin(math.radians(a)))
            x2 = x + w - 85 + int(38 * math.cos(math.radians(a)))
            y2 = y + h - 65 + int(38 * math.sin(math.radians(a)))
            d.line([(x1, y1), (x2, y2)], fill=(20, 20, 20), width=5)
    elif kind == "chip":
        d.rectangle([x + 60, y + 40, x + w - 60, y + h - 40], fill=(30, 50, 90))
        d.rectangle([x + 110, y + 90, x + w - 110, y + h - 90],
                    fill=(230, 180, 60))
        for i in range(5):
            d.line([(x + 60, y + 70 + i * 40), (x + 20, y + 70 + i * 40)],
                   fill=(200, 200, 200), width=6)
            d.line([(x + w - 60, y + 70 + i * 40), (x + w - 20, y + 70 + i * 40)],
                   fill=(200, 200, 200), width=6)
    elif kind == "nepal":
        d.polygon([(x + 10, y + h - 40), (x + 150, y + 60), (x + 290, y + h - 40)],
                  fill=(90, 100, 120))
        d.polygon([(x + 130, y + 60), (x + 150, y + 60), (x + 175, y + 105),
                   (x + 125, y + 105)], fill=(255, 255, 255))
        d.polygon([(x + 200, y + h - 40), (x + 330, y + 90), (x + 430, y + h - 40)],
                  fill=(70, 80, 105))
        d.rectangle([x, y + h - 70, x + w, y + h], fill=(46, 110, 170))
        for wx in range(x + 10, x + w - 10, 70):
            d.arc([wx, y + h - 55, wx + 60, y + h - 15], 0, 180,
                  fill=(255, 255, 255), width=5)
        d.rectangle([x + 60, y + h - 130, x + 110, y + h - 80],
                    fill=(150, 90, 50))
        d.polygon([(x + 50, y + h - 130), (x + 85, y + h - 160),
                   (x + 120, y + h - 130)], fill=(120, 40, 40))
    elif kind == "outpost":
        d.polygon([(x, y + h), (x, y + h - 90), (x + w, y + h - 140),
                   (x + w, y + h)], fill=(140, 170, 110))
        for hx in (60, 200, 330):
            d.rectangle([x + hx, y + h - 200, x + hx + 80, y + h - 140],
                        fill=(245, 240, 225))
            d.polygon([(x + hx - 8, y + h - 200), (x + hx + 40, y + h - 235),
                       (x + hx + 88, y + h - 200)], fill=(150, 50, 40))
        d.line([(x + 60, y + h - 60), (x + w - 60, y + h - 60)],
               fill=RED, width=10)
    elif kind == "estonia":
        d.rectangle([x, y + h - 70, x + w, y + h], fill=(90, 90, 90))
        d.line([(x, y + h - 70), (x + w, y + h - 70)], fill=(255, 255, 255),
               width=4)
        for i in range(6):
            px = x + 30 + i * 70
            d.rectangle([px, y + 90, px + 10, y + h - 70], fill=(60, 60, 60))
        for i in range(3):
            by = y + 120 + i * 45
            for j in range(6):
                bx = x + 20 + j * 70
                d.rectangle([bx, by, bx + 60, by + 22],
                            fill=RED if (i + j) % 2 == 0 else (255, 255, 255))


def draw_scene(img, d, x, y, w, h, kind, num):
    """Draw the scene at fixed art size, scale it into the box, add badge."""
    tmp = Image.new("RGB", (720, 300), SKY)
    td = ImageDraw.Draw(tmp)
    _scene_art(td, 0, 0, 720, 300, kind)
    tmp = tmp.resize((w, h), Image.LANCZOS)
    img.paste(tmp, (x, y))
    badge(d, x + 12, y + 12, num)


LEADS = [
    ("kyiv", "UKRAINE · KYIV",
     "Kyiv counts 24 dead — then a mall is hit",
     "WED 2 DEC: Russian strikes kill 24 across Ukraine, 10 in Kyiv, "
     "90 hurt (Interior Ministry). THU 3 DEC: a missile hits the Oasis "
     "mall in Obolon — 4 killed, 26 injured.",
     "CONFIRMED · REUTERS, AP"),
    ("beijing", "CHINA · BEIJING",
     "Kim ends first state visit to China",
     "Kim Jong Un meets Xi Jinping in Beijing, pledging closer ties on "
     "his first state visit. He tours Tianjin and heads home by train.",
     "CONFIRMED · AP, XINHUA"),
    ("boat", "MAURITANIA · ATLANTIC",
     "224 feared dead as migrant boat sinks",
     "A boat from Senegal runs aground off Mauritania: 395 aboard, "
     "171 survive. One of the deadliest Atlantic crossings yet.",
     "CONFIRMED · AP, REUTERS"),
]

SMALL = [
    ("climate", "CLIMATE · WORLD",
     "November first month above 2°C",
     "November averaged 2.05°C above pre-industrial — a first.",
     "CONFIRMED · COPERNICUS"),
    ("seoul", "SOUTH KOREA · SEOUL",
     "Kim Keon Hee's 5-year term upheld",
     "Top court finalises the term; with a 4-year term she faces 9.",
     "CONFIRMED · YONHAP"),
    ("clipper", "SPACE · EARTH",
     "Clipper flies by Earth tonight",
     "Swings past at 20:14 UTC, 3,200 km up, bound for Jupiter.",
     "OFFICIAL · NASA"),
    ("riyadh", "SAUDI ARABIA · RIYADH",
     "Houthi missile debris injures 4 in Riyadh",
     "Debris hits a tower; four injured as defences intercept.",
     "CONFIRMED · AL JAZEERA"),
    ("capitol", "USA · WASHINGTON",
     "Senate passes Epstein files bill",
     "The Senate passes the bill; it now goes to Trump.",
     "CONFIRMED · AP"),
    ("hormuz", "STRAIT OF HORMUZ",
     "Tanker hits mine as US–Iran fight grows",
     "A tanker hits a mine; fighting in the strait peaks.",
     "REPORTED · REUTERS"),
    ("chip", "TECH · USA",
     "Nvidia chief faces Senate over China chips",
     "Huang testifies as senators press him on China chips.",
     "CONFIRMED · AL JAZEERA"),
    ("nepal", "NEPAL · FLOODS",
     "Nepal flood toll nearly doubles to 5,366",
     "3,915 missing from August's flood declared dead.",
     "CONFIRMED · AP"),
    ("outpost", "ISRAEL · WEST BANK",
     "Israel dismantles 6 settler outposts",
     "Outposts removed after weeks of pressure.",
     "CONFIRMED · AP"),
    ("estonia", "ESTONIA · BORDER",
     "Estonia shuts all crossings with Russia",
     "All crossings close for six months, citing sabotage.",
     "OFFICIAL · REUTERS"),
]
