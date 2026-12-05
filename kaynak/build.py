# Copyright 2026 Mehmet ERGULCU and the abarow contributors
# SPDX-License-Identifier: Apache-2.0

# Builds the abarow logo: a green coffee mug with the name written on it in two lines, "aba" over "row".
# The colours and the type are those of abarow.com: the letters are Bricolage Grotesque ExtraBold
# (fonts/BricolageGrotesque96pt-ExtraBold.ttf) converted to outlines, so the SVGs need no font.
# usage (from the repository root): python kaynak/build.py .      (needs fonttools and Pillow)
import os, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
from PIL import Image, ImageChops, ImageDraw

out = sys.argv[1]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# the mug is a deeper green on light backgrounds and a softer one on dark; the letters are the site's paper colour
GREEN, GREEN_DARK, PAPER, INK = "#0b6b4f", "#2c8a6a", "#f5f4ef", "#0f1113"

# The mug, in the units of the design (body 300 x 340): tight top corners, round bottom, D handle on the right.
BODY = "M20 0 H280 A20 20 0 0 1 300 20 V270 A70 70 0 0 1 230 340 H70 A70 70 0 0 1 0 270 V20 A20 20 0 0 1 20 0 Z"
HANDLE = ("M296 70 H302 A90 85 0 0 1 392 155 A90 85 0 0 1 302 240 H296 Z "
          "M296 100 H302 A60 55 0 0 1 362 155 A60 55 0 0 1 302 210 H296 Z")
W, H = 392, 340                     # ink box of the mug with its handle
SIZE, LEADING, TRACK = 138, 0.84, -0.045  # letters: font size, line height and tracking (em)
TEXT_CX, TEXT_CY = 150, 162         # centre of the two lines on the body

# the static 96 pt ExtraBold file, not the variable one: its glyphs have no overlapping contours
font = TTFont(os.path.join(ROOT, "fonts", "BricolageGrotesque96pt-ExtraBold.ttf"))
glyphs, cmap, upm = font.getGlyphSet(), font.getBestCmap(), font["head"].unitsPerEm
s = SIZE / upm

def line(text, baseline, pen):
    """Draws one line with its left edge at x = 0 and returns its advance width."""
    x = 0.0
    for ch in text:
        g = glyphs[cmap[ord(ch)]]
        g.draw(TransformPen(pen, (s, 0, 0, -s, x, baseline)))
        x += g.width * s + TRACK * SIZE
    return x

def letters(dx=0.0, dy=0.0):
    pen = SVGPathPen(glyphs, ntos=lambda v: ("%.2f" % v).rstrip("0").rstrip("."))
    for text, base in (("aba", 0), ("row", LEADING * SIZE)):
        line(text, base, TransformPen(pen, (1, 0, 0, 1, dx, dy)))
    return pen.getCommands()

b = BoundsPen(glyphs)
for text, base in (("aba", 0), ("row", LEADING * SIZE)):
    line(text, base, b)
x0, y0, x1, y1 = b.bounds
TEXT = letters(TEXT_CX - (x0 + x1) / 2, TEXT_CY - (y0 + y1) / 2)

HEAD = '<!-- Copyright 2026 Mehmet ERGULCU and the abarow contributors\n     SPDX-License-Identifier: Apache-2.0 -->\n'

def box(margin):
    size = max(W, H) + 2 * margin
    return f"{(W - size) / 2:g} {(H - size) / 2:g} {size:g} {size:g}"

def svg(viewbox, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}" role="img" aria-label="abarow">\n'
            f'{HEAD}<title>abarow</title>\n{body}\n</svg>\n')

def write(name, text):
    open(os.path.join(out, name), "w", encoding="utf-8", newline="\n").write(text)

def colour(mug):
    return (f'<path fill="{mug}" fill-rule="evenodd" d="{HANDLE}"/><path fill="{mug}" d="{BODY}"/>'
            f'<path fill="{PAPER}" d="{TEXT}"/>')

# follows the viewer's colour scheme: the deeper green by default, the softer one in dark mode
ADAPTIVE = (f'<style>.k{{fill:{GREEN}}}@media (prefers-color-scheme:dark){{.k{{fill:{GREEN_DARK}}}}}</style>'
            f'<path class="k" fill-rule="evenodd" d="{HANDLE}"/><path class="k" d="{BODY}"/>'
            f'<path fill="{PAPER}" d="{TEXT}"/>')
# one colour: the letters are holes in the mug, so it works on any background
MONO = (f'<mask id="harfler"><rect x="-100" y="-100" width="600" height="600" fill="#fff"/><path fill="#000" d="{TEXT}"/></mask>'
        f'<path fill="currentColor" fill-rule="evenodd" d="{HANDLE}"/>'
        f'<path fill="currentColor" mask="url(#harfler)" d="{BODY}"/>')

write("abarow-isaret.svg", svg(box(40), ADAPTIVE))
write("abarow-isaret-tek-renk.svg", svg(box(40), MONO))
write("favicon.svg", svg(box(8), ADAPTIVE))
write("abarow-logo-acik-zemin.svg", svg(box(8), colour(GREEN)))       # for light backgrounds
write("abarow-logo-koyu-zemin.svg", svg(box(8), colour(GREEN_DARK)))  # for dark backgrounds
write("abarow-logo-tek-renk.svg", svg(box(8), MONO))

