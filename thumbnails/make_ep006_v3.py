"""ep006 thumbnails v3 (16 Dec 2026, owner: v2 not clickable; research again).
What the animated AI winners do (measured 16 Dec): ONE huge image filling the frame, extreme close-up, glowing,
radial burst, 2-3 word threat line. Kurzgesagt 'WE LOST CONTROL' (giant burning AI eye) 25M; '100% AI' extreme
close-up face 10.8M; 'SUPERINTELLIGENCE' glowing figure; Species 'It begins.' 5.3M; Rational Animations
'EMERGENCY VIDEO' 612k in 3 days. Ours had small characters, a busy scene and a calm palette.
v3: the AI's eye, huge, glowing, with the invented symbols pouring out of the pupil."""
import math, os, sys, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "graphics", "motion"))
os.environ.setdefault("WHY_SCALE", "1")
import cairo
from engine import text, text_width
from kit02 import INK, WHITE, hexc, rgba
import scenes_ep006 as S
from make_ep006_v2 import ink_text, words

OUT = os.path.join(os.path.dirname(__file__), "v3"); os.makedirs(OUT, exist_ok=True)
W, H = 1920, 1080
YEL = hexc("FFE03A")


def radial(c, x, y, r, stops):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    for o, col, a in stops:
        g.add_color_stop_rgba(o, *col, a)
    c.set_source(g)


def eye_scene(c, ex=960, ey=650, R=420, iris=(hexc("3DFFB0"), hexc("0B7A5C")), burst=hexc("FF5A1F"), glyphs=True):
    # background: deep night with a hot radial burst behind the eye
    c.rectangle(0, 0, W, H); radial(c, ex, ey, 1500, [(0, hexc("3A0D1A"), 1), (1, hexc("07070F"), 1)]); c.fill()
    rnd = random.Random(5)
    for k in range(64):
        a = k * 2 * math.pi / 64 + rnd.uniform(-0.03, 0.03)
        r0, r1 = R * 1.05, R * rnd.uniform(1.6, 3.4)
        c.new_path(); c.move_to(ex + r0 * math.cos(a), ey + r0 * 0.62 * math.sin(a))
        c.line_to(ex + r1 * math.cos(a), ey + r1 * 0.75 * math.sin(a))
        c.set_line_width(rnd.uniform(4, 14)); rgba(c, burst if k % 3 else YEL, rnd.uniform(0.35, 0.8)); c.stroke()
    c.rectangle(0, 0, W, H); radial(c, ex, ey, R * 2.0, [(0, burst, 0.55), (0.5, burst, 0.18), (1, burst, 0)]); c.fill()
    # eye (almond)
    def almond():
        c.new_path(); c.move_to(ex - R * 1.45, ey)
        c.curve_to(ex - R * 0.7, ey - R * 0.95, ex + R * 0.7, ey - R * 0.95, ex + R * 1.45, ey)
        c.curve_to(ex + R * 0.7, ey + R * 0.95, ex - R * 0.7, ey + R * 0.95, ex - R * 1.45, ey); c.close_path()
    almond(); radial(c, ex, ey, R * 1.4, [(0, hexc("FFFFFF"), 1), (0.8, hexc("FFD9C9"), 1), (1, hexc("E8836A"), 1)]); c.fill_preserve()
    c.set_line_width(22); rgba(c, INK); c.stroke()
    c.save(); almond(); c.clip()
    for k in range(14):                                   # red veins
        a = rnd.uniform(0, 2 * math.pi); r = R * rnd.uniform(1.0, 1.4)
        c.new_path(); c.move_to(ex + r * math.cos(a), ey + r * 0.6 * math.sin(a))
        c.curve_to(ex + r * 0.85 * math.cos(a + 0.1), ey + r * 0.5 * math.sin(a + 0.1), ex + r * 0.75 * math.cos(a - 0.08),
                   ey + r * 0.45 * math.sin(a - 0.08), ex + R * 0.66 * math.cos(a), ey + R * 0.66 * math.sin(a))
        c.set_line_width(4); rgba(c, hexc("D6293E"), 0.7); c.stroke()
    ri = R * 0.7
    c.new_path(); c.arc(ex, ey, ri, 0, 2 * math.pi)
    radial(c, ex, ey, ri, [(0, iris[0], 1), (0.55, iris[0], 1), (1, iris[1], 1)]); c.fill_preserve()
    c.set_line_width(14); rgba(c, INK); c.stroke()
    for k in range(40):                                   # circuit-like iris fibres
        a = k * 2 * math.pi / 40
        c.new_path(); c.move_to(ex + ri * 0.35 * math.cos(a), ey + ri * 0.35 * math.sin(a))
        c.line_to(ex + ri * 0.62 * math.cos(a), ey + ri * 0.62 * math.sin(a))
        c.line_to(ex + ri * 0.62 * math.cos(a + 0.05), ey + ri * 0.62 * math.sin(a + 0.05))
        c.line_to(ex + ri * 0.92 * math.cos(a + 0.05), ey + ri * 0.92 * math.sin(a + 0.05))
        c.set_line_width(4); rgba(c, hexc("063D2F"), 0.55); c.stroke()
    c.new_path(); c.save(); c.translate(ex, ey); c.scale(0.32, 1); c.arc(0, 0, ri * 0.62, 0, 2 * math.pi); c.restore()
    rgba(c, hexc("05080A")); c.fill()                       # slit pupil
    c.new_path(); c.arc(ex - ri * 0.38, ey - ri * 0.4, ri * 0.16, 0, 2 * math.pi); rgba(c, WHITE, 0.9); c.fill()
    c.restore()
    if glyphs:                                             # the invented language pouring out of the pupil
        for k in range(26):
            a = -math.pi * 0.95 + k * 0.23 + rnd.uniform(-0.1, 0.1)
            d = R * rnd.uniform(1.15, 2.6)
            gx, gy = ex + d * math.cos(a) * 1.15, ey + d * math.sin(a) * 0.8
            if gy < 300: continue                               # keep the text zone clean
            sz = rnd.uniform(20, 46) * (d / R)
            rgba(c, hexc("000000"), 0.5); S.glyph(c, k % 5, gx + 5, gy + 5, sz, hexc("000000"))
            S.glyph(c, k % 5, gx, gy, sz, (hexc("3DFFB0"), YEL, WHITE)[k % 3])


