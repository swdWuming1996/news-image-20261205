#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news poster (1024x1024)."""
from PIL import Image, ImageDraw, ImageFont
import math
import os

W = H = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

NAVY = (10, 16, 38)
INK = (8, 10, 20)
PAPER = (250, 246, 235)
RED = (226, 38, 54)
YELLOW = (255, 196, 0)
TEAL = (0, 178, 169)
ORANGE = (255, 122, 26)
SKY = (64, 156, 255)
PINK = (255, 92, 168)
GREEN = (46, 204, 113)
GREY = (210, 214, 226)


def font(size, bold=True):
    return ImageFont.truetype(BOLD if bold else REG, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, text, fnt, fill, max_w, leading=1.12):
    x, y = xy
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += int(fnt.size * leading)
    return y


def card(draw, box, colour, kicker, headline, body):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=18, fill=PAPER)
    draw.rounded_rectangle([x0, y0, x1, y0 + 34], radius=18, fill=colour)
    draw.rectangle([x0, y0 + 18, x1, y0 + 34], fill=colour)
    draw.text((x0 + 16, y0 + 5), kicker, font=font(18), fill=(255, 255, 255))
    y = text_block(draw, (x0 + 16, y0 + 40), headline, font(27), INK, x1 - x0 - 32)
    text_block(draw, (x0 + 16, y + 3), body, font(19, bold=False), (45, 50, 66),
               x1 - x0 - 32, leading=1.16)


def main():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)

    # diagonal energy stripes, top-right
    for i, colour in enumerate([RED, ORANGE, YELLOW, TEAL]):
        off = i * 34
        d.polygon([(830 + off, 0), (892 + off, 0), (790 + off, 140), (728 + off, 140)],
                  fill=colour)
    # dotted world-ish grid, bottom-left of header
    for r in range(3):
        for c in range(14):
            x, y = 36 + c * 26, 118 + r * 22
            d.ellipse([x, y, x + 7, y + 7], fill=(70, 90, 150))

    d.text((36, 18), "THE WORLD IN ONE DAY", font=font(24), fill=YELLOW)
    d.text((34, 46), "SATURDAY 5 DECEMBER 2026", font=font(46), fill=PAPER)

    # ---- lead story ----
    d.rounded_rectangle([28, 148, 996, 338], radius=22, fill=RED)
    d.text((52, 164), "PAKISTAN · BALOCHISTAN · BREAKING", font=font(22), fill=YELLOW)
    text_block(d, (50, 192), "HOSTAGES TAKEN AT COPPER-GOLD MINE",
               font(44), (255, 255, 255), 620, leading=1.05)
    text_block(d, (52, 290),
               "Militants seized several people, including foreigners, at "
               "Barrick's Reko Diq camp. Rescue operation under way.",
               font(20, bold=False), (255, 230, 230), 630, leading=1.16)
    # mine / mountain icon, right side
    d.polygon([(700, 322), (800, 196), (900, 322)], fill=(120, 12, 24))
    d.polygon([(770, 322), (855, 232), (940, 322)], fill=(90, 8, 18))
    d.polygon([(778, 232), (800, 196), (824, 232), (810, 222), (800, 236), (790, 222)],
              fill=PAPER)
    d.ellipse([742, 164, 786, 208], fill=YELLOW)
    d.text((754, 172), "!", font=font(30), fill=INK)

    # ---- card grid ----
    cards = [
        (ORANGE, "MARKETS", "Bitcoin crashes below $50,000",
         "First time since Aug 2024; $48,688 at Friday's US close, worst "
         "week since Nov 2022."),
        (SKY, "UNITED STATES", "Firing-squad execution set for today",
         "Supreme Court cleared Nidal Hasan's 1pm Texas execution — first "
         "US military execution since 1961."),
        (TEAL, "LEBANON", "Grenade wounds 3 soldiers in Beirut",
         "Attack near the airport road amid Hezbollah protests over an "
         "explosives-case referral."),
        (PINK, "GAZA", "Winter storm floods the tent camps",
         "22,500 tents flooded or damaged; WHO warns over disease as rain "
         "drags into the weekend."),
        (GREEN, "US ECONOMY", "America shed 6,000 jobs in November",
         "Payrolls fell instead of rising 90,000 as forecast; unemployment "
         "ticked down to 4.0%."),
        (RED, "CHESS · GENEVA", "Sindarov still leads Gukesh 5.5–3.5",
         "Game 9 drawn in 41 moves; challenger needs 2 points from 5 games "
         "for the world title."),
    ]
    top, ch, gap = 352, 172, 12
    cw = (996 - 28 - gap) // 2
    for i, (colour, kicker, head, body) in enumerate(cards):
        col, row = i % 2, i // 2
        x0 = 28 + col * (cw + gap)
        y0 = top + row * (ch + gap)
        card(d, [x0, y0, x0 + cw, y0 + ch], colour, kicker, head, body)

    # ---- bottom strip: Bolton + footer ----
    d.rounded_rectangle([28, 900, 996, 964], radius=16, fill=YELLOW)
    d.text((48, 910), "ALSO TODAY", font=font(18), fill=RED)
    d.text((48, 932), "Ex-Trump adviser John Bolton jailed 6 months, fined $2.25m "
                      "over classified notes.",
           font=font(20), fill=INK)
    d.text((28, 978), "Sources: Reuters · WSJ · AP · Al Jazeera · WHO/UN · Chess.com — "
                       "reported 5 Dec 2026 (Asia-Pacific) / set for 5 Dec.",
           font=font(16, bold=False), fill=GREY)
    img.save(OUT, optimize=True)
    print(OUT, img.size, os.path.getsize(OUT))


if __name__ == "__main__":
    main()
