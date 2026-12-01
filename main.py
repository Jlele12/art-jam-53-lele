#!/usr/bin/env python3
"""Entry for Tiny Robot Coffee Buddy Art Jam (u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f).

Deterministically draws a cozy tiny robot buddy holding a cup of coffee to
/output/entry.png with Pillow: 2048-canvas supersampled, LANCZOS-downscaled to
exactly 1024x1024, PNG, under 1 MiB, zero randomness so both graded runs are
byte-identical.
"""
import os
from pathlib import Path
from PIL import Image, ImageDraw

SIZE = 2048
OUT = 1024


def ellipse(d, box, **kw):
    d.ellipse(box, **kw)


def rounded(d, box, r, **kw):
    d.rounded_rectangle(box, radius=r, **kw)


def draw():
    W = H = SIZE
    img = Image.new("RGB", (W, H), "#f6ead8")
    d = ImageDraw.Draw(img)

    # warm radial-ish backdrop: soft concentric warm circles, no randomness
    for r, col in [(1900, "#fdf3e2"), (1500, "#fbe9cd"), (1100, "#f8dfb9")]:
        ellipse(d, [W/2 - r, H/2 - r, W/2 + r, H/2 + r], fill=col)

    # floor shadow under the robot
    ellipse(d, [620, 1800, 1500, 1930], fill="#e6cdb0")

    # ---- robot (clear main subject, centered) ----
    body_fill = "#b9c6d6"
    body_edge = "#7d8ca0"
    head_fill = "#c9d5e2"
    cream = "#f2ede2"

    # body: rounded capsule torso
    rounded(d, [800, 1150, 1280, 1720], 120, fill=body_fill, outline=body_edge, width=10)
    # belly panel
    rounded(d, [900, 1260, 1180, 1560], 70, fill=cream, outline="#aeb9c8", width=6)
    # belly gauge: little heart (proper heart, centered) (cozy, not machine)
    ellipse(d, [1000, 1322, 1044, 1366], fill="#e88a7d")
    ellipse(d, [1036, 1322, 1080, 1366], fill="#e88a7d")
    d.polygon([(1001, 1348), (1079, 1348), (1040, 1408)], fill="#e88a7d")

    # legs with big boots
    rounded(d, [930, 1700, 1010, 1820], 36, fill=body_edge)
    rounded(d, [1070, 1700, 1150, 1820], 36, fill=body_edge)
    rounded(d, [880, 1800, 1040, 1880], 40, fill="#8a6f56")
    rounded(d, [1040, 1800, 1200, 1880], 40, fill="#8a6f56")

    # head: large rounded square, slightly tilted for charm
    hx0, hy0, hx1, hy1 = 770, 480, 1310, 1140
    rounded(d, [hx0, hy0, hx1, hy1], 170, fill=head_fill, outline=body_edge, width=10)
    # face plate
    rounded(d, [880, 640, 1200, 1040], 130, fill=cream)
    # antenna with soft bobble
    d.line([1040, 480, 1040, 360], fill=body_edge, width=16)
    ellipse(d, [1000, 280, 1080, 360], fill="#f0b25a", outline="#d89a3f", width=8)
    # side ear discs
    ellipse(d, [740, 760, 820, 900], fill="#8fa2b8")
    ellipse(d, [1260, 760, 1340, 900], fill="#8fa2b8")

    # eyes: big warm glossy circles with double highlights
    for cx in (970, 1110):
        ellipse(d, [cx - 62, 770, cx + 62, 894], fill="#3a3238")
        ellipse(d, [cx - 24, 790, cx + 10, 824], fill="#fdfbf7")
        ellipse(d, [cx + 18, 852, cx + 40, 874], fill="#cfc8c2")
    # happy closed-curve mouth + blush
    d.arc([995, 900, 1085, 990], 15, 165, fill="#7a6a5f", width=14)
    ellipse(d, [890, 930, 960, 990], fill="#f2b8a4")
    ellipse(d, [1120, 930, 1190, 990], fill="#f2b8a4")

    # ---- arms: right arm cradles the coffee cup ----
    # left arm: little wave-free rest, hand near belly
    d.line([800, 1260, 700, 1400], fill=body_edge, width=44)
    ellipse(d, [640, 1380, 730, 1460], fill=body_fill, outline=body_edge, width=8)
    # right arm reaching to the mug handle
    d.line([1280, 1260, 1640, 1420], fill=body_edge, width=44)
    # coffee cup: smaller mug held at chest height
    cup_x0, cup_y0, cup_x1, cup_y1 = 1330, 1320, 1600, 1560
    rounded(d, [cup_x0, cup_y0, cup_x1, cup_y1], 50, fill="#e4e0d5", outline="#b0a896", width=10)
    # cup rim ellipse
    ellipse(d, [cup_x0 - 12, cup_y0 - 44, cup_x1 + 12, cup_y0 + 52], fill="#d9d3c4", outline="#b0a896", width=10)
    ellipse(d, [cup_x0 + 26, cup_y0 - 20, cup_x1 - 26, cup_y0 + 28], fill="#6d4a33")
    # handle on the right, gripped by the hand
    d.arc([1596, 1360, 1710, 1500], -80, 95, fill="#b0a896", width=24)
    # hand over the handle (drawn after cup so it grips it)
    ellipse(d, [1600, 1380, 1690, 1480], fill=body_fill, outline=body_edge, width=8)
    # steam: three lazy curves
    for k, dx in enumerate((-70, 0, 70)):
        d.arc([1400 + dx, 1150, 1500 + dx, 1290], 300, 40, fill="#cbb9a4", width=12)

    # little star sparkles for cozy mood
    for (sx, sy) in ((470, 620), (1660, 560), (1760, 1050), (420, 1180)):
        d.polygon([(sx, sy - 34), (sx + 10, sy - 10), (sx + 34, sy), (sx + 10, sy + 10),
                   (sx, sy + 34), (sx - 10, sy + 10), (sx - 34, sy), (sx - 10, sy - 10)],
                  fill="#eec98a")

    return img


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    img = draw()
    final = img.resize((OUT, OUT), Image.LANCZOS)
    path = out / "entry.png"
    final.save(path, "PNG", optimize=True)
    size = os.path.getsize(path)
    assert final.size == (OUT, OUT), "must be 1024x1024"
    assert size <= 1024 * 1024, "must be <=1 MiB"
    print(path, size, "bytes")


if __name__ == "__main__":
    main()
