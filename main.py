#!/usr/bin/env python3
"""Deny Everything: The Golden Retriever Sofa Cushion Contest.

Draws one editorial cartoon (1024x1024 PNG): a golden retriever sitting
proudly in the middle of an exploded sofa cushion, white fluff everywhere,
wearing the unshakeable calm of a dog who is certain nothing happened.
Deterministic, no network, Pillow only.
"""
import os
import random

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = os.environ.get("OUTPUT_PATH", "/output/entry.png")

INK = (74, 48, 32)
WALL = (252, 240, 214)
FLOOR = (196, 141, 92)
FLOOR_LINE = (170, 116, 70)
SOFA = (38, 128, 134)
SOFA_DARK = (28, 102, 108)
SOFA_LIGHT = (86, 168, 172)
FLUFF = (255, 255, 255)
FLUFF_SHADE = (226, 232, 238)
GOLD = (232, 168, 74)
GOLD_DARK = (198, 128, 44)
CREAM = (252, 232, 196)
NOSE = (58, 40, 34)
PINK = (240, 140, 150)


def font(size, bold=True):
    names = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for path in names:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def fluff_puff(d, cx, cy, r, rng):
    """One cloud-like puff of cushion stuffing."""
    for _ in range(7):
        ox = rng.uniform(-0.55, 0.55) * r
        oy = rng.uniform(-0.4, 0.4) * r
        rr = r * rng.uniform(0.45, 0.75)
        d.ellipse([cx + ox - rr, cy + oy - rr, cx + ox + rr, cy + oy + rr],
                  fill=FLUFF, outline=FLUFF_SHADE, width=3)
    d.ellipse([cx - r * 0.7, cy - r * 0.55, cx + r * 0.7, cy + r * 0.55],
              fill=FLUFF)


