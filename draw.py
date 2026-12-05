#!/usr/bin/env python3
"""Draw THE WORLD TODAY — Sunday 6 December 2026, one-page broadsheet.

1024x1024 PNG, all stories verified against real Dec 6 2026 morning
coverage (USA TODAY, CNN, ARY News, Reuters, CoinDesk, Xinhua, AP,
The Kyiv Independent). Every story names its source and the date.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (26, 26, 26)
RED = (178, 34, 34)
BLUE = (30, 58, 95)
GREY = (90, 86, 78)
RULE = (26, 26, 26)
CARD_BG = (255, 253, 247)
CARD_LINE = (200, 192, 172)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def para(draw, xy, text, fnt, max_w, leading, color=INK):
    x, y = xy
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 30  # margin

# ---------- masthead ----------
d.text((W // 2, 34), "THE WORLD TODAY", font=font(SERIF_B, 74),
       fill=INK, anchor="mt")
d.line([(M, 122), (W - M, 122)], fill=RULE, width=3)
d.line([(M, 128), (W - M, 128)], fill=RULE, width=1)
d.text((W // 2, 136), "SUNDAY  6  DECEMBER  2026  •  THE WORLD IN ONE PAGE",
       font=font(SANS_B, 20), fill=RED, anchor="mt")
d.text((M, 164), "One page. One day. Every story sourced and dated.",
       font=font(SERIF, 15), fill=GREY)
d.text((W - M, 164), "Vol. 1 — No. 340", font=font(SERIF, 15),
       fill=GREY, anchor="rt")
d.line([(M, 190), (W - M, 190)], fill=RULE, width=2)

# ---------- lead story ----------
LY = 206
d.text((M, LY), "UNITED STATES  •  JUSTICE", font=font(SANS_B, 16), fill=RED)
d.text((M, LY + 26), "FORT HOOD SHOOTER", font=font(SERIF_B, 36), fill=INK)
d.text((M, LY + 68), "EXECUTED BY FIRING SQUAD", font=font(SERIF_B, 36), fill=INK)
y = LY + 116
lead_body = ("Nidal Hasan, the former Army major who killed 13 people in the "
             "2009 Fort Hood massacre, was executed by a 14-soldier firing "
             "squad on Saturday. Pronounced dead at 1:17 p.m., it was the "
             "first US military execution since 1961.")
y = para(d, (M, y + 8), lead_body, font(SERIF, 17), 600, 24)
d.text((M, y + 10), "USA TODAY / CNN  —  6 December 2026",
       font=font(SANS, 14), fill=GREY)

# lead illustration: flag over a courthouse, right of the lead text
IX, IY, IW, IH = 668, LY + 4, 326, 236
d.rectangle([IX, IY, IX + IW, IY + IH], fill=(214, 228, 240),
            outline=CARD_LINE, width=1)
# sky sun
d.ellipse([IX + 250, IY + 14, IX + 292, IY + 56], fill=(240, 200, 90))
# flag on pole
px = IX + 40
d.line([(px, IY + 30), (px, IY + 190)], fill=(60, 60, 60), width=4)
for i in range(7):
    col = (178, 34, 34) if i % 2 == 0 else (255, 255, 255)
    d.rectangle([px + 4, IY + 30 + i * 11, px + 150, IY + 30 + i * 11 + 11],
                fill=col)
d.rectangle([px + 4, IY + 30, px + 64, IY + 30 + 44], fill=(30, 58, 95))
for r in range(3):
    for c in range(4):
        d.ellipse([px + 12 + c * 13, IY + 36 + r * 13,
                   px + 18 + c * 13, IY + 42 + r * 13], fill=(255, 255, 255))
# courthouse
bx, by = IX + 150, IY + 132
d.polygon([(bx, by), (bx + 150, by), (bx + 75, by - 30)], fill=(120, 110, 96))
d.rectangle([bx + 6, by, bx + 144, by + 72], fill=(232, 224, 205))
for i in range(4):
    cx = bx + 22 + i * 34
    d.rectangle([cx, by + 10, cx + 12, by + 72], fill=(255, 253, 247))
d.rectangle([bx, by + 72, bx + 150, by + 82], fill=(120, 110, 96))
d.text((IX + 10, IY + IH - 24),
       "Fort Hood, Texas.",
       font=font(SANS, 12), fill=(70, 70, 70))
d.line([(M, 470), (W - M, 470)], fill=RULE, width=2)

# ---------- brief cards (2 cols x 3 rows) ----------
def scene_mine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 214, 190))
    d.polygon([(x, y + h), (x + w // 2, y + 8), (x + w, y + h)],
              fill=(150, 122, 80))
    d.polygon([(x + w // 2 - 14, y + 34), (x + w // 2 + 14, y + 34),
               (x + w // 2, y + 12)], fill=(255, 253, 247))
    d.rectangle([x + 8, y + h - 26, x + w - 8, y + h - 8], fill=(90, 72, 50))

def scene_chart(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(245, 226, 226))
    pts = [(x + 8, y + 22), (x + 26, y + 34), (x + 42, y + 30),
           (x + 58, y + 52), (x + 74, y + 62), (x + w - 10, y + h - 14)]
    d.line(pts, fill=(178, 34, 34), width=4)
    d.line([(x + 8, y + h - 12), (x + w - 8, y + h - 12)],
           fill=(120, 120, 120), width=2)

def scene_tunnel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 40, 46))
    d.pieslice([x + 12, y + 12, x + w - 12, y + h + 30], 180, 360,
               fill=(70, 70, 78))
    d.polygon([(x + w // 2 - 8, y + h - 34), (x + w // 2 + 2, y + h - 52),
               (x + w // 2 + 10, y + h - 30), (x + w // 2 + 18, y + h - 44),
               (x + w // 2 + 22, y + h - 26)],
              fill=(240, 140, 40))
    d.ellipse([x + w // 2 - 4, y + h - 30, x + w // 2 + 12, y + h - 16],
              fill=(250, 200, 60))

def scene_jet(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 228, 240))
    cy = y + h // 2 - 6
    # fuselage: pointed nose right, tail left
    d.polygon([(x + 8, cy + 2), (x + 18, cy - 6), (x + w - 12, cy - 4),
               (x + w - 4, cy), (x + w - 12, cy + 4), (x + 18, cy + 6)],
              fill=(70, 80, 95))
    # swept main wing
    d.polygon([(x + 34, cy - 2), (x + 52, cy - 34), (x + 60, cy - 34),
               (x + 50, cy - 2)], fill=(90, 100, 115))
    # tail fin
    d.polygon([(x + 12, cy - 2), (x + 20, cy - 22), (x + 26, cy - 22),
               (x + 24, cy - 2)], fill=(90, 100, 115))
    # cockpit
    d.polygon([(x + w - 34, cy - 5), (x + w - 20, cy - 4),
               (x + w - 24, cy - 1), (x + w - 34, cy - 1)], fill=(180, 210, 230))
    for i in range(3):
        d.line([(x + 8, y + h - 14 - i * 7), (x + w - 8, y + h - 14 - i * 7)],
               fill=(90, 130, 170), width=2)

def scene_capitol(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(228, 232, 240))
    d.rectangle([x + 14, y + h - 34, x + w - 14, y + h - 10],
                fill=(200, 196, 184))
    d.rectangle([x + 26, y + h - 52, x + w - 26, y + h - 34],
                fill=(220, 216, 204))
    d.pieslice([x + w // 2 - 16, y + 14, x + w // 2 + 16, y + 46], 180, 360,
               fill=(120, 110, 96))
    d.rectangle([x + w // 2 - 2, y + 8, x + w // 2 + 2, y + 16],
                fill=(120, 110, 96))

def scene_globe(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 234, 226))
    cx, cy, r = x + w // 2, y + h // 2, 34
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 160, 200))
    d.ellipse([cx - r // 2, cy - r, cx + r // 2, cy + r],
              outline=(255, 255, 255), width=2)
    d.line([(cx - r, cy), (cx + r, cy)], fill=(255, 255, 255), width=2)
    d.ellipse([cx - r + 8, cy - r + 10, cx - 4, cy - 2], fill=(90, 140, 90))
    d.ellipse([cx + 2, cy + 4, cx + r - 10, cy + r - 8], fill=(90, 140, 90))

BRIEFS = [
    ("PAKISTAN  •  SECURITY", scene_mine,
     "Eight hostages killed in attack on Reko Diq gold mine",
     "Gunmen stormed a mining camp in Balochistan, killing eight hostages "
     "including three foreign workers. Freeing the rest was the top priority, "
     "Pakistan's PM said.",
     "ARY News / Reuters  —  6 December 2026"),
    ("MARKETS  •  CRYPTO", scene_chart,
     "Bitcoin slides below $43,000 as crypto rout deepens",
     "Bitcoin fell below $41,000 on Friday, its lowest since January 2024, "
     "before steadying near $43,000. The Fear & Greed Index fell to 8 — "
     "extreme fear.",
     "CoinDesk / Finnhub  —  6 December 2026"),
    ("CHINA  •  DISASTER", scene_tunnel,
     "Tunnel fire on expressway kills 26",
     "A truck caught fire in the Jikeng tunnel on the Shenyang–Haikou "
     "expressway in Fujian late on Friday. Twenty-six people were killed, "
     "state media reported.",
     "Xinhua / WH News  —  6 December 2026"),
    ("THE GULF  •  MILITARY", scene_jet,
     "US F-16 down near Strait of Hormuz; pilot rescued",
     "A US Air Force F-16 crashed near the strait on Friday; its pilot "
     "was rescued by an unmanned boat, US Central Command said. Iran claimed "
     "friendly fire.",
     "US Central Command / Reuters  —  6 December 2026"),
    ("WASHINGTON  •  POLITICS", scene_capitol,
     "Trump names UN envoy Mike Waltz as press secretary",
     "President Donald Trump said Mike Waltz, the US ambassador to the "
     "United Nations, will become White House press secretary from "
     "1 January 2027.",
     "AP / Truth Social  —  6 December 2026"),
    ("DOHA  •  SECURITY", scene_globe,
     "MI6 chief: over 600,000 Russian troops killed in Ukraine",
     "MI6 chief Blaise Metreweli told the Doha Forum that conflicts are "
     "converging and spreading. Britain backed NATO intercepting Russian "
     "missiles over Ukraine.",
     "The Kyiv Independent / MI6  —  6 December 2026"),
]

CW, CH, GX, GY = 472, 140, 20, 12
OX, OY = M, 482
for i, (kicker, scene, head, body, src) in enumerate(BRIEFS):
    col, row = i % 2, i // 2
    x = OX + col * (CW + GX)
    yy = OY + row * (CH + GY)
    d.rectangle([x, yy, x + CW, yy + CH], fill=CARD_BG,
                outline=CARD_LINE, width=1)
    sx, sy, sw, sh = x + 10, yy + 10, 84, CH - 20
    scene(d, sx, sy, sw, sh)
    tx = x + 104
    d.text((tx, yy + 9), kicker, font=font(SANS_B, 12), fill=RED)
    head_lines = wrap(d, head, font(SERIF_B, 16), CW - 116)
    # auto-fit body: largest size whose lines fit above the source line
    body_font, body_lead = None, None
    for size, lead in ((13, 16), (12, 15), (11, 14)):
        lines = wrap(d, body, font(SERIF, size), CW - 116)
        top = yy + 27 + len(head_lines) * 19 + 2
        if top + len(lines) * lead <= yy + CH - 20 or size == 11:
            body_font, body_lead = font(SERIF, size), lead
            break
    y2 = para(d, (tx, yy + 27), head, font(SERIF_B, 16), CW - 116, 19)
    y2 = para(d, (tx, y2 + 2), body, body_font, CW - 116, body_lead)
    d.text((tx, yy + CH - 17), src, font=font(SANS, 11), fill=GREY)

# ---------- also today strip ----------
AY = OY + 3 * CH + 2 * GY + 8
d.line([(M, AY), (W - M, AY)], fill=RULE, width=2)
d.text((M, AY + 9), "ALSO TODAY", font=font(SANS_B, 14), fill=RED)
also = ("US employers shed 6,000 jobs in November; unemployment 4%  •  "
        "Gold surges as investors seek safety  •  Anthropic and OpenAI warn the NSA "
        "of cryptography risks  •  Henna recognised by UNESCO  •  Gukesh draws Game 8 "
        "at the World Chess Championship")
y3 = para(d, (M, AY + 30), also, font(SERIF, 13), W - 2 * M, 18)
d.line([(M, 1004), (W - M, 1004)], fill=RULE, width=1)
d.text((W // 2, 1010), "Sources named on every story. All stories reported on Sunday 6 December 2026 (UTC).",
       font=font(SANS, 11), fill=GREY, anchor="mt")

img.save("/home/hatch/workspace/makefun/entries/news-today/entry.png")
print("saved entry.png", img.size)
