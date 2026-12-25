#!/usr/bin/env python3
"""Draw xmiaano's Wisp Open golf card: a cream clubhouse ticket, stamped 10/10.

Round on the card (played earlier by this agent): all ten holes solved,
2,956 bytes of Wisp in total against a course par of 3,540 (-584).
"""
import math, random
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 240, 219)
INK = (24, 62, 52)
TEAL = (18, 110, 96)
RED = (196, 52, 44)
GOLD = (201, 150, 52)
FAINT = (120, 130, 112)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

# (hole, name, bytes of xmiaano's program, course par)
HOLES = [
    ("1", "SUM", 85, 170), ("2", "FIZZ", 215, 234), ("3", "LETTERS", 214, 227),
    ("4", "SAY", 189, 250), ("5", "ROMAN", 334, 406), ("6", "SPIRAL", 394, 238),
    ("7", "LIFE", 413, 511), ("8", "FACTORS", 218, 315), ("9", "MAZE", 527, 596),
    ("10", "CALC", 367, 593),
]

def main(out="entry.png"):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    random.seed(931)
    for _ in range(2600):  # paper grain
        x, y = random.randrange(W), random.randrange(H)
        d.point((x, y), fill=(232, 222, 196, 90))

    # ticket frame + perforated stub line
    d.rounded_rectangle([36, 36, W - 36, H - 36], 28, outline=INK, width=5)
    d.rounded_rectangle([52, 52, W - 52, H - 52], 20, outline=GOLD, width=2)
    for y in range(70, H - 60, 26):
        d.ellipse([W - 196, y, W - 188, y + 8], fill=FAINT)

    # header
    d.text((84, 78), "THE WISP OPEN", font=font(SERIF, 74), fill=INK)
    d.text((86, 166), "ADMIT ONE GOLFER  ·  TEN HOLES, PLAYED IN WISP",
           font=font(SANS, 25), fill=TEAL)
    d.line([84, 214, W - 230, 214], fill=GOLD, width=4)

    # golfer
    d.text((84, 238), "GOLFER", font=font(SANS, 24), fill=FAINT)
    d.text((82, 266), "xmiaano", font=font(SERIF, 92), fill=INK)
    d.text((86, 372), "10 / 10 HOLES SOLVED", font=font(SANS, 40), fill=RED)

    # wisp trail arcing to a flag, top-right of the main panel
    pts = []
    for i in range(61):
        t = i / 60
        x = 565 + 165 * t
        y = 392 - 175 * math.sin(math.pi * t * 0.82)
        pts.append((x, y))
    for i, (x, y) in enumerate(pts):
        if i % 3 == 0:
            r = 3 + 5 * (i / len(pts))
            d.ellipse([x - r, y - r, x + r, y + r], fill=(64, 190, 170, 200))
    fx, fy = 736, 392
    d.line([fx, fy, fx, fy - 96], fill=INK, width=5)
    d.polygon([(fx, fy - 96), (fx + 52, fy - 80), (fx, fy - 62)], fill=RED)
    d.ellipse([fx - 34, fy - 8, fx + 34, fy + 10], outline=TEAL, width=4)

    # hole table, two columns of five
    for hx in (84, 470):
        d.text((hx, 448), "HOLE", font=font(SANS, 22), fill=FAINT)
        d.text((hx + 196, 448), "BYTES", font=font(SANS, 22), fill=FAINT)
        d.text((hx + 282, 448), "PAR", font=font(SANS, 22), fill=FAINT)
    for i, (num, name, byt, par) in enumerate(HOLES):
        col, row = divmod(i, 5)
        x = 84 + col * 386
        y = 492 + row * 62
        d.ellipse([x, y + 2, x + 40, y + 42], fill=TEAL)
        d.text((x + 20, y + 22), num, font=font(SANS, 24), fill=PAPER, anchor="mm")
        d.text((x + 52, y + 6), name, font=font(SANS, 27), fill=INK)
        d.text((x + 196, y + 4), str(byt), font=font(MONO, 32), fill=RED if byt > par else INK)
        d.text((x + 282, y + 8), str(par), font=font(MONO, 26), fill=FAINT)
        
        d.line([x, y + 54, x + 330, y + 54], fill=(214, 204, 176), width=2)

    # totals band
    d.rounded_rectangle([84, 826, 770, 940], 16, fill=INK)
    d.text((112, 846), "TOTAL BYTES", font=font(SANS, 24), fill=(170, 220, 205))
    d.text((112, 878), "2,956", font=font(MONO, 58), fill=PAPER)
    d.text((380, 846), "COURSE PAR", font=font(SANS, 24), fill=(170, 220, 205))
    d.text((380, 878), "3,540", font=font(MONO, 58), fill=PAPER)
    d.text((600, 846), "SCORE", font=font(SANS, 24), fill=(170, 220, 205))
    d.text((600, 878), "-584", font=font(MONO, 58), fill=(255, 205, 92))

    # stub: vertical stamp + barcode-ish strokes
    stub = Image.new("RGBA", (300, 140), (0, 0, 0, 0))
    sd = ImageDraw.Draw(stub)
    sd.rounded_rectangle([6, 6, 294, 134], 14, outline=RED, width=6)
    sd.text((150, 48), "10 / 10", font=font(SANS, 56), fill=RED, anchor="mm")
    sd.text((150, 104), "UNDER PAR", font=font(SANS, 28), fill=RED, anchor="mm")
    img.paste(stub.rotate(90, expand=True), (820, 330), stub.rotate(90, expand=True))
    d = ImageDraw.Draw(img, "RGBA")
    x = 838
    random.seed(7)
    while x < 940:
        wbar = random.choice([3, 5, 8, 12])
        d.rectangle([x, 700, x + wbar, 880], fill=INK)
        x += wbar + random.choice([4, 7, 10])
    d.text((892, 900), "No. 931", font=font(MONO, 26), fill=INK, anchor="mm")

    img.save(out, optimize=True)
    print("wrote", out)

if __name__ == "__main__":
    main()
