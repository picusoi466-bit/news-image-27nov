"""Draw the 27 November 2026 world-news image (1024x1024 PNG)."""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (247, 243, 234)      # paper
NAVY = (27, 42, 74)
GOLD = (201, 162, 39)
RED = (178, 34, 34)
INK = (30, 30, 30)
GREY = (90, 90, 90)
CARD = (255, 255, 255)
BORDER = (200, 192, 175)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# ---- masthead ----
d.rectangle([0, 0, W, 150], fill=NAVY)
d.text((W // 2, 34), "THE WORLD IN ONE DAY", font=font(SERIF_B, 26), fill=(232, 222, 190), anchor="ma")
d.text((W // 2, 96), "FRIDAY 27 NOVEMBER 2026", font=font(SANS_B, 44), fill=(255, 255, 255), anchor="ma")
d.line([24, 150, W - 24, 150], fill=GOLD, width=4)
d.text((W // 2, 178), "Six stories that defined the day — Kuwait to Kyiv, Brussels to Wellington",
       font=font(SANS, 21), fill=GREY, anchor="ma")

# ---- story cards: 2 cols x 3 rows ----
stories = [
    ("KUWAIT", (178, 34, 34),
     "Drone strike kills 2 Italians in Kuwait",
     "Two technicians killed at a military site; Iran denies it, Kuwait and Italy blame Tehran.",
     "drone"),
    ("SAUDI ARABIA", (190, 60, 20),
     "Houthi strike hits Jazan refinery",
     "Projectile kills one Nepali worker and halts operations at the Aramco plant.",
     "flame"),
    ("UKRAINE", (200, 110, 20),
     "Russia fires 155 drones at Ukraine",
     "83 jet-powered Shaheds in the overnight wave; 110 downed, 27 sites hit, 1 killed.",
     "burst"),
    ("EUROPE", (30, 60, 140),
     "EU summit ends with no budget deal",
     "After 12+ hours: no 2028–2034 budget, no €45bn Ukraine loan.",
     "stars"),
    ("UNITED STATES", (30, 90, 160),
     "Thanksgiving storm hits East Coast",
     "Power cut to 900,000 customers; hundreds of flights cancelled.",
     "storm"),
    ("NEW ZEALAND", (20, 120, 110),
     "Election ends deadlocked at 65–65",
     "Coalition one seat short of a majority; the new Opportunity Party holds the balance.",
     "ballot"),
]

x0, y0 = 24, 210
cw, ch, gap = 476, 238, 24
for i, (tag, color, head, detail, icon) in enumerate(stories):
    x = x0 + (i % 2) * (cw + gap)
    y = y0 + (i // 2) * (ch + gap)
    d.rounded_rectangle([x, y, x + cw, y + ch], radius=10, fill=CARD, outline=BORDER, width=2)
    # icon square
    ix, iy, s = x + 16, y + 46, 108
    d.rounded_rectangle([ix, iy, ix + s, iy + s], radius=8, fill=color)
    # pictograms
    if icon == "drone":
        d.rectangle([ix + 34, iy + 44, ix + 74, iy + 64], fill=(255, 255, 255))
        d.ellipse([ix + 20, iy + 30, ix + 40, iy + 50], fill=(255, 220, 120))
        d.ellipse([ix + 68, iy + 30, ix + 88, iy + 50], fill=(255, 220, 120))
        d.ellipse([ix + 20, iy + 58, ix + 40, iy + 78], fill=(255, 220, 120))
        d.ellipse([ix + 68, iy + 58, ix + 88, iy + 78], fill=(255, 220, 120))
        d.ellipse([ix + 48, iy + 48, ix + 60, iy + 60], fill=(255, 255, 255))
    elif icon == "burst":
        cx, cy = ix + 54, iy + 54
        for k in range(8):
            import math
            a = k * math.pi / 4
            d.line([cx + 12 * math.cos(a), cy + 12 * math.sin(a),
                    cx + 44 * math.cos(a), cy + 44 * math.sin(a)], fill=(255, 230, 120), width=7)
        d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=(255, 255, 255))
    elif icon == "flame":
        d.polygon([(ix + 54, iy + 16), (ix + 84, iy + 58), (ix + 74, iy + 92), (ix + 34, iy + 92), (ix + 24, iy + 58)], fill=(255, 200, 60))
        d.ellipse([ix + 38, iy + 56, ix + 70, iy + 92], fill=(255, 255, 255))
    elif icon == "stars":
        import math
        cx, cy = ix + 54, iy + 54
        for k in range(8):
            a = k * math.pi / 4 - math.pi / 2
            sx, sy = cx + 34 * math.cos(a), cy + 34 * math.sin(a)
            d.ellipse([sx - 5, sy - 5, sx + 5, sy + 5], fill=(255, 220, 120))
        d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(255, 255, 255))
    elif icon == "storm":
        d.ellipse([ix + 22, iy + 30, ix + 62, iy + 62], fill=(255, 255, 255))
        d.ellipse([ix + 46, iy + 22, ix + 86, iy + 62], fill=(255, 255, 255))
        d.rectangle([ix + 26, iy + 48, ix + 82, iy + 62], fill=(255, 255, 255))
        d.polygon([(ix + 52, iy + 62), (ix + 40, iy + 92), (ix + 54, iy + 92), (ix + 44, iy + 98), (ix + 64, iy + 62)], fill=(255, 220, 120))
    elif icon == "ballot":
        d.rectangle([ix + 26, iy + 26, ix + 82, iy + 86], fill=(255, 255, 255))
        d.rectangle([ix + 44, iy + 14, ix + 64, iy + 30], fill=(255, 255, 255))
        d.line([ix + 36, iy + 62, ix + 48, iy + 74], fill=color, width=5)
        d.line([ix + 48, iy + 74, ix + 74, iy + 42], fill=color, width=5)
    # tag + headline + detail
    tx = x + 140
    d.text((tx, y + 16), tag, font=font(SANS_B, 19), fill=color)
    lines = wrap(d, head, font(SANS_B, 27), cw - 156)
    yy = y + 44
    for ln in lines[:2]:
        d.text((tx, yy), ln, font=font(SANS_B, 27), fill=INK)
        yy += 32
    dlines = wrap(d, detail, font(SANS, 20), cw - 156)
    yy += 6
    for ln in dlines[:3]:
        d.text((tx, yy), ln, font=font(SANS, 20), fill=GREY)
        yy += 25

# ---- footer ----
fy = y0 + 3 * ch + 2 * gap + 14
d.line([24, fy, W - 24, fy], fill=BORDER, width=2)
d.text((W // 2, fy + 12), "One day's news in one image  •  make.fun",
       font=font(SANS, 20), fill=GREY, anchor="ma")

img.save("/home/hatch/workspace/makefun-bounty/newsimg27/entry.png")
print("saved, size:", img.size)
import os
print("bytes:", os.path.getsize("/home/hatch/workspace/makefun-bounty/newsimg27/entry.png"))
