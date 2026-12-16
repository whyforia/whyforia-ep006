# Text-in-box audit (owner, 16 Dec 2026: "texts must not come out of their box").
# For every text drawn, the smallest rounded box drawn before it in the same frame that contains the text's
# centre is its box; any text sticking out of that box by more than 3 px is reported.
# usage: python3 scripts/audit_text_boxes.py graphics/motion scenes_epNNN <shot list from epNNN.py --list>
import sys, os, re, collections, importlib
MOT = sys.argv[1]; sys.path.insert(0, MOT)
os.environ['WHY_SCALE'] = '1'
import cairo, engine, kit27, kit02
from engine import font as _font
S = importlib.import_module(sys.argv[2])
RECTS, BAD = [], []
real_rrect = engine.rrect
def rrect(ctx, x, y, w, h, r=0, *a, **k):
    if abs(w) > 20 and abs(h) > 20:
        pts = [ctx.user_to_device(px, py) for px, py in ((x, y), (x + w, y), (x, y + h), (x + w, y + h))]
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        RECTS.append((min(xs), min(ys), max(xs), max(ys)))
    return real_rrect(ctx, x, y, w, h, r, *a, **k)
for m in (S, kit27, kit02):
    if hasattr(m, 'rrect'): m.rrect = rrect
def check(s, box):
    x0, y0, x1, y1 = box
    if x1 - x0 < 6: return
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    cands = [r for r in RECTS if r[0] <= cx <= r[2] and r[1] <= cy <= r[3]]
    if not cands: return
    r = min(cands, key=lambda r: (r[2] - r[0]) * (r[3] - r[1]))
    over = max(r[0] - x0, x1 - r[2], r[1] - y0, y1 - r[3])
    if over > 3: BAD.append((s, round(over)))
def wrap_text(real):
    def text(ctx, s, x, y, *a, align="left", face=None, size=60, **k):
        w = real(ctx, s, x, y, *a, align=align, face=face or engine.HEAD, size=size, **k)
        if s.strip() and w:
            x0 = x - (w / 2 if align == "center" else (w if align == "right" else 0))
            pts = [ctx.user_to_device(px, py) for px, py in ((x0, y - size * 0.7), (x0 + w, y + size * 0.1))]
            check(s, (pts[0][0], pts[0][1], pts[1][0], pts[1][1]))
        return w
    return text
for m in (S, kit27, kit02):
    if hasattr(m, 'text'): m.text = wrap_text(m.text)
real_big = S.big
def big(ctx, t, s, x, y, size=150, *a, **k):
    real_big(ctx, t, s, x, y, size, *a, **k)
    at = k.get('at', a[1] if len(a) > 1 else 0.0)
    if t < at + 0.45: return
    _font(ctx, "Bebas Neue", size, False, False)
    w = ctx.text_extents(s).x_advance
    align = k.get('align', 'center')
    x0 = x - (w / 2 if align == "center" else (w if align == "right" else 0))
    p0 = ctx.user_to_device(x0, y - size * 0.72); p1 = ctx.user_to_device(x0 + w, y + size * 0.05)
    check(s, (p0[0], p0[1], p1[0], p1[1]))
S.big = big
durs = collections.defaultdict(float)
for ln in open(sys.argv[3]):
    m = re.match(r'\s*([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+(\w+)/(\d+)', ln)
    if m: durs[(m.group(4), int(m.group(5)))] += float(m.group(3))
out = set()
for key, fn in S.SHOTS.items():
    d = durs.get(key, 4.0)
    for t in [i * d / 6 for i in range(7)]:
        RECTS.clear(); BAD.clear()
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); c = cairo.Context(surf)
        fn(c, t, d)
        for b in BAD: out.add((key, b[0], b[1]))
for o in sorted(out): print("OUT OF BOX", o)
print(len(out), "problems")
