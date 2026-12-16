"""ep006 thumbnails v5 (16 Dec 2026, owner: the eye isn't clear, choose another graphic; text must keep 2027/prediction).
Same research rule: one huge object that fills the frame, hot burst behind, 2-4 words. Objects: the torn calendar
(the episode's key scene), Agent-4 / an AI face in extreme close-up talking in symbols, a red countdown display."""
import math, os, sys, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "graphics", "motion"))
os.environ.setdefault("WHY_SCALE", "1")
import cairo
from engine import text, rrect
from kit02 import INK, WHITE, hexc, rgba, fillstroke
from kit27 import agent, calendar_page, ALARM, AI
import scenes_ep006 as S
from make_ep006_v2 import canvas, words
from make_ep006_v3 import radial

OUT = os.path.join(os.path.dirname(__file__), "v5"); os.makedirs(OUT, exist_ok=True)
W, H, T = 1920, 1080, 1.3
YEL = hexc("FFE03A")


def burst(c, x, y, inner, outer, rays_col, n=56, seed=5):
    c.rectangle(0, 0, W, H); radial(c, x, y, 1500, [(0, inner, 1), (1, outer, 1)]); c.fill()
    rnd = random.Random(seed)
    for k in range(n):
        a = k * 2 * math.pi / n
        c.new_path(); c.move_to(x, y)
        c.line_to(x + 2600 * math.cos(a - 0.025), y + 2600 * math.sin(a - 0.025))
        c.line_to(x + 2600 * math.cos(a + 0.025), y + 2600 * math.sin(a + 0.025)); c.close_path()
        rgba(c, rays_col, rnd.uniform(0.10, 0.22)); c.fill()


def scene_calendar(c):
    burst(c, 1000, 680, hexc("FF6A3D"), hexc("5A0A1E"), YEL)
    calendar_page(c, T, 820, 700, "Today", 2026, scale=1.55, col=ALARM)   # the page that is up now
    calendar_page(c, T, 1300, 560, "AI 2027 said", 2027, tear=0.38, scale=1.4, col=hexc("2A9D8F"))


def scene_face(c):
    burst(c, 960, 700, hexc("2BD9A0"), hexc("06122A"), WHITE)
    agent(c, T, 3, 960, 760, 3.3, look=(0, -0.2), seed=1, talk=1.0)
    rnd = random.Random(3)
    for k in range(16):
        a = -math.pi * 0.15 + (k % 8) * 0.04 + (0.0 if k < 8 else math.pi + 0.3)
        d = 380 + (k // 2) * 40
        S.glyph(c, k % 5, 960 + d * math.cos(a) * (1 if k < 8 else -1), 980 - 40 * (k % 8), 30, (YEL, WHITE, AI)[k % 3])


def scene_countdown(c, year="2027"):
    burst(c, 960, 640, hexc("FF2E4D"), hexc("1A0410"), hexc("FFB0B0"))
    rrect(c, 360, 360, 1200, 560, 50); fillstroke(c, hexc("120A12"), 22)
    rrect(c, 410, 410, 1100, 460, 30); rgba(c, hexc("2A0710")); c.fill()
    for k in range(6):
        c.new_path(); c.arc(420 + k * 210, 340, 26, 0, 2 * math.pi); fillstroke(c, ALARM if k % 2 else YEL, 8)
    text(c, year, 960, 820, hexc("FF3D57"), align="center", face="Space Mono", size=360, bold=True)
    text(c, year, 960, 820, hexc("FFB3BE"), 0.35, align="center", face="Space Mono", size=360, bold=True)
    # crack
    c.new_path(); c.move_to(1180, 410); c.line_to(1120, 560); c.line_to(1210, 640); c.line_to(1150, 870)
    c.set_line_width(10); rgba(c, WHITE, 0.85); c.stroke()


SETS = [
    ("G1_calendar_came_early", scene_calendar, [("2027", YEL), ("CAME", WHITE), ("EARLY.", WHITE)]),
    ("G2_display_2026_came_early", lambda c: scene_countdown(c, "2026"), [("2027", YEL), ("CAME", WHITE), ("EARLY.", WHITE)]),
    ("G3_countdown_predicted", scene_countdown, [("IT", WHITE), ("PREDICTED", WHITE), ("THIS.", YEL)]),
]
if __name__ == "__main__":
    paths = []
    for name, scene, parts in SETS:
        s, c = canvas(); scene(c); words(c, parts, 960, 225, 250, 1700)
        p = os.path.join(OUT, f"ep006_thumb_{name}.png"); s.write_to_png(p); paths.append(p)
    prev = cairo.ImageSurface(cairo.FORMAT_RGB24, 3 * 650 + 10, 590)
    pc = cairo.Context(prev); pc.set_source_rgb(0.06, 0.06, 0.07); pc.paint()
    for i, p in enumerate(paths):
        im = cairo.ImageSurface.create_from_png(p)
        pc.save(); pc.translate(10 + i * 650, 10); pc.scale(0.5, 0.5); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
        pc.save(); pc.translate(10 + i * 650, 390); pc.scale(0.25, 0.25); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
    prev.write_to_png(os.path.join(OUT, "preview.png"))
