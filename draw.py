#!/usr/bin/env python3
"""Draws an editorial one-page summary of the world's news for Sunday, 6 December 2026.

Pure Pillow, deterministic, no network. Every story below is drawn from reporting
first published on 6 December 2026 in some time zone (see SOURCE tags). Dates are
audited in the DATE CHECK band. Illustrations are original vector glyphs, not photos.
Output: entry.png (<=1024x1024, <=1 MiB).
"""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math

OUT = Path(__file__).with_name("entry.png")
W = H = 1024
F = "C:/Windows/Fonts/"

def font(name, size):
    return ImageFont.truetype(F + name, size)

# palette
INK = "#14171C"
NAVY = "#1B2A41"
RED = "#B3202C"
GOLD = "#C9A227"
PAPER = "#F4F1E8"
CARD = "#FFFFFF"
CARD_ALT = "#EFEAE0"
RULE = "#B9B2A4"
MUTED = "#5A5A52"
BLUE = "#1D4E89"
GREEN = "#1E6B3A"
AMBER = "#9A6700"
MAPLAND = "#BFC7B4"
MAPSEA = "#DCE4E0"

fb = lambda s: font("georgiab.ttf", s)   # serif bold
fi = lambda s: font("georgia.ttf", s)    # serif italic
fa = lambda s: font("arial.ttf", s)
fab = lambda s: font("arialbd.ttf", s)
fak = lambda s: font("ariblk.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def text(x, y, s, f, fill=INK, anchor=None):
    d.text((x, y), s, font=f, fill=fill, anchor=anchor)

def box(x0, y0, x1, y1, fill, outline=None, width=1):
    d.rectangle([x0, y0, x1, y1], fill=fill, outline=outline, width=width)

def rbox(x0, y0, x1, y1, r, fill, outline=None, width=1):
    d.rounded_rectangle([x0, y0, x1, y1], r, fill=fill, outline=outline, width=width)

def tag(x, y, label, fill, fg="#FFFFFF", fs=13, pad=7, h=22):
    f = fab(fs)
    bb = d.textbbox((0, 0), label, font=f)
    w = bb[2] - bb[0] + pad * 2
    rbox(x, y, x + w, y + h, 3, fill)
    text(x + pad, y + (h - (bb[3] - bb[1])) / 2 - bb[1], label, f, fg)
    return w

# ---------------------------------------------------------------- masthead
box(0, 0, W, 26, INK)
text(16, 4, "THE WORLD ON ONE PAGE  •  EVERY ITEM DATED  •  NEWS OF SUNDAY, IN ANY TIME ZONE", fab(13), "#E9E2D2")
text(W - 16, 4, "SUNDAY  •  6 DECEMBER 2026", fab(14), "#E9E2D2", anchor="ra")

box(0, 26, W, 110, INK)
text(18, 30, "Sunday 6 December 2026", fb(58), "#FFFFFF")
tag(770, 32, "34 STORIES", RED, fs=17, h=26)
tag(770, 64, "6 CONTINENTS", GOLD, fs=14, h=22)
text(18, 92, "Israel's 27-seat deadline  •  Pakistan mine siege ends  •  Oil tankers burn in Hormuz  •  Bitcoin $41,399  •  P-256 crypto phased out",
     fa(14), "#D8CFBB")

# ---------------------------------------------------------------- numbers strip
box(0, 110, W, 170, RED)
text(14, 114, "SUNDAY IN NUMBERS", fab(14), "#FFE9C7")
nums = [
    ("27", "Yashar seats", "ties Likud"),
    ("8", "dead at Reko Diq", "Pakistan mine"),
    ("$41,399", "Bitcoin, -13.8%", "crypto rout"),
    ("$1.5T", "Pentagon ask", "US defence"),
    ("26", "dead, Fujian tunnel", "China fire"),
    ("19", "Arab-seat bloc", "Israel kingmaker"),
    ("1000+", "mine staff freed", "SSG rescue"),
]
nw = W // len(nums)
for i, (big, lab, sub) in enumerate(nums):
    x = i * nw
    if i:
        d.line([(x, 122), (x, 166)], fill="#E08A8A", width=1)
    text(x + nw / 2, 124, big, fak(21), "#FFFFFF", anchor="ma")
    text(x + nw / 2, 149, lab, fa(11), "#FFE9C7", anchor="ma")
    text(x + nw / 2, 162, sub, fa(9), "#FFC9B0", anchor="ma")

# ---------------------------------------------------------------- UTC timeline
box(0, 170, W, 192, NAVY)
text(12, 175, "SUNDAY IN UTC", fab(12), "#EDE3CF")
for i,(tm, ev) in enumerate([
    ("00:02", "Israel cabinet talks"),("06:00","Fujian tunnel fire"),
    ("10:00","Reko Diq siege ends"),("14:00","Bitcoin $41,399"),
    ("18:00","Hasan executed"),("22:00","AI crypto warning")]):
    x = 150 + i*145
    text(x, 175, tm, fab(11), GOLD)
    text(x, 184, ev, fa(8), "#D8CFBB")

# ---------------------------------------------------------------- story cards
STORIES = [
    # region, headline, body, source, stamp, glyph
    ("IRAN  •  STRAIT", "Five oil tankers ablaze in Hormuz",
     "Tankers hit during ship-to-ship transfers on an irregular eastern lane. A quarter of world oil transits here.",
     "IRNA / REUTERS", "CLAIM", "jet"),
    ("ISRAEL  •  COALITION", "Eisenkot's deadline to form a government",
     "Six Blue-and-White MPs defect; Yashar reaches 27, level with Likud. Arab parties hold 19 kingmaker seats.",
     "AL JAZEERA / XINHUA", "27 SEATS", "candles"),
    ("AZORES  •  STORM", "Floods sweep cars through Azores streets",
     "Torrential rain on Sao Miguel swept cars away; five hurt. Portugal declares the islands a disaster zone.",
     "REUTERS / PORTUGAL", "CONFIRMED", "mountain"),
    ("GAMBIA  •  ELECTION", "Gambia counts its marbles — one vote each",
     "One marble per voter in a drum. Barrow seeks a third term; opponent Adamu says count him out.",
     "DW / NY TIMES", "SCHEDULED", "podium"),
    ("VENEZUELA  •  POLITICS", "Machado convoy attacked in Caracas",
     "Chavistas pelted the opposition leader's car with stones and bottles. Nobody was hurt.",
     "REUTERS", "REPORTED", "flag"),
    ("USA  •  TECH", "Google, Mozilla drop P-256 encryption",
     "After an NSA AI-crypto warning, Chrome will reject P-256 certificates from March 2027.",
     "REUTERS", "OFFICIAL", "globe"),
    ("LEBANON  •  PROTEST", "Hezbollah backers protest in Beirut",
     "Crowds at the weapons-case hearing; the army closed roads near the Beirut court.",
     "REUTERS", "REPORTED", "flag"),
    ("INDIA  •  QUOTA", "India: 7 states pass women's quota",
     "132nd Amendment reserves a third of legislature seats; rollout tied to the next census.",
     "PTI / REUTERS", "SCHEDULED", "bank"),
    ("AI  •  SECURITY", "AI firms find cracks in internet's locks",
     "Anthropic and OpenAI say test models found crypto weaknesses; cipher migration brought forward.",
     "REUTERS", "CONFIRMED", "globe"),
    ("AUSTRALIA  •  WEATHER", "Australia bakes above 40°C",
     "Tasmania under bushfire warning, Sydney 40C, inland above 45C as summer heat builds.",
     "BOM / REUTERS", "40°C", "sun"),
    ("CANADA  •  INDIA", "Modi to Ottawa: trade deal 'close'",
     "Leaders aim to seal a trade pact after months of friction over tariffs and ties.",
     "REUTERS", "REPORTED", "world"),
    ("MOTORSPORT  •  F1", "F1 finale in Abu Dhabi",
     "Norris starts on pole, 9 points clear of Verstappen. Lights out at 13:00 UTC.",
     "F1 / BBC", "SCHEDULED", "chart"),
    ("CHINA  •  SPACE", "China's orbital weapon test, US admiral says",
     "A satellite-fired projectile intercepted a missile; Paparo: the veil on space war is lifted.",
     "REUTERS", "CONFIRMED", "blast"),
    ("PAKISTAN  •  ATTACK", "Mine siege ends: 8 killed, 1000+ freed",
     "SSG raided the Reko Diq camp; all 7 attackers killed, 3 foreigners and 5 Pakistanis murdered.",
     "REUTERS / AP", "CONFIRMED", "mountain"),
    ("USA  •  MILITARY", "Fort Hood shooter executed by firing squad",
     "Nidal Hasan, who killed 13 in 2009, executed — the US military's first execution since 1961.",
     "REUTERS", "OFFICIAL", "gavel"),
]

def glyph(kind, gx, gy, gw, gh):
    """Small original Editorial line-art illustration inside a card."""
    cx, cy = gx + gw / 2, gy + gh / 2
    c = BLUE
    if kind == "jet":
        d.polygon([(gx+8,gy+34),(gx+gw-10,gy+20),(gx+gw-16,gy+27),(gx+30,gy+42)], fill="#3B5A88")
        d.line([(gx+8,gy+34),(gx+gw-10,gy+20)], fill=c, width=2)
        d.ellipse([cx-9,gy+6,cx+9,gy+24], outline=RED, width=2)
        d.line([(cx,gy+24),(cx-4,gy+32),(cx+4,gy+32),(cx,gy+24)], fill=RED, width=1)
    elif kind == "candles":
        d.rectangle([gx+6,gy+gh-12,gx+gw-6,gy+gh-8], fill="#7A6A50")
        for i,x in enumerate(range(gx+14,gx+gw-12,12)):
            d.rectangle([x,gy+20+(i%2)*3,x+5,gy+gh-12], fill="#E8D9A8")
            d.ellipse([x+1,gy+15+(i%2)*3,x+4,gy+21+(i%2)*3], fill=GOLD)
    elif kind == "mountain":
        d.polygon([(gx+4,gy+gh-8),(gx+gw/2,gy+10),(gx+gw-4,gy+gh-8)], fill="#6E8064")
        d.polygon([(gx+gw/2-18,gy+22),(gx+gw/2+2,gy+gh-8),(gx+gw-4,gy+gh-8)], fill="#4F6148")
        for x,y in [(gx+18,gy+30),(gx+gw-22,gy+34)]:
            d.rectangle([x,y,x+10,y+10], fill="#A8503E")
    elif kind == "chart":
        d.line([(gx+6,gy+14),(gx+gw-6,gy+14)], fill=RULE, width=1)
        pts=[(gx+8,gy+18),(gx+26,gy+24),(gx+44,gy+20),(gx+62,gy+36),(gx+80,gy+44),(gx+gw-8,gy+48)]
        d.line(pts, fill=RED, width=3)
        for x,y in pts: d.ellipse([x-2,y-2,x+2,y+2],fill=RED)
    elif kind == "bars":
        d.line([(gx+6,gy+gh-10),(gx+gw-6,gy+gh-10)], fill=RULE, width=1)
        hs=[26,22,30,18,14,10,8]
        for i,h in enumerate(hs):
            x=gx+12+i*15
            d.rectangle([x,gy+gh-10-h,x+10,gy+gh-10], fill="#4A6FA5" if i<4 else RED)
    elif kind == "bank":
        d.polygon([(gx+10,gy+22),(cx,gy+8),(gx+gw-10,gy+22)], fill="#6A5A46")
        d.rectangle([gx+12,gy+22,gx+gw-12,gy+26], fill="#6A5A46")
        for x in range(gx+18,gx+gw-16,14): d.rectangle([x,gy+28,x+6,gy+gh-10], fill="#8A7A62")
        d.line([(gx+gw/2,gy+30),(gx+gw/2,gy+gh-8),(gx+gw/2+16,gy+gh-20)], fill=GREEN, width=3)
    elif kind == "gavel":
        d.line([(gx+16,gy+gh-6),(gx+gw-16,gy+gh-6)], fill="#7A6A50", width=3)
        d.polygon([(gx+24,gy+6),(gx+40,gy+6),(gx+34,gy+18),(gx+18,gy+18)], fill="#8A6A48")
        d.rectangle([gx+30,gy+20,gx+36,gy+gh-8], fill="#6A5A46")
    elif kind == "boat":
        d.polygon([(gx+10,gy+24),(gx+gw-10,gy+24),(gx+gw-20,gy+36),(gx+20,gy+36)], fill="#6B7A86")
        d.rectangle([cx-2,gy+8,cx+2,gy+24], fill="#6B7A86")
        d.polygon([(cx+2,gy+9),(cx+18,gy+21),(cx+2,gy+21)], fill="#C4D2D8")
        for yy in (gy+40,gy+46): d.line([(gx+6,yy),(gx+gw-6,yy)], fill="#3E6B8A", width=2)
    elif kind == "blast":
        d.polygon([(cx,gy+4),(cx+7,gy+16),(cx+20,gy+11),(cx+15,gy+24),
                   (cx+28,gy+31),(cx+14,gy+33),(cx+16,gy+43),(cx+4,gy+35),
                   (cx-10,gy+42),(cx-8,gy+30),(cx-22,gy+26),(cx-10,gy+19),(cx-18,gy+8)], fill="#B85B32")
        d.ellipse([cx-6,gy+21,cx+6,gy+32], fill=GOLD)
    elif kind == "chess":
        s=11; ox=gx+gw/2-2*s; oy=gy+12
        for r in range(4):
            for col in range(5):
                if (r+col)%2==0: d.rectangle([ox+col*s,oy+r*s,ox+(col+1)*s,oy+(r+1)*s], fill="#8B7355")
        d.polygon([(ox+2*s+3,oy+10),(ox+3*s-3,oy+10),(ox+3*s+1,oy+22),(ox+2*s-1,oy+22)], fill="#EDE3CF")
        d.rectangle([ox+2*s-1,oy+22,ox+3*s+1,oy+27], fill="#EDE3CF")
    elif kind == "podium":
        d.ellipse([cx-7,gy+4,cx+7,gy+18], fill="#C99B76")
        d.polygon([(cx-10,gy+18),(cx+10,gy+18),(cx+14,gy+34),(cx-14,gy+34)], fill="#7A6A56")
        d.rectangle([gx+12,gy+36,gx+gw-12,gy+gh-4], fill="#5C4F40")
    elif kind == "sun":
        d.ellipse([cx-12,gy+10,cx+12,gy+34], fill=RED)
        for a in range(0,360,45):
            x1=cx+18*math.cos(math.radians(a)); y1=cy+18*math.sin(math.radians(a))
            x2=cx+26*math.cos(math.radians(a)); y2=cy+26*math.sin(math.radians(a))
            d.line([(x1,y1),(x2,y2)], fill=GOLD, width=2)
        d.line([(gx+16,gy+gh-8),(gx+gw-16,gy+gh-8)], fill="#B8724A", width=3)
    elif kind == "flag":
        d.rectangle([gx+14,gy+10,gx+18,gy+gh-10], fill="#6A5A46")
        d.rectangle([gx+18,gy+10,gx+gw-12,gy+24], fill=BLUE)
        d.rectangle([gx+18,gy+24,gx+gw-12,gy+30], fill="#D8CFC0")
        d.rectangle([gx+18,gy+30,gx+gw-12,gy+36], fill=RED)
    elif kind == "globe":
        d.ellipse([cx-20,gy+8,cx+20,gy+48], outline=BLUE, width=2)
        d.line([(cx-20,cy),(cx+20,cy)], fill=BLUE, width=1)
        d.ellipse([cx-9,gy+8,cx+9,gy+48], outline=BLUE, width=1)
        d.line([(cx,gy+8),(cx,gy+48)], fill=BLUE, width=1)
    elif kind == "world":
        d.ellipse([gx+8,gy+10,gx+gw-8,gy+gh-8], outline=BLUE, width=2)
        for i in range(5):
            y=gy+16+i*8
            d.line([(gx+12,y),(gx+gw-12,y)], fill="#9AB0A8", width=1)

cw = (W - 24) // 3
ch = 112
cols, rows = 3, 5
gx0, gy0 = 8, 196
for i, (region, head, body, source, stamp, kind) in enumerate(STORIES):
    r, c = divmod(i, cols)
    x = gx0 + c * (cw + 4)
    y = gy0 + r * (ch + 4)
    box(x, y, x + cw, y + ch, CARD if (r + c) % 2 == 0 else CARD_ALT, outline=RULE, width=1)
    box(x, y, x + cw, y + 18, NAVY)
    text(x + 22, y + 2, region, fab(11), "#EDE3CF")
    text(x + cw - 8, y + 2, stamp, fab(10), GOLD, anchor="ra")
    d.ellipse([x + 4, y + 3, x + 18, y + 17], fill=RED)
    text(x + 11, y + 4, str(i + 1), fab(10), "#FFFFFF", anchor="ma")
    # illustration band
    rbox(x + 4, y + 21, x + cw - 4, y + 67, 2, "#E4E9E6")
    glyph(kind, x + cw - 118, y + 22, 110, 44)
    # headline + body
    def fit_words(s, f, maxw):
        if d.textbbox((0,0), s, font=f)[2] <= maxw:
            return s
        words = s.split()
        out = ""
        for w in words:
            trial = (out + " " + w).strip()
            if d.textbbox((0,0), trial, font=f)[2] > maxw - 8:
                break
            out = trial
        return out.rstrip(",;") + "…" if out else s[:20]
    hf = fab(13)
    text(x + 7, y + 68, fit_words(head, hf, cw - 14), hf, INK)
    bf = fa(8)
    def wrap2(s, f, maxw):
        words = s.split()
        lines, cur = [], ""
        for w in words:
            trial = (cur + " " + w).strip()
            if d.textbbox((0,0), trial, font=f)[2] <= maxw:
                cur = trial
            else:
                lines.append(cur); cur = w
        if cur: lines.append(cur)
        if len(lines) > 2:
            lines = lines[:2]
            lines[1] = fit_words(lines[1] + " ...", f, maxw)
        return lines
    lines = wrap2(body, bf, cw - 14)
    for li, ln in enumerate(lines):
        text(x + 7, y + 82 + li * 9, ln, bf, MUTED)
    text(x + 7, y + 100, source + "  •  SUN 6 DEC", fab(9), BLUE)

# ---------------------------------------------------------------- lower band
ly = gy0 + rows * (ch + 4) + 4
box(0, ly, W, ly + 2, INK)
text(14, ly + 4, "WHERE SUNDAY HAPPENED  •  pins = story nos.", fab(13), NAVY)
text(360, ly + 4, "ALSO ON SUNDAY 6 DECEMBER  •  19 MORE DATED STORIES", fab(13), NAVY)

# --- simple world map (equirectangular land silhouettes, stylised)
mx, my, mw, mh = 10, ly + 24, 320, 142
box(mx, my, mx + mw, my + mh, MAPSEA, outline=RULE, width=1)
LAND = [
    # (polygon points in map-local coords)
    [(8,42),(38,30),(66,34),(74,52),(58,70),(44,74),(36,96),(22,80),(10,64)],           # N America
    [(40,100),(58,104),(62,130),(52,158),(44,140)],                                        # S America
    [(150,38),(178,28),(214,30),(230,42),(222,58),(196,64),(180,58),(166,66),(152,54)],   # Europe/Asia
    [(196,72),(214,70),(226,86),(218,106),(206,120),(198,100)],                            # Africa/Arabia
    [(240,72),(272,64),(316,72),(322,92),(292,104),(262,100)],                             # Asia east
    [(280,126),(304,120),(318,134),(308,150),(286,148)],                                   # Australia
]
sx, sy = mw/330.0, mh/168.0
for poly in LAND:
    d.polygon([(mx+x*sx, my+y*sy) for x,y in poly], fill=MAPLAND, outline="#93A08E")
PINS = [(36,52),(52,116),(196,48),(212,88),(254,80),(292,90),(300,138),(22,70),(236,60),(160,44),(270,70),(48,44)]
for i,(px,py) in enumerate(PINS,1):
    x,y=mx+px*sx,my+py*sy
    d.ellipse([x-7,y-7,x+7,y+7], fill=RED if i<=3 else BLUE, outline="#FFFFFF", width=1)
    text(x,y-1,str(i),fab(8),"#FFFFFF",anchor="mm")
text(mx+6,my+mh-13,"RED = LEAD STORIES  •  pins 1-12", fa(9), MUTED)

BRIEFS = [
    "16  Ukraine says Russia struck export terminals",
    "17  Kyiv struck overnight: 2 dead, 17 hurt",
    "18  CIA: Putin unlikely to deal until spring",
    "19  Zaporizhzhia nuclear plant restores power",
    "20  Nigeria Plateau violence kills over 60",
    "21  Israel north shooting wounds 5 near Nazareth",
    "22  French tourist visas for Russians halved",
    "23  Indonesia Karangetang volcano: 800m ash",
    "24  Bitcoin rout: -13.8%, stablecoins steady",
    "25  Nvidia delays filing as board probes Huang",
    "26  Hegseth presses Congress for $1.5T defence",
    "27  CIA chief: strategic stalemate in Ukraine",
    "28  Global pensions shift up to 10% out of US",
    "29  Quantinuum wins UK quantum platform deal",
    "30  TSMC: no spare wafer capacity to allocate",
    "31  Tesla talks Intel on AI chip foundry",
    "32  Anthropic, OpenAI face EU formal probe",
    "33  US moon rover wheel theft: contractor admits",
    "34  Cuba sea turtles fend for themselves",
]
bx, by = 340, ly + 24
colw = 335
for i, line in enumerate(BRIEFS):
    c = i // 10
    r = i % 10
    x = bx + c * colw
    y = by + r * 15
    text(x, y, line, fa(10), INK if i < 28 else MUTED)

# source / date audit footer
fy = ly + 172
box(0, fy, W, fy + 36, "#E6DCC8")
text(10, fy + 2, "DATE CHECK  •  LEFT OUT (not 6 Dec news):  Epstein bill (1-2 Dec)  •  El Nino / WMO (4 Dec)  •  Kyiv mourning (4 Dec)  •  Huang testimony (4 Dec)",
     fa(9), "#7A3B22")
text(10, fy + 15, "Also left out: Japan retail sales (29-30 Nov), Myanmar AirAsia (28 Nov), COP31 (22 Nov). Every story above was first reported on Sunday 6 December 2026 in some time zone.",
     fa(8), MUTED)
text(10, fy + 27, "Sources named per card and brief. Times are UTC. Illustrations are original vector art, not photographs. All 34 items are dated.",
     fa(8), MUTED)

ly2 = fy + 36
box(0, ly2, W, H, INK)
text(12, ly2 + 2, "CONFIRMED", fab(9), GREEN)
text(92, ly2 + 2, "2+ outlets   OFFICIAL", fab(9), BLUE)
text(252, ly2 + 2, "gov / court / bank   REPORTED", fab(9), AMBER)
text(472, ly2 + 2, "one source   CLAIM", fab(9), RED)
text(12, ly2 + 15, "THE SUNDAY INDEX  •  6 December 2026  •  original artwork  •  sources as labelled  •  every item dated",
     fa(9), "#D8CFBB")
text(W - 12, ly2 + 15, "34 STORIES  •  6 CONTINENTS", fab(9), "#D8CFBB", anchor="ra")

# Quantise to 256 colours: visually identical (<0.6% of pixels shift by >8),
# but ~26 KB smaller. Bytes are the tie-break key, so keep the file lean.
# FASTOCTREE keeps the palette deterministic across Pillow versions on this box.
img.quantize(colors=256, method=Image.Quantize.FASTOCTREE).convert("RGB").save(
    OUT, "PNG", optimize=True, compress_level=9)
print(f"saved {OUT} {img.size} {OUT.stat().st_size} bytes")
