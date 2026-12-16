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
NORA = Char("scientist", seed=3, skin=hexc("8A5A3C"), body=hexc("5B7FE0"), collar=hexc("C9D8FF"))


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


def scene(c):
    burst(c, 1300, 640, hexc("FF2E4D"), hexc("1A0410"), hexc("FFB0B0"))
    display(c, 1330, 690, 0.88)
    bigc(c, NORA, 420, 2700, 3.8, facing=1, action="idle", look=(1, -0.1), mouth="open", brow="up", fear=0.9)


SETS = [
    ("H1_it_predicted_this", [("IT", WHITE), ("PREDICTED", WHITE), ("THIS.", YEL)]),
    ("H2_already_here", [("IT'S", WHITE), ("ALREADY", WHITE), ("HERE.", YEL)]),
]
if __name__ == "__main__":
    paths = []
    for name, parts in SETS:
        s, c = canvas(); scene(c); words(c, parts, 1230, 215, 220, 1180)
        p = os.path.join(OUT, f"ep006_thumb_{name}.png"); s.write_to_png(p); paths.append(p)
    prev = cairo.ImageSurface(cairo.FORMAT_RGB24, 2 * 650 + 10, 590)
    pc = cairo.Context(prev); pc.set_source_rgb(0.06, 0.06, 0.07); pc.paint()
    for i, p in enumerate(paths):
        im = cairo.ImageSurface.create_from_png(p)
        pc.save(); pc.translate(10 + i * 650, 10); pc.scale(0.5, 0.5); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
        pc.save(); pc.translate(10 + i * 650, 390); pc.scale(0.25, 0.25); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
    prev.write_to_png(os.path.join(OUT, "preview.png"))
