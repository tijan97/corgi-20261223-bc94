#!/usr/bin/env python3
"""Render the corgi astronaut scene (flat illustration, 2x supersampled)."""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

S = 2
W = 1024


def pt(x, y):
    return (x * S, y * S)


def box(x0, y0, x1, y1):
    return [x0 * S, y0 * S, x1 * S, y1 * S]


def font(size, bold=True):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{name}", size * S)


def ellipse(d, xy, **kw):
    d.ellipse(box(*xy), **kw)


def line(d, pts, fill, width):
    d.line([pt(x, y) for x, y in pts], fill=fill, width=width * S, joint="curve")


def starfield(d):
    rng = random.Random(7)
    for _ in range(240):
        x, y = rng.uniform(0, W), rng.uniform(0, W)
        r = rng.choice([1.2, 1.8, 2.6, 3.4])
        c = rng.choice([(255, 255, 255), (190, 225, 255), (255, 240, 200)])
        ellipse(d, (x - r, y - r, x + r, y + r), fill=c)
    for x, y in [(120, 130), (880, 110), (90, 760), (940, 860), (700, 70)]:
        line(d, [(x - 16, y), (x + 16, y)], (255, 255, 255), 3)
        line(d, [(x, y - 16), (x, y + 16)], (255, 255, 255), 3)


def earth_window(img):
    d = ImageDraw.Draw(img, "RGBA")
    # riveted porthole, upper right
    ellipse(d, (560, 60, 1010, 510), fill=(148, 163, 184))
    ellipse(d, (585, 85, 985, 485), fill=(71, 85, 105))
    ellipse(d, (605, 105, 965, 465), fill=(8, 20, 48))
    # Earth clipped inside the glass
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ellipse(ld, (560, 250, 1010, 700), fill=(37, 99, 235, 255))
    ellipse(ld, (560, 250, 1010, 700), outline=(147, 197, 253, 255), width=6 * S)
    for xy in [(640, 330, 790, 410), (800, 300, 930, 380), (700, 420, 850, 470)]:
        ellipse(ld, xy, fill=(34, 197, 94, 255))
    for xy in [(620, 300, 800, 345), (780, 390, 950, 435), (660, 440, 820, 478)]:
        ellipse(ld, xy, fill=(255, 255, 255, 255))
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).ellipse(box(605, 105, 965, 465), fill=255)
    img.paste(Image.composite(layer, Image.new("RGBA", img.size, (0, 0, 0, 0)), mask),
              (0, 0), Image.composite(layer, Image.new("RGBA", img.size, (0, 0, 0, 0)), mask))
    d = ImageDraw.Draw(img, "RGBA")
    # glass shine
    d.arc(box(625, 125, 945, 445), start=120, end=205, fill=(224, 242, 254), width=10 * S)
    for i in range(12):
        a = i * math.pi / 6
        x, y = 785 + 205 * math.cos(a), 285 + 205 * math.sin(a)
        ellipse(d, (x - 9, y - 9, x + 9, y + 9), fill=(226, 232, 240),
                outline=(71, 85, 105), width=2 * S)


def corgi(d):
    orange, cream, dark = (232, 138, 60), (255, 240, 214), (60, 38, 24)
    suit, trim = (241, 245, 249), (14, 165, 183)
    # backpack + hose
    d.rounded_rectangle(box(150, 470, 300, 760), radius=36 * S, fill=(203, 213, 225),
                        outline=(100, 116, 139), width=5 * S)
    line(d, [(285, 540), (360, 500), (420, 540)], trim, 16)
    ellipse(d, (196, 520, 244, 568), fill=(248, 113, 113))
    ellipse(d, (196, 600, 244, 648), fill=(52, 211, 153))
    # stubby legs paddling in zero-g
    for xy in [(300, 800, 420, 890), (500, 820, 620, 905)]:
        d.rounded_rectangle(box(*xy), radius=40 * S, fill=suit,
                            outline=(100, 116, 139), width=5 * S)
        ellipse(d, (xy[0] + 62, xy[1] + 18, xy[2] - 6, xy[3] - 14), fill=orange)
    # suit body (round corgi barrel)
    ellipse(d, (240, 520, 680, 880), fill=suit, outline=(100, 116, 139), width=6 * S)
    ellipse(d, (330, 620, 590, 855), fill=(226, 232, 240))
    # chest control panel + mission patch
    d.rounded_rectangle(box(400, 640, 530, 745), radius=16 * S, fill=(30, 41, 59))
    for i, c in enumerate([(248, 113, 113), (250, 204, 21), (52, 211, 153)]):
        ellipse(d, (422 + i * 38, 662, 448 + i * 38, 688), fill=c)
    d.text(pt(465, 712), "CORGI-1", font=font(21), fill=(255, 255, 255), anchor="mm")
    ellipse(d, (545, 620, 625, 700), fill=(37, 99, 235), outline=(250, 204, 21), width=5 * S)
    d.text(pt(585, 662), "★", font=font(40), fill=(255, 255, 255), anchor="mm")
    # ears poking up inside the helmet
    for pts in [[(330, 330), (300, 180), (420, 250)], [(560, 250), (650, 170), (620, 340)]]:
        d.polygon([pt(x, y) for x, y in pts], fill=orange, outline=dark, width=5 * S)
    inner = [(345, 300), (335, 225), (395, 262)]
    d.polygon([pt(x, y) for x, y in inner], fill=(251, 207, 232))
    inner2 = [(575, 272), (628, 215), (605, 312)]
    d.polygon([pt(x, y) for x, y in inner2], fill=(251, 207, 232))
    # head
    ellipse(d, (300, 270, 660, 620), fill=orange, outline=dark, width=6 * S)
    ellipse(d, (380, 420, 600, 615), fill=cream)
    ellipse(d, (430, 300, 535, 470), fill=cream)
    # happy closed eyes + brows
    d.arc(box(368, 380, 448, 455), start=15, end=165, fill=dark, width=9 * S)
    d.arc(box(520, 380, 600, 455), start=15, end=165, fill=dark, width=9 * S)
    # nose, open slurping mouth, tongue
    ellipse(d, (452, 468, 518, 522), fill=dark)
    ellipse(d, (466, 476, 494, 496), fill=(255, 255, 255))
    d.pieslice(box(425, 500, 555, 640), start=15, end=165, fill=(127, 29, 29),
               outline=dark, width=5 * S)
    ellipse(d, (462, 565, 525, 645), fill=(244, 114, 182), outline=dark, width=4 * S)
    line(d, [(493, 585), (493, 630)], (190, 24, 93), 4)
    for xy in [(330, 480, 405, 535), (565, 480, 640, 535)]:
        ellipse(d, xy, fill=(253, 186, 116))
    # helmet bubble over the head
    ellipse(d, (255, 150, 705, 650), outline=(186, 230, 253), width=12 * S)
    d.arc(box(285, 180, 675, 620), start=115, end=190, fill=(255, 255, 255), width=12 * S)
    d.rounded_rectangle(box(415, 612, 555, 650), radius=18 * S, fill=trim,
                        outline=(8, 145, 178), width=4 * S)


