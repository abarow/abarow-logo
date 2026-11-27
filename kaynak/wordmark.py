# Copyright 2026 Mehmet ERGULCU and the abarow contributors
# SPDX-License-Identifier: Apache-2.0

# Writes the "abarow" wordmark as one SVG path (Bricolage Grotesque, instanced, shaped with HarfBuzz).
# usage: python wordmark.py <font.woff2> <out.json> [wght] [opsz] [tracking-units]
# the logo: python kaynak/wordmark.py fonts/bricolage-grotesque-500-800-normal-latin.woff2 kaynak/wordmark.json 600 24 -30
import io, json, sys
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import uharfbuzz as hb

src, out = sys.argv[1], sys.argv[2]
wght = float(sys.argv[3]) if len(sys.argv) > 3 else 800
opsz = float(sys.argv[4]) if len(sys.argv) > 4 else 24
track = float(sys.argv[5]) if len(sys.argv) > 5 else -30
text = "abarow"

font = TTFont(src)
inst = instantiateVariableFont(font, {"wght": wght, "opsz": opsz})
inst.flavor = None
buf = io.BytesIO()
inst.save(buf)
data = buf.getvalue()

face = hb.Face(data)
hbfont = hb.Font(face)
b = hb.Buffer()
b.add_str(text)
b.guess_segment_properties()
hb.shape(hbfont, b, {"kern": True, "liga": False})

gs = inst.getGlyphSet()
order = inst.getGlyphOrder()
parts = []
x = 0.0
for i, (info, pos) in enumerate(zip(b.glyph_infos, b.glyph_positions)):
    name = order[info.codepoint]
    pen = SVGPathPen(gs, ntos=lambda v: ("%.1f" % v).rstrip("0").rstrip("."))
    # font units, y up -> SVG, y down; baseline at y=0
    gs[name].draw(TransformPen(pen, (1, 0, 0, -1, x + pos.x_offset, -pos.y_offset)))
    parts.append(pen.getCommands())
    x += pos.x_advance + (track if i < len(b.glyph_infos) - 1 else 0)

# ink bounds
from fontTools.pens.boundsPen import BoundsPen
xmin = ymin = 1e9; xmax = ymax = -1e9
x = 0.0
for i, (info, pos) in enumerate(zip(b.glyph_infos, b.glyph_positions)):
    bp = BoundsPen(gs)
    gs[order[info.codepoint]].draw(bp)
    if bp.bounds:
        a, c, d, e = bp.bounds
        xmin = min(xmin, x + a); xmax = max(xmax, x + d)
        ymin = min(ymin, -e); ymax = max(ymax, -c)
    x += pos.x_advance + track

json.dump({"d": " ".join(parts), "bounds": [xmin, ymin, xmax, ymax],
           "xHeight": inst["OS/2"].sxHeight, "capHeight": inst["OS/2"].sCapHeight,
           "wght": wght, "opsz": opsz, "track": track}, open(out, "w"))
print("bounds", [round(v, 1) for v in (xmin, ymin, xmax, ymax)], "xh", inst["OS/2"].sxHeight)
