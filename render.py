#!/usr/bin/env python3
"""
THE WORLD TODAY - Thursday 26 November 2026.
A one-page newspaper front page drawn entirely in code (Pillow).
Deterministic: fixed seed, no wall-clock reads, all copy is static data.
Run:  python3 render.py   ->  writes entry.png (1024x1024) beside this file.
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

random.seed(20261126)

W = H = 1024
PAPER = (246, 241, 229)
PAPER_DARK = (238, 230, 210)
BOXBG = (255, 253, 246)
INK = (26, 22, 18)
SOFT = (74, 66, 54)
GRAY = (110, 101, 84)
RED = (163, 22, 33)
BLUE = (29, 78, 107)
GOLD = (176, 132, 32)
SKY = (178, 196, 205)
SEA = (233, 226, 205)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(FONT_DIR, "DejaVuSerif.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
SANS_O = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# --- paper grain (deterministic speckle) -------------------------------------
for _ in range(2600):
    x = random.randrange(W)
    y = random.randrange(H)
    tone = random.choice([(240, 234, 218), (250, 246, 236), (243, 237, 222)])
    d.point((x, y), fill=tone)


def tw(text, font):
    return d.textlength(text, font=font)


def center(text, y, font, fill=INK):
    d.text(((W - tw(text, font)) / 2, y), text, font=font, fill=fill)


def wrap(text, font, maxw):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(t, font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def rule(y, x0=24, x1=1000, wdt=2, fill=INK):
    d.rectangle([x0, y, x1, y + wdt], fill=fill)


# =============================================================================
# TOP RULES + DATELINE BAR
# =============================================================================
d.rectangle([0, 0, W, 7], fill=INK)
d.rectangle([0, 10, W, 12], fill=INK)
f_date = F(SANS_B, 11)
f_date_r = F(SANS, 11)
d.text((24, 17), "ONE PAGE  •  ALL TIMES UTC  •  WIRES: AP / AFP / REUTERS / ANI",
       font=f_date, fill=INK)
right = "No. 330 — THURSDAY"
d.text((1000 - tw(right, f_date_r), 17), right, font=f_date_r, fill=SOFT)
rule(36, wdt=1, fill=GRAY)

# =============================================================================
# MASTHEAD
# =============================================================================
f_mast = F(SERIF_B, 54)
center("THE WORLD TODAY", 42, f_mast)
f_sub = F(SANS_B, 11)
center("T H U R S D A Y   2 6   N O V E M B E R   2 0 2 6"
       "        •        4 3   S T O R I E S   •   N I N E   R E G I O N S",
       102, f_sub, fill=RED)
rule(122, wdt=3)
rule(128, wdt=1, fill=GRAY)

# =============================================================================
# UTC TIMELINE STRIP
# =============================================================================
f_tl = F(SANS_B, 9)
f_tl_s = F(SANS, 8)
tl_y = 152
d.text((24, 137), "THE DAY IN UTC", font=f_tl, fill=INK)
x0, x1 = 90, 996
d.line([x0, tl_y, x1, tl_y], fill=INK, width=1)
for hr in range(0, 25):
    x = x0 + (x1 - x0) * hr / 24
    d.line([x, tl_y - 3, x, tl_y + 3], fill=INK, width=1)
    if hr % 3 == 0:
        lab = f"{hr:02d}"
        d.text((x - tw(lab, f_tl_s) / 2, tl_y + 5), lab, font=f_tl_s, fill=SOFT)
marks = [
    (1.0, "FLINDERS FIRE", -1),
    (5.0, "MUMBAI WREATHS", 1),
    (7.0, "BANGKOK BLAST", -1),
    (9.0, "BRUSSELS SUMMIT", 1),
    (13.5, "PARADE HOUR, NYC", -1),
    (17.0, "GENEVA GAME 3", 1),
]
for hr, lab, side in marks:
    x = x0 + (x1 - x0) * hr / 24
    d.ellipse([x - 3.5, tl_y - 3.5, x + 3.5, tl_y + 3.5], fill=RED)
    if side > 0:
        d.text((x - tw(lab, f_tl_s) / 2, tl_y - 15), lab, font=f_tl_s, fill=INK)
    else:
        d.text((x - tw(lab, f_tl_s) / 2, tl_y + 14), lab, font=f_tl_s, fill=INK)

# =============================================================================
# LEAD STORY (left) + PARADE SCENE (right)
# =============================================================================
lead_x, lead_w = 24, 612
y = 182
d.text((lead_x, y), "NEW YORK  •  WEATHER  •  THANKSGIVING", font=F(SANS_B, 11),
       fill=RED)
y += 16
f_head = F(SERIF_B, 31)
for ln in wrap("STORM CALLS OFF THE 100TH MACY'S PARADE — A FIRST IN ITS HISTORY",
               f_head, lead_w):
    d.text((lead_x, y), ln, font=f_head, fill=INK)
    y += 37
y += 4
f_deck = F(SANS, 12)
deck = ("For the first time in a century, the balloons never left the ground: "
        "an East Coast storm with gusts near 97 km/h made them too dangerous "
        "to fly. The centenary parade steps off Saturday at 8:30 a.m.; NBC "
        "aired a 2025 rerun.")
for ln in wrap(deck, f_deck, lead_w):
    d.text((lead_x, y), ln, font=f_deck, fill=(40, 36, 30))
    y += 15
y += 3
d.text((lead_x, y), "— CNN / AP / AL JAZEERA", font=F(SANS_O, 10), fill=GRAY)


def parade_scene(x, y, w, h):
    """Scene 1: a grounded parade balloon under storm rain."""
    d.rectangle([x, y, x + w, y + h], fill=SKY, outline=INK, width=2)
    # skyline
    rng = random.Random(7)
    bx = x + 4
    while bx < x + w - 16:
        bw = rng.randrange(18, 34)
        bh = rng.randrange(22, 52)
        d.rectangle([bx, y + h - 26 - bh, bx + bw, y + h - 26],
                    fill=(88, 96, 104))
        for wy in range(y + h - 26 - bh + 5, y + h - 32, 8):
            for wx in range(bx + 3, bx + bw - 3, 7):
                if rng.random() < 0.5:
                    d.point((wx, wy), fill=(240, 220, 130))
        bx += bw + 3
    # street
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(70, 66, 60))
    # balloon: big striped ellipse, tilted, held low
    cx, cy, rx, ry = x + w // 2, y + 58, 74, 46
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(198, 44, 52),
              outline=INK, width=2)
    for i, col in enumerate([(246, 241, 229), (29, 78, 107), (246, 241, 229)]):
        ex = cx - rx + 26 + i * 46
        d.ellipse([ex, cy - ry + 6, ex + 26, cy + ry - 6], fill=col)
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], outline=INK, width=2)
    d.text((cx - tw("100", F(SANS_B, 15)) / 2, cy - 10), "100",
           font=F(SANS_B, 15), fill=INK)
    # ropes to handlers + basket
    for hx in (cx - 52, cx + 52):
        d.line([cx, cy + ry - 4, hx, y + h - 26], fill=INK, width=1)
        d.ellipse([hx - 3, y + h - 32, hx + 3, y + h - 26], fill=INK)
    # rain streaks
    rng2 = random.Random(11)
    for _ in range(90):
        rx_ = rng2.randrange(x + 4, x + w - 12)
        ry_ = rng2.randrange(y + 4, y + h - 30)
        d.line([rx_, ry_, rx_ - 4, ry_ + 9], fill=(90, 120, 140), width=1)
    # wind gust arcs
    for gx, gy in ((x + 26, y + 22), (x + w - 62, y + 16)):
        d.arc([gx, gy, gx + 34, gy + 16], start=200, end=340, fill=INK, width=2)


parade_scene(664, 182, 336, 124)
d.text((664, 310), "Grounded: the centenary balloon waits out the storm.",
       font=F(SANS_O, 9.5), fill=SOFT)

# =============================================================================
# MAP BAND + TWO MINI-LEADS
# =============================================================================
map_x, map_y, map_w, map_h = 24, 376, 640, 124


def ll(lon, lat):
    return (map_x + (lon + 168) * map_w / 360.0,
            map_y + (78 - lat) * map_h / 136.0)


def poly(pts, fill=(120, 112, 92)):
    d.polygon([ll(a, b) for a, b in pts], fill=fill)


def blob(lon, lat, rx, ry, fill=(120, 112, 92)):
    cx, cy = ll(lon, lat)
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=fill)


d.rectangle([map_x, map_y, map_x + map_w, map_y + map_h], fill=SEA,
            outline=INK, width=1)
# faint graticule
for lon in range(-150, 181, 30):
    gx, _ = ll(lon, 0)
    d.line([gx, map_y + 1, gx, map_y + map_h - 15], fill=(222, 214, 190), width=1)
for lat in range(-60, 76, 30):
    _, gy = ll(0, lat)
    d.line([map_x + 1, gy, map_x + map_w - 1, gy], fill=(222, 214, 190), width=1)

LAND = (122, 113, 92)
poly([(-165, 68), (-140, 72), (-125, 71), (-110, 68), (-95, 69), (-85, 66),
      (-82, 60), (-78, 58), (-70, 55), (-65, 50), (-68, 45), (-72, 42),
      (-74, 39), (-76, 36), (-79, 33), (-80, 31), (-81, 25), (-84, 29),
      (-88, 29), (-93, 29), (-97, 27), (-97, 23), (-95, 19), (-91, 19),
      (-87, 21), (-86, 16), (-83, 9), (-79, 9), (-81, 13), (-84, 15),
      (-88, 14), (-92, 15), (-96, 16), (-101, 18), (-105, 20), (-108, 23),
      (-111, 27), (-114, 30), (-118, 33), (-122, 36), (-124, 42),
      (-124, 47), (-128, 51), (-133, 56), (-146, 60), (-155, 59),
      (-162, 61), (-166, 64)], fill=LAND)
poly([(-46, 60), (-38, 62), (-30, 66), (-22, 70), (-19, 74), (-22, 78),
      (-32, 81), (-50, 80), (-56, 76), (-55, 70), (-53, 64)], fill=LAND)
poly([(-78, 7), (-75, 10), (-72, 12), (-66, 11), (-61, 9), (-55, 6),
      (-51, 3), (-50, 0), (-44, -2), (-38, -5), (-35, -8), (-38, -12),
      (-39, -15), (-40, -21), (-46, -24), (-50, -29), (-54, -34),
      (-57, -38), (-62, -39), (-63, -42), (-65, -45), (-66, -48),
      (-67, -52), (-68, -55), (-70, -54), (-72, -50), (-73, -44),
      (-73, -37), (-72, -30), (-70, -23), (-70, -18), (-74, -15),
      (-77, -11), (-79, -7), (-80, -4), (-80, 0), (-78, 3)], fill=LAND)
poly([(-9, 37), (-2, 36), (0, 38), (3, 41), (3, 43), (7, 44), (10, 44),
      (13, 45), (16, 44), (19, 43), (19, 41), (23, 40), (26, 38),
      (28, 36), (30, 36), (28, 39), (26, 41), (28, 44), (24, 48),
      (28, 50), (24, 52), (21, 55), (18, 56), (14, 54), (10, 54),
      (8, 55), (5, 53), (2, 51), (-1, 50), (-2, 49), (-5, 48),
      (-1, 46), (-2, 44), (-9, 44)], fill=LAND)
poly([(5, 58), (8, 57), (12, 56), (16, 57), (19, 59), (21, 61), (20, 64),
      (22, 66), (24, 68), (20, 69), (14, 67), (10, 64), (6, 61)], fill=LAND)
blob(-2, 53.5, 7, 4, fill=LAND)
poly([(-6, 35), (3, 37), (10, 37), (11, 34), (20, 32), (28, 31), (32, 31),
      (34, 27), (37, 22), (39, 20), (40, 15), (43, 12), (46, 11),
      (51, 11), (48, 6), (44, 1), (41, -4), (40, -10), (39, -16),
      (37, -20), (35, -24), (33, -27), (31, -30), (28, -33), (24, -34),
      (19, -35), (18, -33), (16, -29), (14, -23), (13, -18), (12, -13),
      (13, -7), (11, -2), (9, 0), (9, 4), (4, 6), (-3, 5), (-8, 4),
      (-12, 8), (-16, 12), (-17, 15), (-17, 19), (-16, 24), (-15, 28),
      (-12, 31), (-9, 33)], fill=LAND)
poly([(44, -13), (47, -13), (50, -16), (49, -20), (47, -24), (45, -25),
      (44, -22), (43, -18)], fill=LAND)
poly([(34, 28), (38, 24), (41, 20), (43, 14), (46, 12), (52, 13),
      (56, 16), (59, 19), (60, 22), (57, 25), (52, 26), (50, 29),
      (48, 30), (49, 25), (53, 24), (50, 21), (46, 19), (42, 16),
      (39, 20), (36, 24)], fill=LAND)
poly([(30, 46), (40, 44), (50, 42), (60, 42), (70, 44), (80, 46),
      (90, 48), (100, 50), (110, 52), (120, 54), (130, 54), (140, 54),
      (150, 56), (160, 58), (170, 62), (178, 65), (178, 68), (160, 70),
      (140, 72), (120, 73), (100, 73), (80, 72), (60, 69), (45, 68),
      (35, 65), (30, 60), (28, 52)], fill=LAND)
poly([(68, 24), (72, 20), (73, 16), (75, 12), (77, 8), (80, 10), (80, 14),
      (83, 18), (86, 20), (88, 22), (91, 22), (90, 24), (86, 25),
      (80, 27), (75, 28), (70, 27)], fill=LAND)
poly([(97, 27), (100, 29), (105, 30), (110, 31), (115, 30), (119, 28),
      (121, 31), (120, 35), (118, 38), (121, 40), (124, 41), (126, 40),
      (127, 37), (125, 34), (122, 32), (119, 30), (114, 27), (109, 25),
      (105, 24), (100, 23), (96, 24), (94, 22)], fill=LAND)
poly([(92, 16), (94, 17), (97, 16), (98, 13), (99, 10), (100, 7),
      (101, 4), (103, 2), (104, 6), (105, 9), (107, 11), (109, 13),
      (109, 16), (107, 18), (105, 20), (102, 22), (99, 24), (96, 24),
      (93, 20)], fill=LAND)
for jlon, jlat in ((130, 31), (133, 34), (137, 35), (139, 37), (141, 40),
                   (142, 44)):
    blob(jlon, jlat, 3, 2.4, fill=LAND)
for ilon, ilat in ((95, 5), (100, 0), (105, -6), (110, -7), (115, -8),
                   (120, -9), (125, -10), (131, -3), (136, -4), (141, -4)):
    blob(ilon, ilat, 4, 2.2, fill=LAND)
poly([(113, -22), (114, -28), (115, -33), (118, -35), (124, -33),
      (129, -32), (132, -32), (135, -35), (137, -35), (139, -37),
      (141, -38), (145, -38), (147, -38), (150, -37), (150, -33),
      (151, -30), (153, -27), (153, -22), (151, -18), (149, -15),
      (146, -12), (142, -11), (142, -14), (140, -18), (139, -20),
      (136, -15), (135, -12), (132, -11), (130, -12), (126, -14),
      (122, -17), (118, -20), (114, -21)], fill=LAND)
blob(167, -45, 3.4, 2.4, fill=LAND)
blob(172, -41, 3.4, 2.4, fill=LAND)
blob(176, -38, 3, 2, fill=LAND)

pins = [(1, -74, 41), (2, -70, 11.4), (3, 4.4, 50.9), (4, 31.2, 30.0),
        (5, 23.5, -2.5), (6, 72.9, 19.1), (7, 100.5, 13.8), (8, 148.0, -40.0)]
f_pin = F(SANS_B, 8)
for n, plon, plat in pins:
    px, py = ll(plon, plat)
    d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=RED, outline=PAPER, width=1)
    lab = str(n)
    d.text((px - tw(lab, f_pin) / 2, py - 4.5), lab, font=f_pin, fill=PAPER)
d.rectangle([map_x, map_y + map_h - 14, map_x + map_w, map_y + map_h],
            fill=PAPER)
d.line([map_x, map_y + map_h - 14, map_x + map_w, map_y + map_h - 14],
       fill=INK, width=1)
d.text((map_x + 6, map_y + map_h - 11.5),
       "1 NEW YORK   2 AMUAY   3 BRUSSELS   4 CAIRO   5 DR CONGO   "
       "6 MUMBAI   7 BANGKOK   8 FLINDERS IS.",
       font=F(SANS_B, 8.5), fill=INK)

# mini-lead column (right of map)
mx = 680
mw2 = 320
# --- mini lead A: Mumbai candles scene + text
d.rectangle([mx, map_y, mx + 64, map_y + 62], fill=(38, 34, 40))
for i, ch in enumerate((26, 34, 30, 40, 24)):
    cxp = mx + 8 + i * 11
    base = map_y + 58
    d.rectangle([cxp, base - ch, cxp + 5, base], fill=(240, 236, 224))
    d.ellipse([cxp, base - ch - 8, cxp + 5, base - ch + 1], fill=GOLD)
    d.ellipse([cxp + 1.5, base - ch - 5.5, cxp + 3.5, base - ch - 0.5],
              fill=(255, 214, 90))
f_mini = F(SERIF_B, 12.5)
tx = mx + 72
yy = map_y
for ln in wrap("MUMBAI REMEMBERS 26/11, 18 YEARS ON", f_mini, mw2 - 72):
    d.text((tx, yy), ln, font=f_mini, fill=INK)
    yy += 15
f_mini_t = F(SANS, 9.5)
for ln in wrap("President Murmu and CM Fadnavis lay wreaths for the 166 "
               "killed in 2008. [THE HINDU / ANI]",
               f_mini_t, mw2 - 72):
    d.text((tx, yy), ln, font=f_mini_t, fill=SOFT)
    yy += 12
# --- mini lead B: chess scene + text
by = map_y + 64
sq = 7
for r in range(4):
    for c in range(4):
        col = (240, 236, 224) if (r + c) % 2 == 0 else (60, 56, 50)
        d.rectangle([mx + c * sq, by + r * sq, mx + (c + 1) * sq,
                     by + (r + 1) * sq], fill=col)
d.rectangle([mx, by, mx + 4 * sq, by + 4 * sq], outline=INK, width=1)
# two kings
for kx, ky, col in ((mx + 10, by + 8, INK), (mx + 24, by + 22, RED)):
    d.polygon([(kx, ky - 5), (kx + 3, ky + 4), (kx - 3, ky + 4)], fill=col)
    d.line([kx, ky - 8, kx, ky - 5], fill=col, width=1)
tx = mx + 40
yy = by - 2
for ln in wrap("GENEVA: GUKESH HOLDS SINDAROV IN 60-MOVE THRILLER",
               f_mini, mw2 - 40):
    d.text((tx, yy), ln, font=f_mini, fill=INK)
    yy += 15
for ln in wrap("Game 3 drawn; Sindarov makes move 40 with six seconds "
               "left. Match level, 1.5-1.5. [CHESS.COM]", f_mini_t, mw2 - 40):
    d.text((tx, yy), ln, font=f_mini_t, fill=SOFT)
    yy += 12

rule(506, wdt=2)

# =============================================================================
# REGION GRID  (3 x 3)
# =============================================================================
REGIONS = [
    ("NORTH AMERICA", [
        ("Texas marching band raises $350K in hours to stay for Saturday's parade", "AP"),
        ("American Airlines flight lands safely after passenger tries to open door mid-air", "NDTV"),
        ("FAA halts Miami airport traffic after FedEx cargo jet overruns runway", "WEBINDIA"),
        ("Army detonates five tons of lead azide at Iowa facility", "NDTV"),
        ("US deports 1,700 Indians this year, Delhi tells parliament", "NDTV"),
        ("SpaceX cleared to launch up to a million orbital data-centre satellites", "AFP"),
    ]),
    ("LATIN AMERICA", [
        ("Brazil pulls envoy from Buenos Aires; Milei left off Lula inauguration list", "MERCO PRESS"),
        ("Fire hits Venezuela's Amuay refinery; PDVSA reports no injuries", "FRANCE 24"),
        ("Chile's Senate approves finance chapter of 2027 budget, 14-6", "EMOL"),
        ("Cartagena supermarket siege ends with all hostages rescued alive", "GROUND SIGNAL"),
        ("Real slides five straight sessions as Brazil spending-cap bill advances", "RIO TIMES"),
    ]),
    ("EUROPE", [
        ("EU summit deadlocks on $1.76T budget; 24 states back €45bn Ukraine loan", "AL JAZEERA"),
        ("UK net migration falls to 77,000 — lowest since 1997 outside Covid years", "NDTV"),
        ("Diesel tanker sinks off Ibiza with 7,000 tonnes aboard; one sailor dead", "DAILY MIRROR"),
        ("Depardieu will stand trial on rape charge, his lawyer confirms", "AP"),
        ("Hoor Al Qasimi named first Arab woman to lead Venice Biennale", "AP"),
        ("UN report: five women killed every hour by partners or family in 2025", "NDTV"),
    ]),
    ("AFRICA", [
        ("Cairo ring-road tanker blaze kills 31, injures 21; driver detained", "AP"),
        ("DR Congo Ebola cases pass 12,000 with 5,904 deaths, data show", "REUTERS"),
        ("Kenya court halts US-backed Ebola quarantine base at Laikipia", "AFRICA THIS MORNING"),
        ("Ethiopian troops escort 300 stranded Kenyan trucks across Moyale", "CITIZEN"),
        ("DR Congo suspends all cobalt exports from Monday until further notice", "ARECOMS"),
        ("Nigeria mourns Nollywood patriarch Pete Edochie, dead at 79", "AFRICA THIS MORNING"),
    ]),
    ("MIDDLE EAST", [
        ("Houthi projectile hits Jizan port; drones, missiles intercepted", "WEBINDIA"),
        ("Israeli strike kills Hamas security chief and family in Gaza City", "NDTV"),
        ("Slain Gaza journalist honoured with the Rory Peck Prize", "NDTV"),
        ("Kushner urges Israel to trade 'wartime mindset' for economic diplomacy", "WEBINDIA"),
        ("Oil climbs as Iran claims mine strikes on Hormuz shipping", "DAILY MIRROR"),
    ]),
    ("SOUTH ASIA", [
        ("France, Israel envoys lay wreaths at Taj memorial for 26/11 victims", "WEBINDIA"),
        ("Hasina's ex-aide arrested in Dhaka days ahead of her planned return", "NDTV"),
        ("Bangladesh garment workers' wage protests force factory shutdowns", "NDTV"),
        ("India-Nepal satellite link to reach remote Himalayan villages", "DAILY MIRROR"),
    ]),
    ("EAST ASIA", [
        ("Seoul news anchor tears up on air discussing stock-market crash", "NDTV"),
        ("Kim Jong Un calls for diversified tactical nuclear weapons", "AFP"),
        ("Third Chinese Type 095 nuclear attack sub spotted at Huludao", "JANES"),
        ("Hong Kong marks deadly fire anniversary with flowers and prayers", "AP"),
    ]),
    ("SOUTHEAST ASIA", [
        ("Bangkok oil depot explosion injures seven, four critically", "DAILY MIRROR"),
        ("Nvidia halts server shipments to four Southeast Asian countries", "NDTV"),
    ]),
    ("OCEANIA", [
        ("Flinders Island blaze burns a tenth of the island; homes destroyed", "AFP"),
        ("Fire chiefs warn of heightened summer bushfire risk across the south", "AAP"),
    ]),
]

f_rh = F(SANS_B, 11)
f_story = F(SANS, 10)
f_tag = F(SANS_B, 8)
grid_x = 24
cell_w, gap = 317, 12
row_h = [168, 168, 120]
row_y = [514, 690, 866]

for idx, (name, stories) in enumerate(REGIONS):
    cx = grid_x + (idx % 3) * (cell_w + gap)
    cy = row_y[idx // 3]
    cell_h = row_h[idx // 3]
    d.rectangle([cx, cy, cx + cell_w, cy + cell_h], fill=BOXBG, outline=INK,
                width=1)
    d.rectangle([cx, cy, cx + cell_w, cy + 18], fill=INK)
    d.text((cx + 7, cy + 3.5), name, font=f_rh, fill=PAPER)
    cnt = f"{len(stories)} STORIES"
    d.text((cx + cell_w - 7 - tw(cnt, f_tag), cy + 5), cnt, font=f_tag,
           fill=(210, 200, 175))
    sy = cy + 22
    for text, tag in stories:
        tag_s = "[" + tag + "] "
        tag_w = tw(tag_s, f_tag)
        lines = []
        words = text.split()
        cur, curw = "", cell_w - 14 - tag_w
        for w_ in words:
            t = (cur + " " + w_).strip()
            if tw(t, f_story) <= curw or not cur:
                cur = t
            else:
                lines.append(cur)
                cur, curw = w_, cell_w - 14
        if cur:
            lines.append(cur)
        d.text((cx + 7, sy + 1), tag_s, font=f_tag, fill=RED)
        for li, ln in enumerate(lines):
            lx = cx + 7 + (tag_w if li == 0 else 0)
            d.text((lx, sy), ln, font=f_story, fill=INK)
            sy += 11
        sy += 2

# =============================================================================
# FOOTER: DATE CHECK
# =============================================================================
d.rectangle([24, 990, 1000, 1021], outline=RED, width=1)
f_dc = F(SANS, 9)
dc1 = ("DATE CHECK — All 43 stories dated Thursday 26 November 2026 "
       "(00:00-24:00 UTC). EXCLUDED: items dated Wed 25 Nov or Fri 27 Nov "
       "2026, and undated features.")
dc2 = ("The parade postponement was announced late Wednesday; it is counted "
       "because the parade fell due — and the storm struck — today.")
d.text((32, 994), dc1, font=f_dc, fill=INK)
d.text((32, 1006), dc2, font=f_dc, fill=SOFT)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, format="PNG")
print("wrote", out, os.path.getsize(out), "bytes")
