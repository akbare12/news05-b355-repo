#!/usr/bin/env python3
"""Render the 5 Dec 2026 news front page (1024x1024) with PIL."""
import math, os, random
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PLUM = (74, 16, 51); PLUM2 = (58, 10, 40); GOLD = (212, 160, 32)
CREAM = (246, 239, 227); PAPER = (252, 248, 238); INK = (32, 24, 28)
MUT = (110, 96, 104); RED = (178, 34, 52); TEAL = (14, 116, 120)
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIFR = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def F(p, s): return ImageFont.truetype(p, s)
img = Image.new("RGB", (W, H), (46, 20, 40)); d = ImageDraw.Draw(img, "RGBA")
rnd = random.Random(355)

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def pill(x, y, label, fill):
    f = F(SANSB, 8); w = d.textlength(label, font=f) + 12
    d.rounded_rectangle([x, y, x + w, y + 14], 7, fill=fill)
    text(x + w / 2, y + 7, label, f, (255, 255, 255), "mm")
    return w

def badge(x, y, n, fill=RED):
    d.ellipse([x, y, x + 26, y + 26], fill=fill, outline=(255, 255, 255), width=2)
    text(x + 13, y + 13, str(n), F(SANSB, 13), (255, 255, 255), "mm")

# ---------- scenes (simple flat illustrations) ----------
def sky(box, top, bot):
    x0, y0, x1, y1 = box
    for i in range(int(y1 - y0)):
        t = i / max(1, y1 - y0)
        c = tuple(int(top[k] + (bot[k] - top[k]) * t) for k in range(3))
        d.line([x0, y0 + i, x1, y0 + i], fill=c)

def scene(kind, box):
    global d
    x0, y0, x1, y1 = [int(v) for v in box]
    tmp = Image.new("RGB", (W, H), CREAM)
    keep = d; d = ImageDraw.Draw(tmp, "RGBA")
    scene_draw(kind, box)
    d = keep
    img.paste(tmp.crop((x0, y0, x1, y1)), (x0, y0))
    d.rectangle(box, outline=(60, 40, 55), width=1)