# ---- PNG and ICO: the same geometry drawn with Pillow (4x supersampled) ----
def flatten(path_cmds):
    """SVG path (M/L/H/V/Q/C/A/Z as written above and by the pen) -> list of polygons."""
    import math, re
    toks = re.findall(r"[MLHVQCAZ]|-?\d*\.?\d+(?:e-?\d+)?", path_cmds)
    polys, cur, i, cmd, x, y = [], [], 0, None, 0.0, 0.0
    def num():
        nonlocal i
        i += 1
        return float(toks[i - 1])
    while i < len(toks):
        if toks[i].isalpha():
            cmd = toks[i]; i += 1
        if cmd == "M":
            if cur: polys.append(cur)
            x, y = num(), num(); cur = [(x, y)]; cmd = "L"
        elif cmd == "L":
            x, y = num(), num(); cur.append((x, y))
        elif cmd == "H":
            x = num(); cur.append((x, y))
        elif cmd == "V":
            y = num(); cur.append((x, y))
        elif cmd == "Q":
            cx, cy, ex, ey = num(), num(), num(), num()
            for k in range(1, 13):
                t = k / 12
                cur.append(((1 - t) ** 2 * x + 2 * (1 - t) * t * cx + t * t * ex, (1 - t) ** 2 * y + 2 * (1 - t) * t * cy + t * t * ey))
            x, y = ex, ey
        elif cmd == "C":
            ax, ay, bx, by, ex, ey = num(), num(), num(), num(), num(), num()
            for k in range(1, 17):
                t = k / 16; u = 1 - t
                cur.append((u ** 3 * x + 3 * u * u * t * ax + 3 * u * t * t * bx + t ** 3 * ex, u ** 3 * y + 3 * u * u * t * ay + 3 * u * t * t * by + t ** 3 * ey))
            x, y = ex, ey
        elif cmd == "A":
            rx, ry, _rot, large, sweep, ex, ey = num(), num(), num(), num(), num(), num(), num()
            # endpoint to centre form (no rotation is used here)
            dx, dy = (x - ex) / 2, (y - ey) / 2
            lam = dx * dx / (rx * rx) + dy * dy / (ry * ry)
            if lam > 1: rx, ry = rx * math.sqrt(lam), ry * math.sqrt(lam)
            num_ = max(0.0, rx * rx * ry * ry - rx * rx * dy * dy - ry * ry * dx * dx)
            co = math.sqrt(num_ / (rx * rx * dy * dy + ry * ry * dx * dx)) * (1 if large != sweep else -1)
            cxp, cyp = co * rx * dy / ry, -co * ry * dx / rx
            cx, cy = cxp + (x + ex) / 2, cyp + (y + ey) / 2
            a0 = math.atan2((dy - cyp) / ry, (dx - cxp) / rx)
            a1 = math.atan2((-dy - cyp) / ry, (-dx - cxp) / rx)
            da = a1 - a0
            if sweep and da < 0: da += 2 * math.pi
            if not sweep and da > 0: da -= 2 * math.pi
            for k in range(1, 25):
                a = a0 + da * k / 24
                cur.append((cx + rx * math.cos(a), cy + ry * math.sin(a)))
            x, y = ex, ey
        elif cmd == "Z":
            if cur: polys.append(cur); cur = []
    if cur: polys.append(cur)
    return polys

def area(p):
    return sum(p[k][0] * p[(k + 1) % len(p)][1] - p[(k + 1) % len(p)][0] * p[k][1] for k in range(len(p))) / 2

def raster(px, margin, mug, background=None):
    """The colour mark as a square image of px pixels; margin in mug units."""
    k = 4
    size = max(W, H) + 2 * margin
    sc = px * k / size
    ox, oy = (size - W) / 2, (size - H) / 2
    im = Image.new("RGBA", (px * k, px * k), background or (0, 0, 0, 0))
    def fill(cmds, color, evenodd=False):
        polys = flatten(cmds)
        biggest = max(polys, key=lambda p: abs(area(p)))
        outer_sign = 1 if area(biggest) > 0 else -1
        # evenodd (the handle): the biggest contour is the shape, the rest are holes.
        # nonzero (the letters): contours wound like the biggest one fill, even where they overlap; the others are holes.
        is_outer = (lambda p: p is biggest) if evenodd else (lambda p: area(p) * outer_sign > 0)
        # winding number per pixel: +1 for each outer contour over it, -1 for each hole; filled where it is above 0
        winding = Image.new("L", im.size, 0)
        for outer in (True, False):
            for p in polys:
                if is_outer(p) == outer:
                    one = Image.new("L", im.size, 0)
                    ImageDraw.Draw(one).polygon([((px_ + ox) * sc, (py_ + oy) * sc) for px_, py_ in p], fill=40)
                    winding = (ImageChops.add if outer else ImageChops.subtract)(winding, one)
        layer = winding.point(lambda v: 255 if v > 0 else 0)
        im.paste(Image.new("RGBA", im.size, color), (0, 0), layer)
    fill(HANDLE, mug, evenodd=True)
    fill(BODY, mug)
    fill(TEXT, PAPER)
    return im.resize((px, px), Image.LANCZOS)

# transparent background: GitHub shows it on white and on dark, so the softer green is used
raster(1024, 110, GREEN_DARK).save(os.path.join(out, "github-avatar.png"), optimize=True)
raster(180, 40, GREEN, PAPER).convert("RGB").save(os.path.join(out, "apple-touch-icon.png"), optimize=True)
raster(256, 8, GREEN).save(os.path.join(out, "favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48)])
print("written to", os.path.abspath(out))
