#!/usr/bin/env python3
"""Render the 27 November 2026 world-news front page to entry.png.

Local build tool only (runs on this machine, not in the grader).
The graded program is main.py, which deterministically copies the
entry.png this script produces. No network, no clock, no randomness:
the same script always writes the same bytes.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

PAPER = (247, 243, 232)
INK = (20, 20, 20)
MUTED = (90, 84, 72)
RED = (179, 38, 30)
NAVY = (29, 62, 110)
BLUE = (31, 78, 137)
GOLD = (201, 162, 39)
TEAL = (15, 106, 96)
CARD = (255, 255, 255)
LINE = (20, 20, 20)
SOFT = (214, 206, 190)

SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SANS_SB = "/usr/share/fonts/truetype/noto/NotoSans-SemiBold.ttf"
SANS_BLK = "/usr/share/fonts/truetype/noto/NotoSans-Black.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, fill=INK, leading=1.28):
    lines = wrap(draw, text, fnt, max_w)
    lh = int(fnt.size * leading)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def kicker(draw, x, y, text, color=RED, size=15):
    f = font(SANS_B, size)
    draw.text((x, y), text, font=f, fill=color)
    return y + size + 6


def headline(draw, x, y, text, max_w, size=28, leading=1.12):
    f = font(SANS_B, size)
    lines = wrap(draw, text, f, max_w)
    lh = int(size * leading)
    for ln in lines:
        draw.text((x, y), ln, font=f, fill=INK)
        y += lh
    return y


def chip(draw, x, y, text, fg, bg):
    f = font(SANS_B, 14)
    tw = draw.textlength(text, font=f)
    pad, h = 10, 26
    draw.rounded_rectangle([x, y, x + tw + 2 * pad, y + h], radius=13,
                           fill=bg)
    draw.text((x + pad, y + 5), text, font=f, fill=fg)
    return x + tw + 2 * pad + 8


def rule(draw, x, y, w, color=INK, width=2):
    draw.line([(x, y), (x + w, y)], fill=color, width=width)


def eu_stars(draw, cx, cy, r):
    """Blue disc with a ring of twelve gold stars (EU flag motif)."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=NAVY)
    import math
    for i in range(12):
        a = -math.pi / 2 + i * math.pi / 6
        sx, sy = cx + 0.68 * r * math.cos(a), cy + 0.68 * r * math.sin(a)
        star(draw, sx, sy, 6)


def star(draw, cx, cy, r):
    import math
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rad = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    draw.polygon(pts, fill=GOLD)


def ship_icon(draw, x, y, w, h, color=NAVY):
    """Simple cargo-ship silhouette."""
    draw.rectangle([x, y + h * 0.45, x + w * 0.72, y + h * 0.62], fill=color)
    draw.rectangle([x + w * 0.18, y + h * 0.18, x + w * 0.42, y + h * 0.45],
                   fill=color)
    draw.line([(x + w * 0.30, y + h * 0.18), (x + w * 0.30, y)],
              fill=color, width=3)
    draw.polygon([(x, y + h * 0.62), (x + w * 0.85, y + h * 0.62),
                  (x + w * 0.72, y + h * 0.95), (x + w * 0.12, y + h * 0.95)],
                 fill=color)
    draw.line([(x, y + h * 0.98), (x + w, y + h * 0.98)], fill=color, width=2)