def scene_draw(kind, box):
    x0, y0, x1, y1 = box; w, h = x1 - x0, y1 - y0; cx = (x0 + x1) / 2
    pal = {"gambia": ((250, 205, 120), (240, 140, 70)), "fort": ((70, 90, 140), (200, 170, 120)),
           "kyiv": ((24, 28, 58), (90, 60, 90)), "jet": ((90, 160, 210), (220, 235, 245)),
           "riyadh": ((40, 36, 80), (150, 90, 80)), "tunnel": ((60, 55, 60), (30, 28, 32)),
           "mine": ((170, 150, 120), (90, 75, 60)), "btc": ((30, 30, 46), (70, 50, 30)),
           "power": ((28, 30, 48), (60, 58, 80)), "doha": ((120, 190, 215), (245, 225, 180)),
           "tanker": ((70, 140, 185), (200, 225, 235)), "sarov": ((150, 165, 175), (225, 230, 225)),
           "waltz": ((96, 40, 90), (190, 130, 160))}
    sky(box, *pal[kind])
    if kind == "gambia":
        d.ellipse([cx - 34, y0 + 8, cx + 34, y0 + 66], fill=(255, 240, 190))
        d.rectangle([x0, y1 - 26, x1, y1], fill=(120, 80, 45))
        d.rounded_rectangle([cx - 52, y1 - 62, cx + 52, y1 - 14], 6, fill=(245, 245, 240), outline=INK, width=2)
        d.rectangle([cx - 40, y1 - 62, cx + 40, y1 - 54], fill=INK)
        for i, c in enumerate([(200, 40, 40), (30, 120, 200), (240, 190, 40), (40, 160, 90), (150, 60, 180)]):
            mx = cx - 66 + i * 32
            d.ellipse([mx - 11, y1 - 34, mx + 11, y1 - 12], fill=c, outline=(255, 255, 255), width=2)
        for i in range(7):
            px = x0 + 18 + i * (w - 36) / 6
            d.ellipse([px - 6, y0 + 14, px + 6, y0 + 26], fill=(90, 55, 35))
            d.rectangle([px - 7, y0 + 26, px + 7, y0 + 46], fill=[RED, TEAL, GOLD, PLUM][i % 4])
    elif kind == "fort":
        d.rectangle([x0, y1 - 30, x1, y1], fill=(105, 95, 70))
        for i in range(5):
            bx = x0 + 14 + i * (w - 28) / 5
            d.rectangle([bx, y1 - 66, bx + 34, y1 - 28], fill=(215, 200, 170), outline=(120, 105, 80))
            d.polygon([(bx - 3, y1 - 66), (bx + 17, y1 - 84), (bx + 37, y1 - 66)], fill=(120, 60, 50))
        d.rectangle([cx - 3, y0 + 8, cx + 3, y1 - 60], fill=(240, 240, 240))
        for i in range(7):
            d.rectangle([cx + 3, y0 + 8 + i * 4, cx + 54, y0 + 12 + i * 4],
                        fill=RED if i % 2 == 0 else (255, 255, 255))
        d.rectangle([cx + 3, y0 + 8, cx + 26, y0 + 24], fill=(40, 60, 140))
        for r in range(3):
            for cc in range(4):
                d.ellipse([cx + 6 + cc * 6, y0 + 10 + r * 5, cx + 9 + cc * 6, y0 + 13 + r * 5], fill=(255, 255, 255))
        d.ellipse([x0 + 16, y0 + 10, x0 + 44, y0 + 38], fill=(255, 235, 180))
    elif kind == "kyiv":
        for i in range(9):
            bx = x0 + 8 + i * (w - 16) / 9; bh = 34 + (i * 37) % 44
            d.rectangle([bx, y1 - bh, bx + 26, y1], fill=(18, 20, 38))
            for r in range(4):
                if (i + r) % 3: d.rectangle([bx + 5, y1 - bh + 8 + r * 13, bx + 12, y1 - bh + 15 + r * 13], fill=(255, 205, 90))
        for i in range(14):
            dx, dy = x0 + 16 + (i * 53) % int(w - 32), y0 + 10 + (i * 29) % 42
            d.line([dx - 9, dy, dx + 9, dy], fill=(255, 170, 80), width=2)
            d.ellipse([dx - 3, dy - 3, dx + 3, dy + 3], fill=(255, 220, 140))
        d.polygon([(x1 - 60, y1), (x1 - 38, y1 - 58), (x1 - 16, y1)], fill=(255, 120, 40))
        d.ellipse([x1 - 52, y1 - 74, x1 - 24, y1 - 46], fill=(255, 190, 80))
    elif kind == "jet":
        d.rectangle([x0, y1 - 24, x1, y1], fill=(30, 110, 160))
        for i in range(6): d.arc([x0 + i * w / 6, y1 - 26, x0 + (i + 1) * w / 6, y1 - 6], 180, 360, fill=(200, 235, 250), width=2)
        jx, jy = cx - 10, y0 + h * 0.42
        d.polygon([(jx - 58, jy + 10), (jx + 46, jy - 6), (jx + 66, jy + 2), (jx + 30, jy + 12), (jx - 8, jy + 30), (jx - 22, jy + 12), (jx - 58, jy + 22)], fill=(225, 232, 238), outline=(90, 105, 120))
        d.polygon([(jx - 52, jy + 8), (jx - 72, jy - 16), (jx - 40, jy - 2)], fill=(170, 185, 198))
        d.ellipse([jx + 18, jy - 6, jx + 44, jy + 4], fill=(70, 130, 180))
        d.line([jx - 60, jy + 14, x0 + 8, jy + 34], fill=(255, 255, 255), width=3)
        d.ellipse([x1 - 52, y1 - 40, x1 - 22, y1 - 24], fill=(240, 180, 40), outline=INK)
        d.rectangle([x1 - 42, y1 - 48, x1 - 32, y1 - 38], fill=RED)
    elif kind == "riyadh":
        for i in range(7):
            bx = x0 + 10 + i * (w - 20) / 7; bh = 26 + (i * 31) % 40
            d.rectangle([bx, y1 - bh, bx + 20, y1], fill=(26, 24, 52))
            d.rectangle([bx + 6, y1 - bh + 8, bx + 13, y1 - bh + 15], fill=(255, 210, 110))
        d.polygon([(cx, y1), (cx - 8, y0 + 26), (cx + 8, y0 + 26)], fill=(200, 200, 215))
        d.arc([x0 + 14, y0 + 4, x1 - 14, y0 + h * 1.15], 200, 335, fill=(255, 190, 90), width=3)
        d.ellipse([x1 - 44, y0 + 12, x1 - 20, y0 + 36], fill=(255, 150, 60))
        for a in range(8):
            d.line([x1 - 32, y0 + 24, x1 - 32 + 26 * math.cos(a), y0 + 24 + 26 * math.sin(a)], fill=(255, 205, 110), width=2)
    elif kind == "tunnel":
        d.rectangle([x0, y0, x1, y1], fill=(52, 50, 56))
        d.pieslice([cx - w * 0.36, y0 + 6, cx + w * 0.36, y1 + h * 0.9], 180, 360, fill=(16, 14, 18))
        d.rectangle([cx - w * 0.36, y0 + h * 0.48, cx + w * 0.36, y1], fill=(16, 14, 18))
        for i in range(5):
            fx = cx - 44 + i * 22
            d.polygon([(fx - 13, y1 - 8), (fx, y1 - 44 - (i % 3) * 12), (fx + 13, y1 - 8)], fill=(240, 110, 30))
            d.polygon([(fx - 6, y1 - 8), (fx, y1 - 30), (fx + 6, y1 - 8)], fill=(255, 205, 80))
        d.rectangle([cx - 30, y1 - 26, cx + 30, y1 - 12], fill=(35, 35, 42), outline=(200, 200, 200))
        for i in range(10):
            sx, sy = cx - 60 + (i * 27) % 120, y0 + 10 + (i * 13) % 26
            d.ellipse([sx - 12, sy - 7, sx + 12, sy + 7], fill=(120, 118, 125, 170))
    elif kind == "mine":
        d.polygon([(x0, y1), (cx - 30, y0 + 14), (cx + 40, y1)], fill=(140, 105, 75))
        d.polygon([(cx + 10, y1), (x1 - 30, y0 + 30), (x1, y1)], fill=(110, 84, 62))
        d.polygon([(cx - 48, y0 + 40), (cx - 30, y0 + 14), (cx - 10, y0 + 42)], fill=(245, 240, 230))
        d.rectangle([cx - 22, y1 - 34, cx + 22, y1], fill=(30, 24, 20))
        d.arc([cx - 22, y1 - 52, cx + 22, y1 - 16], 180, 360, fill=(30, 24, 20))
        for i in range(4):
            px = x0 + 22 + i * 26
            d.ellipse([px - 5, y1 - 30, px + 5, y1 - 20], fill=(80, 55, 35))
            d.rectangle([px - 6, y1 - 20, px + 6, y1 - 2], fill=[TEAL, RED, GOLD, PLUM][i])
        d.line([x1 - 58, y0 + 16, x1 - 20, y0 + 16], fill=INK, width=3)
        d.rectangle([x1 - 58, y0 + 16, x1 - 20, y0 + 30], fill=(240, 240, 240), outline=INK)
    elif kind == "btc":
        pts = [(x0 + 12 + i * (w - 24) / 7, y0 + 16 + v) for i, v in enumerate([4, 14, 8, 26, 34, 30, 44, 52])]
        pts = [(px, min(py, y1 - 14)) for px, py in pts]
        d.line(pts, fill=(255, 90, 80), width=4)
        for px, py in pts: d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(255, 220, 160))
        d.ellipse([x1 - 58, y0 + 8, x1 - 14, y0 + 52], fill=(247, 147, 26), outline=(255, 220, 160), width=3)
        text(x1 - 36, y0 + 30, "B", F(SANSB, 26), (255, 255, 255), "mm")
        d.line([x0 + 10, y1 - 12, x1 - 10, y1 - 12], fill=(150, 150, 170), width=2)
    elif kind == "power":
        for tx in (cx - 52, cx + 30):
            d.line([tx, y1, tx + 16, y0 + 14], fill=(170, 175, 195), width=3)
            d.line([tx + 32, y1, tx + 16, y0 + 14], fill=(170, 175, 195), width=3)
            d.line([tx - 8, y0 + 26, tx + 40, y0 + 26], fill=(170, 175, 195), width=3)
            d.line([tx - 2, y0 + 44, tx + 34, y0 + 44], fill=(170, 175, 195), width=2)
            d.line([tx, y1 - 26, tx + 32, y1 - 26], fill=(140, 145, 165), width=2)
        d.arc([x0, y0 - 20, x1, y0 + 70], 15, 165, fill=(120, 125, 150), width=2)
        d.ellipse([x0 + 14, y0 + 10, x0 + 40, y0 + 36], fill=(235, 238, 245))
        d.ellipse([x0 + 24, y0 + 6, x0 + 48, y0 + 32], fill=pal["power"][0])
        for i in range(6): d.rectangle([x0 + 12 + i * (w - 24) / 6, y1 - 20, x0 + 30 + i * (w - 24) / 6, y1], fill=(20, 22, 40))
    elif kind == "doha":
        d.rectangle([x0, y1 - 18, x1, y1], fill=(40, 140, 175))
        for i, bh in enumerate([44, 62, 52, 70, 48]):
            bx = x0 + 16 + i * (w - 32) / 5
            d.rectangle([bx, y1 - 18 - bh, bx + 22, y1 - 18], fill=(235, 238, 242), outline=(150, 165, 180))
            d.polygon([(bx, y1 - 18 - bh), (bx + 11, y1 - 30 - bh), (bx + 22, y1 - 18 - bh)], fill=GOLD)
        d.ellipse([x1 - 46, y0 + 8, x1 - 18, y0 + 36], fill=(255, 225, 140))
    elif kind == "tanker":
        d.rectangle([x0, y1 - 26, x1, y1], fill=(26, 105, 155))
        d.polygon([(x0 + 18, y1 - 26), (x0 + 34, y1 - 44), (x1 - 34, y1 - 44), (x1 - 14, y1 - 26)], fill=(70, 74, 84))
        d.rectangle([x0 + 44, y1 - 58, x1 - 70, y1 - 44], fill=(150, 60, 45))
        d.rectangle([x1 - 62, y1 - 72, x1 - 38, y1 - 44], fill=(240, 242, 245), outline=(120, 130, 140))
        for i in range(3):
            fx = cx - 26 + i * 24
            d.polygon([(fx - 11, y1 - 56), (fx, y1 - 92 - i * 6), (fx + 11, y1 - 56)], fill=(242, 115, 32))
            d.polygon([(fx - 5, y1 - 56), (fx, y1 - 78), (fx + 5, y1 - 56)], fill=(255, 210, 90))
        for i in range(5): d.arc([x0 + i * w / 5, y1 - 24, x0 + (i + 1) * w / 5, y1 - 4], 180, 360, fill=(205, 238, 252), width=2)
    elif kind == "sarov":
        d.rectangle([x0, y1 - 22, x1, y1], fill=(105, 130, 105))
        for tx in (cx - 56, cx + 22):
            d.polygon([(tx, y1 - 20), (tx + 12, y0 + 26), (tx + 34, y0 + 26), (tx + 46, y1 - 20)], fill=(215, 220, 224), outline=(140, 150, 158))
            d.ellipse([tx + 8, y0 + 18, tx + 38, y0 + 34], fill=(240, 243, 245))
        d.ellipse([cx - 26, y0 + 4, cx + 30, y0 + 40], fill=(150, 155, 162, 220))
        d.ellipse([cx - 14, y0 + 26, cx + 18, y0 + 54], fill=(185, 190, 196, 220))
        text(x1 - 8, y0 + 8, "rad: normal", F(SANSB, 10), TEAL, "ra")
    elif kind == "waltz":
        d.rectangle([x0, y1 - 24, x1, y1], fill=(52, 26, 56))
        for i in range(5):
            px = x0 + 24 + i * (w - 48) / 4
            d.ellipse([px - 7, y0 + 6, px + 7, y0 + 20], fill=(232, 190, 160))
            d.rectangle([px - 9, y0 + 20, px + 9, y1 - 10], fill=[(40, 44, 80), RED, TEAL, (70, 70, 80), PLUM][i])
        d.polygon([(cx - 26, y1 - 4), (cx - 19, y1 - 30), (cx + 19, y1 - 30), (cx + 26, y1 - 4)], fill=(120, 74, 40), outline=(80, 48, 24))
        d.line([cx, y1 - 30, cx + 12, y1 - 44], fill=INK, width=3)
        d.ellipse([cx + 9, y1 - 49, cx + 18, y1 - 40], fill=INK)
    d.rectangle(box, outline=(60, 40, 55), width=1)

