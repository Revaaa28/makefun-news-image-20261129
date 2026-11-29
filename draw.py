#!/usr/bin/env python3
"""ni29 v1 — 'SUNDAY, 29 NOVEMBER 2026' world-news poster.
Draws one 2048x2048 broadsheet with PIL, downscales Lanczos to 1024x1024.
Deterministic: no timestamps, no randomness, fixed layout.
All code written fresh in this session for news-image-20261129.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 2048, 2048
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (246, 241, 227)
INK = (26, 26, 26)
NAVY = (22, 35, 63)
RED = (163, 31, 31)
GOLD = (201, 162, 39)
GOLD_LT = (232, 196, 90)
GREY = (110, 104, 90)
LINE = (180, 172, 150)
CARD_BG = (255, 252, 244)
SKY = (214, 231, 240)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, font, max_w):
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, font, fill, max_w, lh, max_lines=None):
    lines = wrap(d, text, font, max_w)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y


def chip(d, x, y, text, font, bg, fg):
    tw = d.textlength(text, font=font)
    w = int(tw + 22)
    h = font.size + 14
    d.rounded_rectangle([x, y, x + w, y + h], radius=8, fill=bg)
    d.text((x + 11, y + 6), text, font=font, fill=fg)
    return w


def kicker(d, x, y, place, field, tag, tag_bg, max_w, size=24):
    """PLACE · FIELD line + status chip, shrinking until it fits max_w."""
    for fs in range(size, 17, -1):
        f = F(SANS_B, fs)
        tw = d.textlength(place + " · " + field, font=f)
        cf = F(SANS_B, fs - 3)
        cw = d.textlength(tag, font=cf) + 22
        if tw + 12 + cw <= max_w:
            break
    d.text((x, y), place + " · " + field, font=f, fill=RED)
    chip(d, x + int(tw) + 12, y - 4, tag, cf, tag_bg, (255, 255, 255))
    return y + fs + 10


# ---------------------------------------------------------------- scenes (hero scenes are 470x180, card scenes 353x92)
def scene_ballot(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.ellipse([x + w - 96, y + 14, x + w - 26, y + 84], fill=GOLD_LT)
    bx, by, bw, bh = x + 34, y + h - 104, 150, 92
    d.rectangle([bx, by, bx + bw, by + bh], fill=RED)
    d.rectangle([bx - 10, by - 12, bx + bw + 10, by + 4], fill=(120, 20, 20))
    d.rectangle([bx + 52, by - 44, bx + 98, by - 12], fill=(255, 255, 255),
                outline=INK, width=3)
    d.line([bx + 60, by - 28, bx + 70, by - 18, bx + 90, by - 38],
           fill=RED, width=6)
    for i, vx in enumerate([x + 210, x + 244, x + 278]):
        d.ellipse([vx, y + h - 66, vx + 22, y + h - 44], fill=NAVY if i != 1 else GREY)
        d.rectangle([vx - 2, y + h - 42, vx + 24, y + h - 12], fill=NAVY if i != 1 else GREY)
    bars = [("PP 31%", 0.31, (31, 119, 180)), ("PSOE 29%", 0.29, RED),
            ("VOX 18%", 0.18, (46, 125, 50))]
    bx0 = x + w - 170
    for i, (lab, frac, col) in enumerate(bars):
        byy = y + 16 + i * 34
        bw = max(90, int(140 * frac / 0.31))
        d.rectangle([bx0, byy, bx0 + bw, byy + 22], fill=col)
        d.text((bx0 + 4, byy + 1), lab, font=F(SANS_B, 18), fill=(255, 255, 255))


def scene_trophy(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 46, 32))
    d.rectangle([x + 24, y + 14, x + w - 24, y + 66], fill=(255, 255, 255))
    d.text((x + 44, y + 20), "PAL  1 – 0  EST", font=F(SANS_B, 36), fill=INK)
    cx = x + w // 2
    d.ellipse([cx - 52, y + 82, cx + 52, y + 140], fill=GOLD)
    d.polygon([(cx - 52, y + 88), (cx - 80, y + 112), (cx - 52, y + 118)], fill=GOLD)
    d.polygon([(cx + 52, y + 88), (cx + 80, y + 112), (cx + 52, y + 118)], fill=GOLD)
    d.rectangle([cx - 9, y + 138, cx + 9, y + 162], fill=GOLD)
    d.rectangle([cx - 44, y + 160, cx + 44, y + 172], fill=GOLD)


def scene_gp(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    sq = 30
    for r in range(2):
        for c in range(w // sq + 1):
            if (r + c) % 2 == 0:
                d.rectangle([x + c * sq, y + r * sq, x + (c + 1) * sq, y + (r + 1) * sq],
                            fill=(255, 255, 255))
    d.text((x + 26, y + 72), "1:21.695", font=F(SANS_B, 62), fill=(255, 255, 255))
    d.text((x + 28, y + 140), "RUSSELL · POLE · +0.128s", font=F(SANS_B, 24), fill=GOLD_LT)


def scene_pitch(d, x, y, w, h, label):
    d.rectangle([x, y, x + w, y + h], fill=(58, 140, 66))
    d.line([x + w // 2, y, x + w // 2, y + h], fill=(255, 255, 255), width=3)
    d.ellipse([x + w // 2 - 30, y + h // 2 - 30, x + w // 2 + 30, y + h // 2 + 30],
              outline=(255, 255, 255), width=3)
    d.ellipse([x + w - 56, y + h // 2 - 18, x + w - 20, y + h // 2 + 18],
              fill=(255, 255, 255), outline=INK, width=2)
    d.text((x + 14, y + h - 36), label, font=F(SANS_B, 24), fill=(255, 255, 255))


def scene_cricket(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.text((x + 20, y + 8), "NZ 356", font=F(SANS_B, 38), fill=INK)
    d.text((x + 20, y + 50), "IND 116/6", font=F(SANS_B, 38), fill=RED)
    d.rectangle([x + w - 62, y + 12, x + w - 22, y + h - 12], fill=(139, 90, 43))
    d.ellipse([x + w - 92, y + h - 38, x + w - 68, y + h - 14], fill=RED)


def scene_bars(d, x, y, w, h, a_lab, a_val, b_lab, b_val, a_col, b_col):
    d.rectangle([x, y, x + w, y + h], fill=(238, 232, 214))
    bw = (w - 70) // 2
    d.rectangle([x + 20, y + h - 14 - a_val * 4, x + 20 + bw, y + h - 14], fill=a_col)
    d.rectangle([x + 40 + bw, y + h - 14 - b_val * 4, x + 40 + 2 * bw, y + h - 14], fill=b_col)
    d.text((x + 22, y + 6), a_lab + " " + str(a_val), font=F(SANS_B, 26), fill=INK)
    d.text((x + 42 + bw, y + 6), b_lab + " " + str(b_val), font=F(SANS_B, 26), fill=INK)


def scene_number(d, x, y, w, h, big, small, bg, fg):
    d.rectangle([x, y, x + w, y + h], fill=bg)
    d.text((x + 20, y + 10), big, font=F(SANS_B, 44), fill=fg)
    d.text((x + 20, y + 60), small, font=F(SANS_B, 22), fill=fg)


def scene_flags(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 232, 214))
    d.rectangle([x + 24, y + 12, x + 130, y + 62], fill=(0, 0, 0))
    d.rectangle([x + 24, y + 29, x + 130, y + 46], fill=(187, 10, 10))
    d.rectangle([x + 24, y + 46, x + 130, y + 62], fill=(0, 122, 51))
    d.rectangle([x + 150, y + 12, x + 256, y + 62], fill=(0, 87, 184))
    d.rectangle([x + 150, y + 29, x + 256, y + 46], fill=(254, 209, 0))
    d.text((x + 20, y + 68), "THAW AFTER YEARS OF STRAIN", font=F(SANS_B, 20), fill=INK)


def scene_vial(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.rectangle([x + w // 2 - 24, y + 16, x + w // 2 + 24, y + h - 30], fill=(255, 255, 255),
                outline=INK, width=3)
    d.rectangle([x + w // 2 - 14, y + 6, x + w // 2 + 14, y + 18], fill=INK)
    d.text((x + 20, y + h - 26), "1.5M DOSES · GAVI", font=F(SANS_B, 20), fill=INK)


# ---------------------------------------------------------------- page
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    MX = 48
    CW = W - 2 * MX  # 1952

    # top strip
    d.text((MX, 26), "THE DAY'S NEWS, WORLDWIDE", font=F(SANS_B, 32), fill=INK)
    right = "38 STORIES  ·  10 REGIONS  ·  18 FIELDS"
    d.text((W - MX - d.textlength(right, font=F(SANS_B, 32)), 26), right,
           font=F(SANS_B, 32), fill=INK)
    d.line([MX, 80, W - MX, 80], fill=INK, width=4)

    # masthead — the date in giant type
    d.text((MX, 92), "SUNDAY, 29 NOVEMBER 2026", font=F(SERIF, 96), fill=INK)
    d.text((MX, 196), "SPAIN VOTES TODAY  ·  PALMEIRAS CHAMPIONS  ·  QATAR GP 16:00 GMT",
           font=F(SANS_B, 40), fill=RED)
    d.line([MX, 246, W - MX, 246], fill=INK, width=3)

    # region chips
    chips = [("EUROPE", 9, (31, 119, 180)), ("MIDDLE EAST", 5, (196, 120, 30)),
             ("AFRICA", 2, (46, 125, 50)), ("SOUTH ASIA", 2, (156, 39, 176)),
             ("EAST ASIA", 3, (183, 28, 28)), ("SE ASIA", 5, (0, 121, 107)),
             ("OCEANIA", 2, (2, 136, 209)), ("N. AMERICA", 4, (90, 60, 140)),
             ("LATIN AMERICA", 5, (230, 126, 34)), ("WORLD", 1, (110, 104, 90))]
    cx = MX
    for name, n, col in chips:
        w = chip(d, cx, 258, f"{name} {n}", F(SANS_B, 24), col, (255, 255, 255))
        cx += w + 11
    d.line([MX, 306, W - MX, 306], fill=INK, width=3)

    # timeline bar
    stops = ["08:00  SPAIN POLLS OPEN", "12:00  F2 RACE",
             "15:15  DEPORTIVO–BARÇA", "16:00  QATAR GP",
             "16:30  ARSENAL–CITY", "19:00  SPAIN POLLS CLOSE"]
    d.rectangle([MX, 318, W - MX, 360], fill=NAVY)
    tx = MX + 16
    for s in stops:
        f = F(SANS_B, 24)
        d.text((tx, 331), s, font=f, fill=(255, 255, 255))
        tx += int(d.textlength(s, font=f)) + 30

    # ---- heroes: 3 + numbers panel
    HY = 374
    colw = (CW - 3 * 24) // 4  # 470
    hx = [MX + i * (colw + 24) for i in range(4)]

    def hero(x, scene_fn, place, field, tag, tag_bg, head, body, extra=None):
        scene_fn(d, x, HY, colw, 180)
        y = HY + 192
        y = kicker(d, x, y, place, field, tag, tag_bg, colw, size=24)
        y = para(d, x, y, head, F(SERIF, 48), INK, colw, 54, max_lines=2)
        y = para(d, x, y + 4, body, F(SANS, 28), INK, colw, 34, max_lines=2)
        if extra:
            para(d, x, y + 6, extra, F(SANS_B, 26), RED, colw, 30, max_lines=1)

    hero(hx[0], scene_ballot, "MADRID, SPAIN", "ELECTION", "REPORTED", (31, 119, 180),
         "SPAIN VOTES TODAY",
         "38.7M voters pick all 350 seats; 176 for a majority.",
         "TONIGHT: polls close 19:00 GMT")
    hero(hx[1], scene_trophy, "MONTEVIDEO", "FOOTBALL", "REPORTED", (31, 119, 180),
         "PALMEIRAS CHAMPIONS",
         "Sosa's 52nd-minute goal beats Estudiantes 1–0 — a 4th title.",
         "LAST NIGHT · 20:00–22:06 UTC SAT")
    hero(hx[2], scene_gp, "LUSAIL, QATAR", "SPORT", "OFFICIAL", (46, 125, 50),
         "QATAR GP TODAY",
         "57 laps at Lusail. Russell on pole 1:21.695, +0.128s over Antonelli.",
         "RESULT LANDS ~17:30 GMT")

    # numbers panel (4th hero column)
    nx = hx[3]
    d.rectangle([nx, HY, nx + colw, HY + 436], fill=NAVY)
    d.text((nx + 24, HY + 16), "THE DAY IN NUMBERS", font=F(SANS_B, 30), fill=GOLD_LT)
    d.line([nx + 24, HY + 56, nx + colw - 24, HY + 56], fill=GOLD, width=3)
    nums = [("38.7M", "Spaniards eligible to vote"),
            ("350", "seats in Congress · 176 for a majority"),
            ("1–0", "Palmeiras over Estudiantes"),
            ("1:21.695", "Russell's pole lap, Lusail")]
    ny = HY + 70
    for big, lab in nums:
        d.text((nx + 24, ny), big, font=F(SANS_B, 46), fill=GOLD)
        ny += 56
        ny = para(d, nx + 24, ny, lab, F(SANS, 26), (255, 255, 255), colw - 48, 30, max_lines=1)
        ny += 14

    d.line([MX, 822, W - MX, 822], fill=INK, width=3)

    # ---- cards: 2 rows x 5
    CY, CH = 836, 252
    ccolw = (CW - 4 * 22) // 5  # 373
    cards = [
        ("LONDON", "SPORT", "REPORTED", (31, 119, 180),
         "ARSENAL v CITY, 16:30 GMT",
         "Arsenal 6 clear, could go 9; City winless in 4.",
         lambda dd, x, y, w, h: scene_pitch(dd, x, y, w, h, "TOP OF THE TABLE")),
        ("LIVERPOOL", "SPORT", "REPORTED", (31, 119, 180),
         "DERBY DAY, 12:00 GMT",
         "Everton v Liverpool at Goodison. Result ~14:00 GMT.",
         lambda dd, x, y, w, h: scene_pitch(dd, x, y, w, h, "MERSEYSIDE")),
        ("LA CORUÑA", "SPORT", "REPORTED", (31, 119, 180),
         "BARÇA AT DEPORTIVO, 15:15 GMT",
         "La Liga leaders visit Riazor. Result ~17:10 GMT.",
         lambda dd, x, y, w, h: scene_pitch(dd, x, y, w, h, "LA LIGA")),
        ("COMO", "SPORT", "REPORTED", (31, 119, 180),
         "COMO v JUVENTUS, 19:45 GMT",
         "Serie A closes the day. Result ~21:40 GMT.",
         lambda dd, x, y, w, h: scene_pitch(dd, x, y, w, h, "SERIE A")),
        ("CHRISTCHURCH", "SPORT", "REPORTED", (31, 119, 180),
         "TEST, DAY 3",
         "NZ 356 all out; India 116/6 at stumps. Day three today.",
         scene_cricket),
        ("TAIPEI", "ELECTION", "REPORTED", (31, 119, 180),
         "DPP'S BEST IN A DECADE",
         "KMT 11, DPP 10 of 22 races. Referendum YES 7.43M.",
         lambda dd, x, y, w, h: scene_bars(dd, x, y, w, h, "KMT", 11, "DPP", 10,
                                           (31, 119, 180), (46, 125, 50))),
        ("KUALA LUMPUR", "SPORT", "REPORTED", (31, 119, 180),
         "MALAYSIA'S FIRST WORLD CHAMPION",
         "Lai Yong Ren wins U-15 doubles — a first.",
         lambda dd, x, y, w, h: scene_number(dd, x, y, w, h, "1ST", "WORLD TITLE · U-15",
                                             (238, 232, 214), INK)),
        ("MANILA", "POLITICS", "REPORTED", (31, 119, 180),
         "P661M DRUG HAUL AT NAIA",
         "P661M of shabu seized at the airport, Sunday edition.",
         lambda dd, x, y, w, h: scene_number(dd, x, y, w, h, "₱661M", "SEIZED AT NAIA",
                                             (238, 232, 214), INK)),
        ("NAIROBI", "POLITICS", "REPORTED", (31, 119, 180),
         "KENYA–DRC THAW",
         "Ruto–Tshisekedi thaw leads Nairobi's Sunday papers.",
         scene_flags),
        ("EASTERN CONGO", "HEALTH", "REPORTED", (31, 119, 180),
         "EBOLA TRIALS START MONDAY",
         "Two Bundibugyo vaccines; Gavi holds 1.5M doses.",
         scene_vial),
    ]
    for i, (place, field, tag, tbg, head, body, scene_fn) in enumerate(cards):
        row, col = divmod(i, 5)
        x = MX + col * (ccolw + 22)
        y = CY + row * (CH + 12)
        d.rectangle([x, y, x + ccolw, y + CH], fill=CARD_BG, outline=LINE, width=2)
        scene_fn(d, x + 10, y + 8, ccolw - 20, 84)
        yy = y + 96
        yy = kicker(d, x + 10, yy, place, field, tag, tbg, ccolw - 20, size=20)
        yy = para(d, x + 10, yy, head, F(SERIF, 32), INK, ccolw - 20, 33, max_lines=2)
        para(d, x + 10, yy + 2, body, F(SANS, 24), INK, ccolw - 20, 26, max_lines=2)

    d.line([MX, 1364, W - MX, 1364], fill=INK, width=3)

    # ---- ALSO: 25 more, 2 columns
    d.text((MX, 1376), "ALSO ON SUNDAY 29 NOVEMBER:  25 MORE STORIES",
           font=F(SANS_B, 34), fill=INK)
    also = [
        ("14", "F2 feature race, 12:00 UTC; Ugochukwu on pole at Lusail."),
        ("15", "Kunar toll revised: 10 killed, 110 wounded. (Sat)"),
        ("16", "Myanmar wedding strike: 21 killed, incl. 5 children. (Sat)"),
        ("17", "LA quake M5.0: aftershocks continue. (Sat)"),
        ("18", "ITLOS rules 18–3 against Argentina on Falklands oil. (Sat)"),
        ("19", "Marsa Virgo hijack ends; crew safe. (Sat)"),
        ("20", "Albanese arrives in Mexico City after Costa Rica bar. (Sat)"),
        ("21", "Honduras bus crash: 9 killed, 28 hurt. (Sat)"),
        ("22", "Korea Post breach: 113,855 customers' data viewed. (Sat)"),
        ("23", "Victoria: Wilson's first Sunday as premier-elect. (Sat vote)"),
        ("24", "Sarawak campaign day; polling day 12 Dec. (Sat nominations)"),
        ("25", "UK Sunday papers: Netflix viewers to pay BBC licence fee."),
        ("26", "Norse Atlantic files for bankruptcy. (REPORTED)"),
        ("27", "US Air Force Cloud One platform breached. (REPORTED)"),
        ("28", "UK pensions dept hit by cyber attack. (REPORTED)"),
        ("29", "Mexico slams US cartel hotline. (REPORTED)"),
        ("30", "Canada petition: 290,000 to oust US envoy. (REPORTED)"),
        ("31", "Iran claims a drone downed over Hormuz. (CLAIM)"),
        ("32", "Pakistan & Turkey vow to defend Saudi Arabia. (REPORTED)"),
        ("33", "Zhuhai air show: J-35A stealth jet on show. (REPORTED)"),
        ("34", "India warns inflation may pick up. (Sat report)"),
        ("35", "Wall Street Friday: S&P +1.60%, Dow 50,774.94. (Fri)"),
        ("36", "Brent settles $95.44 Friday. (Fri)"),
        ("37", "Canary Islands: 14 migrants found dead. (REPORTED)"),
        ("38", "Philippines: unions demand P1,200 minimum wage. (Sun edition)"),
    ]
    col_w = (CW - 40) // 2
    ay = 1422
    for j, (num, txt) in enumerate(also):
        col = 0 if j < 13 else 1
        row = j if j < 13 else j - 13
        x = MX + col * (col_w + 40)
        y = ay + row * 30
        d.text((x, y), num, font=F(SANS_B, 26), fill=RED)
        d.text((x + 44, y), txt, font=F(SANS, 26), fill=INK)

    # ---- map + date check
    MY = 1828
    d.rectangle([MX, MY, MX + 640, MY + 150], fill=SKY, outline=LINE, width=2)
    d.text((MX + 14, MY + 6), "WHERE IT HAPPENED", font=F(SANS_B, 26), fill=INK)
    d.text((MX + 14, MY + 36), "pins = pictured stories", font=F(SANS, 22), fill=GREY)
    d.ellipse([MX + 60, MY + 72, MX + 250, MY + 132], fill=(238, 220, 180))
    d.ellipse([MX + 270, MY + 66, MX + 410, MY + 126], fill=(238, 220, 180))
    d.ellipse([MX + 410, MY + 72, MX + 620, MY + 140], fill=(238, 220, 180))
    pins = [(1, 0.50, 0.55), (2, 0.16, 0.78), (3, 0.60, 0.58), (4, 0.49, 0.48),
            (5, 0.48, 0.44), (6, 0.47, 0.52), (7, 0.53, 0.50), (8, 0.92, 0.82),
            (9, 0.80, 0.58), (10, 0.74, 0.66), (11, 0.82, 0.62), (12, 0.57, 0.72),
            (13, 0.55, 0.74)]
    for n, fx, fy in pins:
        px, py = MX + int(640 * fx), MY + int(150 * fy)
        d.ellipse([px - 10, py - 10, px + 10, py + 10], fill=RED, outline=(255, 255, 255), width=2)
        d.text((px - 3, py - 12), str(n), font=F(SANS_B, 18), fill=(255, 255, 255))

    dx = MX + 664
    dw = W - MX - dx
    d.text((dx, MY), "DATE CHECK", font=F(SANS_B, 28), fill=RED)
    dc = ("Left out, from an earlier day: Macy's parade Sat · Ukraine 162 drones Sat · "
          "France recession Fri · AA jets clip wings Fri · Pacific Archer Thu · Perm sub Fri · "
          "Uganda trial Fri · Mashaba Fri · Sudan RSF Tue · Delhi frees 164 Thu. "
          "Not yet happened: Spain results ~20:00 GMT · Qatar GP ~17:30 · Arsenal–City ~18:25.")
    para(d, dx, MY + 36, dc, F(SANS, 26), INK, dw, 32, max_lines=4)

    # footer
    d.line([MX, 1996, W - MX, 1996], fill=INK, width=3)
    d.text((MX, 2006),
           "HOW SURE:  OFFICIAL = authority's own word or count  ·  REPORTED carried by named outlets  ·  "
           "ON RECORD a named person said so  ·  CLAIM one side's word, unverified.",
           font=F(SANS, 22), fill=INK)
    d.text((MX, 2022),
           "Sources: Reuters, AP, BBC, AFP, FIFA, Focus Taiwan, CEC, UKMTO, The Race.  "
           "All 38 stories Sun 29 Nov 2026 UTC unless dated in text.  Drawn scenes, not photos.",
           font=F(SANS, 22), fill=GREY)

    img = img.resize((1024, 1024), Image.LANCZOS)
    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    build()