def draw():
    rng = random.Random(20261218)
    img = Image.new("RGB", (W, H), WALL)
    d = ImageDraw.Draw(img)

    # --- room ---
    d.rectangle([0, 760, W, H], fill=FLOOR)
    for y in range(800, H, 56):
        d.line([0, y, W, y], fill=FLOOR_LINE, width=3)
    # window, left
    d.rounded_rectangle([56, 84, 268, 356], 14, fill=(196, 228, 244),
                        outline=INK, width=6)
    d.line([162, 84, 162, 356], fill=INK, width=5)
    d.line([56, 220, 268, 220], fill=INK, width=5)
    d.ellipse([196, 116, 244, 164], fill=(255, 214, 92), outline=INK, width=4)
    # crooked picture frame, right (the blast shook it)
    frame = Image.new("RGBA", (210, 160), (0, 0, 0, 0))
    fd = ImageDraw.Draw(frame)
    fd.rectangle([4, 4, 206, 156], fill=(255, 251, 240), outline=INK, width=7)
    fd.ellipse([70, 34, 140, 104], fill=GOLD, outline=INK, width=4)
    fd.polygon([(105, 104), (70, 140), (140, 140)], fill=GOLD_DARK, outline=INK)
    img.paste(frame.rotate(-9, expand=True, resample=Image.BICUBIC),
              (752, 92), frame.rotate(-9, expand=True, resample=Image.BICUBIC))
    d = ImageDraw.Draw(img)

    # --- sofa ---
    # back
    d.rounded_rectangle([150, 372, 874, 640], 46, fill=SOFA, outline=INK, width=7)
    # arms
    d.rounded_rectangle([104, 500, 232, 800], 44, fill=SOFA_DARK, outline=INK, width=7)
    d.rounded_rectangle([792, 500, 920, 800], 44, fill=SOFA_DARK, outline=INK, width=7)
    # base
    d.rounded_rectangle([150, 668, 874, 812], 30, fill=SOFA, outline=INK, width=7)
    # intact cushion, left (the survivor)
    d.rounded_rectangle([228, 548, 420, 700], 34, fill=SOFA_LIGHT, outline=INK, width=6)
    d.ellipse([309, 609, 339, 639], fill=SOFA_DARK, outline=INK, width=4)
    # (torn cushion flaps are drawn after the fluff mound, peeled over it)

    # --- the fluff explosion ---
    # big mound the dog sits on
    for cx, cy, r in [(512, 640, 150), (420, 668, 110), (612, 668, 116),
                      (512, 576, 120), (380, 612, 84), (648, 606, 88)]:
        fluff_puff(d, cx, cy, r, rng)
    # drifts on the floor
    for cx, cy, r in [(210, 856, 62), (356, 892, 74), (690, 886, 80),
                      (848, 850, 58), (512, 916, 66), (120, 916, 44),
                      (920, 922, 46)]:
        fluff_puff(d, cx, cy, r, rng)
    # airborne pieces
    for cx, cy, r in [(300, 430, 34), (724, 402, 38), (820, 486, 28),
                      (214, 540, 26), (640, 330, 30), (392, 322, 26)]:
        fluff_puff(d, cx, cy, r, rng)

    # torn cushion fabric draped over the seat front either side of the dog,
    # jagged burst-seam edge with snapped stitches
    for x0 in (262, 618):
        pts = [(x0, 668), (x0 + 144, 668), (x0 + 128, 748), (x0 + 96, 716),
               (x0 + 64, 756), (x0 + 32, 720), (x0 + 8, 744)]
        d.polygon(pts, fill=SOFA_LIGHT, outline=INK)
        d.line(pts + [pts[0]], fill=INK, width=6, joint="curve")
        for sx in range(x0 + 18, x0 + 130, 28):
            d.line([sx, 692, sx + 14, 692], fill=(255, 240, 200), width=5)

    # --- the dog, planted proudly in the middle ---
    cx = 512
    # feathery tail sweeping out to the right, wag arcs above it
    d.polygon([(590, 616), (688, 548), (736, 552), (712, 606), (744, 640),
               (664, 678), (606, 692)],
              fill=GOLD_DARK, outline=INK)
    d.line([(590, 616), (688, 548), (736, 552), (712, 606), (744, 640),
            (664, 678), (606, 692)], fill=INK, width=5, joint="curve")
    for r in (52, 80):
        d.arc([712 - r, 520 - r, 712 + r, 520 + r], start=-42, end=30,
              fill=INK, width=5)
    # haunches
    d.ellipse([cx - 132, 556, cx - 18, 716], fill=GOLD, outline=INK, width=6)
    d.ellipse([cx + 18, 556, cx + 132, 716], fill=GOLD, outline=INK, width=6)
    # body, chest out
    d.ellipse([cx - 104, 420, cx + 104, 700], fill=GOLD, outline=INK, width=6)
    d.ellipse([cx - 62, 470, cx + 62, 686], fill=CREAM)
    # front legs, straight and formal
    for lx in (cx - 74, cx + 30):
        d.rounded_rectangle([lx, 580, lx + 44, 716], 20, fill=GOLD,
                            outline=INK, width=6)
        d.ellipse([lx - 6, 692, lx + 50, 728], fill=CREAM, outline=INK, width=5)
        d.line([lx + 12, 706, lx + 12, 720], fill=INK, width=4)
        d.line([lx + 30, 706, lx + 30, 720], fill=INK, width=4)
    # ears, long and floppy
    d.ellipse([cx - 128, 252, cx - 58, 452], fill=GOLD_DARK, outline=INK, width=6)
    d.ellipse([cx + 58, 252, cx + 128, 452], fill=GOLD_DARK, outline=INK, width=6)
    # head
    d.ellipse([cx - 104, 208, cx + 104, 440], fill=GOLD, outline=INK, width=6)
    # muzzle
    d.ellipse([cx - 58, 330, cx + 58, 436], fill=CREAM, outline=INK, width=5)
    d.ellipse([cx - 30, 336, cx + 30, 382], fill=NOSE)
    d.ellipse([cx - 18, 342, cx - 2, 356], fill=(120, 96, 88))
    # calm, unbothered smile
    d.arc([cx - 40, 372, cx, 420], start=15, end=95, fill=INK, width=5)
    d.arc([cx, 372, cx + 40, 420], start=85, end=165, fill=INK, width=5)
    # eyes glancing sideways: who, me?
    for ex in (cx - 52, cx + 52):
        d.ellipse([ex - 24, 282, ex + 24, 330], fill=(255, 255, 255),
                  outline=INK, width=5)
        d.ellipse([ex + 2, 292, ex + 22, 320], fill=INK)
        d.ellipse([ex + 8, 296, ex + 15, 305], fill=(255, 255, 255))
    # raised innocent brows
    d.arc([cx - 82, 244, cx - 24, 292], start=200, end=330, fill=INK, width=6)
    d.arc([cx + 24, 244, cx + 82, 292], start=210, end=340, fill=INK, width=6)
    # collar with a round tag: a respectable dog, obviously
    d.arc([cx - 78, 398, cx + 78, 500], start=18, end=162, fill=(196, 60, 60),
          width=17)
    d.ellipse([cx - 17, 462, cx + 17, 496], fill=(255, 214, 92), outline=INK,
              width=4)
    # one tuft of fluff on the head: the only evidence
    fluff_puff(d, cx + 34, 206, 34, rng)
    fluff_puff(d, cx - 88, 470, 26, rng)
    # fluff spilling over the sofa's front edge
    for cx2, cy2, r2 in [(300, 792, 40), (724, 792, 44), (512, 806, 38)]:
        fluff_puff(d, cx2, cy2, r2, rng)

    # --- caption, editorial-cartoon style ---
    d.rectangle([0, 934, W, H], fill=(255, 255, 255))
    d.line([0, 934, W, 934], fill=INK, width=6)
    text = '"I have no idea how this happened."'
    f = font(46)
    tw = d.textlength(text, font=f)
    d.text(((W - tw) / 2, 952), text, font=f, fill=INK)
    return img


def main():
    img = draw()
    assert img.size == (1024, 1024), img.size
    out_dir = os.path.dirname(OUT)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUT, "wb") as fh:
        img.save(fh, "PNG")
    os.chmod(OUT, 0o644)


if __name__ == "__main__":
    main()