def ramen(d):
    # arm reaching to the cup
    line(d, [(620, 680), (735, 640)], (241, 245, 249), 62)
    ellipse(d, (705, 605, 785, 685), fill=(232, 138, 60), outline=(60, 38, 24), width=5 * S)
    # floating cup, tilted
    d.polygon([pt(700, 700), pt(905, 665), pt(865, 880), pt(730, 895)],
              fill=(220, 38, 38), outline=(127, 29, 29), width=6 * S)
    ellipse(d, (695, 645, 910, 720), fill=(254, 243, 199), outline=(180, 83, 9), width=6 * S)
    d.text(pt(802, 795), "RAMEN", font=font(40), fill=(255, 255, 255), anchor="mm")
    d.text(pt(802, 838), "space edition", font=font(22, bold=False),
           fill=(254, 226, 226), anchor="mm")
    # noodles escaping in spirals toward the mouth
    noodle = (251, 191, 36)
    for off, amp in [(0, 26), (34, 20), (-30, 22)]:
        pts = []
        for i in range(41):
            t = i / 40
            x = 800 - 300 * t
            y = 665 - 95 * t + off + amp * math.sin(t * 9 + off)
            pts.append((x, y))
        line(d, pts, noodle, 9)
    # one heroic strand straight into the slurp
    line(d, [(760, 650), (640, 600), (545, 575)], noodle, 11)
    # chopsticks in the paw
    line(d, [(745, 640), (905, 500)], (146, 64, 14), 12)
    line(d, [(765, 660), (940, 545)], (180, 83, 9), 12)
    # floating droplets, egg, narutomaki, spring onions
    for x, y, r in [(660, 470, 13), (720, 420, 10), (610, 540, 9), (905, 610, 11), (950, 720, 9)]:
        ellipse(d, (x - r, y - r, x + r, y + r), fill=(254, 240, 138),
                outline=(217, 119, 6), width=3 * S)
    ellipse(d, (905, 350, 975, 420), fill=(255, 255, 255), outline=(217, 119, 6), width=4 * S)
    ellipse(d, (928, 370, 956, 402), fill=(249, 115, 22))
    ellipse(d, (640, 300, 712, 372), fill=(255, 255, 255), outline=(244, 114, 182), width=5 * S)
    d.arc(box(655, 315, 697, 357), start=0, end=300, fill=(236, 72, 153), width=7 * S)
    for x, y in [(560, 240), (760, 300), (120, 420), (180, 300)]:
        ellipse(d, (x - 16, y - 16, x + 16, y + 16), outline=(74, 222, 128), width=7 * S)


def main():
    img = Image.new("RGB", (W * S, W * S), (10, 18, 44))
    d = ImageDraw.Draw(img, "RGBA")
    for i in range(16):  # soft vertical gradient bands
        d.rectangle(box(0, i * 64, W, (i + 1) * 64), fill=(10 + i, 18 + i, 44 + 2 * i))
    starfield(d)
    earth_window(img)
    d = ImageDraw.Draw(img, "RGBA")
    corgi(d)
    ramen(d)
    # caption ribbon
    d.rounded_rectangle(box(52, 918, 700, 982), radius=30 * S, fill=(255, 255, 255))
    d.text(pt(376, 951), "zero-gravity slurp: mission accomplished",
           font=font(26), fill=(30, 41, 59), anchor="mm")
    img = img.resize((W, W), Image.LANCZOS)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scene.png")
    img.save(out, optimize=True)
    print(out, os.path.getsize(out))


if __name__ == "__main__":
    main()
