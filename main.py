#!/usr/bin/env python3
"""World's Worst Alarm Clock: Wake the Cat.

One caption-free picture: a frantic little alarm clock hauls on a rope to
tip a bucket of ice water over an impossibly sleepy orange cat -- who is
already asleep, bone dry, under an open umbrella.
"""
import math
import os

from PIL import Image, ImageDraw

S = 2  # supersample factor, downscaled at the end for smooth edges
W = H = 1024


def P(x, y):
    return (x * S, y * S)


def ellipse(d, box, **kw):
    d.ellipse([box[0] * S, box[1] * S, box[2] * S, box[3] * S], **kw)


def line(d, pts, fill, width):
    d.line([(x * S, y * S) for x, y in pts], fill=fill, width=width * S, joint="curve")


def poly(d, pts, **kw):
    d.polygon([(x * S, y * S) for x, y in pts], **kw)


def arc(d, box, start, end, fill, width):
    d.arc([box[0] * S, box[1] * S, box[2] * S, box[3] * S], start, end,
          fill=fill, width=width * S)


INK = (58, 42, 38)
CREAM = (252, 240, 214)
WALL = (250, 226, 188)
FLOOR = (222, 170, 120)
RUG = (196, 90, 80)
ORANGE = (244, 141, 44)
ORANGE_D = (214, 104, 26)
CREAM_CAT = (255, 226, 178)
RED = (214, 58, 58)
RED_D = (172, 38, 44)
TEAL = (38, 150, 158)
TEAL_D = (26, 112, 122)
WATER = (86, 178, 232)
WATER_D = (52, 132, 200)
STEEL = (150, 158, 170)
STEEL_D = (104, 112, 126)
WHITE = (255, 252, 246)


def draw_room(d):
    d.rectangle([0, 0, W * S, 760 * S], fill=WALL)
    d.rectangle([0, 760 * S, W * S, H * S], fill=FLOOR)
    for i in range(5):
        y = 800 + i * 52
        line(d, [(0, y), (W, y - 14)], (202, 148, 100), 4)
    ellipse(d, (90, 812, 970, 1006), fill=RUG)
    ellipse(d, (140, 838, 920, 982), fill=(210, 112, 98))
    # soft sun patch on the wall, upper left
    ellipse(d, (-140, -160, 330, 300), fill=(252, 234, 196))


