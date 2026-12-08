# Draws labels, leader lines and explode trace lines on top of a render.
#
#   python annotate.py <render dir> <output dir> <font file> [shots.json]
#
# Reads every <name>.raw.png and <name>.meta.json written by render.py and
# writes <name>.png. Label positions come from the shots file as an offset in
# pixels from the anchor point, so a label follows its part when the camera or
# the CAD changes.

import glob
import json
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

SRC, DST, FONT = sys.argv[1], sys.argv[2], sys.argv[3]
# Optional shots file: label text, offset and alignment are read from it, so
# label positions can be adjusted without rendering the CAD again.
LABELS = {}
PAPER = "#FFFFFF"
if len(sys.argv) > 4:
    spec = json.load(open(sys.argv[4]))
    PAPER = spec.get("defaults", {}).get("style", {}).get("paper", PAPER)
    for shot in spec["shots"]:
        LABELS[shot["name"]] = shot.get("annotations", [])
PAPER = tuple(int(PAPER.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)) + (255,)

if FONT.endswith(".woff2"):
    # Pillow cannot read woff2, so unpack it to a plain font file first.
    import tempfile
    from fontTools.ttLib import TTFont
    unpacked = TTFont(FONT)
    unpacked.flavor = None
    FONT = os.path.join(tempfile.mkdtemp(), "font.ttf")
    unpacked.save(FONT)
os.makedirs(DST, exist_ok=True)

BLACK = (0, 0, 0, 255)
TRACE = (90, 90, 90, 255)
S = 2  # draw at 2x and scale down so lines and text are smooth


def font(size, weight=600):
    f = ImageFont.truetype(FONT, int(size * S))
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f


def dashed(draw, a, b, dash, gap, width, fill):
    length = math.hypot(b[0] - a[0], b[1] - a[1])
    if length < 1:
        return
    ux, uy = (b[0] - a[0]) / length, (b[1] - a[1]) / length
    t = 0.0
    while t < length:
        e = min(t + dash, length)
        draw.line([(a[0] + ux * t, a[1] + uy * t), (a[0] + ux * e, a[1] + uy * e)], fill=fill, width=width)
        t += dash + gap


def arrow_head(draw, a, b, size, fill):
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    pts = [b]
    for da in (2.6, -2.6):
        pts.append((b[0] + size * math.cos(ang + da), b[1] + size * math.sin(ang + da)))
    draw.polygon(pts, fill=fill)


def clip_to_box(p, box):
    """Point on the edge of box that is closest to p."""
    x = min(max(p[0], box[0]), box[2])
    y = min(max(p[1], box[1]), box[3])
    return (x, y)


for meta_path in sorted(glob.glob(os.path.join(SRC, "*.meta.json"))):
    meta = json.load(open(meta_path))
    name = meta["name"]
    w, h = meta["size"]
    raw = Image.open(os.path.join(SRC, name + ".raw.png")).convert("RGBA")
    base = raw.resize((w * S, h * S), Image.LANCZOS)
    over = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(over)
    sc = lambda p: (p[0] * S, p[1] * S)

    for t in meta.get("traces", []):
        a, b = sc(t["from"]), sc(t["to"])
        dashed(d, a, b, 10 * S, 7 * S, int(2 * S), TRACE)
        arrow_head(d, a, b, 13 * S, TRACE)

    f = font(meta.get("font_size", 26))
    for i, a in enumerate(meta["annotations"]):
        fresh = LABELS.get(name, [])
        if i < len(fresh) and len(fresh[i]["targets"]) == len(a["px"]):
            a = dict(fresh[i], px=a["px"])
        first = sc(a["px"][0])
        off = a.get("offset", [80, -60])
        lx, ly = first[0] + off[0] * S, first[1] + off[1] * S
        lines = a["text"].split("\n")
        widths = [d.textlength(t, font=f) for t in lines]
        tw = max(widths)
        asc, desc = f.getmetrics()
        lh = asc + desc
        th = lh * len(lines)
        pad = 8 * S
        align = a.get("align", "left" if off[0] >= 0 else "right")
        x0 = lx if align == "left" else lx - tw if align == "right" else lx - tw / 2
        y0 = ly - th / 2
        box = (x0 - pad, y0 - pad / 2, x0 + tw + pad, y0 + th + pad / 2)
        if box[0] < 0 or box[1] < 0 or box[2] > w * S or box[3] > h * S:
            print("  WARNING label outside image:", name, a["text"])
        for p in a["px"]:
            p = sc(p)
            end = clip_to_box(p, box)
            d.line([p, end], fill=BLACK, width=int(1.5 * S))
            r = 5 * S
            d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=BLACK, outline=PAPER, width=int(1.5 * S))
        d.rectangle(box, fill=PAPER)
        for i, t in enumerate(lines):
            tx = x0 if align == "left" else x0 + tw - widths[i] if align == "right" else x0 + (tw - widths[i]) / 2
            d.text((tx, y0 + i * lh), t, font=f, fill=BLACK)

    out = Image.alpha_composite(base, over).resize((w, h), Image.LANCZOS)
    if meta.get("flatten", True):
        bg = Image.new("RGBA", out.size, PAPER)
        out = Image.alpha_composite(bg, out).convert("RGB")
    out.save(os.path.join(DST, name + ".png"), optimize=True)
    print("wrote", name + ".png")