# ---------- masthead / ticker / KPI ----------
d.rectangle([0, 0, W, 94], fill=PLUM)
d.rectangle([0, 94, W, 98], fill=GOLD)
text(18, 10, "THE DAILY LEDGER  •  WORLD FRONT PAGE", F(SANSB, 11), GOLD)
text(18, 28, "Saturday 5 December 2026", F(SERIF, 44), (255, 250, 238))
text(1006, 16, "31 STORIES", F(SANSB, 17), (255, 255, 255), "ra")
text(1006, 40, "13 PICTURED", F(SANSB, 17), GOLD, "ra")
text(1006, 66, "No. 355  •  one day, verified", F(SANS, 10), (235, 215, 230), "ra")
d.rectangle([0, 98, W, 122], fill=GOLD)
text(14, 110, "LIVE TICKER", F(SANSB, 11), PLUM2, "lm")
tick = "Gambia votes  •  Fort Hood execution scheduled 1pm CST  •  Kyiv/Kaniv barrage  •  Hormuz F-16 cause CLAIM  •  Bitcoin $41-45k range"
text(108, 110, tick, F(SANSB, 11.5), (52, 34, 8), "lm")
KPI = [("1.15M", "Gambia voters"), ("4", "killed Kyiv/Kaniv"), ("123", "drones overnight"),
       ("26", "dead Fujian tunnel"), ("5 + ~30", "Reko Diq dead/hostages"),
       ("1961", "last US mil. execution"), ("3rd", "night over Riyadh")]
