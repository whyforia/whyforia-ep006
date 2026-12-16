"""ep006 thumbnails v2 (16 Dec 2026, after research on what wins right now for AI 2027 / 'AI language' videos).
Measured on YouTube: CNN 'AI agents communicating in a language we don't understand' 4.9M in 7 days; DOAC 'We Have
18 Months Left' 10.2M; TheAIGRID '"WE CAN'T READ IT."' 180k in 5 days (so our old A1 text is already taken);
'WAIT, WE ARE ALL AI?' 5.1M (three glowing phones talking). Winners: one scared face + a short scary claim, or the
AIs themselves talking. Ours must be different: the fact only we have is the title's answer, A YEAR EARLY.
People = kit02 (mouths), AIs = kit27 agents with mouths. Writes thumbnails/v2/*.png + preview."""
import math, os, sys, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "graphics", "motion"))
os.environ.setdefault("WHY_SCALE", "1")
import cairo
from engine import text, rrect, text_width
from kit02 import Char, INK, WHITE, hexc, mix, line, fillstroke, rgba, grad, glowc
from kit27 import agent, calendar_page, AI, ALARM
import scenes_ep006 as S

OUT = os.path.join(os.path.dirname(__file__), "v2"); os.makedirs(OUT, exist_ok=True)
W, H, T = 1920, 1080, 1.3
YEL = hexc("FFE03A")
NORA = Char("scientist", seed=3, skin=hexc("8A5A3C"), body=hexc("5B7FE0"), collar=hexc("C9D8FF"))


def canvas():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1280, 720); c = cairo.Context(s); c.scale(1280 / W, 1280 / W); return s, c


def ink_text(c, s, x, y, size, col, ink=16, align="left"):
    for k in range(20):
        a = k * math.pi / 10
        text(c, s, x + 10 + ink * math.cos(a), y + 12 + ink * math.sin(a), hexc("000000"), align=align, face="Bebas Neue", size=size, bold=False)
    for k in range(20):
        a = k * math.pi / 10
        text(c, s, x + ink * math.cos(a), y + ink * math.sin(a), INK, align=align, face="Bebas Neue", size=size, bold=False)
    text(c, s, x, y, col, align=align, face="Bebas Neue", size=size, bold=False)


def words(c, parts, x, y, size, maxw):
    ws = [text_width(c, w, "Bebas Neue", size, False) for w, _ in parts]
    gap = size * 0.22; tot = sum(ws) + gap * (len(ws) - 1)
    if tot > maxw:
        return words(c, parts, x, y, size * maxw / tot, maxw)
    xx = x - tot / 2
    for (w, col), wd in zip(parts, ws):
        ink_text(c, w, xx, y, size, col); xx += wd + gap


def rays(c, x, y, col, a=0.12, n=18):
    for k in range(n):
        a0 = k * 2 * math.pi / n
        c.new_path(); c.move_to(x, y)
        c.line_to(x + 3000 * math.cos(a0), y + 3000 * math.sin(a0))
        c.line_to(x + 3000 * math.cos(a0 + math.pi / n), y + 3000 * math.sin(a0 + math.pi / n))
        c.close_path(); rgba(c, col, a); c.fill()


def big(c, ch, x, y, s, **kw):
    c.save(); c.translate(x, y); c.scale(s, s); ch.draw(c, T, 0, 0, **kw); c.restore()


def scene_early(c):
    """Nora huge and shocked; the 2027 page tears away and 2026 is underneath."""
    grad(c, hexc("FF5E5E"), hexc("B0124A")); rays(c, 1300, 560, WHITE, 0.11)
    calendar_page(c, T, 1130, 660, "It's already", 2026, scale=1.15, col=ALARM)
    calendar_page(c, T, 1480, 520, "AI 2027 said", 2027, tear=0.45, scale=0.85, col=hexc("2A9D8F"))
    big(c, NORA, 470, 2680, 3.7, facing=1, action="idle", look=(1, -0.2), mouth="open", brow="up", fear=0.7)


def scene_swarm(c):
    """1,200 agents around one glowing board; Nora huge in front, scared."""
    grad(c, hexc("3A2A9A"), hexc("120F2E")); rays(c, 1300, 520, AI, 0.07)
    rnd = random.Random(4)
    for k in range(70):
        x, y = rnd.uniform(820, 1900), rnd.uniform(380, 1080)
        agent(c, T + k, 3, x, y, rnd.uniform(0.16, 0.3), seed=k, talk=1.0 if k % 3 == 0 else 0.0)
    rrect(c, 1080, 420, 620, 300, 24); fillstroke(c, hexc("1E2140"), 10)
    for i, s_ in enumerate(("zz HOLD", "zz VETO", "zz STOP")):
        text(c, s_, 1130, 510 + i * 80, AI, face="Space Mono", size=60, bold=True)
    big(c, NORA, 430, 2680, 3.7, facing=1, action="idle", look=(1, -0.1), mouth="open", brow="up", fear=0.8)


def scene_talk(c):
    """Two AIs talking to each other in symbols, close up, mouths open."""
    grad(c, hexc("49D7FF"), hexc("6A2BE0")); rays(c, 960, 620, WHITE, 0.12)
    agent(c, T, 3, 480, 800, 2.3, look=(1, -0.2), seed=1, talk=1.0)
    agent(c, T + 0.3, 3, 1440, 800, 2.3, look=(-1, -0.2), seed=2, talk=1.0)
    S.glyph_bubble(c, T, 640, 430, 520, 200, 3, 0.0, tail=1, shimmer=0)
    S.glyph_bubble(c, T, 1290, 470, 520, 200, 8, 0.0, tail=-1, shimmer=0)


SETS = [
    ("A_year_early", scene_early, [("A", WHITE), ("YEAR", WHITE), ("EARLY.", YEL)], (1330, 230), 230, 1100),
    ("B_1200_ais", scene_swarm, [("1,200", YEL), ("AGENTS.", WHITE), ("ONE", WHITE), ("PLAN.", YEL)], (1330, 250), 220, 1100),
    ("C_no_words", scene_talk, [("THEY", WHITE), ("STOPPED", WHITE), ("USING", WHITE), ("WORDS.", YEL)], (960, 200), 200, 1750),
]
if __name__ == "__main__":
    paths = []
    for name, scene, parts, (x, y), size, mw in SETS:
        s, c = canvas(); scene(c); words(c, parts, x, y, size, mw)
        p = os.path.join(OUT, f"ep006_thumb_{name}.png"); s.write_to_png(p); paths.append(p)
    prev = cairo.ImageSurface(cairo.FORMAT_RGB24, 3 * 650 + 10, 590)
    pc = cairo.Context(prev); pc.set_source_rgb(0.06, 0.06, 0.07); pc.paint()
    for i, p in enumerate(paths):
        im = cairo.ImageSurface.create_from_png(p)
        pc.save(); pc.translate(10 + i * 650, 10); pc.scale(0.5, 0.5); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
        pc.save(); pc.translate(10 + i * 650, 390); pc.scale(0.25, 0.25); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
    prev.write_to_png(os.path.join(OUT, "preview.png"))
