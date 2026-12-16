"""Ep. 006 thumbnail sketches (16 Dec 2026), drawn with the ep. 001 cast (kit27) so the sequel looks like part of the
series, but with the 15 Dec rules: bright saturated background, the line in quotes as huge text (white + one yellow
word), one big face with strong emotion, one big metaphor object, a full frame.
A1/A2 = same image, two texts (one-variable A/B); B = a different image."""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "graphics", "motion"))
os.environ.setdefault("WHY_SCALE", "1")
import cairo
from engine import text, text_width, rrect
from kit27 import INK, AI, ALARM, WHITE, hexc, glow, Person, agent, agent_swarm, fillstroke, line

OUT = os.path.join(HERE, "sketch")
os.makedirs(OUT, exist_ok=True)
W, H, T = 1920, 1080, 2.3
YEL = hexc("FFE03A")


def canvas():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1280, 720)
    c = cairo.Context(s); c.scale(1280 / W, 1280 / W)
    return s, c


def grad(c, top, bot):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()


def rays(c, x, y, a=0.12, n=18):
    for k in range(n):
        a0 = k * 2 * math.pi / n
        c.new_path(); c.move_to(x, y)
        c.line_to(x + 3000 * math.cos(a0), y + 3000 * math.sin(a0))
        c.line_to(x + 3000 * math.cos(a0 + math.pi / n), y + 3000 * math.sin(a0 + math.pi / n))
        c.close_path(); c.set_source_rgba(1, 1, 1, a); c.fill()


def ink_text(c, s, x, y, size, col, ink=16):
    for k in range(20):
        a = k * math.pi / 10
        text(c, s, x + 10 + ink * math.cos(a), y + 12 + ink * math.sin(a), hexc("000000"), align="left", face="Bebas Neue", size=size, bold=False)
    for k in range(20):
        a = k * math.pi / 10
        text(c, s, x + ink * math.cos(a), y + ink * math.sin(a), INK, align="left", face="Bebas Neue", size=size, bold=False)
    text(c, s, x, y, col, align="left", face="Bebas Neue", size=size, bold=False)


def quote(c, parts, x, y, size, maxw=1150):
    ws = [text_width(c, w, "Bebas Neue", size, False) for w, _ in parts]
    gap = size * 0.22
    total = sum(ws) + gap * (len(ws) - 1)
    if total > maxw:
        return quote(c, parts, x, y, size * maxw / total, maxw)
    xx = x - total / 2
    for (w, col), wd in zip(parts, ws):
        ink_text(c, w, xx, y, size, col); xx += wd + gap


def glyph_bubble(c, x, y, w, h, seed, tail=1):
    """A speech bubble full of made-up symbols: the 'language we can't read'."""
    rrect(c, x - w / 2, y - h / 2, w, h, 34)
    c.move_to(x + tail * w * 0.15, y + h / 2 - 2); c.line_to(x + tail * w * 0.32, y + h / 2 + 60); c.line_to(x + tail * w * 0.32 - tail * 70, y + h / 2 - 2)
    fillstroke(c, WHITE, 9)
    rnd = random.Random(seed)
    cols = (INK, hexc("7B3FF2"), hexc("E2367B"))
    for row in range(2):
        for k in range(5):
            gx = x - w / 2 + 50 + k * (w - 100) / 4.0
            gy = y - h / 4 + row * h / 2
            col = cols[rnd.randrange(3)]
            c.set_source_rgb(*col); c.set_line_width(9); c.new_path()
            kind = rnd.randrange(5)
            r = 20
            if kind == 0:
                c.arc(gx, gy, r, 0, 2 * math.pi); c.stroke(); c.new_path(); c.arc(gx, gy, 5, 0, 2 * math.pi); c.fill()
            elif kind == 1:
                c.move_to(gx - r, gy + r); c.line_to(gx, gy - r); c.line_to(gx + r, gy + r); c.stroke()
                c.move_to(gx - r * 0.6, gy + 4); c.line_to(gx + r * 0.6, gy + 4); c.stroke()
            elif kind == 2:
                c.move_to(gx - r, gy - r); c.line_to(gx + r, gy - r); c.line_to(gx - r, gy + r); c.line_to(gx + r, gy + r); c.stroke()
            elif kind == 3:
                c.arc(gx, gy, r, math.pi * 0.2, math.pi * 1.6); c.stroke(); c.new_path(); c.move_to(gx, gy - r - 8); c.line_to(gx, gy + r + 8); c.stroke()
            else:
                c.move_to(gx - r, gy); c.curve_to(gx - r / 2, gy - r * 1.4, gx + r / 2, gy + r * 1.4, gx + r, gy); c.stroke()
                c.new_path(); c.arc(gx + r, gy - r, 5, 0, 2 * math.pi); c.fill()


