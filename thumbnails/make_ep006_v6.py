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
from kit02 import Char, INK, WHITE, hexc, rgba, fillstroke, mix, line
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
    # instead of a planet: the robots' own language rising from the crowd into the sky (the episode's neuralese)
    import scenes_ep006 as S
    for k in range(0):
        gx, gy = rnd.uniform(560, 1900), rnd.uniform(60, 900)
        if 700 < gx < 1820 and 300 < gy < 860:
            continue                                         # keep the text clean
        S.glyph(c, k % 5, gx, gy, rnd.uniform(10, 22), (hexc("3DFFB0"), hexc("FFE03A"), WHITE)[k % 3])
    # the dawn of 2027 rising early over the robot army: a giant red-orange sun on the horizon
    sx, sy, sr = 1230, 1010, 520
    c.rectangle(0, 0, 1920, 1080); radial(c, sx, sy, sr * 1.9, [(0, hexc("FF8A3D"), 0.75), (0.6, hexc("FF3D8B"), 0.25), (1, hexc("FF3D8B"), 0)]); c.fill()
    for k in range(24):
        a = math.pi + k * math.pi / 23
        c.new_path(); c.move_to(sx, sy)
        c.line_to(sx + 2200 * math.cos(a - 0.03), sy + 2200 * math.sin(a - 0.03))
        c.line_to(sx + 2200 * math.cos(a + 0.03), sy + 2200 * math.sin(a + 0.03)); c.close_path()
        rgba(c, hexc("FFD36B"), 0.16); c.fill()
    c.new_path(); c.arc(sx, sy, sr, math.pi, 2 * math.pi); c.close_path()
    radial(c, sx, sy, sr, [(0, hexc("FFB347"), 1), (1, hexc("FF4F5E"), 1)]); c.fill()
    for k in range(5):                                       # retro stripes through the sun
        yy = sy - 60 - k * 70
        c.rectangle(sx - sr, yy, 2 * sr, 10 + k * 3); rgba(c, hexc("C23CFF"), 0.55); c.fill()
    # the horizon: an army of humanoid robots standing shoulder to shoulder, eyes lit, looking up
    c.rectangle(0, 0, 1920, 1080); radial(c, 1100, 1080, 900, [(0, hexc("3DFFB0"), 0.45), (1, hexc("3DFFB0"), 0)]); c.fill()
    for row, (y, sz, gap, n) in enumerate(((1000, 0.3, 70, 30), (1060, 0.42, 96, 22), (1130, 0.55, 124, 17))):
        off = (row % 2) * gap / 2
        shade = (hexc("8C95C9"), hexc("B6BEE6"), hexc("DDE2F7"))[row]
        for k in range(n):
            humanoid(c, -30 + off + k * gap + rnd.uniform(-6, 6), y + rnd.uniform(-8, 8), sz, shade,
                     talk=rnd.random() < 0.3, seed=row * 50 + k)


def humanoid(c, x, y, s, body, talk=False, seed=0):
    """Front-facing humanoid robot, feet at (x, y): visor with two glowing eyes, a mouth grille, arms at its sides."""
    c.save(); c.translate(x, y); c.scale(s, s)
    for lx in (-28, 28):                                   # legs
        rrect(c, lx - 16, -170, 32, 170, 12); fillstroke(c, mix(body, INK, 0.25), 7)
    for ax in (-1, 1):                                     # arms resting at the sides
        rrect(c, ax * 74 - 15, -330, 30, 150, 14); fillstroke(c, mix(body, INK, 0.15), 7)
        c.new_path(); c.arc(ax * 74, -172, 17, 0, 2 * math.pi); fillstroke(c, mix(body, INK, 0.3), 6)
    rrect(c, -62, -350, 124, 190, 30); fillstroke(c, body, 8)        # torso
    c.new_path(); c.arc(0, -280, 16, 0, 2 * math.pi); fillstroke(c, hexc("3DFFE0"), 5)
    rrect(c, -14, -385, 28, 40, 8); fillstroke(c, mix(body, INK, 0.3), 6)  # neck
    rrect(c, -58, -500, 116, 120, 40); fillstroke(c, body, 8)        # head
    rrect(c, -44, -470, 88, 40, 18); fillstroke(c, hexc("120A2E"), 5)  # visor
    for ex in (-20, 20):
        c.new_path(); c.arc(ex, -450, 9, 0, 2 * math.pi); rgba(c, hexc("3DFFB0")); c.fill()
    if talk:                                               # mouth, open (talking)
        c.new_path(); c.save(); c.translate(0, -405); c.scale(1, 0.55); c.arc(0, 0, 16, 0, 2 * math.pi); c.restore()
        fillstroke(c, hexc("120A2E"), 4)
    else:                                                  # mouth grille, closed
        line(c, [(-18, -407), (18, -407)], 7, hexc("120A2E"))
    c.new_path(); c.move_to(0, -500); c.line_to(0, -530); c.set_line_width(6); rgba(c, INK); c.stroke()
    c.new_path(); c.arc(0, -536, 9, 0, 2 * math.pi); fillstroke(c, hexc("FF4FC8"), 4)
    c.restore()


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
            words(c, [("2027", YEL)], 1230, 540, 470, 1000)
            words(c, [("CAME", WHITE), ("EARLY.", WHITE)], 1230, 805, 240, 1000)
        p = os.path.join(OUT, f"ep006_thumb_{name}.png"); s.write_to_png(p); paths.append(p)
    prev = cairo.ImageSurface(cairo.FORMAT_RGB24, 650 + 10 + 330, 380)
    pc = cairo.Context(prev); pc.set_source_rgb(0.06, 0.06, 0.07); pc.paint()
    for i, p in enumerate(paths):
        im = cairo.ImageSurface.create_from_png(p)
        pc.save(); pc.translate(10 + i * 650, 10); pc.scale(0.5, 0.5); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
        pc.save(); pc.translate(660, 10); pc.scale(0.25, 0.25); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
    prev.write_to_png(os.path.join(OUT, "preview.png"))