kw = W / 7
for i, (num, lab) in enumerate(KPI):
    x = i * kw
    d.rectangle([x + 3, 126, x + kw - 3, 162], fill=PAPER, outline=(205, 190, 170))
    d.rectangle([x + 3, 126, x + kw - 3, 130], fill=[RED, PLUM, TEAL, GOLD][i % 4])
    text(x + kw / 2, 131, num, F(SERIF, 19), PLUM, "ma")
    text(x + kw / 2, 152, lab, F(SANS, 8.5), MUT, "ma")

HERO = [
 (1, "gambia", "AFRICA • ELECTION", "Gambia votes as Barrow seeks a third term",
  "1.15M voters cast marbles among 7 candidates in a closely watched presidential contest.",
  "WHY: a third-term test for Gambian democracy.", "CONFIRMED", TEAL),
 (2, "fort", "USA • MILITARY JUSTICE", "Fort Hood: Hasan firing squad set for 1pm CST",
  "Scheduled today — first US military execution since 1961. Hasan killed 13 in 2009.",
  "WHY: a 65-year first, still only scheduled.", "SCHEDULED", RED),
 (3, "kyiv", "EUROPE • WAR", "Russian barrage hits Kyiv and Kaniv overnight",
  "123 drones and 25 cruise missiles; 4 killed. Kaniv dam hit is a CLAIM, traffic closed.",
  "WHY: air defence and the grid under strain.", "CONFIRMED", TEAL),
]
for i, (n, kind, kick, head, body, why, st, col) in enumerate(HERO):
    x = 10 + i * 338; y = 168; w = 328; h = 238
    dark = i != 1
    d.rounded_rectangle([x, y, x + w, y + h], 8, fill=(58, 26, 52) if dark else PAPER, outline=GOLD if dark else (190, 170, 160), width=1)
    scene(kind, (x + 6, y + 6, x + w - 6, y + 104))
    badge(x + 12, y + 12, n)
    text(x + 12, y + 110, kick, F(SANSB, 9), GOLD if dark else RED)
    yy = y + 124
    for ln in wrap(head, F(SERIF, 19), w - 24):
        text(x + 12, yy, ln, F(SERIF, 19), (252, 246, 235) if dark else INK); yy += 22
    for ln in wrap(body, F(SANS, 10.5), w - 24)[:3]:
        text(x + 12, yy + 2, ln, F(SANS, 10.5), (232, 218, 228) if dark else (62, 54, 60)); yy += 14
    text(x + 12, y + h - 34, why, F(SANSB, 9.5), GOLD if dark else PLUM)
    text(x + 12, y + h - 18, "Source: wire + consensus pool", F(SANS, 8.5), (205, 190, 205) if dark else MUT)
    pill(x + w - 92, y + h - 20, st, col)

