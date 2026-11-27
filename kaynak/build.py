# Copyright 2026 Mehmet ERGULCU and the abarow contributors
# SPDX-License-Identifier: Apache-2.0

# Builds the abarow logo SVGs from one geometry (64 grid) and the wordmark path (wordmark.json).
# usage (from the repository root): python kaynak/build.py .
import json, math, os, sys

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
COOL, WARM = "#1b93b5", "#b5742f"      # code (A, arrow) / coffee (cup)
INK_LIGHT, INK_DARK = "#16181d", "#e7e9ec"

# The mug (64 grid): straight walls, rounded bottom, D handle. Its top edge (y 32) is the A's crossbar.
MUG = "M11.5 32 H46.5 V54 A6.5 6.5 0 0 1 40 60.5 H18 A6.5 6.5 0 0 1 11.5 54 Z"
HANDLE = "M46.5 37 H50.5 A5.75 5.75 0 0 1 56.25 42.75 V48.25 A5.75 5.75 0 0 1 50.5 54 H46.5"
MUG_TOP, MUG_BOTTOM = 32, 60.5
# A (arrow): apex (29, 13), feet 10.6 to either side, 34 lower
A_PATH, A_APEX_Y, A_DX, A_DY = "M18.4 47 L29 13 L39.6 47", 13, 10.6, 34
A_STROKE, MUG_STROKE = 3, 3
FAV_A_STROKE, FAV_MUG_STROKE = 4.5, 4.5   # favicon: thicker, so 16-32 px stays visible

def strokes(favicon):
    return (FAV_A_STROKE, FAV_MUG_STROKE) if favicon else (A_STROKE, MUG_STROKE)

def bounds(favicon=False):
    """Ink box of the mark: the A's mitred tip is the top, the mug's outer edges the rest."""
    wa, wc = strokes(favicon)
    tip = A_APEX_Y - (wa / 2) / math.sin(math.atan(A_DX / A_DY))
    return 11.5 - wc / 2, tip, 56.25 + wc / 2, MUG_BOTTOM + wc / 2

def square(favicon=False, margin=4.5):
    x0, y0, x1, y1 = bounds(favicon)
    size = max(x1 - x0, y1 - y0) + 2 * margin
    return f"{(x0 + x1 - size) / 2:.2f} {(y0 + y1 - size) / 2:.2f} {size:.2f} {size:.2f}"

def mark(favicon=False, mono=None):
    """The A (arrow) dipping into the mug."""
    a = A_PATH
    wa, wc = strokes(favicon)
    ca, cc = (mono, mono) if mono else (COOL, WARM)
    return (f'<g fill="none" stroke="{cc}" stroke-width="{wc}" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="{MUG}"/><path d="{HANDLE}"/></g>'
            f'<g fill="none" stroke="{ca}" stroke-width="{wa}" stroke-linecap="round" stroke-linejoin="miter" stroke-miterlimit="6">'
            f'<path d="{a}"/></g>')

HEAD = '<!-- Copyright 2026 Mehmet ERGULCU and the abarow contributors\n     SPDX-License-Identifier: Apache-2.0 -->\n'

def svg(viewbox, body, title, w=None, h=None):
    size = f' width="{w}" height="{h}"' if w else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}"{size} role="img" aria-label="{title}">\n'
            f'{HEAD}<title>{title}</title>\n{body}\n</svg>\n')

def write(name, text):
    open(os.path.join(out, name), "w", encoding="utf-8", newline="\n").write(text)

# the mark, centred in a square; the favicon with a tighter margin so it fills the tab icon
MARK_VB = square()
FAV_VB = square(favicon=True, margin=1)
write("abarow-isaret.svg", svg(MARK_VB, mark(), "abarow"))
write("abarow-isaret-tek-renk.svg", svg(MARK_VB, mark(mono="currentColor"), "abarow"))
write("favicon.svg", svg(FAV_VB, mark(favicon=True), "abarow"))

# lockup: wordmark x-height = mug's top edge, baseline = mug's bottom edge (outer edges of the stroke)
wm = json.load(open(os.path.join(os.path.dirname(__file__), "wordmark.json")))
x0, _, x1, _ = wm["bounds"]
top, base = MUG_TOP - MUG_STROKE / 2, MUG_BOTTOM + MUG_STROKE / 2
s = (base - top) / wm["xHeight"]
TEXT_X = 71
tx = TEXT_X - x0 * s
word = lambda color: f'<path fill="{color}" transform="translate({tx:.2f} {base}) scale({s:.5f})" d="{wm["d"]}"/>'
right = TEXT_X + (x1 - x0) * s
_, tip, _, _ = bounds()
LOCK_VB = f"8 {tip - 1.5:.2f} {right + 1.5 - 8:.1f} {base + 1.5 - (tip - 1.5):.2f}"
write("abarow-logo-acik-zemin.svg", svg(LOCK_VB, mark() + word(INK_LIGHT), "abarow"))
write("abarow-logo-koyu-zemin.svg", svg(LOCK_VB, mark() + word(INK_DARK), "abarow"))
write("abarow-logo-tek-renk.svg", svg(LOCK_VB, mark(mono="currentColor") + word("currentColor"), "abarow"))
print("lockup viewBox", LOCK_VB)

# preview page (logo/index.html)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "preview.py"), encoding="utf-8").read())
