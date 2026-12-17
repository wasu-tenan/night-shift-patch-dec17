"""Draw the Night Shift Operator mission patch with PIL.

The patch is rendered at 4x size and downscaled to 1024x1024 so every
edge and letter stays crisp. Vector-style shapes keep the ring text
legible at sleeve size, which an AI-generated image could not promise.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

S = 4                      # supersampling factor
SIZE = 1024 * S
CX = CY = SIZE // 2

NAVY = (18, 27, 77)
DEEP = (10, 15, 46)
SKY = (20, 48, 110)
CREAM = (255, 243, 214)
ORANGE = (255, 122, 41)
YELLOW = (255, 197, 61)
TEAL = (31, 182, 166)
RED = (230, 57, 70)
CYAN = (110, 231, 255)

FONT_PATHS = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
]


def font(px):
    for path in FONT_PATHS:
        if os.path.exists(path):
            return ImageFont.truetype(path, px * S)
    return ImageFont.load_default()


def box(x0, y0, x1, y1):
    return [x0 * S, y0 * S, x1 * S, y1 * S]


def circle(d, cx, cy, r, **kw):
    d.ellipse(box(cx - r, cy - r, cx + r, cy + r), **kw)


def star(d, cx, cy, r, fill):
    """Four-point sparkle star, the patch's recurring motif."""
    pts = []
    for i in range(8):
        ang = math.pi / 2 * (i // 2) + (math.pi / 4 if i % 2 else 0)
        rad = r if i % 2 == 0 else r * 0.32
        pts.append(((cx + rad * math.cos(ang - math.pi / 2)) * S,
                    (cy + rad * math.sin(ang - math.pi / 2)) * S))
    d.polygon(pts, fill=fill)


def arc_text(img, text, radius, center_deg, flip):
    """Place letters one by one along a circle, tangent to the ring."""
    fnt = font(62)
    widths = []
    probe = ImageDraw.Draw(img)
    for ch in text:
        bb = probe.textbbox((0, 0), ch, font=fnt)
        widths.append((bb[2] - bb[0]) / S + 10)
    total = sum(widths)
    spread = math.degrees(total / radius)
    if flip:   # bottom arc: walk right-to-left in angle, letters upright
        angle = center_deg + spread / 2
        step_sign = -1
    else:      # top arc: walk left-to-right
        angle = center_deg - spread / 2
        step_sign = 1
    for ch, w in zip(text, widths):
        step = math.degrees(w / radius)
        mid = angle + step_sign * step / 2
        rad = math.radians(mid)
        x = 512 + radius * math.cos(rad)
        y = 512 + radius * math.sin(rad)
        tile = Image.new("RGBA", (140 * S, 140 * S), (0, 0, 0, 0))
        td = ImageDraw.Draw(tile)
        td.text((70 * S, 70 * S), ch, font=fnt, fill=CREAM, anchor="mm")
        rotation = (90 - mid) if flip else -(mid + 90)
        tile = tile.rotate(rotation, resample=Image.BICUBIC, expand=False)
        img.paste(tile, (int((x - 70) * S), int((y - 70) * S)), tile)
        angle += step_sign * step


def draw():
    img = Image.new("RGB", (SIZE, SIZE), DEEP)
    d = ImageDraw.Draw(img)

    # faint stars outside the patch, on the card ground
    for x, y, r in [(70, 90, 10), (950, 70, 12), (60, 940, 12),
                    (960, 950, 10), (120, 512, 8), (905, 512, 8)]:
        star(d, x, y, r, (90, 110, 190))

    # patch body: cream rim, navy text ring, sky disc
    circle(d, 512, 512, 496, fill=CREAM)
    circle(d, 512, 512, 478, fill=NAVY)
    circle(d, 512, 512, 374, fill=SKY, outline=ORANGE, width=10 * S)

    # stitched edge: navy dashes on the cream rim
    for i in range(72):
        a0 = math.radians(i * 5)
        a1 = math.radians(i * 5 + 2.4)
        d.line([(512 + 487 * math.cos(a0)) * S, (512 + 487 * math.sin(a0)) * S,
                (512 + 487 * math.cos(a1)) * S, (512 + 487 * math.sin(a1)) * S],
               fill=NAVY, width=5 * S)

    # sky contents, clipped to the inner disc
    sky = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sky)
    for x, y, r, c in [(250, 300, 16, YELLOW), (790, 280, 13, CREAM),
                       (700, 210, 10, CREAM), (320, 210, 10, CYAN),
                       (210, 470, 11, CREAM), (820, 470, 14, YELLOW),
                       (260, 620, 10, CYAN), (780, 640, 10, CREAM)]:
        star(sd, x, y, r, c)
    # crescent-moon halo behind the helmet
    circle(sd, 512, 420, 218, fill=CREAM)
    circle(sd, 600, 368, 196, fill=SKY)
    # retro horizon stripes
    for y, h, c in [(742, 26, YELLOW), (772, 26, ORANGE), (802, 30, RED)]:
        sd.rectangle(box(138, y, 886, y + h), fill=c)
    sd.rectangle(box(138, 836, 886, 890), fill=DEEP)
    mask = Image.new("L", (SIZE, SIZE), 0)
    ImageDraw.Draw(mask).ellipse(box(512 - 368, 512 - 368, 512 + 368, 512 + 368),
                                 fill=255)
    img.paste(sky, (0, 0), Image.composite(sky.split()[3], Image.new("L", (SIZE, SIZE), 0), mask))
    d = ImageDraw.Draw(img)
    circle(d, 512, 512, 374, outline=ORANGE, width=10 * S)

    # ring lettering and side stars
    arc_text(img, "NIGHT SHIFT", 426, -90, flip=False)
    arc_text(img, "OPERATOR \u2022 03:00", 426, 90, flip=True)
    d = ImageDraw.Draw(img)
    star(d, 86, 512, 26, ORANGE)
    star(d, 938, 512, 26, ORANGE)

    # ---- robot operator ----
    # arms first, behind the torso: left down, right raised with a mug
    for pts in [[(402, 668), (318, 760), (352, 838)],
                [(622, 668), (716, 716), (742, 648)]]:
        d.line([(x * S, y * S) for x, y in pts], fill=DEEP, width=70 * S,
               joint="curve")
        d.line([(x * S, y * S) for x, y in pts], fill=TEAL, width=46 * S,
               joint="curve")
    circle(d, 352, 842, 34, fill=CREAM, outline=DEEP, width=10 * S)

    # torso
    d.polygon([(398 * S, 612 * S), (626 * S, 612 * S),
               (694 * S, 862 * S), (330 * S, 862 * S)],
              fill=NAVY, outline=DEEP, width=12 * S)
    # scarf collar
    d.polygon([(430 * S, 600 * S), (594 * S, 600 * S), (512 * S, 676 * S)],
              fill=ORANGE, outline=DEEP, width=10 * S)
    # chest panel with a clock reading 3 o'clock
    d.rounded_rectangle(box(436, 692, 588, 830), radius=34 * S,
                        fill=CREAM, outline=DEEP, width=10 * S)
    circle(d, 512, 748, 40, fill=(255, 255, 255), outline=DEEP, width=8 * S)
    d.line([512 * S, 748 * S, 512 * S, 720 * S], fill=DEEP, width=9 * S)
    d.line([512 * S, 748 * S, 538 * S, 748 * S], fill=RED, width=9 * S)
    circle(d, 512, 748, 7, fill=DEEP)
    for x, c in [(472, RED), (512, YELLOW), (552, TEAL)]:
        circle(d, x, 808, 13, fill=c, outline=DEEP, width=6 * S)

    # mug in the raised claw
    # steam curls rising off the coffee
    for x in (728, 762):
        d.arc(box(x - 14, 496, x + 14, 548), start=270, end=90,
              fill=CREAM, width=9 * S)
        d.arc(box(x - 14, 446, x + 14, 498), start=90, end=270,
              fill=CREAM, width=9 * S)
    # handle first so the mug body overlaps its joins
    d.arc(box(748, 578, 846, 646), start=-85, end=85, fill=ORANGE, width=20 * S)
    d.arc(box(748, 578, 846, 646), start=-85, end=85, fill=DEEP, width=6 * S)
    d.rounded_rectangle(box(706, 566, 792, 652), radius=16 * S,
                        fill=ORANGE, outline=DEEP, width=10 * S)
    d.rectangle(box(714, 574, 784, 592), fill=(90, 52, 30))
    star(d, 749, 622, 17, CREAM)
    circle(d, 742, 650, 30, fill=CREAM, outline=DEEP, width=10 * S)

    # antenna with a star tip
    d.line([512 * S, 306 * S, 512 * S, 232 * S], fill=DEEP, width=16 * S)
    star(d, 512, 208, 34, YELLOW)
    circle(d, 512, 208, 9, fill=ORANGE)

    # ear knobs
    for x in (338, 686):
        circle(d, x, 452, 34, fill=ORANGE, outline=DEEP, width=10 * S)
        circle(d, x, 452, 14, fill=YELLOW)

    # helmet and visor
    d.rounded_rectangle(box(356, 298, 668, 580), radius=96 * S,
                        fill=CREAM, outline=DEEP, width=14 * S)
    d.rounded_rectangle(box(396, 356, 628, 512), radius=72 * S,
                        fill=DEEP)
    # eyes: one bright, one sleepy wink — it is 03:00, after all
    circle(d, 468, 428, 21, fill=CYAN)
    circle(d, 461, 420, 7, fill=(255, 255, 255))
    d.arc(box(532, 408, 580, 448), start=20, end=160, fill=CYAN, width=11 * S)
    d.arc(box(478, 448, 546, 500), start=15, end=165, fill=CREAM, width=10 * S)
    # cheeks and a chin light
    for x in (424, 600):
        circle(d, x, 478, 17, fill=(255, 170, 120))
    circle(d, 512, 548, 11, fill=TEAL, outline=DEEP, width=5 * S)
    # left claw redrawn in front of the torso so both hands read
    circle(d, 352, 842, 34, fill=CREAM, outline=DEEP, width=10 * S)

    return img.resize((1024, 1024), Image.LANCZOS)


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here, "art.png")
    draw().save(out, optimize=True)
    print(out, os.path.getsize(out), "bytes")