def scene_whisper(c):
    """Two AI agents talk in symbols above a scared human face who can't read it."""
    grad(c, hexc("49D7FF"), hexc("7B3FF2"))
    rays(c, 1350, 560)
    glow(c, 1350, 560, 700, WHITE, 0.25)
    agent(c, T, 3, 1060, 760, size=1.6, look=(1, -0.3), seed=1)
    agent(c, T, 3, 1700, 760, size=1.6, look=(-1, -0.3), seed=2)
    glyph_bubble(c, 1130, 470, 400, 180, 3, tail=1)
    glyph_bubble(c, 1640, 500, 400, 180, 8, tail=-1)
    Person("researcher", seed=3, scale=3.6).draw(c, T, 430, 2700, facing=1, action="idle",
                                                  look=(0.6, -0.4), fear=1.0, mouth="scream")


def scene_board(c):
    """B: a red message board crawling with hundreds of small agents; one big agent eye in front."""
    grad(c, hexc("FF6B5A"), hexc("B8123C"))
    rays(c, 1300, 560, 0.10)
    rrect(c, 680, 230, 1200, 760, 30); fillstroke(c, hexc("1E2140"), 12)
    rnd = random.Random(4)
    for r in range(8):
        for k in range(14):
            x = 740 + k * 80 + rnd.uniform(-6, 6); y = 300 + r * 84 + rnd.uniform(-6, 6)
            agent(c, T + k * 0.3 + r, 3 if rnd.random() < 0.7 else 2, x, y, size=0.32, look=(rnd.uniform(-1, 1), 0), seed=k + r * 20)
    text(c, "zz HOLD   zz VETO   zz STOP", 1280, 975, hexc("FFE03A"), align="center", face="Bebas Neue", size=54, bold=False)
    glow(c, 360, 640, 420, ALARM, 0.45)
    agent(c, T, 4, 340, 720, size=1.7, look=(1, -0.2), seed=9, alert=1.0)


VARIANTS = [
    ("A1_cant_read", scene_whisper, [("WE", WHITE), ("CAN'T", WHITE), ("READ", YEL), ("IT.", WHITE)]),
    ("A2_happening", scene_whisper, [("“IT'S", WHITE), ("HAPPENING.”", YEL)]),
    ("B_700_ais", scene_board, [("700", YEL), ("AGENTS.", WHITE), ("ONE", WHITE), ("PLAN.", YEL)]),
]

if __name__ == "__main__":
    paths = []
    for name, scene, parts in VARIANTS:
        s, c = canvas(); scene(c)
        quote(c, parts, 1300, 200, 220)
        p = os.path.join(OUT, f"ep006_thumb_{name}.png"); s.write_to_png(p); paths.append(p)
    prev = cairo.ImageSurface(cairo.FORMAT_RGB24, 3 * 650 + 10, 370 + 190)
    q = cairo.Context(prev); q.set_source_rgb(0.1, 0.1, 0.12); q.paint()
    for i, p in enumerate(paths):
        im = cairo.ImageSurface.create_from_png(p)
        q.save(); q.translate(10 + i * 650, 10); q.scale(0.5, 0.5); q.set_source_surface(im, 0, 0); q.paint(); q.restore()
        q.save(); q.translate(10 + i * 650, 380); q.scale(300 / 1280, 300 / 1280); q.set_source_surface(im, 0, 0); q.paint(); q.restore()
    prev.write_to_png(os.path.join(OUT, "ep006_sketch_preview.png"))
    print("ok")
