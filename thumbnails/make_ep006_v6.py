"""ep006 thumbnails v6 (16 Dec 2026): owner picked 'IT PREDICTED THIS.' + red display, asked to verify it is clickable.
Research (YouTube, 16 Dec): a near-copy of that idea, 'AI 2027 Predicted This Year — Here's What Came True' (book +
checklist, no face), has 306 views in 5 days; the winners on the same theme pair a FACE with a strong emotion or
claim: Simpsons 2027 'THIS IS TERRIFYING!' 419k/7 days, AI Revolution '2027 WE SOLVED INTELLIGENCE' 104k/18 h,
DOAC 'Too Late' 6M, Idiocracy 1.5M (face + the known artifact). And the thumbnail text should not repeat the title
(our title already says 'Predicted This'). v6: Nora's scared face huge + the red 2027 display, two texts."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "graphics", "motion"))
os.environ.setdefault("WHY_SCALE", "1")
import cairo
from engine import text, rrect
from kit02 import Char, INK, WHITE, hexc, rgba, fillstroke
from kit27 import ALARM
from make_ep006_v2 import canvas, words, big as bigc
from make_ep006_v5 import burst

OUT = os.path.join(os.path.dirname(__file__), "v6"); os.makedirs(OUT, exist_ok=True)
YEL = hexc("FFE03A")
NORA = Char("scientist", seed=3, skin=hexc("9A6644"), body=hexc("2E7BFF"), collar=hexc("DDE8FF"))


def display(c, x, y, s, year="2027"):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -600, -280, 1200, 560, 50); fillstroke(c, hexc("120A12"), 22)
    rrect(c, -550, -230, 1100, 460, 30); rgba(c, hexc("2A0710")); c.fill()
    for k in range(6):
        c.new_path(); c.arc(-540 + k * 210, -300, 26, 0, 2 * math.pi); fillstroke(c, ALARM if k % 2 else YEL, 8)
    text(c, year, 0, 180, hexc("FF3D57"), align="center", face="Space Mono", size=360, bold=True)
    c.new_path(); c.move_to(220, -230); c.line_to(160, -80); c.line_to(250, 0); c.line_to(190, 230)
    c.set_line_width(10); rgba(c, WHITE, 0.85); c.stroke()
    c.restore()


def alien_bg(c):
    """Bright alien sky: violet-to-teal nebula, two moons (one ringed), stars, glowing alien hills."""
    import random
    from make_ep006_v3 import radial
    g = cairo.LinearGradient(0, 0, 0, 1080)
    g.add_color_stop_rgb(0, *hexc("5B2BE0")); g.add_color_stop_rgb(0.55, *hexc("C23CFF")); g.add_color_stop_rgb(1, *hexc("1FE0C8"))
    c.rectangle(0, 0, 1920, 1080); c.set_source(g); c.fill()
    for (x, y, r, col, a) in ((1500, 300, 700, hexc("FF7AE6"), 0.45), (700, 700, 650, hexc("3DFFE0"), 0.35), (1200, 150, 500, hexc("FFE03A"), 0.25)):
        c.rectangle(0, 0, 1920, 1080); radial(c, x, y, r, [(0, col, a), (1, col, 0)]); c.fill()
    rnd = random.Random(7)
    for k in range(140):
        x, y, r = rnd.uniform(0, 1920), rnd.uniform(0, 760), rnd.uniform(1.5, 5)
        c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); rgba(c, WHITE, rnd.uniform(0.5, 1)); c.fill()
    # ringed planet
    px, py, pr = 1770, 200, 130
    c.new_path(); c.arc(px, py, pr, 0, 2 * math.pi)
    radial(c, px - 50, py - 50, pr * 1.4, [(0, hexc("FFD6F5"), 1), (1, hexc("FF4FC8"), 1)]); c.fill_preserve()
    c.set_line_width(10); rgba(c, INK); c.stroke()
    c.save(); c.translate(px, py); c.rotate(-0.35); c.scale(1, 0.26)
    c.new_path(); c.arc(0, 0, pr * 1.8, 0, 2 * math.pi); c.set_line_width(26); rgba(c, hexc("FFE03A"), 0.95); c.stroke()
    c.restore()
    c.new_path(); c.arc(1000, 110, 46, 0, 2 * math.pi); fillstroke(c, hexc("B8FFF0"), 8)
    # city blocks instead of hills: two rows of apartment buildings, lit windows, neon edges
    for k, (base, col, hmin, hmax) in enumerate(((1080, hexc("2A0F6B"), 150, 230), (1080, hexc("14063D"), 80, 150))):
        x = -40 + k * 70
        while x < 1960:
            w = rnd.uniform(120, 200); h = rnd.uniform(hmin, hmax)
            c.rectangle(x, base - h, w, h); rgba(c, col); c.fill_preserve()
            c.set_line_width(6); rgba(c, hexc("3DFFB0"), 0.85); c.stroke()
            for wy in range(int(base - h + 24), base - 20, 40):
                for wx in range(int(x + 18), int(x + w - 24), 34):
                    if rnd.random() < 0.55:
                        c.rectangle(wx, wy, 16, 20); rgba(c, (hexc("FFE03A"), hexc("3DFFE0"), hexc("FF8FE0"))[rnd.randrange(3)], 0.9); c.fill()
            x += w + rnd.uniform(6, 30)


def scene(c, year="2027"):
    alien_bg(c)
    if year:
        display(c, 1330, 690, 0.88, year)
    bigc(c, NORA, 420, 2700, 3.8, facing=1, action="idle", look=(1, -0.1), mouth="open", brow="up", fear=0.9)


SETS = [
    ("H4_2027_came_early", None, None),
]
if __name__ == "__main__":
    paths = []
    for name, year, parts in SETS:
        s, c = canvas(); scene(c, year)
        if parts:
            words(c, parts, 1250, 235, 270, 1260)
        else:   # two lines: the year huge, then the claim
            words(c, [("2027", YEL)], 1290, 560, 470, 1100)
            words(c, [("CAME", WHITE), ("EARLY.", WHITE)], 1290, 850, 250, 1100)
        p = os.path.join(OUT, f"ep006_thumb_{name}.png"); s.write_to_png(p); paths.append(p)
    prev = cairo.ImageSurface(cairo.FORMAT_RGB24, 650 + 10 + 330, 380)
    pc = cairo.Context(prev); pc.set_source_rgb(0.06, 0.06, 0.07); pc.paint()
    for i, p in enumerate(paths):
        im = cairo.ImageSurface.create_from_png(p)
        pc.save(); pc.translate(10 + i * 650, 10); pc.scale(0.5, 0.5); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
        pc.save(); pc.translate(660, 10); pc.scale(0.25, 0.25); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
    prev.write_to_png(os.path.join(OUT, "preview.png"))