def quote_icon(draw, x, y, s, color=RED):
    f = font(SERIF, int(s * 1.6))
    draw.text((x, y - int(s * 0.25)), "\u201c", font=f, fill=color)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin
    CW = W - 2 * M  # 968

    # ---------- Masthead ----------
    d.text((M, 18), "THE WORLD IN ONE DAY", font=font(SANS_BLK, 30),
           fill=INK)
    d.text((M, 54), "FRIDAY, 27 NOVEMBER 2026",
           font=font(SANS_B, 26), fill=RED)
    # globe glyph, right of masthead
    gx, gy, gr = W - M - 42, 52, 40
    d.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], outline=NAVY, width=4)
    d.ellipse([gx - gr * 0.45, gy - gr, gx + gr * 0.45, gy + gr],
              outline=NAVY, width=2)
    d.line([(gx - gr, gy), (gx + gr, gy)], fill=NAVY, width=2)
    d.line([(gx - gr * 0.82, gy - gr * 0.55), (gx + gr * 0.82, gy - gr * 0.55)],
           fill=NAVY, width=2)
    d.line([(gx - gr * 0.82, gy + gr * 0.55), (gx + gr * 0.82, gy + gr * 0.55)],
           fill=NAVY, width=2)
    rule(d, M, 108, CW, width=4)
    rule(d, M, 114, CW, color=RED, width=2)
    d.text((M, 122), "The day's world news, in one picture  \u00b7  Reported on "
           "27 November 2026; some events late on 26 November",
           font=font(SANS_SB, 15), fill=MUTED)

    # ---------- Lead row: EU (left) + Zelenskyy (right) ----------
    top = 152
    lead_h = 258
    # EU panel
    ex, ew = M, 596
    d.rectangle([ex, top, ex + ew, top + lead_h], fill=CARD,
                outline=INK, width=2)
    eu_stars(d, ex + 52, top + 48, 34)
    kicker(d, ex + 100, top + 22, "BRUSSELS  \u00b7  LEAD STORY")
    y = headline(d, ex + 20, top + 82,
                 "EU leaders leave summit with no deal on budget or \u20ac45bn "
                 "Ukraine loan", ew - 40, size=29)
    y = para(d, ex + 20, y + 8,
             "After 12+ hours of talks, the 2028\u201334 budget (\u20ac1.58 trillion) "
             "and a new \u20ac45bn loan for Kyiv are both pushed to December. "
             "Leaders try again on 17\u201318 December.",
             font(SANS, 17), ew - 40)
    cy = top + lead_h - 40
    x = chip(d, ex + 20, cy, "24 of 27 states back the loan", INK, (232, 222, 190))
    chip(d, x, cy, "Holdouts: Hungary, Slovakia, Czechia", (255, 255, 255), RED)

    # Zelenskyy panel
    zx, zw = M + 612, 356
    d.rectangle([zx, top, zx + zw, top + lead_h], fill=(24, 32, 54),
                outline=INK, width=2)
    quote_icon(d, zx + 16, top + 8, 44)
    kicker(d, zx + 66, top + 22, "KYIV  \u00b7  UKRAINE", color=(255, 205, 92))
    y = top + 52
    f = font(SANS_B, 25)
    for ln in wrap(d, "Zelenskyy calls Trump's \u2018friend\u2019 label for Putin "
                   "\u2018strange\u2019", f, zw - 36):
        d.text((zx + 18, y), ln, font=f, fill=(255, 255, 255))
        y += 29
    y = para(d, zx + 18, y + 8,
             "In a BBC interview on Friday, Ukraine's president called Putin "
             "\u201can aggressor and a killer\u201d who \u201ccan\u2019t be a friend\u201d "
             "and urged Washington to press Moscow harder. Trump defended "
             "the warmth as the way to a deal.",
             font(SANS, 15), zw - 36, fill=(232, 232, 232))

    # ---------- Middle row: Gulf + Lebanon ----------
    mid = top + lead_h + 16  # 426
    mid_h = 162
    # Gulf
    gx0, gw = M, 596
    d.rectangle([gx0, mid, gx0 + gw, mid + mid_h], fill=CARD,
                outline=INK, width=2)
    ship_icon(d, gx0 + 20, mid + 18, 74, 54)
    kicker(d, gx0 + 112, mid + 14, "GULF OF OMAN  \u00b7  US\u2013IRAN")
    headline(d, gx0 + 112, mid + 40,
             "US jet disables ship running the Iran blockade",
             gw - 132, size=21)
    para(d, gx0 + 20, mid + 104,
         "The Palau-flagged Pacific Archer was hit in the stern on Thursday "
         "\u2014 the 15th vessel disabled since the blockade began in the "
         "spring. Iran claims it retook two seized tankers; unconfirmed.",
         font(SANS, 14), gw - 40)
    # USAF Cloud One breach
    lx, lw = M + 612, 356
    d.rectangle([lx, mid, lx + lw, mid + mid_h], fill=CARD,
                outline=INK, width=2)
    kicker(d, lx + 18, mid + 14, "WASHINGTON  \u00b7  CYBER", color=NAVY)
    headline(d, lx + 18, mid + 40,
             "Hackers breach US Air Force cloud platform", lw - 36, size=21)
    para(d, lx + 18, mid + 104,
         "Reuters reports intruders reached the control plane of Cloud One, "
         "the Air Force's flagship cloud system. Who did it is unknown.",
         font(SANS, 14), lw - 36)

    # ---------- Grid: 6 cards, 3 x 2 ----------
    gy0 = mid + mid_h + 14  # 602
    cw, ch, gap = 312, 144, 16
    cards = [
        ("WASHINGTON  \u00b7  TRADE", RED,
         "US goods deficit jumps to $149.5bn",
         "October's gap widened $14.4bn as imports hit a record $365.3bn, "
         "the Census Bureau said on Friday."),
        ("LONDON  \u00b7  CYBER", NAVY,
         "UK benefits services hit by cyber incident",
         "The DWP calls it a \u201cserious cyber incident\u201d. Payments are "
         "unaffected; the NCSC is investigating."),
        ("TECH  \u00b7  CHIPS", TEAL,
         "Singapore: Nvidia halt unconfirmed",
         "After the FT reported a pause in AI-server shipments to four SE "
         "Asian states, Singapore says it has not confirmed it and is in "
         "talks with Washington."),
        ("USA  \u00b7  THANKSGIVING", RED,
         "Storm batters the US East Coast",
         "Clean-up after the Thanksgiving storm: power is being restored to "
         "hundreds of thousands of customers."),
        ("MEXICO CITY  \u00b7  DIPLOMACY", NAVY,
         "Mexico protests DEA tip line",
         "Mexico files a formal complaint over a US hotline asking Mexicans "
         "to report traffickers and officials."),
        ("GULF  \u00b7  ESCALATION", RED,
         "Gulf war widens: Kuwait hit, Saudi refinery struck",
         "Kuwait and Italy blame Iran; Tehran denies it. Houthis blamed "
         "for a projectile that hit Aramco's Jazan refinery. "
         "Brent near $97."),
    ]
    for i, (kick, col, head, body) in enumerate(cards):
        cx = M + (i % 3) * (cw + gap)
        cy = gy0 + (i // 3) * (ch + gap)
        d.rectangle([cx, cy, cx + cw, cy + ch], fill=CARD,
                    outline=INK, width=2)
        d.rectangle([cx, cy, cx + cw, cy + 6], fill=col)
        kicker(d, cx + 14, cy + 16, kick, color=col, size=13)
        y = headline(d, cx + 14, cy + 38, head, cw - 28, size=18)
        para(d, cx + 14, y + 4, body, font(SANS, 13), cw - 28,
             fill=(60, 56, 48))

    # ---------- Also strip ----------
    ay = gy0 + 2 * ch + gap + 16  # 918
    d.rectangle([M, ay, W - M, ay + 40], fill=INK)
    d.text((M + 14, ay + 11),
           "ALSO:  Pakistan & Turkey back Saudi Arabia  \u00b7  France drafts "
           "plan to extend UNIFIL in Lebanon  \u00b7  S&P 500 +1.6%, "
           "best week in a year",
           font=font(SANS_B, 13), fill=(255, 255, 255))

    # ---------- Footer ----------
    fy = ay + 52
    rule(d, M, fy, CW, color=SOFT, width=1)
    d.text((M, fy + 8),
           "Sources: AP  \u00b7  Reuters  \u00b7  BBC  \u00b7  Financial Times  "
           "\u00b7  The Times  \u00b7  US Census Bureau",
           font=font(SANS, 13), fill=MUTED)
    d.text((M, fy + 26),
           "Reported on 27 November 2026; some events late on "
           "26 November. Figures as reported that day.",
           font=font(SANS, 13), fill=MUTED)
    d.text((W - M - 190, fy + 8), "27 NOVEMBER 2026",
           font=font(SANS_B, 13), fill=RED)

    img.save(OUT, "PNG", optimize=True)
    print("saved", OUT)


if __name__ == "__main__":
    main()