SETS = [
    ("F1_2027_came_early", dict(), [("2027", YEL), ("CAME", WHITE), ("EARLY.", WHITE)]),
    ("F2_it_predicted_this", dict(), [("IT", WHITE), ("PREDICTED", WHITE), ("THIS.", YEL)]),
    ("F3_2027_is_here_red", dict(iris=(hexc("FF3D57"), hexc("7A0A1E")), burst=hexc("FF2E7A")), [("2027", YEL), ("IS", WHITE), ("ALREADY", WHITE), ("HERE.", WHITE)]),
]
if __name__ == "__main__":
    from make_ep006_v2 import canvas
    paths = []
    for name, kw, parts in SETS:
        s, c = canvas(); eye_scene(c, **kw); words(c, parts, 960, 225, 250, 1700)
        p = os.path.join(OUT, f"ep006_thumb_{name}.png"); s.write_to_png(p); paths.append(p)
    prev = cairo.ImageSurface(cairo.FORMAT_RGB24, 3 * 650 + 10, 590)
    pc = cairo.Context(prev); pc.set_source_rgb(0.06, 0.06, 0.07); pc.paint()
    for i, p in enumerate(paths):
        im = cairo.ImageSurface.create_from_png(p)
        pc.save(); pc.translate(10 + i * 650, 10); pc.scale(0.5, 0.5); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
        pc.save(); pc.translate(10 + i * 650, 390); pc.scale(0.25, 0.25); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
    prev.write_to_png(os.path.join(OUT, "preview.png"))
