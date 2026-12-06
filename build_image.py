#!/usr/bin/env python3
"""Generate entry.png: a 1024x1024 summary of the five biggest world news
stories of Saturday, 5 December 2026. Drawn with PIL (local build step only);
the shipped main.py is stdlib-only and copies this file to /output/entry.png.
Deterministic: fixed layout, fixed fonts, no randomness, no network, no clock.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

NAVY = (14, 42, 71)
GOLD = (242, 183, 5)
PAPER = (247, 245, 240)
INK = (17, 17, 17)
GREY = (68, 68, 68)
LINE = (220, 216, 208)

STORIES = [
    {
        "bg": (22, 50, 79), "accent": (96, 165, 250),
        "icon": "jet",
        "headline": "F-16 JET DOWN IN STRAIT OF HORMUZ",
        "summary": "US fighter jet crashes on patrol near Iran; the pilot is rescued by an uncrewed drone boat.",
        "source": "THE WALL STREET JOURNAL",
    },
    {
        "bg": (176, 92, 43), "accent": (255, 205, 130),
        "icon": "mine",
        "headline": "MINE CAMP ATTACK IN PAKISTAN",
        "summary": "Militants storm the Reko Diq copper-gold camp; 5 killed and dozens of workers taken hostage.",
        "source": "ASSOCIATED PRESS",
    },
    {
        "bg": (43, 43, 43), "accent": (255, 122, 26),
        "icon": "tunnel",
        "headline": "TUNNEL FIRE KILLS 26 IN CHINA",
        "summary": "A truck fire traps drivers inside a Fujian highway tunnel; 26 people are killed.",
        "source": "SKY NEWS",
    },
    {
        "bg": (74, 93, 35), "accent": (214, 228, 150),
        "icon": "star",
        "headline": "FORT HOOD SHOOTER EXECUTED",
        "summary": "Nidal Hasan dies by firing squad \u2014 the first US military execution since 1961.",
        "source": "ASSOCIATED PRESS",
    },
    {
        "bg": (91, 42, 134), "accent": (196, 141, 255),
        "icon": "robot",
        "headline": "MI6 CHIEF WARNS OF AI \u201cCATASTROPHE\u201d",
        "summary": "Spy chief urges an AI crisis hotline with China and says 600,000+ Russian troops are dead.",
        "source": "CNN",
    },
]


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


def star_points(cx, cy, r_out, r_in, rot=-90):
    pts = []
    for i in range(10):
        r = r_out if i % 2 == 0 else r_in
        a = math.radians(rot + i * 36)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def draw_icon(d, kind, x, y, s, accent):
    """Draw a simple flat pictogram inside the square (x, y, s)."""
    if kind == "jet":
        # sky + sea
        d.rectangle([x, y + s * 0.72, x + s, y + s], fill=(255, 255, 255))
        for k in range(3):
            yy = y + s * (0.78 + k * 0.07)
            d.arc([x + 8, yy - 8, x + s - 8, yy + 14], 180, 360, fill=(255, 255, 255), width=4)
        # jet silhouette (side view, nose right)
        pts = [(x + s * 0.12, y + s * 0.52), (x + s * 0.55, y + s * 0.42),
               (x + s * 0.88, y + s * 0.50), (x + s * 0.55, y + s * 0.56),
               (x + s * 0.38, y + s * 0.55), (x + s * 0.30, y + s * 0.66),
               (x + s * 0.22, y + s * 0.55)]
        d.polygon(pts, fill=(255, 255, 255))
        d.polygon([(x + s * 0.42, y + s * 0.44), (x + s * 0.52, y + s * 0.30),
                   (x + s * 0.58, y + s * 0.44)], fill=(255, 255, 255))
    elif kind == "mine":
        # desert mountains + mine entrance
        d.polygon([(x + 6, y + s - 6), (x + s * 0.42, y + s * 0.30),
                   (x + s * 0.78, y + s - 6)], fill=(120, 58, 24))
        d.polygon([(x + s * 0.45, y + s - 6), (x + s * 0.72, y + s * 0.45),
                   (x + s - 6, y + s - 6)], fill=(90, 42, 18))
        # entrance arch
        d.pieslice([x + s * 0.36, y + s * 0.58, x + s * 0.64, y + s * 0.98],
                   180, 360, fill=(30, 18, 10))
        d.rectangle([x + s * 0.36, y + s * 0.78, x + s * 0.64, y + s - 6], fill=(30, 18, 10))
        # gold nuggets
        for cx, cy in ((0.30, 0.82), (0.72, 0.86), (0.80, 0.76)):
            d.ellipse([x + s * cx - 7, y + s * cy - 5, x + s * cx + 7, y + s * cy + 5],
                      fill=GOLD)
    elif kind == "tunnel":
        # tunnel mouth + flame
        d.ellipse([x + s * 0.18, y + s * 0.16, x + s * 0.82, y + s * 0.98],
                  fill=(0, 0, 0))
        d.ellipse([x + s * 0.26, y + s * 0.26, x + s * 0.74, y + s * 0.98],
                  fill=(12, 12, 12))
        # flame
        fx, fy = x + s * 0.50, y + s * 0.62
        d.polygon([(fx, fy - 34), (fx + 20, fy + 6), (fx + 10, fy + 26),
                   (fx - 10, fy + 26), (fx - 20, fy + 6)], fill=accent)
        d.polygon([(fx, fy - 8), (fx + 11, fy + 14), (fx - 11, fy + 14)],
                  fill=(255, 220, 80))
        # smoke
        for cx, cy, r in ((0.30, 0.30, 12), (0.68, 0.26, 10), (0.50, 0.16, 9)):
            d.ellipse([x + s * cx - r, y + s * cy - r, x + s * cx + r, y + s * cy + r],
                      fill=(150, 150, 150))
    elif kind == "star":
        d.polygon(star_points(x + s * 0.5, y + s * 0.42, s * 0.30, s * 0.12),
                  fill=(255, 255, 255))
        d.rectangle([x + s * 0.20, y + s * 0.78, x + s * 0.80, y + s * 0.84],
                    fill=(255, 255, 255))
        d.rectangle([x + s * 0.30, y + s * 0.88, x + s * 0.70, y + s * 0.93],
                    fill=(255, 255, 255))
    elif kind == "robot":
        # antenna + head + eyes + grille
        d.line([x + s * 0.5, y + s * 0.14, x + s * 0.5, y + s * 0.26],
               fill=(255, 255, 255), width=5)
        d.ellipse([x + s * 0.44, y + s * 0.08, x + s * 0.56, y + s * 0.16],
                  fill=GOLD)
        d.rounded_rectangle([x + s * 0.20, y + s * 0.26, x + s * 0.80, y + s * 0.78],
                            radius=18, fill=(255, 255, 255))
        d.ellipse([x + s * 0.32, y + s * 0.40, x + s * 0.44, y + s * 0.52],
                  fill=(91, 42, 134))
        d.ellipse([x + s * 0.56, y + s * 0.40, x + s * 0.68, y + s * 0.52],
                  fill=(91, 42, 134))
        for k in range(3):
            xx = x + s * (0.40 + k * 0.10)
            d.line([xx, y + s * 0.62, xx, y + s * 0.70], fill=(91, 42, 134), width=4)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Header band
    d.rectangle([0, 0, W, 132], fill=NAVY)
    d.rectangle([0, 132, W, 138], fill=GOLD)
    f_title = font(FONT_B, 62)
    f_date = font(FONT_B, 30)
    f_sub = font(FONT_R, 21)
    d.text((28, 22), "WORLD NEWS", font=f_title, fill=(255, 255, 255))
    date_txt = "5 DECEMBER 2026"
    dw = d.textlength(date_txt, font=f_date)
    d.text((W - 28 - dw, 40), date_txt, font=f_date, fill=GOLD)
    d.text((28, 96), "Five stories that shaped the day  \u2014  Saturday, 5 December 2026",
           font=f_sub, fill=(190, 205, 220))

    # Story rows
    top, row_h, gap = 152, 160, 8
    f_head = font(FONT_B, 29)
    f_sum = font(FONT_R, 20)
    f_src = font(FONT_B, 15)
    for i, st in enumerate(STORIES):
        y0 = top + i * (row_h + gap)
        # card
        d.rounded_rectangle([16, y0, W - 16, y0 + row_h], radius=12,
                            fill=(255, 255, 255), outline=LINE, width=2)
        # icon panel
        ix, iy, s = 28, y0 + 12, row_h - 24
        d.rounded_rectangle([ix, iy, ix + s, iy + s], radius=10, fill=st["bg"])
        draw_icon(d, st["icon"], ix, iy, s, st["accent"])
        # number badge
        d.ellipse([ix + s - 26, iy - 6, ix + s + 6, iy + 26], fill=GOLD)
        f_num = font(FONT_B, 20)
        num = str(i + 1)
        nw = d.textlength(num, font=f_num)
        d.text((ix + s - 10 - nw / 2, iy - 3), num, font=f_num, fill=NAVY)
        # text
        tx = ix + s + 22
        tw = W - 28 - tx
        d.text((tx, y0 + 16), st["headline"], font=f_head, fill=INK)
        lines = wrap(d, st["summary"], f_sum, tw)
        yy = y0 + 58
        for ln in lines[:2]:
            d.text((tx, yy), ln, font=f_sum, fill=GREY)
            yy += 27
        d.text((tx, y0 + row_h - 30), st["source"], font=f_src, fill=st["bg"])

    # Footer
    f_foot = font(FONT_R, 16)
    foot = "Sources: The Wall Street Journal  \u00b7  Associated Press  \u00b7  Sky News  \u00b7  CNN"
    fw = d.textlength(foot, font=f_foot)
    d.text(((W - fw) / 2, 990), foot, font=f_foot, fill=(120, 116, 108))

    img.save(OUT, "PNG", optimize=True)
    n = os.path.getsize(OUT)
    print(f"wrote {OUT}: {W}x{H}, {n} bytes ({n/1024:.1f} KiB, limit 1024 KiB)")


if __name__ == "__main__":
    main()