SMALL = [
 (4, "jet", "GULF • AIR", "US F-16 down near Hormuz", "Off Oman; pilot ejected, rescued by drone boat. Cause disputed.", "CLAIM", (190, 120, 20)),
 (5, "riyadh", "MIDEAST • DEFENCE", "Missile downed over Riyadh", "Houthi missile intercepted, 3rd night; Farasan pier hit, limited damage.", "REPORTED", (90, 90, 160)),
 (6, "tunnel", "ASIA • DISASTER", "Fujian tunnel fire kills 26", "Truck fire inside tunnel; toll confirmed at 26 dead.", "CONFIRMED", TEAL),
 (7, "mine", "ASIA • SECURITY", "Reko Diq mine attack", "5 killed, ~24-30 hostages incl. foreigners; 950+ secured.", "REPORTED", (90, 90, 160)),
 (8, "btc", "MARKETS • CRYPTO", "Bitcoin below $50k", "~$41-45k intraday range; quantum/AI encryption fears cited.", "REPORTED", (90, 90, 160)),
 (9, "power", "EUROPE • ENERGY", "Ukraine all-day power cuts", "Cuts follow strikes on the power grid across the country.", "CONFIRMED", TEAL),
 (10, "doha", "MIDEAST • DIPLOMACY", "Doha Forum opens", "Iran/US stalemate in focus as Araghchi attends forum.", "REPORTED", (90, 90, 160)),
 (11, "tanker", "GULF • SHIPPING", "Tankers hit off Fujairah", "Tankers hit / on fire off UAE near Hormuz strait.", "REPORTED", (90, 90, 160)),
 (12, "sarov", "EUROPE • INCIDENT", "Sarov explosion, 5 dead", "Blast reported 4-5 Dec; radiation readings normal.", "REPORTED", (90, 90, 160)),
 (13, "waltz", "USA • WHITE HOUSE", "Waltz named press secretary", "Waltz reported as new White House press secretary.", "REPORTED", (90, 90, 160)),
]
for i, (n, kind, kick, head, body, st, col) in enumerate(SMALL):
    col_i, row = i % 5, i // 5
    x = 10 + col_i * 202; y = 414 + row * 172; w = 194; h = 164
    dark = col_i % 2 == 0
    d.rounded_rectangle([x, y, x + w, y + h], 7, fill=(62, 30, 56) if dark else PAPER, outline=GOLD if dark else (195, 180, 168))
    scene(kind, (x + 5, y + 5, x + w - 5, y + 56))
    badge(x + 9, y + 9, n, PLUM)
    text(x + 9, y + 60, kick, F(SANSB, 7.5), GOLD if dark else RED)
    yy = y + 72
    for ln in wrap(head, F(SANSB, 12.5), w - 18)[:2]:
        text(x + 9, yy, ln, F(SANSB, 12.5), (252, 246, 235) if dark else INK); yy += 15
    for ln in wrap(body, F(SANS, 9), w - 18)[:3]:
        text(x + 9, yy + 1, ln, F(SANS, 9), (230, 216, 226) if dark else (70, 62, 68)); yy += 12
    text(x + 9, y + h - 16, "wire/consensus", F(SANS, 7.5), (200, 185, 200) if dark else MUT)
    pill(x + w - 78, y + h - 18, st, col)