def draw_cat(d):
    # cushion
    ellipse(d, (470, 742, 982, 884), fill=TEAL)
    ellipse(d, (500, 758, 952, 862), fill=TEAL_D)
    ellipse(d, (522, 766, 930, 848), fill=TEAL)
    # tail curling around the front of the cushion
    arc(d, (660, 716, 992, 896), 305, 125, ORANGE, 42)
    for a in (345, 15, 55, 95):
        x = 826 + 160 * math.cos(math.radians(a))
        y = 806 + 86 * math.sin(math.radians(a))
        line(d, [(x - 5, y - 15), (x + 5, y + 15)], ORANGE_D, 11)
    # big loaf body
    ellipse(d, (520, 548, 952, 822), fill=ORANGE, outline=INK, width=5 * S)
    # belly
    ellipse(d, (620, 668, 900, 822), fill=CREAM_CAT)
    # back stripes
    for i, x in enumerate((610, 680, 750, 820)):
        arc(d, (x, 540 + (i % 2) * 16, x + 66, 660), 200, 340, ORANGE_D, 15)
    # dangling front paw over the cushion edge
    ellipse(d, (566, 742, 656, 852), fill=ORANGE, outline=INK, width=5 * S)
    for dx in (-24, 0, 24):
        line(d, [(611 + dx, 806), (611 + dx, 838)], ORANGE_D, 6)
    # head, sunk into the cushion, blissful
    ellipse(d, (478, 520, 740, 772), fill=ORANGE, outline=INK, width=5 * S)
    # ears
    poly(d, [(512, 566), (492, 452), (592, 516)], fill=ORANGE, outline=INK, width=5 * S)
    poly(d, [(516, 548), (506, 478), (566, 516)], fill=(250, 178, 168))
    poly(d, [(688, 540), (742, 446), (756, 566)], fill=ORANGE, outline=INK, width=5 * S)
    poly(d, [(700, 532), (734, 476), (740, 548)], fill=(250, 178, 168))
    # forehead stripes
    for dx in (-38, 0, 38):
        line(d, [(609 + dx, 540), (609 + dx, 584)], ORANGE_D, 11)
    # muzzle
    ellipse(d, (528, 648, 694, 756), fill=CREAM_CAT)
    # closed happy eyes (curved down)
    arc(d, (516, 600, 586, 656), 15, 165, INK, 9)
    arc(d, (632, 600, 702, 656), 15, 165, INK, 9)
    # nose + contented mouth
    poly(d, [(592, 668), (630, 668), (611, 690)], fill=(226, 96, 110), outline=INK, width=3 * S)
    arc(d, (560, 664, 614, 716), 20, 150, INK, 7)
    arc(d, (608, 664, 662, 716), 30, 160, INK, 7)
    # whiskers, relaxed and droopy
    for dy, bend in ((0, 16), (20, 30)):
        line(d, [(540, 682 + dy), (452, 686 + dy + bend)], INK, 4)
        line(d, [(682, 682 + dy), (770, 686 + dy + bend)], INK, 4)
    # blush
    ellipse(d, (506, 664, 556, 694), fill=(250, 170, 150))
    ellipse(d, (666, 664, 716, 694), fill=(250, 170, 150))
    # sleep bubbles (no letters -- just drifting bubbles)
    for cx, cy, r in ((452, 452, 15), (414, 398, 21), (362, 330, 29)):
        ellipse(d, (cx - r, cy - r, cx + r, cy + r), outline=(150, 170, 200), width=5 * S)
        ellipse(d, (cx - r // 2, cy - r // 2, cx - r // 5, cy - r // 5), fill=(210, 226, 245))


def draw_umbrella(d):
    # pole planted beside the cushion, canopy over the cat
    line(d, [(880, 486), (916, 856)], STEEL_D, 13)
    arc(d, (884, 826, 946, 886), 300, 200, STEEL_D, 11)  # handle hook
    # canopy: scalloped dome
    cx, cy, rx, ry = 738, 500, 272, 158
    pts = []
    for a in range(180, -1, -4):
        pts.append((cx + rx * math.cos(math.radians(a)),
                    cy - ry * math.sin(math.radians(a))))
    # scalloped lower edge back to the start
    for i in range(6, -1, -1):
        x0 = cx - rx + i * (2 * rx / 6)
        for t in range(0, 11):
            ang = math.pi * t / 10
            pts.append((x0 + (2 * rx / 6) * t / 10,
                        cy + 26 * math.sin(ang)))
    poly(d, pts, fill=RED, outline=INK, width=5 * S)
    # alternating panels
    for i in range(6):
        if i % 2 == 0:
            continue
        x0 = cx - rx + i * (2 * rx / 6)
        x1 = x0 + 2 * rx / 6
        panel = [(cx, cy - ry)]
        for t in range(11):
            x = x0 + (x1 - x0) * t / 10
            frac = (x - cx) / rx
            y = cy - ry * math.sqrt(max(0.0, 1 - frac * frac))
            panel.append((x, y))
        panel.append((x1, cy + 4))
        panel.append((x0, cy + 4))
        poly(d, panel, fill=(238, 112, 92))
    # ribs + finial
    for i in range(7):
        x = cx - rx + i * (2 * rx / 6)
        frac = (x - cx) / rx
        y = cy - ry * math.sqrt(max(0.0, 1 - frac * frac))
        line(d, [(cx, cy - ry), (x, y + 6)], RED_D, 4)
    line(d, [(cx, cy - ry), (cx, cy - ry - 42)], STEEL_D, 10)
    ellipse(d, (cx - 13, cy - ry - 66, cx + 13, cy - ry - 40), fill=RED_D, outline=INK, width=3 * S)


def draw_bucket_and_water(img, d):
    # pulley arm from the top
    line(d, [(688, 0), (688, 92)], STEEL_D, 12)
    ellipse(d, (652, 80, 724, 152), fill=STEEL, outline=INK, width=5 * S)
    ellipse(d, (676, 104, 700, 128), fill=STEEL_D)
    # classic bucket drawn upright on its own layer, then tipped over
    layer = Image.new("RGBA", (340 * S, 360 * S), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)

    def le(box, **kw):
        ld.ellipse([v * S for v in box], **kw)

    def lp(pts, **kw):
        ld.polygon([(x * S, y * S) for x, y in pts], **kw)

    # handle arc
    ld.arc([30 * S, 6 * S, 310 * S, 210 * S], 180, 360, fill=STEEL_D, width=10 * S)
    # tapered body, wider at the mouth
    lp([(42, 118), (298, 118), (262, 330), (78, 330)], fill=STEEL + (255,))
    ld.line([(42 * S, 118 * S), (78 * S, 330 * S), (262 * S, 330 * S),
             (298 * S, 118 * S)], fill=INK, width=5 * S, joint="curve")
    # reinforcing bands
    for y, inset in ((176, 12), (252, 24)):
        ld.line([((42 + inset) * S, y * S), ((298 - inset) * S, y * S)],
                fill=STEEL_D, width=9 * S)
    # mouth rim with water surface inside
    le((30, 88, 310, 150), fill=STEEL_D + (255,), outline=INK, width=5 * S)
    le((52, 98, 288, 140), fill=WATER + (255,))
    le((84, 104, 180, 128), fill=(150, 208, 244, 255))
    tipped = layer.rotate(-52, resample=Image.BICUBIC, expand=True)
    img.paste(tipped, (596 * S, 22 * S), tipped)
    # ice cubes tumbling out of the lip
    for cx, cy, r in ((880, 300, 19), (916, 342, 15), (844, 334, 13)):
        poly(d, [(cx - r, cy), (cx, cy - r), (cx + r, cy), (cx, cy + r)],
             fill=(214, 240, 252), outline=WATER_D, width=3 * S)
    # curved water stream pouring from the lip onto the canopy
    stream = []
    for t in range(21):
        f = t / 20
        x = 874 - 30 * f * f
        y = 296 + 144 * f
        stream.append((x - 26 + 10 * f, y))
    for t in range(20, -1, -1):
        f = t / 20
        x = 874 - 30 * f * f
        y = 296 + 144 * f
        stream.append((x + 26 - 6 * f, y))
    poly(d, stream, fill=WATER)
    line(d, [(866, 312), (856, 368), (848, 428)], (168, 216, 248), 13)
    # splash crown where it hits
    for dx, dy, r in ((-70, -18, 13), (-34, -40, 16), (6, -48, 14),
                      (44, -34, 16), (76, -12, 12), (-96, 6, 10), (98, 10, 10)):
        cx, cy = 848 + dx, 452 + dy
        ellipse(d, (cx - r, cy - r, cx + r, cy + r), fill=WATER, outline=WATER_D, width=3 * S)
    # runoff dripping off both canopy edges -- cat stays dry
    for x, top in ((478, 522), (998, 522)):
        line(d, [(x, top), (x, top + 92)], WATER, 11)
        ellipse(d, (x - 11, top + 92, x + 11, top + 124), fill=WATER, outline=WATER_D, width=3 * S)
        ellipse(d, (x - 8, top + 150, x + 8, top + 174), fill=WATER)


def draw_clock(d):
    cx, cy, r = 252, 648, 138
    # rope: from bucket, over pulley, down to the clock's hands
    line(d, [(756, 168), (700, 104)], (146, 104, 66), 9)
    line(d, [(676, 112), (398, 506)], (146, 104, 66), 9)
    # braced legs, leaning back with effort
    line(d, [(196, 764), (128, 886)], INK, 20)
    line(d, [(128, 886), (84, 892)], INK, 20)
    line(d, [(300, 770), (356, 884)], INK, 20)
    line(d, [(356, 884), (404, 878)], INK, 20)
    ellipse(d, (52, 876, 128, 908), fill=RED_D, outline=INK, width=4 * S)
    ellipse(d, (368, 862, 444, 894), fill=RED_D, outline=INK, width=4 * S)
    # bells, ringing hard
    for bx, by, ang in ((150, 492, -38), (354, 492, 38)):
        ellipse(d, (bx - 62, by - 46, bx + 62, by + 46), fill=(250, 196, 64),
                outline=INK, width=5 * S)
        ellipse(d, (bx - 30, by - 30, bx + 6, by - 2), fill=(253, 224, 140))
        line(d, [(cx + (bx - cx) * 0.55, cy - 108), (bx, by + 30)], STEEL_D, 13)
    # ringing motion arcs
    for rad, a0, a1 in ((86, 150, 250), (112, 160, 240)):
        arc(d, (150 - rad, 492 - rad, 150 + rad, 492 + rad), a0, a1, RED, 9)
        arc(d, (354 - rad, 492 - rad, 354 + rad, 492 + rad), -60, 30, RED, 9)
    # hammer between the bells, mid-swing
    line(d, [(cx, cy - r), (cx + 44, cy - r - 66)], STEEL_D, 11)
    ellipse(d, (cx + 26, cy - r - 92, cx + 66, cy - r - 52), fill=RED, outline=INK, width=4 * S)
    # body
    ellipse(d, (cx - r, cy - r, cx + r, cy + r), fill=RED, outline=INK, width=6 * S)
    ellipse(d, (cx - r + 26, cy - r + 26, cx + r - 26, cy + r - 26),
            fill=WHITE, outline=INK, width=4 * S)
    # hour ticks (no numerals -- no text anywhere)
    for i in range(12):
        a = math.radians(i * 30)
        r1 = r - 44 if i % 3 == 0 else r - 38
        line(d, [(cx + r1 * math.sin(a), cy - r1 * math.cos(a)),
                 (cx + (r - 30) * math.sin(a), cy - (r - 30) * math.cos(a))],
             INK, 9 if i % 3 == 0 else 5)
    # hands stuck at dawn, trembling
    line(d, [(cx, cy), (cx - 8, cy - 78)], INK, 13)
    line(d, [(cx, cy), (cx + 66, cy + 30)], INK, 13)
    # arms hauling the rope, both hands gripping it clear of the body
    line(d, [(cx + 104, cy - 52), (398, 506)], INK, 19)
    line(d, [(cx + 118, cy + 22), (372, 552)], INK, 19)
    ellipse(d, (374, 482, 422, 530), fill=WHITE, outline=INK, width=5 * S)
    ellipse(d, (348, 528, 396, 576), fill=WHITE, outline=INK, width=5 * S)
    # face: squeezed-shut eyes, gritted teeth, huge effort
    arc(d, (cx - 82, cy - 66, cx - 22, cy - 16), 200, 340, INK, 10)
    arc(d, (cx + 22, cy - 66, cx + 82, cy - 16), 200, 340, INK, 10)
    for sx in (-1, 1):  # strain brows
        line(d, [(cx + sx * 84, cy - 84), (cx + sx * 24, cy - 62)], INK, 11)
    # gritted-teeth mouth
    mx0, my0, mx1, my1 = cx - 52, cy + 44, cx + 52, cy + 92
    d.rounded_rectangle([mx0 * S, my0 * S, mx1 * S, my1 * S], radius=14 * S,
                        fill=WHITE, outline=INK, width=5 * S)
    line(d, [(mx0 + 6, (my0 + my1) / 2), (mx1 - 6, (my0 + my1) / 2)], INK, 5)
    for i in range(1, 4):
        x = mx0 + i * (mx1 - mx0) / 4
        line(d, [(x, my0 + 5), (x, my1 - 5)], INK, 5)
    # sweat flying off
    for cx2, cy2, r2 in ((96, 560, 15), (66, 640, 12), (404, 470, 13), (430, 552, 10)):
        poly(d, [(cx2, cy2 - r2 * 1.7), (cx2 - r2, cy2 + r2 * 0.6),
                 (cx2 + r2, cy2 + r2 * 0.6)], fill=WATER, outline=WATER_D, width=3 * S)
        ellipse(d, (cx2 - r2, cy2 - r2 // 2, cx2 + r2, cy2 + r2), fill=WATER)


def main():
    img = Image.new("RGB", (W * S, H * S), CREAM)
    d = ImageDraw.Draw(img)
    draw_room(d)
    draw_cat(d)
    draw_umbrella(d)
    draw_bucket_and_water(img, d)
    draw_clock(d)
    img = img.resize((W, H), Image.LANCZOS)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else "."
    os.makedirs(out_dir, exist_ok=True)
    img.save(os.path.join(out_dir, "entry.png"), "PNG", optimize=True)


if __name__ == "__main__":
    main()
