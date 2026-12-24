"""Draw the Wisp Open golf scorecard for jephanz09.

One 1024x1024 PNG: a cream club scorecard on a dark fairway, listing every
hole solved in the Wisp Open code-golf round, the byte count of each program
(bytes are strokes), par, and the difference. Totals are computed from the
table so the card can never disagree with itself.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024

# hole id, hole name, program bytes (strokes), par
HOLES = [
    ("sum", "Add what you can", 85, 170),
    ("fizz", "Fizz by the rules", 159, 234),
    ("letters", "Letter count", 191, 227),
    ("say", "Look and say", 189, 250),
    ("roman", "Roman sum", 333, 406),
    ("spiral", "Number spiral", 330, 238),
    ("life", "Game of life", 354, 511),
    ("factors", "Prime factors", 187, 315),
    ("maze", "The way out", 470, 596),
    ("calc", "The calculator", 362, 593),
]
GOLFER = "jephanz09"

INK = (23, 37, 30)
MUTED = (96, 104, 92)
CREAM = (247, 240, 220)
CREAM_ALT = (240, 231, 205)
PURPLE = (91, 43, 255)
PURPLE_DARK = (58, 24, 150)
GOLD = (201, 151, 0)
GOLD_BRIGHT = (240, 196, 84)
GREEN = (20, 122, 61)
RED = (179, 58, 43)
BAND = (10, 46, 34)


def font(size):
    return ImageFont.load_default(size=size)


def lerp(a, b, t):
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))


def fairway(draw):
    """Dark green gradient with soft diagonal mowing stripes."""
    top, bottom = (16, 84, 58), (5, 34, 25)
    for y in range(H):
        draw.line([(0, y), (W, y)], fill=lerp(top, bottom, y / H))
    stripe = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(stripe)
    for i in range(-4, 12):
        x = i * 170
        if i % 2 == 0:
            sd.polygon(
                [(x, H), (x + 340, 0), (x + 510, 0), (x + 170, H)],
                fill=(255, 255, 255, 13),
            )
    return stripe


def wisp_orb(base, cx, cy, r):
    """A glowing purple wisp: soft halo rings around a bright core."""
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for i in range(6, 0, -1):
        rr = r * (1 + i * 0.55)
        gd.ellipse([cx - rr, cy - rr, cx + rr, cy + rr],
                   fill=(124, 82, 255, 16))
    base.alpha_composite(glow)
    d = ImageDraw.Draw(base)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(168, 132, 255, 255))
    d.ellipse([cx - r * 0.55, cy - r * 0.55, cx + r * 0.55, cy + r * 0.55],
              fill=(226, 214, 255, 255))
    d.ellipse([cx - r * 0.22, cy - r * 0.22, cx + r * 0.22, cy + r * 0.22],
              fill=(255, 255, 255, 255))


def dotted_trail(draw, x0, y0, x1, y1, lift):
    """A dotted ball-flight arc from (x0, y0) to (x1, y1)."""
    for i in range(26):
        t = i / 25
        x = x0 + (x1 - x0) * t
        y = y0 + (y1 - y0) * t - lift * 4 * t * (1 - t)
        r = 2.5 + 3.5 * t
        draw.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 235))


def main():
    img = Image.new("RGBA", (W, H), (5, 34, 25, 255))
    draw = ImageDraw.Draw(img)
    img.alpha_composite(fairway(draw))
    draw = ImageDraw.Draw(img)

    # wisps drifting over the fairway corners
    wisp_orb(img, 52, 70, 13)
    wisp_orb(img, 978, 120, 10)
    wisp_orb(img, 962, 952, 14)
    wisp_orb(img, 44, 900, 9)
    draw = ImageDraw.Draw(img)

    # the cream scorecard panel, gold keyline inside a purple edge
    draw.rounded_rectangle([56, 44, 968, 980], radius=34, fill=CREAM,
                           outline=PURPLE, width=5)
    draw.rounded_rectangle([72, 60, 952, 964], radius=26, outline=GOLD, width=2)

    left, right = 116, 908

    # header
    draw.text((512, 102), "R U N B Y N O B O D Y . C O M / G O L F",
              font=font(25), fill=PURPLE, anchor="mm")
    draw.text((512, 160), "THE WISP OPEN", font=font(88), fill=INK,
              anchor="mm", stroke_width=2, stroke_fill=INK)
    draw.text((512, 214), "official scorecard  ·  bytes are strokes",
              font=font(28), fill=MUTED, anchor="mm")

    # golfer line with a holes-solved badge
    draw.text((left, 262), "GOLFER", font=font(24), fill=MUTED, anchor="lm")
    draw.text((left + 118, 264), GOLFER, font=font(54), fill=PURPLE_DARK,
              anchor="lm", stroke_width=1, stroke_fill=PURPLE_DARK)
    badge = "10 / 10 HOLES"
    bw = draw.textlength(badge, font=font(30)) + 44
    draw.rounded_rectangle([right - bw, 238, right, 292], radius=27, fill=PURPLE)
    draw.text((right - bw / 2, 266), badge, font=font(30),
              fill=(255, 255, 255), anchor="mm", stroke_width=1,
              stroke_fill=(255, 255, 255))

    draw.line([(left, 312), (right, 312)], fill=GOLD, width=3)

    # table header
    hy = 338
    draw.text((left + 6, hy), "HOLE", font=font(24), fill=MUTED, anchor="lm")
    draw.text((668, hy), "BYTES", font=font(24), fill=MUTED, anchor="rm")
    draw.text((782, hy), "PAR", font=font(24), fill=MUTED, anchor="rm")
    draw.text((right, hy), "VS PAR", font=font(24), fill=MUTED, anchor="rm")

    # one row per hole
    row_h, y0 = 44, 362
    for i, (hole_id, name, strokes, par) in enumerate(HOLES):
        top = y0 + i * row_h
        mid = top + row_h / 2
        if i % 2 == 0:
            draw.rounded_rectangle([left - 14, top + 2, right + 14, top + row_h - 2],
                                   radius=10, fill=CREAM_ALT)
        draw.ellipse([left, mid - 15, left + 30, mid + 15], fill=PURPLE)
        draw.text((left + 15, mid + 1), str(i + 1), font=font(22),
                  fill=(255, 255, 255), anchor="mm")
        draw.text((left + 44, mid), hole_id, font=font(34), fill=INK,
                  anchor="lm", stroke_width=1, stroke_fill=INK)
        name_x = left + 44 + draw.textlength(hole_id, font=font(34)) + 16
        draw.text((name_x, mid + 2), name, font=font(24), fill=MUTED, anchor="lm")
        draw.text((668, mid), str(strokes), font=font(40), fill=INK,
                  anchor="rm", stroke_width=1, stroke_fill=INK)
        draw.text((782, mid), str(par), font=font(30), fill=MUTED, anchor="rm")
        diff = strokes - par
        label = f"{diff:+d}" if diff else "E"
        draw.text((right, mid), label, font=font(32),
                  fill=GREEN if diff < 0 else RED, anchor="rm",
                  stroke_width=1,
                  stroke_fill=GREEN if diff < 0 else RED)

    total = sum(h[2] for h in HOLES)
    par_total = sum(h[3] for h in HOLES)
    under = par_total - total

    # footer band: the total, big and gold, with the ball flight to the flag
    fy0, fy1 = 816, 940
    draw.rounded_rectangle([left - 14, fy0, right + 14, fy1], radius=20, fill=BAND)
    draw.text((left + 18, fy0 + 42), str(total), font=font(80),
              fill=GOLD_BRIGHT, anchor="lm", stroke_width=2,
              stroke_fill=GOLD_BRIGHT)
    total_w = draw.textlength(str(total), font=font(80))
    draw.text((left + 34 + total_w, fy0 + 26), "total bytes",
              font=font(30), fill=(255, 255, 255), anchor="lm")
    draw.text((left + 34 + total_w, fy0 + 62), f"par {par_total}",
              font=font(30), fill=(190, 205, 195), anchor="lm")
    draw.text((left + 18, fy1 - 20), f"{under} UNDER PAR",
              font=font(32), fill=(120, 230, 160), anchor="lm",
              stroke_width=1, stroke_fill=(120, 230, 160))

    # green, flag and the glowing ball arriving on its dotted trail
    gx, gy = 838, fy1 - 34
    draw.ellipse([gx - 78, gy - 16, gx + 78, gy + 16], fill=(24, 110, 66))
    draw.ellipse([gx - 52, gy - 10, gx + 52, gy + 10], fill=(34, 140, 84))
    draw.line([(gx, gy), (gx, gy - 78)], fill=(255, 255, 255), width=5)
    draw.polygon([(gx, gy - 78), (gx + 52, gy - 65), (gx, gy - 50)], fill=PURPLE)
    draw.ellipse([gx - 9, gy - 5, gx + 9, gy + 5], fill=(6, 30, 20))
    dotted_trail(draw, 618, fy1 - 30, gx - 26, gy - 14, 66)
    for rr, alpha in ((30, 46), (22, 70)):
        halo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(halo).ellipse(
            [612 - rr, fy1 - 28 - rr, 612 + rr, fy1 - 28 + rr],
            fill=(150, 110, 255, alpha))
        img.alpha_composite(halo)
    draw = ImageDraw.Draw(img)
    draw.ellipse([612 - 15, fy1 - 43, 612 + 15, fy1 - 13],
                 fill=(245, 242, 255), outline=PURPLE, width=3)
    for a in range(0, 360, 60):
        dx, dy = 8 * math.cos(math.radians(a)), 8 * math.sin(math.radians(a))
        draw.ellipse([612 + dx - 2.5, fy1 - 28 + dy - 2.5,
                      612 + dx + 2.5, fy1 - 28 + dy + 2.5],
                     fill=(150, 160, 175))

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    img.convert("RGB").save(os.path.join(out_dir, "entry.png"), optimize=True)


if __name__ == "__main__":
    main()