ALSO = [
 (14, "Hezbollah: Qassem protest campaign", "REP"), (15, "Artex hackers claim; China denies", "CLAIM"),
 (16, "Bolton gets 6 months prison", "4 DEC"), (17, "US jobs -6,000 in November", "4 DEC"),
 (18, "Tunisia migrants: 23 dead", "4 DEC"), (19, "Farasan pier hit, limited damage", "REP"),
 (20, "Kaniv dam hit claim; traffic closed", "CLAIM"), (21, "Gambia votes with marbles", "CONF"),
 (22, "Seven candidates for president", "CONF"), (23, "Hasan killed 13 back in 2009", "CONF"),
 (24, "First since 1961 — scheduled only", "CONF"), (25, "123 drones in overnight barrage", "CONF"),
 (26, "25 cruise missiles also launched", "CONF"), (27, "~24-30 hostages incl. foreigners", "REP"),
 (28, "950+ secured at Reko Diq mine", "REP"), (29, "Bitcoin fears: quantum + AI crypto", "REP"),
 (30, "Pilot rescued by drone boat", "REP"), (31, "Sarov radiation readings normal", "REP"),
]
ax, ay, aw, ah = 10, 766, 502, 216
d.rounded_rectangle([ax, ay, ax + aw, ay + ah], 8, fill=PLUM2)
text(ax + 14, ay + 10, "ALSO TODAY  •  14-31", F(SANSB, 13), GOLD)
text(ax + aw - 14, ay + 12, "wire/consensus", F(SANS, 8.5), (220, 195, 215), "ra")
for i, (n, s, st) in enumerate(ALSO):
    cx0 = ax + 12 + (i // 9) * 248; cy0 = ay + 38 + (i % 9) * 19
    d.ellipse([cx0, cy0, cx0 + 17, cy0 + 17], fill=GOLD)
    text(cx0 + 8.5, cy0 + 8.5, str(n), F(SANSB, 8), PLUM2, "mm")
    text(cx0 + 21, cy0 + 2, s, F(SANS, 8.8), (250, 244, 238))
    text(cx0 + 240, cy0 + 3, st, F(SANSB, 6.8), (255, 205, 120), "ra")

# map bottom-right with pins 1-13
mx, my, mw, mh = 522, 766, 492, 150
d.rounded_rectangle([mx, my, mx + mw, my + mh], 8, fill=(24, 42, 66), outline=GOLD)
text(mx + 12, my + 8, "WHERE IT HAPPENED  •  pins = story numbers", F(SANSB, 10), GOLD)
CONT = [
 ([(18, 40), (52, 28), (96, 30), (120, 42), (114, 58), (94, 66), (80, 84), (62, 80), (46, 62), (26, 58)], (168, 196, 150)),
 ([(80, 88), (100, 90), (106, 106), (94, 130), (84, 142), (76, 114)], (150, 190, 140)),
 ([(216, 64), (246, 52), (278, 58), (290, 80), (274, 114), (254, 130), (238, 106), (222, 86)], (225, 205, 150)),
 ([(220, 46), (246, 34), (276, 38), (284, 52), (258, 60), (230, 58)], (190, 205, 160)),
 ([(284, 38), (342, 28), (412, 30), (450, 44), (432, 68), (400, 64), (384, 88), (364, 72),
   (340, 86), (324, 66), (298, 64), (286, 52)], (180, 200, 155)),
 ([(408, 104), (448, 100), (464, 118), (440, 132), (414, 126)], (215, 195, 155)),
]
for pts, col in CONT:
    d.polygon([(mx + a, my + b) for a, b in pts], fill=col, outline=(105, 140, 100))
PINS = {1: (228, 78), 2: (70, 68), 3: (294, 46), 4: (328, 74), 5: (306, 72), 6: (406, 66),
        7: (350, 58), 8: (168, 74), 9: (302, 56), 10: (316, 84), 11: (340, 84), 12: (318, 42), 13: (100, 56)}
for n, (a, b) in PINS.items():
    px, py = mx + a, my + b
    d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=(255, 255, 255), width=1)
    text(px, py, str(n), F(SANSB, 8), (255, 255, 255), "mm")

dy = 924
d.rounded_rectangle([522, dy, 1014, dy + 42], 7, fill=(255, 248, 220), outline=GOLD, width=2)
text(534, dy + 6, "DATE CHECK: Bolton / US jobs / Tunisia are 4 Dec finals — kept out of the leads.", F(SANSB, 10), (90, 60, 10))
text(534, dy + 23, "Hormuz cause + Kaniv dam remain CLAIM; Fort Hood is scheduled, not yet carried out.", F(SANS, 10), (90, 60, 10))
d.rectangle([0, 990, W, H], fill=PLUM)
text(14, 1007, "LEGEND  CONFIRMED = two-source pool  •  REPORTED = wire reports  •  CLAIM = disputed  •  Numbers match map pins + ALSO list", F(SANS, 10), (245, 235, 240), "lm")
text(1010, 1007, "5 DEC 2026", F(SANSB, 10), GOLD, "rm")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out)
print("wrote", out, img.size)
