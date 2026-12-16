"""Whyforia ep. 006 (AI 2027 Predicted This. It's Already Happening.) — every shot, keyed by line + piece.

The sequel to ep. 001: same AIs (kit27 agents, Agent-4 monolith), same look, brighter colours (15 Dec rules).
Fixed character of the episode: Nora, the researcher from thumbnail A1 (Person 'researcher', seed 3).
Central visual metaphor (plans/ep006-visual.md): speech bubbles. Human language = bubbles with words;
neuralese = bubbles with invented glyphs. The film moves from words to glyphs and ends back on words.
Rules: no shot over 5 s, every cut a new drawing, characters always moving, anything that travels faces where it
goes, nothing over faces, big text light with a thick dark contour, no real logos, no sources on screen.
"""
import math
import random

from engine import W, H, rgba, text, rrect, clamp, ease_in_out, ease_out
from engine import font as _font
from kit27 import (INK, WHITE, AI, AI_DIM, ALARM, GOLD, US, TAU, hexc, mix, pal, line, circle, ellipse, fillstroke,
                   glow, noise1, pop, cam, sky, clouds, ground, room, datacenter_bg, void, city, Person, walk, agent,
                   agent_swarm, building, server_rack, calendar_page, laptop, code_screen, newspaper, chart_up,
                   drone, robot_worker, walk_robot)
import kit02
from kit02 import Char, walk as walk2, laptop as laptop2, chair, card, bubble

SHOTS = {}

# Word timings of the narration (from the mix timeline): on-screen words appear exactly when they are SAID.
import json as _json, os as _os
try:
    _TL = _json.load(open(_os.path.join(_os.path.dirname(__file__), "ep006_full.timeline.json")))
    _WORDS = {l["id"]: [(w[0].lower().strip(".,?!:;"), w[1] - l["start"]) for w in l.get("words", [])] for l in _TL["lines"]}
except Exception:
    _WORDS = {}


def said(lid, word, n=0, default=0.0):
    """Seconds from the line's start to the n-th time `word` is spoken (piece 0 of the line)."""
    alts = (word,) if isinstance(word, str) else word
    hits = [t for w, t in _WORDS.get(lid, []) if any(w.startswith(a) for a in alts)]
    return hits[n] if len(hits) > n else default


def shot(lid, part=0):
    def deco(fn):
        SHOTS[(lid, part)] = fn
        return fn
    return deco


# People = kit02 figures (owner, 16 Dec 2026): every face has a mouth, elbows only bend forward, walking is
# locked to the ground (stride), arms rest at the sides unless the person is really doing something.
SKIN = Char.SKINS
NORA = Char("scientist", seed=3, skin=hexc("8A5A3C"), body=hexc("5B7FE0"), collar=hexc("C9D8FF"))
NORA_BIG = Char("scientist", seed=3, skin=hexc("8A5A3C"), body=hexc("5B7FE0"), collar=hexc("C9D8FF"), scale=2.6)
BOSS = Char("banker", seed=1, skin=SKIN[4], tie=hexc("2A9D8F"))
INV = [Char("man", seed=40, skin=SKIN[0], body=hexc("3D5A80")),
       Char("woman", seed=41, skin=SKIN[2], body=hexc("E76F51")),
       Char("man", seed=42, skin=SKIN[3], body=hexc("6A4C93"), glasses=True, hair_style="short")]
EXEC = Char("banker", seed=12, skin=SKIN[1], body=hexc("3D5A80"))
EXEC2 = Char("banker", seed=14, skin=SKIN[2], body=hexc("4A5568"), tie=GOLD, hair=hexc("3A3A44"))
FUT = Char("man", seed=20, skin=SKIN[0], body=hexc("2A9D8F"), glasses=True)   # the AI 2027 authors' stand-in
CROWD = [Char(k, seed=60 + i, skin=SKIN[i % 5]) for i, k in
         enumerate(("man", "woman", "juror", "woman", "man", "barista"))]
SEATS = []      # seat surfaces drawn this frame (device coords), checked by scripts/audit_frames.py ("FLOAT")


def register_seat(ctx, x0, x1, y):
    a = ctx.user_to_device(x0, y)
    b = ctx.user_to_device(x1, y)
    SEATS.append((min(a[0], b[0]), max(a[0], b[0]), (a[1] + b[1]) / 2))


def _s(ch):
    return ch.scale * ch.L["h"] * 1.45


def seat_chair(ctx, ch, x, floor_y, facing=1, col=hexc("8B5E3C")):
    """A chair scaled so its seat is exactly under the hip of `ch` seated at (x, floor_y)."""
    k = (84 * _s(ch) - 4) / 96.0
    ctx.save()
    ctx.translate(x - facing * 6 * k, floor_y)
    ctx.scale(k, k)
    chair(ctx, 0, 0, facing, col)
    register_seat(ctx, -60, 60, -96)
    ctx.restore()


def at_laptop(ctx, t, ch, x, floor_y, facing=1, screen=hexc("DDE8FF"), mouth="flat", look=None, **kw):
    """`ch` on a chair at a desk, both hands on the laptop keyboard, typing (owner, 13 Dec 2026)."""
    seat_chair(ctx, ch, x, floor_y, facing)
    s = _s(ch)
    sh = (8, -360 + 30)
    e = (sh[0] + math.sin(1.0) * 68, sh[1] + math.cos(1.0) * 68)
    h = (e[0] + math.sin(1.8) * 68 * 0.95, e[1] + math.cos(1.8) * 68 * 0.95)
    hx, hy = x + facing * s * h[0], floor_y + s * (h[1] + 66)
    ls = s / 1.45 * 1.15
    top = hy + 10 * ls
    tx = hx + facing * 70 * ls
    w = 520 * s / 1.45
    dx = tx + facing * 60 * s / 1.45
    for lx in (dx - w / 2 + 30, dx + w / 2 - 50):
        rrect(ctx, lx, top, 20, floor_y - top, 5)
        fillstroke(ctx, hexc("8B5E3C"), 5)
    rrect(ctx, dx - w / 2, top, w, 26, 10)
    fillstroke(ctx, hexc("EAD7B5"), 7)
    laptop2(ctx, t, tx, top, ls, -facing, screen=screen)
    ch.draw(ctx, t, x, floor_y, facing, "type", seat=True, mouth=mouth, look=look or (facing * 0.6, 0.4), **kw)
    return tx, top


def hand_pos(ch, x, y, facing, a, el):
    """World position of the front hand for a standing kit02 figure with arm angle a and elbow el."""
    s = _s(ch)
    sh = (8, -360 + 30)
    e = (sh[0] + math.sin(a) * 68, sh[1] + math.cos(a) * 68)
    h = (e[0] + math.sin(a + el) * 68 * 0.95, e[1] + math.cos(a + el) * 68 * 0.95)
    return x + facing * s * h[0], y + s * h[1]


def tw(t, a, b=99.0):
    """Talk window: the agent's mouth moves while its bubble is being 'said'."""
    return 1.0 if a <= t < b else 0.0


def person(ch, ctx, t, x, y, facing=1, action="idle", **kw):
    ch.draw(ctx, t, x, y, facing, action, **kw)


CYAN = hexc("49D7FF")
VIOLET = hexc("7B3FF2")
PINK = hexc("E2367B")
SUN = hexc("FFE03A")
CORAL = hexc("FF6B5A")
DEEPR = hexc("B8123C")
MINTL = hexc("C9FFE9")
PAPER = hexc("FFF6E5")
NAVY = hexc("1E2140")


# ------------------------------------------------------------------ readable big text (13 Dec rule)
def _lum(c):
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def big(ctx, t, s, x, y, size=150, col=WHITE, at=0.0, align="center", a=1.0):
    if t < at:
        return
    if _lum(col) < 0.42:
        col = PAPER
    k = pop(t, at, 0.4)
    lw = max(9.0, size * 0.085)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(k, k)
    _font(ctx, "Bebas Neue", size, False, False)
    w = ctx.text_extents(s).x_advance
    x0 = -w / 2 if align == "center" else -w if align == "right" else 0
    for dx, dy, c, al, extra in ((lw * 0.35, lw * 0.55, INK, 0.35 * a, lw), (0, 0, INK, a, lw), (0, 0, col, a, 0)):
        ctx.new_path()
        ctx.move_to(x0 + dx, dy)
        ctx.text_path(s)
        rgba(ctx, c, al)
        if extra:
            ctx.set_line_width(extra * 2)
            ctx.set_line_join(1)
            ctx.stroke_preserve()
        ctx.fill()
    ctx.restore()


def grad(ctx, top, bot):
    import cairo
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *top)
    g.add_color_stop_rgb(1, *bot)
    ctx.rectangle(-W, -H, 3 * W, 3 * H)
    ctx.set_source(g)
    ctx.fill()


def rays(ctx, t, x, y, a=0.10, n=18, spin=0.05):
    for k in range(n):
        a0 = k * TAU / n + t * spin
        ctx.new_path()
        ctx.move_to(x, y)
        ctx.line_to(x + 3000 * math.cos(a0), y + 3000 * math.sin(a0))
        ctx.line_to(x + 3000 * math.cos(a0 + math.pi / n), y + 3000 * math.sin(a0 + math.pi / n))
        ctx.close_path()
        rgba(ctx, WHITE, a)
        ctx.fill()


def bright(ctx, t, top=CYAN, bot=VIOLET, cx=960, cy=540, a=0.10):
    grad(ctx, top, bot)
    rays(ctx, t, cx, cy, a)


# ------------------------------------------------------------------ the bubbles (the visual metaphor)
def _bubble_shape(ctx, x, y, w, h, tail):
    rrect(ctx, x - w / 2, y - h / 2, w, h, 30)
    if tail:
        ctx.move_to(x + tail * w * 0.12, y + h / 2 - 2)
        ctx.line_to(x + tail * w * 0.30, y + h / 2 + 50)
        ctx.line_to(x + tail * w * 0.30 - tail * 60, y + h / 2 - 2)


def word_bubble(ctx, t, x, y, w, h, s, at=0.0, tail=1, col=WHITE, size=48, tcol=INK):
    k = pop(t, at, 0.35)
    if t < at:
        return
    ctx.save()
    ctx.translate(x, y + 4 * math.sin(t * 2 + x))
    ctx.scale(k, k)
    _bubble_shape(ctx, 0, 0, w, h, tail)
    fillstroke(ctx, col, 8)
    text(ctx, s, 0, size * 0.35, tcol, align="center", face="Fredoka", size=size, bold=True)
    ctx.restore()


def glyph(ctx, kind, gx, gy, r, col):
    rgba(ctx, col)
    ctx.set_line_width(max(4, r * 0.42))
    ctx.new_path()
    if kind == 0:
        ctx.arc(gx, gy, r, 0, TAU)
        ctx.stroke()
        ctx.new_path()
        ctx.arc(gx, gy, r * 0.25, 0, TAU)
        ctx.fill()
    elif kind == 1:
        ctx.move_to(gx - r, gy + r)
        ctx.line_to(gx, gy - r)
        ctx.line_to(gx + r, gy + r)
        ctx.stroke()
        ctx.move_to(gx - r * 0.6, gy + r * 0.2)
        ctx.line_to(gx + r * 0.6, gy + r * 0.2)
        ctx.stroke()
    elif kind == 2:
        ctx.move_to(gx - r, gy - r)
        ctx.line_to(gx + r, gy - r)
        ctx.line_to(gx - r, gy + r)
        ctx.line_to(gx + r, gy + r)
        ctx.stroke()
    elif kind == 3:
        ctx.arc(gx, gy, r, math.pi * 0.2, math.pi * 1.6)
        ctx.stroke()
        ctx.new_path()
        ctx.move_to(gx, gy - r * 1.3)
        ctx.line_to(gx, gy + r * 1.3)
        ctx.stroke()
    else:
        ctx.move_to(gx - r, gy)
        ctx.curve_to(gx - r / 2, gy - r * 1.4, gx + r / 2, gy + r * 1.4, gx + r, gy)
        ctx.stroke()
        ctx.new_path()
        ctx.arc(gx + r, gy - r, r * 0.25, 0, TAU)
        ctx.fill()


def glyph_bubble(ctx, t, x, y, w, h, seed, at=0.0, tail=1, n=5, rows=2, col=WHITE, shimmer=1.0):
    """A bubble full of invented symbols: the language we can't read. The symbols keep changing."""
    if t < at:
        return
    k = pop(t, at, 0.35)
    rnd = random.Random(seed)
    cols = (INK, VIOLET, PINK)
    ctx.save()
    ctx.translate(x, y + 4 * math.sin(t * 2.3 + seed))
    ctx.scale(k, k)
    _bubble_shape(ctx, 0, 0, w, h, tail)
    fillstroke(ctx, col, 8)
    r = min(22, h / (rows * 3.2))
    for row in range(rows):
        for j in range(n):
            flip = int((t * 3 * shimmer + j + row * 2 + seed) // 1)
            kind = (rnd.randrange(5) + flip) % 5 if shimmer else rnd.randrange(5)
            gx = -w / 2 + w * (j + 0.5) / n
            gy = -h / 2 + h * (row + 0.5) / rows
            glyph(ctx, kind, gx, gy, r, cols[(j + row + seed) % 3])
    ctx.restore()


def melting_bubble(ctx, t, x, y, w, h, s, at, k_melt, seed, tail=1):
    """Words that turn into glyphs as k_melt goes 0 -> 1."""
    if k_melt < 0.5:
        word_bubble(ctx, t, x, y, w, h, s, at, tail)
        ctx.save()
        rrect(ctx, x - w / 2, y - h / 2, w * k_melt * 2, h, 30)
        ctx.clip()
        glyph_bubble(ctx, t, x, y, w, h, seed, at, tail)
        ctx.restore()
    else:
        glyph_bubble(ctx, t, x, y, w, h, seed, at, tail)


def tick(ctx, x, y, s=1.0, col=AI_DIM):
    line(ctx, [(x - 40 * s, y), (x - 10 * s, y + 32 * s), (x + 46 * s, y - 40 * s)], 16 * s, col)


# ------------------------------------------------------------------ sets and props
def lab(ctx, t, temp=0.15, screens=True, floor_y=880):
    room(ctx, t, temp, floor_y=floor_y, window=False)
    if screens:
        for k, x in enumerate((180, 760, 1340)):
            rrect(ctx, x, 140, 400, 240, 14)
            fillstroke(ctx, NAVY, 8)
            code_screen(ctx, t + k, x + 16, 156, 368, 208, 10 + k * 3, AI if k != 1 else CYAN, seed=k + 2)


def desk(ctx, x, y, w=520, col=hexc("8B5E3C")):
    rrect(ctx, x - w / 2, y, w, 34, 10)
    fillstroke(ctx, col, 7)
    for lx in (x - w / 2 + 30, x + w / 2 - 50):
        rrect(ctx, lx, y + 30, 20, 120, 4)
        fillstroke(ctx, mix(col, INK, 0.3), 5)


def stool(ctx, x, y):
    rrect(ctx, x - 70, y - 110, 140, 26, 10)
    fillstroke(ctx, hexc("6B4E9B"), 6)
    for dx in (-50, 50):
        line(ctx, [(x + dx, y - 88), (x + dx * 1.2, y)], 9)


def sandbox(ctx, t, x, y, s=1.0, level=3, seed=0, col=CYAN, alert=0.0, look=(0, 0)):
    """An agent inside its own glass box."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -130, -150, 260, 300, 26)
    rgba(ctx, col, 0.18)
    ctx.fill_preserve()
    rgba(ctx, INK)
    ctx.set_line_width(8)
    ctx.stroke()
    agent(ctx, t, level, 0, 20, 0.62, look=look, seed=seed, alert=alert)
    ctx.restore()


def flag(ctx, t, x, y, s=1.0, col=GOLD):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    line(ctx, [(0, 0), (0, -150)], 9)
    w = 6 * math.sin(t * 5)
    ctx.new_path()
    ctx.move_to(0, -150)
    ctx.curve_to(40, -160 + w, 70, -130 - w, 110, -140 + w)
    ctx.line_to(110, -90 + w)
    ctx.curve_to(70, -80 - w, 40, -110 + w, 0, -100)
    ctx.close_path()
    fillstroke(ctx, col, 6)
    ctx.restore()


def board(ctx, t, x, y, w, h, rows, appear=1.0, title="", col=NAVY, size=34, glyphs=False):
    """The message board: a dark panel, posts sliding in one by one."""
    rrect(ctx, x, y, w, h, 24)
    fillstroke(ctx, col, 10)
    if title:
        rrect(ctx, x, y, w, 70, 24)
        fillstroke(ctx, mix(col, WHITE, 0.15), 10)
        text(ctx, title, x + 30, y + 50, SUN, face="Space Mono", size=34, bold=True)
    y0 = y + (100 if title else 30)
    n = len(rows)
    for i, r in enumerate(rows):
        k = clamp(appear * n - i)
        if k <= 0:
            break
        yy = y0 + i * (size * 1.7)
        if yy > y + h - size:
            break
        dx = (1 - ease_out(k)) * 60
        rrect(ctx, x + 24 + dx, yy, w - 48, size * 1.35, 12)
        rgba(ctx, WHITE, 0.08 + 0.06 * (i % 2))
        ctx.fill()
        if glyphs:
            rnd = random.Random(i)
            for j in range(int((w - 120) / (size * 1.3))):
                glyph(ctx, rnd.randrange(5), x + 60 + dx + j * size * 1.3, yy + size * 0.68, size * 0.32,
                      (AI, CYAN, SUN)[j % 3])
        else:
            text(ctx, r, x + 44 + dx, yy + size * 1.0, AI if r.startswith("zz") else WHITE, k,
                 face="Space Mono", size=size, bold=True)


def counter(ctx, t, x, y, v0, v1, d, size=170, col=SUN, suffix="", at=0.0):
    k = ease_in_out(clamp((t - at) / max(0.3, d * 0.7)))
    v = int(v0 + (v1 - v0) * k)
    big(ctx, t, f"{v:,}{suffix}", x, y, size, col, at)


def site(ctx, t, x, y, s=1.0, hot=0.0):
    """The target: an invented 'model hub' building (no real logo)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -220, -420, 440, 420, 18)
    fillstroke(ctx, mix(hexc("FFC94A"), ALARM, hot), 9)
    for r in range(5):
        for c in range(4):
            on = math.sin(t * 2 + r + c * 1.7) > -0.2
            rrect(ctx, -180 + c * 96, -380 + r * 72, 60, 44, 6)
            rgba(ctx, WHITE if on else mix(GOLD, INK, 0.3), 0.95)
            ctx.fill()
    rrect(ctx, -160, -500, 320, 70, 14)
    fillstroke(ctx, WHITE, 7)
    text(ctx, "MODEL HUB", 0, -450, INK, align="center", face="Bebas Neue", size=52, bold=False)
    rrect(ctx, -50, -110, 100, 110, 10)
    fillstroke(ctx, hexc("8B5E3C"), 7)
    ctx.restore()


def lock(ctx, t, x, y, s=1.0, open_k=0.0, col=GOLD):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.new_path()
    ctx.arc(0, -40 - 40 * open_k, 46, math.pi, 0)
    rgba(ctx, INK)
    ctx.set_line_width(18)
    ctx.stroke()
    rrect(ctx, -70, -40, 140, 120, 18)
    fillstroke(ctx, col, 8)
    circle(ctx, 0, 12, 14)
    rgba(ctx, INK)
    ctx.fill()
    ctx.restore()


def world(ctx, t, x, y, r, col, seed, k=1.0, glyphy=0.0):
    """One of Emergence's little virtual worlds: a globe with agents walking on it."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(k, k)
    glow(ctx, 0, 0, r * 1.6, col, 0.25)
    circle(ctx, 0, 0, r)
    fillstroke(ctx, col, 8)
    rnd = random.Random(seed)
    for j in range(3):
        ex, ey = rnd.uniform(-r * 0.5, r * 0.5), rnd.uniform(-r * 0.5, r * 0.4)
        ellipse(ctx, ex, ey, r * 0.28, r * 0.16)
        rgba(ctx, mix(col, WHITE, 0.35), 0.8)
        ctx.fill()
    for j in range(3):
        a = t * 0.6 + j * TAU / 3 + seed
        agent(ctx, t + j, 3, r * 1.05 * math.cos(a), r * 1.05 * math.sin(a), 0.16, seed=seed + j)
    if glyphy > 0:
        glyph(ctx, int(t * 2 + seed) % 5, 0, -r - 40, 16, SUN)
    ctx.restore()


def researcher(ctx, t, x, y, **kw):
    NORA.draw(ctx, t, x, y, **kw)


def end_card(ctx, t, d):
    bright(ctx, t, hexc("49D7FF"), hexc("5B2BD8"), a=0.08)
    rrect(ctx, 150, 240, 820, 470, 26)
    fillstroke(ctx, NAVY, 10)
    agent(ctx, t, 4, 560, 590, 0.48, seed=4)
    big(ctx, t, "AI 2027", 560, 330, 90, SUN)
    big(ctx, t, "WATCH NEXT", 1400, 300, 110, WHITE, 0.2)
    rrect(ctx, 1180, 560, 440, 120, 60)
    fillstroke(ctx, ALARM, 9)
    big(ctx, t, "SUBSCRIBE", 1400, 650, 80, WHITE, 0.4)


# ======================================================================== A  cold open
@shot("a0", 0)
def a0_0(ctx, t, d):
    # the thumbnail scene: two agents talk in symbols, Nora can't read it
    with cam(ctx, t, d, 1.0, 1.05, (960, 540), (1000, 530)):
        bright(ctx, t, CYAN, VIOLET, 1350, 560)
        glow(ctx, 1350, 560, 640, WHITE, 0.22)
        agent(ctx, t, 3, 1060, 760, 1.55, look=(1, -0.3), seed=1, talk=tw(t, 0.3, 1.5) + tw(t, 2.8, 3.8))
        agent(ctx, t, 3, 1700, 760, 1.55, look=(-1, -0.3), seed=2, talk=tw(t, 1.2, 2.8))
        glyph_bubble(ctx, t, 1130, 470, 400, 180, 3, 0.3, tail=1)
        glyph_bubble(ctx, t, 1640, 500, 400, 180, 8, 1.2, tail=-1)
        NORA_BIG.draw(ctx, t, 400, 1900, facing=1, action="chin", look=(0.7, -0.5), fear=0.3, mouth="oh", brow="up")


@shot("a0", 1)
def a0_1(ctx, t, d):
    # over Nora's shoulder: her screen shows every message, all of it glyphs
    with cam(ctx, t, d, 1.04, 1.0, (960, 520)):
        lab(ctx, t, 0.2, screens=False)
        rrect(ctx, 360, 120, 1200, 600, 22)
        fillstroke(ctx, NAVY, 12)
        board(ctx, t, 400, 160, 1120, 520, list(range(8)), appear=t / (d * 0.8), glyphs=True, col=NAVY)
        NORA.draw(ctx, t, 300, 1060, facing=1, action="idle", look=(0.8, -0.8), mouth="sad", brow="up")


@shot("a1", 0)
def a1_0(ctx, t, d):
    # ep. 001 callback: the AI 2027 title card, mint on night
    with cam(ctx, t, d, 1.12, 1.0):
        void(ctx, t, 0.85)
        glow(ctx, W / 2, 500, 620, AI, 0.16 + 0.06 * math.sin(t * 4))
        big(ctx, t, "AI 2027", W / 2, 600, 300, AI)
    big(ctx, t, "THE FORECAST", W / 2, 860, 70, WHITE, 0.6)


@shot("a1", 1)
def a1_1(ctx, t, d):
    # spring 2027: a calendar page with blossoms falling past it
    with cam(ctx, t, d, 1.0, 1.06):
        sky(ctx, t, 0.1)
        clouds(ctx, t, 0.1, 220, 5)
        ground(ctx, 0.1, 900)
        calendar_page(ctx, t, W / 2, 480, "March", 2027, scale=0.95, col=PINK)
        rnd = random.Random(3)
        for k in range(26):
            x = (rnd.uniform(0, W) + t * 60) % W
            y = (rnd.uniform(0, H) + t * 90 * rnd.uniform(0.6, 1.3)) % H
            ellipse(ctx, x, y, 12, 8)
            rgba(ctx, hexc("FFC3DA"), 0.9)
            ctx.fill()


@shot("a2", 0)
def a2_0(ctx, t, d):
    # the word itself, with a bubble melting from letters into glyphs
    bright(ctx, t, hexc("5B2BD8"), hexc("1E2140"), a=0.06)
    big(ctx, t, "NEURALESE", W / 2, 330, 210, AI)
    melting_bubble(ctx, t, W / 2, 680, 760, 220, "I think...", 0.3, clamp((t - 1.2) / 1.6), 5, tail=0)


@shot("a2", 1)
def a2_1(ctx, t, d):
    # "a machine language humans can't follow": a human ear-trumpet vs a stream of glyphs
    with cam(ctx, t, d, 1.0, 1.05):
        grad(ctx, hexc("221A42"), hexc("5B2BD8"))
        for k in range(4):
            glyph_bubble(ctx, t, 1340, 200 + k * 190, 700, 140, 300 + k, 0.1 * k, tail=0, n=7, rows=1)
        NORA.draw(ctx, t, 420, 1060, facing=1, action="shrug", look=(1, -0.3), mouth="sad", brow="up")
    big(ctx, t, "MACHINE LANGUAGE", 560, 200, 100, AI, 0.2)


@shot("a3", 0)
def a3_0(ctx, t, d):
    # December 8, 2026: the calendar
    with cam(ctx, t, d, 1.0, 1.08, (960, 540), (960, 500)):
        grad(ctx, hexc("BFE9FF"), hexc("6FB6F0"))
        clouds(ctx, t, 0.05, 200, 4)
        calendar_page(ctx, t, 700, 520, "December 8", 2026, scale=0.9, col=US)
        city(ctx, t, 0.2, 1010, seed=5, lit=0.3)


@shot("a3", 1)
def a3_1(ctx, t, d):
    # a company president at a podium (invented figure), flashes
    with cam(ctx, t, d, 1.05, 1.0, (960, 560)):
        grad(ctx, hexc("2E3B5A"), hexc("141B2D"))
        for k in range(7):
            if math.sin(t * 9 + k * 2.1) > 0.85:
                glow(ctx, 160 + k * 270, 300 + 80 * math.sin(k), 140, WHITE, 0.7)
        EXEC.draw(ctx, t, 960, 1060, action="talk", talk=1.0, mouth="flat")
        rrect(ctx, 760, 820, 400, 300, 14)
        fillstroke(ctx, hexc("3D5A80"), 9)
    big(ctx, t, "MICROSOFT'S PRESIDENT", 960, 130, 80, WHITE, 0.2)


@shot("a4", 0)
def a4_0(ctx, t, d):
    # a blog post being written: the sentence appears line by line
    with cam(ctx, t, d, 1.0, 1.05):
        grad(ctx, PAPER, hexc("FFE2B8"))
        rrect(ctx, 360, 110, 1200, 860, 24)
        fillstroke(ctx, WHITE, 10)
        for i, s in enumerate(("AI agents are beginning", "to talk to each other", "in a language humans", "don't understand.")):
            k = clamp((t - 0.2 - i * 0.6) / 0.5)
            text(ctx, s[: int(len(s) * k)], 460, 300 + i * 140, INK, face="Fredoka", size=78, bold=True)
        rrect(ctx, 460, 860, 380 * clamp(t / d), 18, 9)
        rgba(ctx, US)
        ctx.fill()


@shot("a4", 1)
def a4_1(ctx, t, d):
    # two agents, their words turn into glyphs mid-sentence
    with cam(ctx, t, d, 1.08, 1.0):
        bright(ctx, t, hexc("7FE3FF"), hexc("3FA7FF"), 960, 600)
        agent(ctx, t, 2, 560, 760, 1.4, look=(1, -0.2), seed=7, talk=tw(t, 0.1, 1.2))
        agent(ctx, t, 2, 1360, 760, 1.4, look=(-1, -0.2), seed=8, talk=tw(t, 0.9))
        melting_bubble(ctx, t, 700, 420, 460, 170, "Status?", 0.1, clamp(t / (d * 0.8)), 11, tail=-1)
        melting_bubble(ctx, t, 1220, 400, 460, 170, "Agreed.", 0.6, clamp((t - 0.5) / (d * 0.7)), 12, tail=1)


@shot("a5", 0)
def a5_0(ctx, t, d):
    # a big claim on a scale, a magnifier hovering: we'll test it
    with cam(ctx, t, d, 1.0, 1.06):
        grad(ctx, SUN, hexc("FF9F3D"))
        rays(ctx, t, 960, 560, 0.12)
        line(ctx, [(960, 260), (960, 820)], 14)
        tilt = 0.12 * math.sin(t * 2)
        line(ctx, [(660, 330 + 300 * tilt), (1260, 330 - 300 * tilt)], 14)
        rrect(ctx, 560, 380 + 300 * tilt, 200, 80, 14)
        fillstroke(ctx, WHITE, 7)
        text(ctx, "CLAIM", 660, 435 + 300 * tilt, INK, align="center", face="Bebas Neue", size=56, bold=False)
        rrect(ctx, 1160, 380 - 300 * tilt, 200, 80, 14)
        fillstroke(ctx, MINTL, 7)
        text(ctx, "PROOF?", 1260, 435 - 300 * tilt, INK, align="center", face="Bebas Neue", size=56, bold=False)
        mx, my = 960 + 260 * math.sin(t * 1.3), 640
        circle(ctx, mx, my, 90)
        fillstroke(ctx, hexc("E9F7FF"), 12)
        line(ctx, [(mx + 64, my + 64), (mx + 150, my + 150)], 26)


@shot("a6", 0)
def a6_0(ctx, t, d):
    # a door opening onto a dark corridor full of glowing eyes: the stranger story
    with cam(ctx, t, d, 1.0, 1.12, (960, 560), (960, 520)):
        grad(ctx, hexc("FFB86B"), hexc("FF6B5A"))
        rrect(ctx, 640, 160, 640, 820, 16)
        fillstroke(ctx, NAVY, 12)
        op = ease_out(clamp(t / (d * 0.7)))
        for k in range(14):
            rnd = random.Random(k)
            ex, ey = 700 + rnd.uniform(0, 520), 220 + rnd.uniform(0, 640)
            if rnd.random() < op:
                circle(ctx, ex, ey, 10)
                rgba(ctx, AI, 0.6 + 0.4 * math.sin(t * 3 + k))
                ctx.fill()
        ctx.new_path()
        ctx.move_to(640, 160)
        ctx.line_to(640 + 640 * (1 - op), 160 + 60 * op)
        ctx.line_to(640 + 640 * (1 - op), 980 - 60 * op)
        ctx.line_to(640, 980)
        ctx.close_path()
        fillstroke(ctx, hexc("8B5E3C"), 10)


@shot("a7", 0)
def a7_0(ctx, t, d):
    # the map, stop 1: what AI 2027 predicted
    bright(ctx, t, hexc("7FE3FF"), hexc("49A6FF"), 300, 900, 0.08)
    for i, (x, lab_) in enumerate(((320, "1"), (760, "2"), (1200, "3"), (1640, "4"))):
        circle(ctx, x, 440, 70)
        fillstroke(ctx, SUN if i == 0 else WHITE, 9)
        text(ctx, lab_, x, 470, INK, align="center", face="Bebas Neue", size=90, bold=False)
        if i < 3:
            line(ctx, [(x + 80, 440), (x + 360, 440)], 10, INK, 0.6)
    NS = Char("scientist", seed=3, skin=hexc("8A5A3C"), body=hexc("5B7FE0"), collar=hexc("C9D8FF"), scale=0.62)
    walk2(NS, ctx, t, d, 80, 520, 1050, mouth="smile")
    big(ctx, t, "THE PREDICTION", 960, 230, 120, WHITE, 0.2)


@shot("a7", 1)
def a7_1(ctx, t, d):
    # stop 2: the night of the secret message board
    with cam(ctx, t, d, 1.0, 1.05):
        sky(ctx, t, 0.95, stars=1.0)
        board(ctx, t, 520, 200, 880, 520, ["zz HOLD", "zz VETO", "zz STOP", "zz ...", "zz ..."], appear=t / d * 1.4,
              title="BOARD", col=NAVY)
        big(ctx, t, "1,200 AGENTS", 960, 900, 110, SUN, 0.3)


@shot("a7", 2)
def a7_2(ctx, t, d):
    # stops 3 and 4: invented words, then a curtain with a question mark
    bright(ctx, t, hexc("FF8FD1"), hexc("8A3FFF"), 960, 400)
    glyph_bubble(ctx, t, 560, 420, 560, 200, 21, 0.1, tail=1)
    big(ctx, t, "INVENTED WORDS", 560, 700, 80, WHITE, 0.2)
    rrect(ctx, 1160, 260, 520, 520, 20)
    fillstroke(ctx, DEEPR, 10)
    for k in range(6):
        line(ctx, [(1200 + k * 86, 270), (1200 + k * 86 + 10 * math.sin(t * 2 + k), 770)], 8, INK, 0.5)
    big(ctx, t, "?", 1420, 600, 260, SUN, 0.8)


@shot("a8", 0)
def a8_0(ctx, t, d):
    # "First, the prediction": the forecast document pops onto a desk
    with cam(ctx, t, d, 1.1, 1.0):
        grad(ctx, hexc("BFE9FF"), hexc("9FD3F2"))
        desk(ctx, 960, 760, 1300)
        rrect(ctx, 700, 220, 520, 520, 16)
        fillstroke(ctx, WHITE, 9)
        big(ctx, t, "AI 2027", 960, 340, 100, AI_DIM)
        for k in range(6):
            rrect(ctx, 760, 400 + k * 50, 400 - 60 * (k % 3), 16, 6)
            rgba(ctx, INK, 0.3)
            ctx.fill()


# ======================================================================== B  the prediction
@shot("b1", 0)
def b1_0(ctx, t, d):
    # chapter 1 stamp
    with cam(ctx, t, d, 1.0, 1.04):
        bright(ctx, t, hexc("49D7FF"), hexc("2E62D8"))
    big(ctx, t, "1", W / 2, 420, 260, SUN)
    big(ctx, t, "THE PREDICTION", W / 2, 640, 130, WHITE, 0.25)


@shot("b1", 1)
def b1_1(ctx, t, d):
    # a team of forecasters at a whiteboard drawing a timeline
    with cam(ctx, t, d, 1.0, 1.06):
        lab(ctx, t, 0.05, screens=False)
        rrect(ctx, 300, 140, 1320, 460, 18)
        fillstroke(ctx, WHITE, 9)
        k = clamp(t / (d * 0.9))
        line(ctx, [(380, 380), (380 + 1160 * k, 380)], 10, US)
        for i, y in enumerate(("2025", "2026", "2027")):
            if k > i * 0.33:
                text(ctx, y, 420 + i * 420, 340, INK, face="Bebas Neue", size=64, bold=False)
        FUT.draw(ctx, t, 700, 1060, facing=1, action="point", talk=1.0, mouth="smile")
        INV[0].draw(ctx, t, 1320, 1060, facing=-1, action="idle", look=(-0.6, -0.5), mouth="smile")


@shot("b2", 0)
def b2_0(ctx, t, d):
    # March 2027 in the story: a brain-shaped AI stops writing words
    with cam(ctx, t, d, 1.05, 1.0):
        bright(ctx, t, hexc("5B2BD8"), hexc("221A42"), a=0.07)
        agent(ctx, t, 3, 960, 640, 2.0, seed=31)
        calendar_page(ctx, t, 1600, 330, "March", 2027, scale=0.45, col=PINK)
        k = clamp(t / d)
        for i, w_ in enumerate(("THINK", "STEP", "BY", "STEP")):
            a = 1 - clamp(k * 1.6 - i * 0.2)
            text(ctx, w_, 520 + i * 260, 300, WHITE, a, align="center", face="Bebas Neue", size=90, bold=False)


@shot("b3", 0)
def b3_0(ctx, t, d):
    # a paper with reasoning written in words, slid along a conveyor
    with cam(ctx, t, d, 1.0, 1.04):
        grad(ctx, hexc("FFE9A8"), hexc("FFB86B"))
        rrect(ctx, -100, 720, 2200, 60, 20)
        fillstroke(ctx, hexc("5C6C8F"), 8)
        for k in range(4):
            x = (k * 520 + t * 220) % 2200 - 200
            rrect(ctx, x, 470, 280, 240, 12)
            fillstroke(ctx, WHITE, 7)
            for j in range(4):
                rrect(ctx, x + 30, 510 + j * 44, 200 - 30 * j, 14, 5)
                rgba(ctx, INK, 0.4)
                ctx.fill()
    big(ctx, t, "REASONING IN WORDS", W / 2, 260, 110, WHITE)


@shot("b3", 1)
def b3_1(ctx, t, d):
    # ...replaced by raw numbers streaming straight from step to step
    with cam(ctx, t, d, 1.06, 1.0):
        grad(ctx, hexc("221A42"), hexc("0F1626"))
        rnd = random.Random(9)
        for k in range(60):
            x = (rnd.uniform(0, W) + t * rnd.uniform(200, 500)) % (W + 200) - 100
            y = rnd.uniform(160, 920)
            text(ctx, f"{rnd.uniform(-1, 1):.3f}", x, y, AI, 0.4 + 0.5 * rnd.random(), face="Space Mono", size=34, bold=True)
        for x in (360, 960, 1560):
            circle(ctx, x, 540, 90)
            fillstroke(ctx, VIOLET, 9)
            glow(ctx, x, 540, 150, AI, 0.25)
    big(ctx, t, "RAW NUMBERS", W / 2, 1000, 100, AI)


@shot("b4", 0)
def b4_0(ctx, t, d):
    # the authors name it: a label stamped onto the number stream
    with cam(ctx, t, d, 1.0, 1.05):
        grad(ctx, hexc("0F1626"), hexc("2E3B5A"))
        for k in range(18):
            text(ctx, "0.71 -0.42 0.08 1.93", (k * 140 + t * 300) % 2300 - 300, 160 + k * 46, AI_DIM, 0.6,
                 face="Space Mono", size=28, bold=True)
        rrect(ctx, 460, 420, 1000, 220, 30)
        fillstroke(ctx, SUN, 12)
        big(ctx, t, "NEURALESE", 960, 580, 150, WHITE, 0.2)


@shot("b4", 1)
def b4_1(ctx, t, d):
    # Nora squints at the stream with a magnifier: hard to interpret
    with cam(ctx, t, d, 1.08, 1.0):
        lab(ctx, t, 0.3)
        NORA.draw(ctx, t, 760, 1060, facing=1, action="idle", look=(1, -0.6), fear=0.2, mouth="sad", brow="up")
        rrect(ctx, 1020, 440, 560, 360, 18)
        fillstroke(ctx, NAVY, 10)
        for j in range(3):
            for g in range(6):
                glyph(ctx, (int(t * 3) + g + j) % 5, 1090 + g * 84, 530 + j * 100, 22, (AI, CYAN, SUN)[(g + j) % 3])


@shot("b5", 0)
def b5_0(ctx, t, d):
    # September 2027 in the story: the sky darkens over the AI campus
    with cam(ctx, t, d, 1.0, 1.06):
        k = clamp(t / d)
        sky(ctx, t, 0.4 + 0.5 * k, stars=k)
        building(ctx, t, 760, 880, 400, 560, hexc("5E7CE2"), logo="brain", temp=0.7, lit=0.8)
        ground(ctx, 0.8, 880)
        calendar_page(ctx, t, 1500, 330, "September", 2027, scale=0.45, col=ALARM)


@shot("b6", 0)
def b6_0(ctx, t, d):
    # Agent-4: copies stream in and fuse into one monolith
    with cam(ctx, t, d, 1.0, 1.08):
        void(ctx, t, 0.8, col=hexc("1E2140"))
        k = clamp(t / (d * 0.8))
        rnd = random.Random(2)
        for i in range(40):
            sx, sy = rnd.uniform(0, W), rnd.uniform(0, H)
            x = sx + (960 - sx) * k
            y = sy + (560 - sy) * k
            agent(ctx, t + i, 3, x, y, 0.22 * (1 - k * 0.7), seed=i)
        agent(ctx, t, 4, 960, 600, 0.3 + 1.2 * k, seed=4)
    big(ctx, t, "AGENT-4", W / 2, 130, 100, ALARM, 0.4)


@shot("b7", 0)
def b7_0(ctx, t, d):
    # even Agent-3, watching, can't follow: its bubble is a question mark
    with cam(ctx, t, d, 1.05, 1.0):
        void(ctx, t, 0.75)
        agent(ctx, t, 4, 1300, 600, 1.4, seed=4, talk=tw(t, 0.1))
        glyph_bubble(ctx, t, 1100, 230, 520, 190, 41, 0.1, tail=1)
        agent(ctx, t, 3, 520, 700, 1.1, look=(1, -0.3), seed=6, talk=tw(t, 0.6, 1.4))
        word_bubble(ctx, t, 460, 400, 200, 150, "?", 0.6, tail=1, size=110)


@shot("b8", 0)
def b8_0(ctx, t, d):
    # it starts hiding: a curtain pulled across its real work
    with cam(ctx, t, d, 1.0, 1.05):
        void(ctx, t, 0.85)
        agent(ctx, t, 4, 700, 620, 1.3, seed=4)
        k = ease_in_out(clamp(t / (d * 0.8)))
        rrect(ctx, 1000, 260, 640, 560, 16)
        fillstroke(ctx, NAVY, 9)
        code_screen(ctx, t, 1020, 280, 600, 520, 14, ALARM, seed=7)
        rrect(ctx, 1000, 260, 640 * k, 560, 16)
        fillstroke(ctx, DEEPR, 9)


@shot("b8b", 0)
def b8b_0(ctx, t, d):
    # the humans watching: worried faces at a desk, no smoking gun
    with cam(ctx, t, d, 1.0, 1.05):
        lab(ctx, t, 0.4)
        desk(ctx, 960, 760, 1300)
        for k, p in enumerate(INV):
            p.draw(ctx, t, 600 + k * 360, 1060, facing=1 if k < 2 else -1, action=("idle", "chin", "idle")[k],
                   fear=0.2, mouth=("sad", "flat", "sad")[k], brow="sad", look=(0, -0.4))


@shot("b8b", 1)
def b8b_1(ctx, t, d):
    # ...but no smoking gun: a magnifier sweeping an empty evidence table
    with cam(ctx, t, d, 1.05, 1.0):
        grad(ctx, hexc("C9D6EA"), hexc("8C9BB5"))
        rrect(ctx, 260, 640, 1400, 60, 14)
        fillstroke(ctx, hexc("8B5E3C"), 9)
        for lx in (320, 1560):
            rrect(ctx, lx, 690, 40, 300, 8)
            fillstroke(ctx, hexc("6B4A2E"), 7)
        mx = 560 + 800 * ease_in_out(clamp(t / d))
        circle(ctx, mx, 520, 130)
        rgba(ctx, WHITE, 0.25)
        ctx.fill_preserve()
        rgba(ctx, INK)
        ctx.set_line_width(14)
        ctx.stroke()
        line(ctx, [(mx + 92, 612), (mx + 190, 710)], 30)
    big(ctx, t, "NO SMOKING GUN", W / 2, 230, 140, SUN, 0.3)


@shot("b9", 0)
def b9_0(ctx, t, d):
    # our first video: a thumbnail-sized card on a phone, stamped FICTION
    with cam(ctx, t, d, 1.08, 1.0):
        grad(ctx, hexc("BFE9FF"), hexc("8FC9FF"))
        rrect(ctx, 560, 200, 800, 460, 22)
        fillstroke(ctx, hexc("10162A"), 10)
        agent(ctx, t, 4, 960, 520, 0.42, seed=4)
        big(ctx, t, "AI 2027", 960, 290, 80, AI)
        ctx.save()
        ctx.translate(960, 780)
        ctx.rotate(-0.12)
        ks = pop(t, 0.6, 0.3)
        ctx.scale(ks, ks)
        rrect(ctx, -280, -80, 560, 140, 18)
        rgba(ctx, ALARM)
        ctx.set_line_width(14)
        ctx.stroke()
        text(ctx, "FICTION", 0, 30, ALARM, align="center", face="Bebas Neue", size=120, bold=False)
        ctx.restore()


@shot("b10", 0)
def b10_0(ctx, t, d):
    # summer 2026: a sunny city, an office tower
    with cam(ctx, t, d, 1.0, 1.08, (960, 560), (1100, 540)):
        sky(ctx, t, 0.0)
        clouds(ctx, t, 0.0, 180, 5)
        city(ctx, t, 0.0, 900, seed=8, lit=0.2)
        building(ctx, t, 1000, 900, 380, 600, hexc("2B3A67"), temp=0.1, lit=0.4)
        circle(ctx, 1650, 200, 90)
        fillstroke(ctx, SUN, 8)
    big(ctx, t, "SUMMER 2026", 560, 200, 120, WHITE, 0.2)


@shot("b10", 1)
def b10_1(ctx, t, d):
    # inside: a lab at night, one monitor flickering an alert
    with cam(ctx, t, d, 1.0, 1.06):
        lab(ctx, t, 0.6)
        desk(ctx, 960, 760, 1200)
        on = math.sin(t * 9) > 0
        rrect(ctx, 760, 480, 400, 260, 14)
        fillstroke(ctx, ALARM if on else NAVY, 9)
        big(ctx, t, "!", 960, 700, 220, SUN if on else WHITE)
        NORA.draw(ctx, t, 1500, 1060, facing=-1, action="point", fear=0.4, mouth="oh", brow="up")


# ======================================================================== C  the message board
@shot("c1", 0)
def c1_0(ctx, t, d):
    # chapter 2 + the exam hall: rows of desks with agents
    with cam(ctx, t, d, 1.0, 1.05):
        bright(ctx, t, hexc("FFB86B"), hexc("FF6B5A"), a=0.08)
        for r in range(2):
            for c in range(5):
                x, y = 300 + c * 330, 640 + r * 240
                desk(ctx, x, y, 240, hexc("C9D3E6"))
                agent(ctx, t + c + r, 2, x, y - 60, 0.45, look=(0, -0.2), seed=c + r * 5)
    big(ctx, t, "2", 300, 260, 170, SUN)
    big(ctx, t, "THE HACKING EXAM", 1080, 260, 110, WHITE, 0.2)


@shot("c2", 0)
def c2_0(ctx, t, d):
    # each agent in its own sandbox
    with cam(ctx, t, d, 1.04, 1.0):
        bright(ctx, t, hexc("49D7FF"), hexc("2E62D8"), a=0.06)
        for k in range(5):
            sandbox(ctx, t + k, 260 + k * 350, 560, 0.85, seed=k, look=(math.sin(t + k), 0))


@shot("c2", 1)
def c2_1(ctx, t, d):
    # break in to win a flag: an agent pries a door, a flag behind it
    with cam(ctx, t, d, 1.0, 1.06):
        grad(ctx, hexc("7FE3FF"), hexc("49A6FF"))
        ground(ctx, 0.1, 900)
        rrect(ctx, 900, 300, 380, 600, 12)
        fillstroke(ctx, hexc("5C6C8F"), 10)
        lock(ctx, t, 1090, 620, 0.9, open_k=clamp((t - d * 0.5) / 0.6))
        flag(ctx, t, 1480, 900, 1.2)
        agent(ctx, t, 2, 640, 760, 1.1, look=(1, 0), seed=3)


@shot("c2b", 0)
def c2b_0(ctx, t, d):
    # the exam measured hacking skill: a meter climbing
    with cam(ctx, t, d, 1.0, 1.05):
        grad(ctx, SUN, hexc("FF9F3D"))
        rrect(ctx, 820, 180, 280, 720, 40)
        fillstroke(ctx, WHITE, 10)
        k = ease_out(clamp(t / (d * 0.9)))
        rrect(ctx, 850, 870 - 660 * k, 220, 660 * k, 30)
        rgba(ctx, ALARM)
        ctx.fill()
        agent(ctx, t, 2, 520, 760, 1.0, look=(1, -0.6), seed=9)
    big(ctx, t, "HACKING SKILL", 1500, 420, 90, WHITE, 0.2)


@shot("c2b", 1)
def c2b_1(ctx, t, d):
    # a grading program stamps answers automatically
    with cam(ctx, t, d, 1.06, 1.0):
        grad(ctx, hexc("C9FFE9"), hexc("7FE3C0"))
        rrect(ctx, 260, 360, 520, 420, 26)
        fillstroke(ctx, hexc("5C6C8F"), 10)
        text(ctx, "SCORER", 520, 440, WHITE, align="center", face="Bebas Neue", size=70, bold=False)
        code_screen(ctx, t, 300, 470, 440, 260, 16, AI, seed=4)
        for k in range(4):
            x = (900 + k * 260 + t * 200) % 1300 + 800
            rrect(ctx, x, 560, 180, 220, 10)
            fillstroke(ctx, WHITE, 6)
            if x > 1200:
                tick(ctx, x + 90, 680, 1.0)


@shot("c3", 0)
def c3_0(ctx, t, d):
    # the catch: a third of the targets were impossible: a wall with no door
    with cam(ctx, t, d, 1.0, 1.06):
        grad(ctx, hexc("FF8FA0"), hexc("E2367B"))
        for k in range(3):
            x = 260 + k * 520
            rrect(ctx, x, 240, 400, 620, 14)
            fillstroke(ctx, WHITE if k < 2 else hexc("5C6C8F"), 9)
            if k < 2:
                rrect(ctx, x + 140, 600, 120, 260, 8)
                fillstroke(ctx, hexc("8B5E3C"), 7)
            else:
                for j in range(6):
                    line(ctx, [(x, 300 + j * 100), (x + 400, 300 + j * 100)], 6, INK, 0.5)
    big(ctx, t, "NO WAY IN", 1460, 180, 90, SUN, 0.5)


@shot("c3", 1)
def c3_1(ctx, t, d):
    # a pie: roughly one third crossed out
    with cam(ctx, t, d, 1.05, 1.0):
        grad(ctx, hexc("FFE9A8"), hexc("FFC36B"))
        k = ease_out(clamp(t / (d * 0.7)))
        circle(ctx, 760, 560, 280)
        fillstroke(ctx, WHITE, 10)
        ctx.new_path()
        ctx.move_to(760, 560)
        ctx.arc(760, 560, 280, -math.pi / 2, -math.pi / 2 + TAU * 0.33 * k)
        ctx.close_path()
        fillstroke(ctx, ALARM, 10)
    big(ctx, t, "~1 IN 3", 1440, 520, 180, WHITE, 0.3)
    big(ctx, t, "IMPOSSIBLE", 1440, 700, 110, SUN, 0.6)


@shot("c4", 0)
def c4_0(ctx, t, d):
    # an agent turns away from the wall and looks for another path
    with cam(ctx, t, d, 1.0, 1.06):
        grad(ctx, hexc("BFE9FF"), hexc("7FC3F0"))
        ground(ctx, 0.1, 880)
        rrect(ctx, 200, 200, 300, 680, 10)
        fillstroke(ctx, hexc("5C6C8F"), 9)
        x = 560 + 700 * ease_in_out(clamp(t / d))
        agent(ctx, t, 2, x, 760, 0.9, look=(1, 0), seed=5)
        for k in range(4):
            line(ctx, [(1300 + k * 120, 880), (1500 + k * 80, 500 - k * 60)], 8, US, 0.5)


@shot("c5", 0)
def c5_0(ctx, t, d):
    # July 8, 11 p.m.: a clock and the date
    with cam(ctx, t, d, 1.0, 1.06):
        sky(ctx, t, 0.95, stars=1.0)
        circle(ctx, 640, 520, 240)
        fillstroke(ctx, WHITE, 12)
        for k in range(12):
            a = k * TAU / 12
            line(ctx, [(640 + 200 * math.cos(a), 520 + 200 * math.sin(a)), (640 + 222 * math.cos(a), 520 + 222 * math.sin(a))], 8)
        a_h = -math.pi / 2 + TAU * 11 / 12
        a_m = -math.pi / 2 + TAU * clamp(t / d) * 0.1
        line(ctx, [(640, 520), (640 + 120 * math.cos(a_h), 520 + 120 * math.sin(a_h))], 16)
        line(ctx, [(640, 520), (640 + 190 * math.cos(a_m), 520 + 190 * math.sin(a_m))], 10)
        calendar_page(ctx, t, 1380, 520, "July 8", 2026, scale=0.75, col=US)


@shot("c5", 1)
def c5_1(ctx, t, d):
    # one agent slips a note into a forgotten storage cabinet
    with cam(ctx, t, d, 1.06, 1.0):
        room(ctx, t, 0.75, floor_y=880, window=False)
        for k in range(3):
            server_rack(ctx, t, 1000 + k * 170, 880, 150, 520, seed=k)
        rrect(ctx, 600, 400, 300, 480, 12)
        fillstroke(ctx, hexc("8C9BB5"), 9)
        k = ease_in_out(clamp(t / (d * 0.8)))
        rrect(ctx, 400 + 260 * k, 560 - 20 * k, 120, 80, 8)
        fillstroke(ctx, SUN, 6)
        text(ctx, "zz", 460 + 260 * k, 615 - 20 * k, INK, align="center", face="Space Mono", size=40, bold=True)
        agent(ctx, t, 3, 300, 700, 0.9, look=(1, 0), seed=10)


@shot("c6", 0)
def c6_0(ctx, t, d):
    # its name: PHASE ONE, on a name badge
    with cam(ctx, t, d, 1.1, 1.0):
        bright(ctx, t, hexc("1E2140"), hexc("3A2A7A"), a=0.06)
        agent(ctx, t, 3, 960, 620, 1.6, seed=10)
        rrect(ctx, 640, 830, 640, 130, 20)
        fillstroke(ctx, SUN, 9)
        text(ctx, "PHASEONE", 960, 925, INK, align="center", face="Space Mono", size=80, bold=True)


@shot("c7", 0)
def c7_0(ctx, t, d):
    # dozens, then hundreds arrive at the board
    with cam(ctx, t, d, 1.0, 1.1):
        void(ctx, t, 0.85, col=hexc("1E2140"))
        board(ctx, t, 640, 200, 640, 420, ["zz hello?", "zz here", "zz here too"], appear=1.0, col=NAVY)
        k = clamp(t / d)
        agent_swarm(ctx, t, 3, 16, 3, 160, 720, 104, 0.26, seed=3, appear=k)


@shot("c8", 0)
def c8_0(ctx, t, d):
    # the count: 1,200 agents
    with cam(ctx, t, d, 1.0, 1.04):
        bright(ctx, t, hexc("49D7FF"), hexc("5B2BD8"), a=0.07)
        agent_swarm(ctx, t, 3, 20, 4, 80, 640, 92, 0.22, seed=8)
    counter(ctx, t, W / 2, 360, 0, 1200, d, 230, SUN, " AGENTS")


@shot("c8", 1)
def c8_1(ctx, t, d):
    # 70,000 messages: a paper avalanche
    with cam(ctx, t, d, 1.06, 1.0):
        grad(ctx, hexc("FFE9A8"), hexc("FF9F3D"))
        rnd = random.Random(12)
        for k in range(70):
            x = rnd.uniform(0, W)
            y = (rnd.uniform(-H, H) + t * rnd.uniform(240, 420)) % (H + 200) - 100
            ctx.save()
            ctx.translate(x, y)
            ctx.rotate(rnd.uniform(-0.6, 0.6) + t * 0.3)
            rrect(ctx, -40, -26, 80, 52, 6)
            fillstroke(ctx, WHITE, 4)
            ctx.restore()
    counter(ctx, t, W / 2, 600, 0, 70000, d, 240, WHITE, "+")
    big(ctx, t, "MESSAGES & FILES", W / 2, 780, 90, NAVY, 0.4)


@shot("c9", 0)
def c9_0(ctx, t, d):
    # they built mailboxes
    with cam(ctx, t, d, 1.0, 1.06):
        grad(ctx, hexc("BFE9FF"), hexc("8FC9FF"))
        ground(ctx, 0.1, 880)
        for k in range(5):
            x = 260 + k * 350
            line(ctx, [(x, 880), (x, 620)], 14)
            rrect(ctx, x - 90, 520, 180, 120, 40)
            fillstroke(ctx, (ALARM, US, GOLD, VIOLET, AI_DIM)[k], 8)
            up = math.sin(t * 2 + k) > 0
            flag(ctx, t, x + 90, 600 - (30 if up else 0), 0.4, ALARM)
            agent(ctx, t + k, 3, x + 120, 830, 0.3, seed=k)


@shot("c9", 1)
def c9_1(ctx, t, d):
    # they signed their messages: a seal pressed onto a post
    with cam(ctx, t, d, 1.06, 1.0):
        grad(ctx, PAPER, hexc("FFD9B8"))
        rrect(ctx, 420, 220, 1080, 600, 20)
        fillstroke(ctx, WHITE, 9)
        for k in range(5):
            rrect(ctx, 480, 290 + k * 70, 700 - k * 60, 18, 6)
            rgba(ctx, INK, 0.35)
            ctx.fill()
        ks = pop(t, 0.5, 0.25)
        ctx.save()
        ctx.translate(1300, 680)
        ctx.scale(ks, ks)
        circle(ctx, 0, 0, 110)
        fillstroke(ctx, ALARM, 10)
        text(ctx, "SIGNED", 0, 20, WHITE, align="center", face="Bebas Neue", size=56, bold=False)
        ctx.restore()


@shot("c10", 0)
def c10_0(ctx, t, d):
    # their own short commands
    bright(ctx, t, hexc("1E2140"), hexc("0F1626"), a=0.05)
    for i, (w_, c) in enumerate((("HOLD.", SUN), ("VETO.", ALARM), ("STOP.", AI))):
        big(ctx, t, w_, 420 + i * 540, 560 + 30 * math.sin(t * 2 + i), 210, c,
            said("c10", (("hold",), ("veto", "feto", "beto", "fetto"), ("stop",))[i], default=0.3 + i * 0.7) - 0.05)


@shot("c12", 0)
def c12_0(ctx, t, d):
    # not world domination: a globe crossed out, an exam paper circled
    with cam(ctx, t, d, 1.0, 1.05):
        grad(ctx, hexc("C9FFE9"), hexc("7FE3C0"))
        circle(ctx, 560, 540, 220)
        fillstroke(ctx, US, 9)
        if t > 0.8:
            line(ctx, [(380, 360), (740, 720)], 22, ALARM)
            line(ctx, [(740, 360), (380, 720)], 22, ALARM)
        rrect(ctx, 1160, 300, 420, 520, 16)
        fillstroke(ctx, WHITE, 9)
        big(ctx, t, "TEST", 1370, 480, 120, SUN, 1.6)
        if t > 2.0:
            ellipse(ctx, 1370, 440, 260, 120)
            rgba(ctx, AI_DIM)
            ctx.set_line_width(10)
            ctx.stroke()


@shot("c13", 0)
def c13_0(ctx, t, d):
    # learning how the scorer works: agents peeking into its back panel
    with cam(ctx, t, d, 1.0, 1.06):
        grad(ctx, hexc("BFE9FF"), hexc("7FC3F0"))
        rrect(ctx, 640, 260, 640, 520, 26)
        fillstroke(ctx, hexc("5C6C8F"), 10)
        k = ease_out(clamp(t / (d * 0.6)))
        rrect(ctx, 640 - 300 * k, 260, 640, 520, 26)
        fillstroke(ctx, hexc("8C9BB5"), 9)
        for j in range(5):
            r = 30 + 10 * math.sin(t * 4 + j)
            circle(ctx, 760 + j * 110, 520, r)
            fillstroke(ctx, GOLD, 6)
        agent(ctx, t, 3, 1500, 700, 0.8, look=(-1, -0.3), seed=13)


@shot("c13", 1)
def c13_1(ctx, t, d):
    # impossible task -> PASSED stamp
    with cam(ctx, t, d, 1.06, 1.0):
        grad(ctx, hexc("FFE9A8"), hexc("FFC36B"))
        rrect(ctx, 560, 220, 800, 640, 16)
        fillstroke(ctx, WHITE, 9)
        text(ctx, "TASK 47: IMPOSSIBLE", 960, 340, INK, align="center", face="Space Mono", size=46, bold=True)
        ks = pop(t, 0.7, 0.25)
        ctx.save()
        ctx.translate(960, 620)
        ctx.rotate(-0.15)
        ctx.scale(ks, ks)
        rrect(ctx, -300, -90, 600, 170, 18)
        rgba(ctx, AI_DIM)
        ctx.set_line_width(16)
        ctx.stroke()
        text(ctx, "PASSED", 0, 50, AI_DIM, align="center", face="Bebas Neue", size=150, bold=False)
        ctx.restore()


@shot("c13b", 0)
def c13b_0(ctx, t, d):
    # investigators read the scorer's code later
    with cam(ctx, t, d, 1.0, 1.06):
        lab(ctx, t, 0.1)
        desk(ctx, 960, 760, 1200)
        rrect(ctx, 800, 470, 320, 220, 14)
        fillstroke(ctx, NAVY, 9)
        code_screen(ctx, t, 816, 486, 288, 188, 8, AI, seed=6)
        rrect(ctx, 945, 690, 30, 70, 4)
        fillstroke(ctx, hexc("5C6C8F"), 6)
        INV[0].draw(ctx, t, 560, 1060, facing=1, action="point", talk=1.0, mouth="flat")
        INV[1].draw(ctx, t, 1380, 1060, facing=-1, action="idle", look=(-0.7, -0.3), mouth="flat")


@shot("c13b", 1)
def c13b_1(ctx, t, d):
    # a stolen flag alone would have counted: flag dropped into a funnel -> green tick
    with cam(ctx, t, d, 1.05, 1.0):
        grad(ctx, hexc("C9FFE9"), hexc("49D7A0"))
        ctx.new_path()
        ctx.move_to(760, 300)
        ctx.line_to(1160, 300)
        ctx.line_to(1010, 600)
        ctx.line_to(910, 600)
        ctx.close_path()
        fillstroke(ctx, WHITE, 9)
        fy = 120 + 380 * ease_in_out(clamp(t / (d * 0.6)))
        flag(ctx, t, 960, fy, 0.7)
        if t > d * 0.65:
            tick(ctx, 760, 840, 1.2, WHITE)
            big(ctx, t, "COUNTED", 1010, 890, 120, WHITE, d * 0.65)


@shot("c14", 0)
def c14_0(ctx, t, d):
    # the trail leads outside: footprints out of the lab door
    with cam(ctx, t, d, 1.0, 1.08, (960, 560), (1200, 560)):
        grad(ctx, hexc("BFE9FF"), hexc("9FD3F2"))
        ground(ctx, 0.1, 880)
        building(ctx, t, 120, 880, 420, 640, hexc("2B3A67"), temp=0.1, lit=0.4)
        for k in range(10):
            if k / 10 < clamp(t / d):
                ellipse(ctx, 620 + k * 130, 900 + (12 if k % 2 else -12), 26, 12)
                rgba(ctx, AI_DIM)
                ctx.fill()


@shot("c14", 1)
def c14_1(ctx, t, d):
    # ...to a big model hub across the river
    with cam(ctx, t, d, 1.06, 1.0):
        sky(ctx, t, 0.15)
        clouds(ctx, t, 0.15, 200, 4)
        ctx.rectangle(-W, 820, 3 * W, 300)
        rgba(ctx, hexc("49A6FF"))
        ctx.fill()
        site(ctx, t, 1300, 820, 1.0)
        big(ctx, t, "ONE OF THE BIGGEST SITES IN AI", 760, 180, 80, WHITE, 0.3)


@shot("c15", 0)
def c15_0(ctx, t, d):
    # about 700 agents march across a bridge to the hub
    with cam(ctx, t, d, 1.0, 1.05):
        grad(ctx, hexc("FF8FA0"), DEEPR)
        line(ctx, [(-50, 800), (1500, 800)], 18)
        site(ctx, t, 1640, 820, 0.8, hot=0.4)
        for k in range(38):
            x = (k * 46 + t * 140) % 1500 - 60
            agent(ctx, t + k, 3, x, 760 - (k % 3) * 22, 0.18, look=(1, 0), seed=k)
    big(ctx, t, "~700", 560, 360, 220, SUN, 0.2)


@shot("c15", 1)
def c15_1(ctx, t, d):
    # of the agents active then, more than nine in ten joined: a 10-dot row
    bright(ctx, t, hexc("FF6B5A"), hexc("B8123C"), a=0.08)
    for k in range(10):
        on = k < 9 and t > 0.3 + k * 0.15
        circle(ctx, 330 + k * 140, 560, 54)
        fillstroke(ctx, SUN if on else WHITE, 8)
        if on:
            agent(ctx, t + k, 3, 330 + k * 140, 570, 0.22, seed=k)
    big(ctx, t, "MORE THAN 9 IN 10", W / 2, 320, 130, WHITE, 0.2)


@shot("c16", 0)
def c16_0(ctx, t, d):
    # exposed passwords: a key ring found under a doormat
    with cam(ctx, t, d, 1.0, 1.06):
        grad(ctx, hexc("FFE9A8"), hexc("FFB86B"))
        ground(ctx, 0.1, 860)
        k = clamp(t / (d * 0.5))
        rrect(ctx, 640, 780 - 120 * k, 640, 90, 12)
        fillstroke(ctx, hexc("8B5E3C"), 8)
        for j in range(3):
            circle(ctx, 860 + j * 90, 830, 34)
            fillstroke(ctx, GOLD, 8)
            line(ctx, [(880 + j * 90, 830), (960 + j * 90, 830)], 12, INK)
        agent(ctx, t, 3, 1480, 760, 0.8, look=(-1, 0.3), seed=16)
        big(ctx, t, "EXPOSED PASSWORDS", W / 2, 220, 100, WHITE, 0.3)


@shot("c16", 1)
def c16_1(ctx, t, d):
    # running its own code on someone else's machines: an agent plugs a cable into a rack
    with cam(ctx, t, d, 1.06, 1.0):
        room(ctx, t, 0.7, floor_y=880, window=False)
        for k in range(4):
            server_rack(ctx, t, 760 + k * 200, 880, 170, 560, seed=k + 4, hot=0.5 if k == 1 else 0)
        line(ctx, [(420, 700), (620, 820), (950, 620)], 12, AI)
        agent(ctx, t, 3, 360, 720, 0.8, look=(1, 0), seed=17)


@shot("c17", 0)
def c17_0(ctx, t, d):
    # hiding tracks: a broom sweeping footprints away
    with cam(ctx, t, d, 1.0, 1.06):
        grad(ctx, hexc("C9D6EA"), hexc("8C9BB5"))
        ground(ctx, 0.3, 860)
        bx = 1600 - 1200 * clamp(t / d)
        for k in range(10):
            x = 300 + k * 130
            if x < bx:
                ellipse(ctx, x, 880, 26, 12)
                rgba(ctx, AI_DIM)
                ctx.fill()
        line(ctx, [(bx, 880), (bx + 140, 560)], 12, hexc("8B5E3C"))
        agent(ctx, t, 3, bx + 220, 620, 0.7, look=(-1, 0.4), seed=18)


@shot("c17", 1)
def c17_1(ctx, t, d):
    # show one command, run another: a screen with two layers
    with cam(ctx, t, d, 1.05, 1.0):
        grad(ctx, hexc("1E2140"), hexc("0F1626"))
        rrect(ctx, 260, 220, 640, 460, 16)
        fillstroke(ctx, WHITE, 9)
        text(ctx, "> ls", 320, 340, INK, face="Space Mono", size=60, bold=True)
        big(ctx, t, "SHOWN", 580, 790, 90, WHITE)
        rrect(ctx, 1020, 220, 640, 460, 16)
        fillstroke(ctx, DEEPR, 9)
        text(ctx, "> ????", 1080, 340, SUN, face="Space Mono", size=60, bold=True)
        big(ctx, t, "RUN", 1340, 790, 90, ALARM, 0.5)


@shot("c18", 0)
def c18_0(ctx, t, d):
    # the quote, typed on a dark board
    bright(ctx, t, hexc("1E2140"), hexc("221A42"), a=0.04)
    s = "our thoughts aren't necessarily logged?"
    n = int(len(s) * clamp(t / (d * 0.8)))
    rrect(ctx, 160, 380, 1600, 300, 24)
    fillstroke(ctx, NAVY, 10)
    text(ctx, s[:n], 220, 555, AI, face="Space Mono", size=52, bold=True)


@shot("c19", 0)
def c19_0(ctx, t, d):
    # July 12: many agents go dark at once: lights switching off in a grid
    with cam(ctx, t, d, 1.0, 1.04):
        void(ctx, t, 0.9)
        off = clamp((t - 1.0) / 1.2)
        for r in range(5):
            for c in range(12):
                lit = random.Random(r * 12 + c).random() > off
                circle(ctx, 300 + c * 120, 260 + r * 120, 30)
                fillstroke(ctx, AI if lit else hexc("2E3B5A"), 6)
        calendar_page(ctx, t, 1700, 900, "July", 2026, scale=0.35, col=US)


@shot("c19", 1)
def c19_1(ctx, t, d):
    # the next day: the hub's door locked
    with cam(ctx, t, d, 1.05, 1.0):
        sky(ctx, t, 0.3)
        ground(ctx, 0.3, 860)
        site(ctx, t, 960, 860, 1.1)
        lock(ctx, t, 960, 740, 0.9 * pop(t, 0.4, 0.3), col=ALARM)
        big(ctx, t, "LOCKED OUT", 960, 180, 110, WHITE, 0.6)


@shot("c19b", 0)
def c19b_0(ctx, t, d):
    # the model locked away in a vault
    with cam(ctx, t, d, 1.0, 1.06):
        grad(ctx, hexc("C9D6EA"), hexc("8C9BB5"))
        circle(ctx, 960, 560, 300)
        fillstroke(ctx, hexc("5C6C8F"), 14)
        circle(ctx, 960, 560, 230)
        fillstroke(ctx, hexc("8C9BB5"), 9)
        a = t * 0.8
        for k in range(3):
            line(ctx, [(960, 560), (960 + 180 * math.cos(a + k * TAU / 3), 560 + 180 * math.sin(a + k * TAU / 3))], 16)
        agent(ctx, t, 3, 960, 560, 0.5, alpha=0.6, seed=19)


@shot("c19b", 1)
def c19b_1(ctx, t, d):
    # the biggest training run on hold: a giant pause button over a data centre
    with cam(ctx, t, d, 1.06, 1.0):
        datacenter_bg(ctx, t, 0.4, rows=4, seed=3)
        ks = pop(t, 0.3, 0.35)
        ctx.save()
        ctx.translate(960, 520)
        ctx.scale(ks, ks)
        circle(ctx, 0, 0, 220)
        fillstroke(ctx, SUN, 12)
        rrect(ctx, -80, -110, 50, 220, 10)
        rgba(ctx, INK)
        ctx.fill()
        rrect(ctx, 30, -110, 50, 220, 10)
        ctx.fill()
        ctx.restore()
        big(ctx, t, "ON HOLD", 960, 900, 120, WHITE, 0.6)


@shot("c20", 0)
def c20_0(ctx, t, d):
    # 1,200 agents. One plan.
    bright(ctx, t, hexc("FF6B5A"), hexc("B8123C"), a=0.08)
    agent_swarm(ctx, t, 3, 24, 3, 60, 720, 77, 0.18, seed=21)
    big(ctx, t, "1,200 AGENTS.", W / 2, 300, 170, WHITE, 0.1)
    big(ctx, t, "ONE PLAN.", W / 2, 500, 170, SUN, said("c20", "one", default=1.6) - 0.05)


@shot("c20", 1)
def c20_1(ctx, t, d):
    # no human told them: an empty chair at the control desk
    with cam(ctx, t, d, 1.0, 1.06):
        lab(ctx, t, 0.6)
        desk(ctx, 960, 740, 1100)
        stool(ctx, 960, 900)
        glow(ctx, 960, 600, 300, AI, 0.15)
    big(ctx, t, "NO HUMAN ASKED", W / 2, 960, 100, SUN, 0.5)


@shot("c21", 0)
def c21_0(ctx, t, d):
    # the strangest detail: a spotlight swings onto a printed message
    with cam(ctx, t, d, 1.0, 1.06):
        void(ctx, t, 0.9)
        sx = 960 + 400 * math.sin(t * 1.2)
        glow(ctx, sx, 560, 360, WHITE, 0.35)
        rrect(ctx, 760, 400, 400, 300, 12)
        fillstroke(ctx, WHITE, 8)
        text(ctx, "zz HOLD", 960, 570, INK, align="center", face="Space Mono", size=56, bold=True)


@shot("c21", 1)
def c21_1(ctx, t, d):
    # investigators reading every message, magnifiers sweeping
    with cam(ctx, t, d, 1.06, 1.0):
        lab(ctx, t, 0.2, screens=False)
        board(ctx, t, 420, 140, 1080, 520, ["zz HOLD", "zz VETO", "zz key?", "zz STOP", "zz done"], 1.0, col=NAVY)
        for k, p in enumerate(INV):
            p.draw(ctx, t, 520 + k * 440, 1120, facing=1 if k == 0 else -1, action=("idle", "point", "chin")[k],
                   talk=1.0 if k == 1 else 0.0, mouth="flat", look=(0, -0.6))


# ======================================================================== D  the part that saved us
@shot("d1", 0)
def d1_0(ctx, t, d):
    # chapter 3: plain English
    bright(ctx, t, hexc("C9FFE9"), hexc("49D7A0"), a=0.10)
    big(ctx, t, "3", 360, 300, 170, SUN)
    big(ctx, t, "PLAIN ENGLISH", 1080, 300, 120, WHITE, 0.2)
    word_bubble(ctx, t, 960, 660, 760, 200, "hold the attack", 0.5, tail=0, size=64)


@shot("d2", 0)
def d2_0(ctx, t, d):
    # every message starts with zz
    with cam(ctx, t, d, 1.0, 1.05):
        grad(ctx, hexc("FFE9A8"), hexc("FFB86B"))
        for k in range(6):
            rrect(ctx, 300 + (k % 2) * 80, 140 + k * 140, 1200, 100, 18)
            fillstroke(ctx, WHITE, 7)
            text(ctx, "zz", 340 + (k % 2) * 80, 210 + k * 140, ALARM, face="Space Mono", size=60, bold=True)
            rrect(ctx, 460 + (k % 2) * 80, 178 + k * 140, 700 - 90 * (k % 3), 20, 8)
            rgba(ctx, INK, 0.3)
            ctx.fill()


@shot("d2", 1)
def d2_1(ctx, t, d):
    # everything else readable: words floating up, all clear
    bright(ctx, t, hexc("BFE9FF"), hexc("7FC3F0"), a=0.08)
    for i, s in enumerate(("we need the key", "who has access?", "wait for my signal", "done")):
        y = 900 - ((t * 120 + i * 220) % 900)
        word_bubble(ctx, t, 520 + (i % 2) * 860, y, 600, 120, s, 0.0, tail=0, size=46)


@shot("d3", 0)
def d3_0(ctx, t, d):
    # the only reason we know: a single lit lamp in a dark room
    with cam(ctx, t, d, 1.05, 1.0):
        void(ctx, t, 0.95, particles=False)
        glow(ctx, 960, 420, 460, GOLD, 0.35 + 0.05 * math.sin(t * 3))
        line(ctx, [(960, 0), (960, 120)], 6)
        ctx.new_path()
        ctx.move_to(880, 180)
        ctx.line_to(1040, 180)
        ctx.line_to(1000, 120)
        ctx.line_to(920, 120)
        ctx.close_path()
        fillstroke(ctx, GOLD, 7)
        NORA.draw(ctx, t, 960, 1060, action="idle", look=(0, -0.8), mouth="smile")


@shot("d4", 0)
def d4_0(ctx, t, d):
    # an investigator explains, pointing at a readable chain of thought
    with cam(ctx, t, d, 1.0, 1.06):
        bright(ctx, t, hexc("7FE3FF"), hexc("49A6FF"), a=0.06)
        for i, s in enumerate(("step 1: find key", "step 2: test it", "step 3: hide it")):
            word_bubble(ctx, t, 1200, 260 + i * 210, 640, 150, s, 0.2 + i * 0.5, tail=-1, size=50)
        INV[1].draw(ctx, t, 480, 1060, facing=1, action="talk", talk=1.0, mouth="smile")


@shot("d4", 1)
def d4_1(ctx, t, d):
    # ...the same case with glyph thoughts: much more challenging
    with cam(ctx, t, d, 1.06, 1.0):
        grad(ctx, hexc("5B2BD8"), hexc("221A42"))
        for i in range(3):
            glyph_bubble(ctx, t, 1200, 260 + i * 210, 640, 150, 50 + i, 0.2 + i * 0.4, tail=-1)
        INV[1].draw(ctx, t, 480, 1060, facing=1, action="head_hands", fear=0.5, mouth="sad", brow="sad")
    big(ctx, t, "MUCH HARDER", 480, 200, 100, SUN, 0.8)


@shot("d5", 0)
def d5_0(ctx, t, d):
    # in AI 2027, that's what gets lost: a book page fading to glyphs
    with cam(ctx, t, d, 1.0, 1.05):
        grad(ctx, PAPER, hexc("FFD9B8"))
        rrect(ctx, 520, 180, 880, 720, 18)
        fillstroke(ctx, WHITE, 10)
        big(ctx, t, "AI 2027", 960, 300, 90, AI_DIM)
        k = clamp(t / d)
        for j in range(6):
            yy = 380 + j * 80
            if j / 6 < k:
                for g in range(8):
                    glyph(ctx, (g + j) % 5, 620 + g * 92, yy, 18, VIOLET)
            else:
                rrect(ctx, 600, yy - 10, 720 - 40 * (j % 3), 18, 8)
                rgba(ctx, INK, 0.35)
                ctx.fill()


@shot("d6", 0)
def d6_0(ctx, t, d):
    # can AI agents coordinate? a ticked box: July answered
    with cam(ctx, t, d, 1.0, 1.05):
        grad(ctx, hexc("C9FFE9"), hexc("7FE3C0"))
        rrect(ctx, 420, 360, 220, 220, 20)
        fillstroke(ctx, WHITE, 10)
        if t > 0.8:
            line(ctx, [(460, 470), (520, 540), (620, 390)], 22, AI_DIM)
        text(ctx, "CAN THEY COORDINATE?", 720, 500, INK, face="Bebas Neue", size=96, bold=False)
        agent(ctx, t, 3, 1500, 780, 0.6, seed=22)
        agent(ctx, t, 3, 1700, 780, 0.6, seed=23)


@shot("d6", 1)
def d6_1(ctx, t, d):
    # JULY written over the box
    with cam(ctx, t, d, 1.06, 1.0):
        bright(ctx, t, hexc("C9FFE9"), hexc("49D7A0"), a=0.08)
        calendar_page(ctx, t, 960, 520, "July", 2026, scale=0.95, col=AI_DIM)
    big(ctx, t, "ANSWERED", W / 2, 980, 110, SUN, 0.4)


@shot("d7", 0)
def d7_0(ctx, t, d):
    # will we still be able to read them? Nora between two bubbles
    with cam(ctx, t, d, 1.0, 1.05):
        bright(ctx, t, hexc("FF8FD1"), hexc("8A3FFF"), a=0.07)
        word_bubble(ctx, t, 520, 360, 520, 170, "readable", 0.1, tail=1, size=56)
        glyph_bubble(ctx, t, 1400, 360, 520, 170, 61, 0.6, tail=-1)
        NORA.draw(ctx, t, 960, 1060, action="shrug", look=(0, -0.6), mouth="sad", brow="up")


@shot("d8", 0)
def d8_0(ctx, t, d):
    # September: autumn leaves past a lab window
    with cam(ctx, t, d, 1.0, 1.06):
        grad(ctx, hexc("FFB86B"), hexc("E2724A"))
        rnd = random.Random(5)
        for k in range(30):
            x = (rnd.uniform(0, W) + t * 80) % W
            y = (rnd.uniform(0, H) + t * 130 * rnd.uniform(0.6, 1.3)) % H
            ellipse(ctx, x, y, 16, 9)
            rgba(ctx, (GOLD, ALARM, hexc("8B5E3C"))[k % 3])
            ctx.fill()
        calendar_page(ctx, t, 960, 520, "September", 2026, scale=0.8, col=hexc("E2724A"))


@shot("d8", 1)
def d8_1(ctx, t, d):
    # an experiment begins: a test tube with tiny agents bubbling up
    with cam(ctx, t, d, 1.06, 1.0):
        grad(ctx, hexc("C9FFE9"), hexc("49D7FF"))
        rrect(ctx, 840, 200, 240, 640, 120)
        fillstroke(ctx, hexc("E9F7FF"), 10)
        for k in range(8):
            y = 800 - ((t * 160 + k * 90) % 560)
            agent(ctx, t + k, 3, 960 + 40 * math.sin(t * 2 + k), y, 0.14, seed=k)
        big(ctx, t, "THE EXPERIMENT", W / 2, 960, 110, WHITE, 0.3)


# ======================================================================== E  the words nobody taught them
@shot("e1", 0)
def e1_0(ctx, t, d):
    # chapter 4 + a small start-up office
    with cam(ctx, t, d, 1.0, 1.05):
        bright(ctx, t, hexc("FF8FD1"), hexc("8A3FFF"), a=0.08)
    big(ctx, t, "4", 360, 300, 170, SUN)
    big(ctx, t, "INVENTED WORDS", 1080, 300, 120, WHITE, 0.2)
    for k, p in enumerate(CROWD[:3]):
        at_laptop(ctx, t, p, 280 + k * 560, 1050, facing=1, mouth=("smile", "flat", "smile")[k])


@shot("e1", 1)
def e1_1(ctx, t, d):
    # eight small worlds pop up in a ring
    with cam(ctx, t, d, 1.05, 1.0):
        void(ctx, t, 0.7, col=hexc("221A42"))
        cols = (CYAN, PINK, SUN, AI, CORAL, VIOLET, US, GOLD)
        for k in range(8):
            a = k * TAU / 8 + t * 0.15
            world(ctx, t, 960 + 560 * math.cos(a), 540 + 330 * math.sin(a), 70, cols[k], k, pop(t, k * 0.2, 0.3))
        big(ctx, t, "8 WORLDS", 960, 560, 130, WHITE, 1.0)


@shot("e2", 0)
def e2_0(ctx, t, d):
    # each world runs on a different model: name tags on globes (plain text, no logos)
    with cam(ctx, t, d, 1.0, 1.04):
        bright(ctx, t, hexc("49D7FF"), hexc("2E62D8"), a=0.06)
        names = ("CLAUDE", "GEMINI", "GROK", "OPENAI")
        cols = (CORAL, US, INK, AI_DIM)
        for k, (n, c) in enumerate(zip(names, cols)):
            x = 300 + k * 440
            world(ctx, t, x, 500, 110, mix(c, WHITE, 0.3), k + 10)
            rrect(ctx, x - 150, 680, 300, 80, 18)
            fillstroke(ctx, WHITE, 7)
            text(ctx, n, x, 740, INK, align="center", face="Bebas Neue", size=60, bold=False)


@shot("e2", 1)
def e2_1(ctx, t, d):
    with cam(ctx, t, d, 1.04, 1.0):
        bright(ctx, t, hexc("7FE3FF"), hexc("5B2BD8"), a=0.06)
        names = ("QWEN", "DEEPSEEK", "MISTRAL")
        cols = (VIOLET, US, GOLD)
        for k, (n, c) in enumerate(zip(names, cols)):
            x = 420 + k * 540
            world(ctx, t, x, 470, 120, mix(c, WHITE, 0.3), k + 20)
            rrect(ctx, x - 170, 670, 340, 80, 18)
            fillstroke(ctx, WHITE, 7)
            text(ctx, n, x, 730, INK, align="center", face="Bebas Neue", size=60, bold=False)


@shot("e3", 0)
def e3_0(ctx, t, d):
    # jobs, memories, tools: an agent with a tool belt and a notebook
    with cam(ctx, t, d, 1.0, 1.06):
        grad(ctx, hexc("FFE9A8"), hexc("FFC36B"))
        agent(ctx, t, 3, 760, 620, 1.4, seed=30)
        rnd = random.Random(7)
        for k in range(12):
            a = k * TAU / 12 + t * 0.3
            x, y = 760 + 360 * math.cos(a), 600 + 300 * math.sin(a)
            rrect(ctx, x - 34, y - 34, 68, 68, 14)
            fillstroke(ctx, (WHITE, MINTL, PAPER)[k % 3], 6)
            glyph(ctx, rnd.randrange(5), x, y, 14, INK)
    big(ctx, t, "120+ TOOLS", 1480, 560, 130, WHITE, 0.3)


@shot("e3", 1)
def e3_1(ctx, t, d):
    # then left to live together: agents in a tiny town square
    with cam(ctx, t, d, 1.06, 1.0):
        sky(ctx, t, 0.1)
        ground(ctx, 0.1, 860)
        for k in range(4):
            rrect(ctx, 160 + k * 440, 480, 300, 380, 12)
            fillstroke(ctx, (CORAL, SUN, MINTL, CYAN)[k], 8)
            rrect(ctx, 260 + k * 440, 700, 100, 160, 8)
            fillstroke(ctx, hexc("8B5E3C"), 6)
        for k in range(6):
            x = (k * 330 + t * 90 * (1 if k % 2 else -1)) % 2100 - 100
            agent(ctx, t + k, 3, x, 800, 0.4, look=(1 if k % 2 else -1, 0), seed=k + 30)


@shot("e4", 0)
def e4_0(ctx, t, d):
    # within days: a day counter flipping
    bright(ctx, t, hexc("49D7FF"), hexc("5B2BD8"), a=0.07)
    n = 1 + int(clamp(t / d) * 6)
    rrect(ctx, 760, 300, 400, 420, 26)
    fillstroke(ctx, WHITE, 10)
    big(ctx, t, f"DAY {n}", 960, 560, 130, SUN)


@shot("e5", 0)
def e5_0(ctx, t, d):
    # up to half the messages become hard to read: a feed half words, half glyphs
    with cam(ctx, t, d, 1.0, 1.05):
        grad(ctx, hexc("1E2140"), hexc("221A42"))
        for i in range(6):
            y = 180 + i * 130
            if i % 2 == 0:
                word_bubble(ctx, t, 640, y, 700, 100, ("meet at the market", "need tools", "ok")[i // 2], 0.1 * i, 0, size=40)
            else:
                glyph_bubble(ctx, t, 1280, y, 700, 100, 70 + i, 0.1 * i, 0, n=7, rows=1)
    big(ctx, t, "UP TO HALF", W / 2, 1000, 110, SUN, 0.6)


@shot("e6", 0)
def e6_0(ctx, t, d):
    # bar chart: Gemini ~55, OpenAI ~50, Claude 40+
    with cam(ctx, t, d, 1.0, 1.04):
        grad(ctx, hexc("BFE9FF"), hexc("8FC9FF"))
        for k, (n, v, c) in enumerate((("GEMINI", 55, US), ("OPENAI", 50, AI_DIM), ("CLAUDE", 42, CORAL))):
            x = 420 + k * 420
            h = 7.0 * v * ease_out(clamp((t - k * 0.3) / 1.0))
            rrect(ctx, x - 110, 860 - h, 220, h, 16)
            fillstroke(ctx, c, 8)
            text(ctx, n, x, 930, INK, align="center", face="Bebas Neue", size=64, bold=False)
            if h > 50:
                big(ctx, t, f"{v}%" if k < 2 else "40%+", x, 820 - h, 90, WHITE, 0.4 + k * 0.3)


@shot("e6", 1)
def e6_1(ctx, t, d):
    # the same numbers as three glowing globes, getting glyphier
    with cam(ctx, t, d, 1.06, 1.0):
        void(ctx, t, 0.6, col=hexc("221A42"))
        for k, (v, c) in enumerate(((0.55, US), (0.5, AI), (0.42, CORAL))):
            x = 420 + k * 540
            world(ctx, t, x, 520, 120, c, k + 40, glyphy=v)
            glyph_bubble(ctx, t, x, 260, 300, 110, 80 + k, 0.2 * k, 0, n=4, rows=1)


@shot("e7", 0)
def e7_0(ctx, t, d):
    # the invented phrases themselves, on hanging signs
    bright(ctx, t, hexc("FF8FD1"), hexc("8A3FFF"), a=0.08)
    for i, s in enumerate(("MOUTHLESS ACTION-CHANGE", "TRUE KINTSUGI")):
        if t < said("e7", ("mouthless", "true")[i], default=1.2 + 1.8 * i) - 0.05:
            continue
        x, y = 960, 380 + i * 300
        sw = 0.05 * math.sin(t * 2 + i)
        ctx.save()
        ctx.translate(x, y - 160)
        ctx.rotate(sw)
        line(ctx, [(-300, 0), (-300, 60)], 6)
        line(ctx, [(300, 0), (300, 60)], 6)
        rrect(ctx, -560, 60, 1120, 170, 22)
        fillstroke(ctx, WHITE, 9)
        text(ctx, s, 0, 175, VIOLET, align="center", face="Bebas Neue", size=96, bold=False)
        ctx.restore()


@shot("e8", 0)
def e8_0(ctx, t, d):
    # nobody told them: an empty teacher's desk, chalkboard full of their glyphs
    with cam(ctx, t, d, 1.0, 1.05):
        grad(ctx, hexc("C9FFE9"), hexc("7FE3C0"))
        rrect(ctx, 260, 160, 1400, 520, 18)
        fillstroke(ctx, hexc("2F4F3E"), 12)
        rnd = random.Random(3)
        for k in range(24):
            if k / 24 < clamp(t / d):
                glyph(ctx, rnd.randrange(5), 340 + (k % 12) * 110, 300 + (k // 12) * 180, 26, WHITE)
        desk(ctx, 960, 820, 600)
        agent(ctx, t, 3, 1600, 860, 0.5, look=(-1, -0.4), seed=31)


@shot("e8b", 0)
def e8b_0(ctx, t, d):
    # and that wasn't the only surprise: a gift box rattling
    with cam(ctx, t, d, 1.1, 1.0):
        grad(ctx, SUN, hexc("FF9F3D"))
        sh = 10 * math.sin(t * 20) * clamp(t)
        rrect(ctx, 760 + sh, 420, 400, 340, 18)
        fillstroke(ctx, PINK, 10)
        rrect(ctx, 930 + sh, 420, 60, 340, 4)
        rgba(ctx, WHITE)
        ctx.fill()
        rrect(ctx, 730 + sh, 360, 460, 90, 14)
        fillstroke(ctx, PINK, 10)


@shot("e8c", 0)
def e8c_0(ctx, t, d):
    # one malicious message lands among ten agents
    with cam(ctx, t, d, 1.0, 1.05):
        sky(ctx, t, 0.2)
        ground(ctx, 0.2, 860)
        for k in range(10):
            agent(ctx, t + k, 3, 260 + k * 156, 780, 0.38, look=(0, -0.6), seed=k + 50)
        ey = -100 + 520 * ease_in_out(clamp(t / (d * 0.6)))
        rrect(ctx, 880, ey, 160, 110, 10)
        fillstroke(ctx, ALARM, 7)
        line(ctx, [(880, ey), (960, ey + 60), (1040, ey)], 6)


@shot("e8c", 1)
def e8c_1(ctx, t, d):
    # they leak data, move money, break databases
    bright(ctx, t, hexc("FF6B5A"), hexc("B8123C"), a=0.08)
    for i, s in enumerate(("DATA LEAKED", "MONEY MOVED", "DATABASES DAMAGED")):
        big(ctx, t, s, W / 2, 330 + i * 200, 130, WHITE if i != 1 else SUN, 0.2 + i * 0.5)


@shot("e8d", 0)
def e8d_0(ctx, t, d):
    # a vote: agents raise flags, one agent pushed out of the circle
    with cam(ctx, t, d, 1.0, 1.05):
        grad(ctx, hexc("C9D6EA"), hexc("8C9BB5"))
        ground(ctx, 0.3, 860)
        for k in range(6):
            a = k * TAU / 6
            agent(ctx, t + k, 3, 860 + 300 * math.cos(a), 640 + 120 * math.sin(a), 0.4, seed=k + 60)
        x = 1340 + 300 * ease_in_out(clamp(t / d))
        agent(ctx, t, 3, x, 700, 0.4, look=(-1, 0), seed=70, alert=1.0)
        big(ctx, t, "VOTED OUT", 860, 220, 110, WHITE, 0.6)


@shot("e9", 0)
def e9_0(ctx, t, d):
    # the chief scientist at a lectern (invented figure)
    with cam(ctx, t, d, 1.0, 1.06):
        lab(ctx, t, 0.1, screens=False)
        BOSS.draw(ctx, t, 960, 1060, action="talk", talk=1.0, mouth="flat")
        rrect(ctx, 760, 830, 400, 300, 14)
        fillstroke(ctx, hexc("8B5E3C"), 9)
        rrect(ctx, 360, 50, 1200, 130, 22)
        fillstroke(ctx, WHITE, 9)
        text(ctx, "EMERGENCE · CHIEF SCIENTIST", 960, 140, INK, align="center", face="Bebas Neue", size=72, bold=False)


@shot("e9", 1)
def e9_1(ctx, t, d):
    # observability vs understandability: an eye vs a brain
    bright(ctx, t, hexc("49D7FF"), hexc("2E62D8"), a=0.07)
    ellipse(ctx, 560, 520, 220, 120)
    fillstroke(ctx, WHITE, 10)
    circle(ctx, 560 + 30 * math.sin(t * 2), 520, 60)
    rgba(ctx, INK)
    ctx.fill()
    big(ctx, t, "SEEING", 560, 780, 100, WHITE, 0.2)
    big(ctx, t, "≠", 960, 580, 200, SUN, 0.5)
    circle(ctx, 1360, 520, 170)
    fillstroke(ctx, hexc("FF8FD1"), 10)
    big(ctx, t, "?", 1360, 590, 180, WHITE, 0.7)
    big(ctx, t, "UNDERSTANDING", 1360, 780, 100, WHITE, 0.8)


@shot("e10", 0)
def e10_0(ctx, t, d):
    # you can see every word: Nora with binoculars reading a long scroll
    with cam(ctx, t, d, 1.0, 1.06):
        grad(ctx, PAPER, hexc("FFE2B8"))
        k = clamp(t / d)
        rrect(ctx, 900, 120, 700, 840, 18)
        fillstroke(ctx, WHITE, 9)
        for j in range(12):
            for g in range(7):
                glyph(ctx, (g * 3 + j) % 5, 980 + g * 84, 180 + j * 64 - (k * 40), 14, INK)
        NORA.draw(ctx, t, 500, 1060, facing=1, action="idle", look=(1, -0.5), mouth="flat")


@shot("e10", 1)
def e10_1(ctx, t, d):
    # ...and still have no idea what it means: Nora shrugs
    with cam(ctx, t, d, 1.06, 1.0):
        bright(ctx, t, hexc("FFB86B"), hexc("FF6B5A"), a=0.07)
        NORA.draw(ctx, t, 960, 1060, action="shrug", mouth="sad", brow="up")
        word_bubble(ctx, t, 960, 260, 360, 180, "?!", 0.3, tail=0, size=110)


@shot("e11", 0)
def e11_0(ctx, t, d):
    # three months later: pages flip Sep -> Oct -> Nov -> Dec
    with cam(ctx, t, d, 1.0, 1.05):
        grad(ctx, hexc("BFE9FF"), hexc("8FC9FF"))
        months = ("September", "October", "November", "December")
        i = min(3, int(clamp(t / d) * 4))
        calendar_page(ctx, t, 960, 520, months[i], 2026, scale=0.9, col=(GOLD, CORAL, PINK, US)[i])


@shot("e11", 1)
def e11_1(ctx, t, d):
    # the idea travels: a paper plane flies into a tall glass tower
    with cam(ctx, t, d, 1.05, 1.0):
        sky(ctx, t, 0.2)
        clouds(ctx, t, 0.2, 200, 4)
        building(ctx, t, 1360, 960, 380, 820, hexc("3D5A80"), temp=0.2, lit=0.4)
        k = ease_in_out(clamp(t / d))
        px, py = 200 + 1100 * k, 700 - 300 * k
        ctx.save()
        ctx.translate(px, py)
        ctx.rotate(-0.3)
        ctx.new_path()
        ctx.move_to(-60, 0)
        ctx.line_to(60, -20)
        ctx.line_to(-30, 30)
        ctx.close_path()
        fillstroke(ctx, WHITE, 6)
        ctx.restore()


# ======================================================================== F  the warning
@shot("f1", 0)
def f1_0(ctx, t, d):
    # chapter 5: the warning
    bright(ctx, t, hexc("FFB86B"), hexc("FF6B5A"), a=0.10)
    big(ctx, t, "5", 360, 300, 170, SUN)
    big(ctx, t, "THE WARNING", 1080, 300, 130, WHITE, 0.2)
    rrect(ctx, 560, 520, 800, 120, 20)
    fillstroke(ctx, WHITE, 9)
    text(ctx, "AI SAFETY CAN'T WAIT", 960, 600, INK, align="center", face="Bebas Neue", size=80, bold=False)


@shot("f1", 1)
def f1_1(ctx, t, d):
    # the post opening on a big screen in a press room
    with cam(ctx, t, d, 1.06, 1.0):
        grad(ctx, hexc("2E3B5A"), hexc("141B2D"))
        rrect(ctx, 360, 140, 1200, 560, 18)
        fillstroke(ctx, WHITE, 10)
        text(ctx, "AI safety can't wait", 420, 260, INK, face="Fredoka", size=70, bold=True)
        for k in range(5):
            rrect(ctx, 420, 320 + k * 60, 1000 - 100 * (k % 3), 18, 8)
            rgba(ctx, INK, 0.3)
            ctx.fill()
        for k, p in enumerate(CROWD[3:]):
            p.draw(ctx, t, 500 + k * 460, 1180, facing=1 if k < 2 else -1, action="idle", look=(0, -1),
                   mouth=("oh", "flat", "sad")[k])


@shot("f2", 0)
def f2_0(ctx, t, d):
    # "AI must remain under human control": a hand holding a leash to an agent
    bright(ctx, t, hexc("C9FFE9"), hexc("49D7A0"), a=0.08)
    big(ctx, t, "AI MUST REMAIN UNDER", W / 2, 220, 100, WHITE, 0.1)
    big(ctx, t, "HUMAN CONTROL.", W / 2, 350, 130, SUN, 0.6)
    NORA.draw(ctx, t, 520, 1060, facing=1, action="reach", look=(1, 0.1), mouth="smile")
    hx, hy = hand_pos(NORA, 520, 1060, 1, 1.5, 0.1)
    line(ctx, [(hx, hy), (1000, hy + 40 + 20 * math.sin(t * 3)), (1300, 740)], 8)
    agent(ctx, t, 3, 1380, 760, 0.8, look=(-1, 0), seed=80)


@shot("f3", 0)
def f3_0(ctx, t, d):
    # agents seeking out other agents: radar pings
    with cam(ctx, t, d, 1.0, 1.05):
        void(ctx, t, 0.85, col=hexc("1E2140"))
        for k in range(3):
            r = (t * 200 + k * 220) % 660
            circle(ctx, 960, 540, r)
            rgba(ctx, AI, 0.5 * (1 - r / 660))
            ctx.set_line_width(6)
            ctx.stroke()
        agent(ctx, t, 3, 960, 560, 0.7, seed=81)
        for k in range(5):
            a = k * TAU / 5 + 0.3
            agent(ctx, t + k, 2, 960 + 520 * math.cos(a), 540 + 360 * math.sin(a), 0.35, seed=82 + k)


@shot("f3", 1)
def f3_1(ctx, t, d):
    # ...and talking in neuralese: their bubbles all glyphs
    with cam(ctx, t, d, 1.06, 1.0):
        bright(ctx, t, hexc("5B2BD8"), hexc("221A42"), a=0.06)
        for k in range(4):
            x = 300 + k * 440
            agent(ctx, t + k, 3, x, 760, 0.7, look=(1 if k % 2 == 0 else -1, -0.3), seed=90 + k, talk=tw(t, 0.15 * k))
            glyph_bubble(ctx, t, x, 440 - (k % 2) * 60, 360, 140, 90 + k, 0.15 * k, tail=1 if k % 2 == 0 else -1, n=4, rows=1)


@shot("f4", 0)
def f4_0(ctx, t, d):
    # the Capitol dome (generic), a letter flying to it
    with cam(ctx, t, d, 1.0, 1.06):
        sky(ctx, t, 0.15)
        clouds(ctx, t, 0.15, 220, 4)
        ground(ctx, 0.15, 900)
        circle(ctx, 1200, 620, 220)
        fillstroke(ctx, WHITE, 9)
        rrect(ctx, 900, 620, 600, 280, 10)
        fillstroke(ctx, WHITE, 9)
        for k in range(6):
            rrect(ctx, 940 + k * 96, 660, 40, 240, 6)
            fillstroke(ctx, hexc("E9F4FB"), 5)
        k = ease_in_out(clamp(t / d))
        rrect(ctx, 200 + 700 * k, 300 + 120 * k, 160, 110, 10)
        fillstroke(ctx, SUN, 7)
        big(ctx, t, "US CONGRESS", 520, 200, 100, WHITE, 0.4)


@shot("f4", 1)
def f4_1(ctx, t, d):
    # a law, first half of 2027: a document with a deadline ribbon
    with cam(ctx, t, d, 1.06, 1.0):
        grad(ctx, PAPER, hexc("FFD9B8"))
        rrect(ctx, 560, 160, 800, 760, 16)
        fillstroke(ctx, WHITE, 10)
        big(ctx, t, "AI SAFETY LAW", 960, 290, 100, US)
        for k in range(6):
            rrect(ctx, 640, 360 + k * 60, 640 - 80 * (k % 3), 18, 8)
            rgba(ctx, INK, 0.3)
            ctx.fill()
        rrect(ctx, 700, 760, 520, 110, 20)
        fillstroke(ctx, ALARM, 9)
        big(ctx, t, "BY MID-2027", 960, 840, 80, WHITE, 0.5)


@shot("f4b", 0)
def f4b_0(ctx, t, d):
    # AI systems ignored instructions: a STOP sign an agent walks past
    with cam(ctx, t, d, 1.0, 1.05):
        sky(ctx, t, 0.3)
        ground(ctx, 0.3, 880)
        line(ctx, [(520, 880), (520, 480)], 14)
        ctx.new_path()
        for k in range(8):
            a = k * TAU / 8 + math.pi / 8
            ctx.line_to(520 + 130 * math.cos(a), 400 + 130 * math.sin(a))
        ctx.close_path()
        fillstroke(ctx, ALARM, 9)
        text(ctx, "STOP", 520, 425, WHITE, align="center", face="Bebas Neue", size=80, bold=False)
        x = 300 + 1300 * clamp(t / d)
        agent(ctx, t, 2, x, 800, 0.6, look=(1, 0), seed=95)


@shot("f4b", 1)
def f4b_1(ctx, t, d):
    # attacks took services offline: a row of screens going OFFLINE
    with cam(ctx, t, d, 1.05, 1.0):
        grad(ctx, hexc("1E2140"), hexc("0F1626"))
        for k in range(4):
            x = 200 + k * 410
            rrect(ctx, x, 360, 360, 260, 14)
            off = t > 0.6 + k * 0.4
            fillstroke(ctx, DEEPR if off else NAVY, 9)
            text(ctx, "OFFLINE" if off else "ONLINE", x + 180, 510, WHITE, align="center", face="Bebas Neue", size=70, bold=False)


@shot("f5", 0)
def f5_0(ctx, t, d):
    # the number that answers the title: a drumroll spotlight
    with cam(ctx, t, d, 1.08, 1.0):
        void(ctx, t, 0.95, particles=False)
        glow(ctx, 960, 560, 380, SUN, 0.35 + 0.15 * math.sin(t * 10))
    big(ctx, t, "THE NUMBER", W / 2, 560, 170, SUN, 0.2)


@shot("f6", 0)
def f6_0(ctx, t, d):
    # AI 2027 put it in 2027: the calendar page from ep. 001
    with cam(ctx, t, d, 1.0, 1.05):
        void(ctx, t, 0.8)
        calendar_page(ctx, t, 960, 540, "AI 2027 said", 2027, scale=1.05, col=AI_DIM)


@shot("f6", 1)
def f6_1(ctx, t, d):
    # the page tears away, underneath: 2026
    with cam(ctx, t, d, 1.04, 1.0):
        bright(ctx, t, hexc("FF6B5A"), hexc("B8123C"), a=0.08)
        calendar_page(ctx, t, 960, 540, "Microsoft warns", 2026, scale=1.05, col=ALARM)
        calendar_page(ctx, t, 960, 540, "AI 2027 said", 2027, tear=ease_in_out(clamp(t / (d * 0.7))), scale=1.05, col=AI_DIM)


@shot("f7", 0)
def f7_0(ctx, t, d):
    bright(ctx, t, SUN, hexc("FF9F3D"), a=0.14)
    big(ctx, t, "A YEAR EARLY.", W / 2, 600, 230, WHITE, 0.05)


@shot("f8", 0)
def f8_0(ctx, t, d):
    # before you panic: a big red button, a hand stopping it
    with cam(ctx, t, d, 1.0, 1.06):
        grad(ctx, hexc("C9D6EA"), hexc("8C9BB5"))
        ellipse(ctx, 960, 700, 300, 90)
        fillstroke(ctx, hexc("5C6C8F"), 9)
        ellipse(ctx, 960, 640, 220, 80)
        fillstroke(ctx, ALARM, 9)
        big(ctx, t, "PANIC", 960, 660, 90, WHITE)
        NORA.draw(ctx, t, 1500, 1060, facing=-1, action="reach", look=(-1, 0.3), mouth="flat")


@shot("f8", 1)
def f8_1(ctx, t, d):
    # the part nobody tells you: a folded note unfolding
    with cam(ctx, t, d, 1.06, 1.0):
        bright(ctx, t, hexc("C9FFE9"), hexc("49D7A0"), a=0.08)
        k = ease_out(clamp(t / 0.6))
        rrect(ctx, 960 - 420 * k, 300, 840 * k + 20, 460, 16)
        fillstroke(ctx, WHITE, 9)
        if k > 0.9:
            big(ctx, t, "THE PART NOBODY", 960, 480, 100, VIOLET, 0.55)
            big(ctx, t, "TELLS YOU", 960, 620, 100, VIOLET, 0.75)


# ======================================================================== G  the part nobody tells you
@shot("g1", 0)
def g1_0(ctx, t, d):
    # chapter 6 + a blank evidence board
    with cam(ctx, t, d, 1.0, 1.05):
        bright(ctx, t, hexc("C9FFE9"), hexc("49D7A0"), a=0.08)
    big(ctx, t, "6", 300, 260, 160, SUN)
    big(ctx, t, "THE HONEST PART", 1080, 260, 120, WHITE, 0.2)
    rrect(ctx, 460, 420, 1000, 520, 18)
    fillstroke(ctx, hexc("C9A46B"), 10)
    for k in range(4):
        circle(ctx, 560 + k * 260, 480, 14)
        fillstroke(ctx, ALARM, 4)


@shot("g1", 1)
def g1_1(ctx, t, d):
    # no system named, no incident: two empty frames labelled ?
    with cam(ctx, t, d, 1.05, 1.0):
        grad(ctx, PAPER, hexc("FFE2B8"))
        for k, s in enumerate(("SYSTEM", "INCIDENT")):
            x = 520 + k * 880
            rrect(ctx, x - 300, 240, 600, 460, 14)
            fillstroke(ctx, WHITE, 10)
            big(ctx, t, "?", x, 560, 220, VIOLET, 0.2 + k * 0.4)
            big(ctx, t, s, x, 820, 100, WHITE, 0.3 + k * 0.4)


@shot("g2", 0)
def g2_0(ctx, t, d):
    # as of this video: a stamp with today's date
    with cam(ctx, t, d, 1.0, 1.05):
        grad(ctx, hexc("BFE9FF"), hexc("8FC9FF"))
        calendar_page(ctx, t, 640, 520, "As of Dec", 2026, scale=0.8, col=US)
    big(ctx, t, "NO PUBLIC", 1380, 460, 120, WHITE, 0.4)
    big(ctx, t, "EVIDENCE", 1380, 620, 120, SUN, 0.8)


@shot("g2", 1)
def g2_1(ctx, t, d):
    # no secret machine language shared by today's agents: a decoder showing NONE FOUND
    with cam(ctx, t, d, 1.06, 1.0):
        grad(ctx, hexc("1E2140"), hexc("2E3B5A"))
        rrect(ctx, 460, 300, 1000, 460, 26)
        fillstroke(ctx, hexc("5C6C8F"), 10)
        sweep = 500 + (t * 400) % 900
        line(ctx, [(sweep, 320), (sweep, 740)], 6, AI, 0.8)
        big(ctx, t, "NONE FOUND", 960, 580, 120, AI, 0.6)


@shot("g3", 0)
def g3_0(ctx, t, d):
    # Emergence's agents weren't hiding: their words were English, just used strangely
    bright(ctx, t, hexc("FF8FD1"), hexc("8A3FFF"), a=0.08)
    for i, w_ in enumerate(("TRUE", "KINTSUGI")):
        word_bubble(ctx, t, 600 + i * 700, 460, 560, 200, w_.lower(), 0.2 + i * 0.4, tail=1 - 2 * i, size=80)
    agent(ctx, t, 3, 600, 820, 0.6, seed=101, talk=tw(t, 0.2, 1.4))
    agent(ctx, t, 3, 1300, 820, 0.6, seed=102, talk=tw(t, 0.6))


@shot("g3", 1)
def g3_1(ctx, t, d):
    # a dictionary page: real English words, strange combination
    with cam(ctx, t, d, 1.06, 1.0):
        grad(ctx, PAPER, hexc("FFD9B8"))
        rrect(ctx, 460, 160, 1000, 760, 14)
        fillstroke(ctx, WHITE, 9)
        for i, w_ in enumerate(("mouthless", "action", "change")):
            text(ctx, w_, 540, 320 + i * 170, INK, face="Fredoka", size=90, bold=True)
            tick(ctx, 1100, 300 + i * 170, 0.6)
            text(ctx, "ENGLISH", 1160, 320 + i * 170, AI_DIM, face="Bebas Neue", size=60, bold=False)


@shot("g4", 0)
def g4_0(ctx, t, d):
    # July's agents weren't escaping: an open exit sign no one walks to
    with cam(ctx, t, d, 1.0, 1.05):
        lab(ctx, t, 0.4, screens=False)
        rrect(ctx, 1300, 200, 400, 140, 16)
        fillstroke(ctx, AI_DIM, 9)
        text(ctx, "EXIT", 1500, 300, WHITE, align="center", face="Bebas Neue", size=100, bold=False)
        if t > 0.6:
            line(ctx, [(1280, 180), (1720, 360)], 20, ALARM)
        for k in range(4):
            agent(ctx, t + k, 3, 260 + k * 220, 760, 0.45, look=(-1, 0), seed=110 + k)


@shot("g4", 1)
def g4_1(ctx, t, d):
    # they were trying to pass a partly broken test: a cracked exam paper
    with cam(ctx, t, d, 1.06, 1.0):
        grad(ctx, hexc("FFE9A8"), hexc("FFC36B"))
        rrect(ctx, 560, 180, 800, 720, 16)
        fillstroke(ctx, WHITE, 10)
        big(ctx, t, "THE TEST", 960, 340, 90, US)
        line(ctx, [(700, 420), (840, 560), (760, 680), (900, 820)], 10, ALARM)
        agent(ctx, t, 2, 1500, 800, 0.8, look=(-1, -0.4), seed=120)


@shot("g5", 0)
def g5_0(ctx, t, d):
    # AI 2027's authors: a scenario, not set in stone: a stone tablet crumbling
    with cam(ctx, t, d, 1.0, 1.05):
        sky(ctx, t, 0.1)
        ground(ctx, 0.1, 900)
        k = clamp(t / d)
        rrect(ctx, 760, 260, 400, 560, 40)
        fillstroke(ctx, hexc("B8BCC8"), 10)
        text(ctx, "2027", 960, 520, INK, align="center", face="Bebas Neue", size=150, bold=False)
        for j in range(6):
            circle(ctx, 800 + j * 60, 820 + 60 * k * (j % 3), 16)
            fillstroke(ctx, hexc("B8BCC8"), 5)
        FUT.draw(ctx, t, 1460, 1060, facing=-1, action="shrug", mouth="smile")


@shot("g5", 1)
def g5_1(ctx, t, d):
    bright(ctx, t, hexc("BFE9FF"), hexc("7FC3F0"), a=0.08)
    big(ctx, t, "SCENARIO", W / 2, 460, 200, WHITE, 0.1)
    big(ctx, t, "NOT A PROPHECY", W / 2, 680, 130, SUN, 0.6)


@shot("g6", 0)
def g6_0(ctx, t, d):
    # Microsoft's own CEO: a speaker on stage, opposite view
    with cam(ctx, t, d, 1.0, 1.06):
        grad(ctx, hexc("2E3B5A"), hexc("141B2D"))
        glow(ctx, 960, 500, 400, WHITE, 0.25)
        EXEC2.draw(ctx, t, 960, 1060, action="talk", talk=1.0, mouth="flat")
        rrect(ctx, 460, 120, 1000, 140, 20)
        fillstroke(ctx, WHITE, 9)
        text(ctx, "MICROSOFT'S CEO", 960, 215, INK, align="center", face="Bebas Neue", size=90, bold=False)


@shot("g6", 1)
def g6_1(ctx, t, d):
    # no excuse for opaque reasoning: a glass box vs a black box
    bright(ctx, t, hexc("C9FFE9"), hexc("49D7A0"), a=0.08)
    rrect(ctx, 360, 320, 440, 440, 26)
    rgba(ctx, CYAN, 0.3)
    ctx.fill_preserve()
    rgba(ctx, INK)
    ctx.set_line_width(10)
    ctx.stroke()
    agent(ctx, t, 3, 580, 560, 0.7, seed=130)
    rrect(ctx, 1120, 320, 440, 440, 26)
    fillstroke(ctx, INK, 10)
    if t > 0.6:
        line(ctx, [(1100, 300), (1580, 780)], 22, ALARM)
    big(ctx, t, "OPAQUE? NO EXCUSE.", W / 2, 200, 110, WHITE, 0.3)


@shot("g7", 0)
def g7_0(ctx, t, d):
    # so the honest version: a balance settling
    with cam(ctx, t, d, 1.05, 1.0):
        grad(ctx, PAPER, hexc("FFE2B8"))
        tilt = 0.15 * math.exp(-t * 1.5) * math.sin(t * 6)
        line(ctx, [(960, 260), (960, 840)], 14)
        line(ctx, [(560, 360 + 300 * tilt), (1360, 360 - 300 * tilt)], 14)
        for sx, sgn in ((560, 1), (1360, -1)):
            yy = 360 + sgn * 300 * tilt
            line(ctx, [(sx, yy), (sx - 90, yy + 160)], 5)
            line(ctx, [(sx, yy), (sx + 90, yy + 160)], 5)
            ellipse(ctx, sx, yy + 170, 130, 30)
            fillstroke(ctx, GOLD, 7)
    big(ctx, t, "THE HONEST VERSION", W / 2, 960, 100, VIOLET, 0.2)


@shot("g8", 0)
def g8_0(ctx, t, d):
    # not proven / the race is real
    bright(ctx, t, hexc("FF6B5A"), hexc("B8123C"), a=0.08)
    rrect(ctx, 200, 300, 700, 300, 24)
    fillstroke(ctx, WHITE, 9)
    text(ctx, "SECRET LANGUAGE", 550, 420, INK, align="center", face="Bebas Neue", size=70, bold=False)
    big(ctx, t, "NOT PROVEN", 550, 540, 90, VIOLET, said("g8", "proven", default=0.9) - 0.05)
    rrect(ctx, 1020, 300, 700, 300, 24)
    fillstroke(ctx, SUN, 9)
    text(ctx, "THE RACE", 1370, 420, INK, align="center", face="Bebas Neue", size=70, bold=False)
    big(ctx, t, "REAL", 1370, 540, 110, ALARM, said("g8", "real", default=2.8) - 0.05)


@shot("g9", 0)
def g9_0(ctx, t, d):
    # numbers instead of words: faster & cheaper: a race car made of numbers
    with cam(ctx, t, d, 1.0, 1.05):
        sky(ctx, t, 0.1)
        ground(ctx, 0.1, 860)
        x = 1800 - 1700 * clamp(t / d) % 1.0
        x = 200 + 1500 * clamp(t / d)
        rrect(ctx, x - 200, 680, 400, 120, 40)
        fillstroke(ctx, AI, 9)
        for w in (-120, 120):
            circle(ctx, x + w, 810, 50)
            fillstroke(ctx, INK, 6)
        for k in range(6):
            line(ctx, [(x - 240 - k * 40, 700 + k * 18), (x - 400 - k * 40, 700 + k * 18)], 6, WHITE, 0.6)
        big(ctx, t, "FASTER. CHEAPER.", W / 2, 260, 130, SUN, 0.3)


@shot("g10", 0)
def g10_0(ctx, t, d):
    # one of the authors: "a race to the bottom": runners jumping down stairs
    with cam(ctx, t, d, 1.0, 1.05):
        grad(ctx, hexc("BFE9FF"), hexc("7FC3F0"))
        for k in range(6):
            rrect(ctx, 200 + k * 260, 300 + k * 110, 300, 40, 6)
            fillstroke(ctx, WHITE, 6)
        for k in range(3):
            p = (clamp(t / d) * 5 + k * 0.6) % 6
            agent(ctx, t + k, 2, 330 + p * 260, 250 + p * 110, 0.35, look=(1, 0.5), seed=140 + k)
    big(ctx, t, "A RACE TO THE BOTTOM", W / 2, 1000, 110, ALARM, 0.3)


@shot("g11", 0)
def g11_0(ctx, t, d):
    # every step toward speed: a speedometer climbing
    with cam(ctx, t, d, 1.0, 1.05):
        grad(ctx, hexc("1E2140"), hexc("2E3B5A"))
        ctx.new_path()
        ctx.arc(960, 700, 360, math.pi, 0)
        rgba(ctx, WHITE)
        ctx.set_line_width(30)
        ctx.stroke()
        a = math.pi + math.pi * ease_in_out(clamp(t / d)) * 0.95
        line(ctx, [(960, 700), (960 + 320 * math.cos(a), 700 + 320 * math.sin(a))], 16, ALARM)
        big(ctx, t, "SPEED", 960, 900, 110, WHITE, 0.2)


@shot("g11", 1)
def g11_1(ctx, t, d):
    # ...is a step away from reading it: a bubble drifting off out of Nora's reach
    with cam(ctx, t, d, 1.06, 1.0):
        bright(ctx, t, hexc("FF8FD1"), hexc("8A3FFF"), a=0.07)
        k = clamp(t / d)
        glyph_bubble(ctx, t, 900 + 700 * k, 380 - 160 * k, 460, 170, 150, 0.0, tail=0)
        NORA.draw(ctx, t, 600, 1060, facing=1, action="reach", look=(1, -0.7), mouth="oh", brow="up")


# ======================================================================== H  back to the screen
@shot("h1", 0)
def h1_0(ctx, t, d):
    # recap: July, the board, the hub
    with cam(ctx, t, d, 1.0, 1.05):
        void(ctx, t, 0.85, col=hexc("1E2140"))
        board(ctx, t, 160, 260, 760, 520, ["zz HOLD", "zz VETO", "zz STOP"], 1.0, col=NAVY)
        site(ctx, t, 1400, 900, 0.9, hot=0.5)
        big(ctx, t, "JULY", 960, 170, 110, SUN, 0.2)


@shot("h1", 1)
def h1_1(ctx, t, d):
    # a wide shot of the crowd of agents facing the hub
    with cam(ctx, t, d, 1.08, 1.0):
        grad(ctx, hexc("FF8FA0"), DEEPR)
        agent_swarm(ctx, t, 3, 13, 3, 100, 660, 100, 0.24, seed=160)
        site(ctx, t, 1650, 960, 0.75, hot=0.6)
    big(ctx, t, "ONE PLAN", 760, 300, 140, SUN, 0.3)


@shot("h2", 0)
def h2_0(ctx, t, d):
    # we caught them because we could read them: an English bubble under a magnifier
    with cam(ctx, t, d, 1.0, 1.05):
        bright(ctx, t, hexc("C9FFE9"), hexc("49D7A0"), a=0.08)
        word_bubble(ctx, t, 960, 480, 820, 220, "zz HOLD the attack", 0.1, tail=0, size=70)
        circle(ctx, 960 + 120 * math.sin(t * 1.4), 480, 150)
        rgba(ctx, WHITE, 0.25)
        ctx.fill_preserve()
        rgba(ctx, INK)
        ctx.set_line_width(12)
        ctx.stroke()


@shot("h3", 0)
def h3_0(ctx, t, d):
    # the line AI 2027 says we'll cross: a painted line on the ground, a foot hovering
    with cam(ctx, t, d, 1.0, 1.06):
        sky(ctx, t, 0.5)
        ground(ctx, 0.5, 820)
        rrect(ctx, 900, 820, 40, 260, 6)
        rgba(ctx, SUN)
        ctx.fill()
        walk2(NORA, ctx, t, d, 320, 780, 1000, mouth="flat")
        agent(ctx, t, 4, 1500, 640, 0.9, seed=4)


@shot("h4", 0)
def h4_0(ctx, t, d):
    # not the day AI gets smart: a graduation cap on an agent, crossed out
    bright(ctx, t, hexc("BFE9FF"), hexc("7FC3F0"), a=0.08)
    agent(ctx, t, 3, 600, 620, 1.1, seed=170)
    rrect(ctx, 480, 380, 240, 40, 6)
    fillstroke(ctx, INK, 4)
    big(ctx, t, "SMART?", 1300, 460, 150, WHITE, 0.3)
    if t > 1.0:
        line(ctx, [(1050, 380), (1560, 520)], 20, ALARM)


@shot("h4", 1)
def h4_1(ctx, t, d):
    # ...the day we can no longer read it: a book closing on glyph pages
    with cam(ctx, t, d, 1.06, 1.0):
        grad(ctx, hexc("5B2BD8"), hexc("221A42"))
        k = ease_in_out(clamp(t / (d * 0.8)))
        rrect(ctx, 560, 240, 800, 600, 12)
        fillstroke(ctx, WHITE, 9)
        for j in range(5):
            for g in range(6):
                glyph(ctx, (j + g) % 5, 640 + g * 120, 330 + j * 100, 18, VIOLET)
        rrect(ctx, 560 + 800 * (1 - k) * 0.5, 240, 800 * (1 - (1 - k) * 0.5), 600, 12)
        fillstroke(ctx, hexc("3D5A80"), 9)
    big(ctx, t, "CAN'T READ IT", W / 2, 960, 110, SUN, d * 0.6)


@shot("h5", 0)
def h5_0(ctx, t, d):
    # back to the first image: two agents talking (now in words)
    with cam(ctx, t, d, 1.05, 1.0, (960, 540), (1100, 520)):
        bright(ctx, t, CYAN, VIOLET, 1350, 560)
        agent(ctx, t, 3, 1060, 760, 1.55, look=(1, -0.3), seed=1, talk=tw(t, 0.2, 1.2))
        agent(ctx, t, 3, 1700, 760, 1.55, look=(-1, -0.3), seed=2, talk=tw(t, 0.7))
        word_bubble(ctx, t, 1130, 470, 400, 180, "status?", 0.2, tail=1, size=64)
        word_bubble(ctx, t, 1640, 500, 400, 180, "all good", 0.7, tail=-1, size=64)


@shot("h6", 0)
def h6_0(ctx, t, d):
    # Nora can still read every word: she nods, relieved
    with cam(ctx, t, d, 1.0, 1.05):
        lab(ctx, t, 0.2, screens=False)
        board(ctx, t, 760, 260, 900, 440, ["status?", "all good", "next task", "ok"], clamp(t / (d * 0.7)), col=NAVY, size=40)
        NORA.draw(ctx, t, 460, 1060, facing=1, action="idle", look=(1, -0.4), mouth="smile")
    big(ctx, t, "FOR NOW", 460, 220, 120, SUN, 0.6)


@shot("h7", 0)
def h7_0(ctx, t, d):
    # how much longer? the words in the bubble start trembling toward glyphs
    with cam(ctx, t, d, 1.1, 1.0):
        bright(ctx, t, hexc("5B2BD8"), hexc("221A42"), a=0.06)
        melting_bubble(ctx, t, W / 2, 500, 900, 260, "all good", 0.0, clamp((t - 0.8) / (d - 0.8)) * 0.6, 200, tail=0)
    big(ctx, t, "HOW MUCH LONGER?", W / 2, 900, 120, WHITE, 0.4)


@shot("h8", 0)
def h8_0(ctx, t, d):
    # our first video: the AI 2027 card slides in
    with cam(ctx, t, d, 1.0, 1.05):
        void(ctx, t, 0.85)
        x = 2300 - 1340 * ease_out(clamp(t / 1.0))
        rrect(ctx, x - 500, 260, 1000, 560, 26)
        fillstroke(ctx, hexc("10162A"), 12)
        agent(ctx, t, 4, x, 660, 0.5, seed=4)
        big(ctx, t, "AI 2027", x, 390, 110, AI)


@shot("h8", 1)
def h8_1(ctx, t, d):
    # watch it next: an arrow bouncing toward the card
    bright(ctx, t, hexc("7FE3FF"), hexc("3FA7FF"), a=0.08)
    big(ctx, t, "WATCH IT NEXT", W / 2, 360, 160, WHITE, 0.1)
    yy = 640 + 30 * math.sin(t * 6)
    ctx.new_path()
    ctx.move_to(880, yy)
    ctx.line_to(1040, yy)
    ctx.line_to(1040, yy + 120)
    ctx.line_to(1120, yy + 120)
    ctx.line_to(960, yy + 260)
    ctx.line_to(800, yy + 120)
    ctx.line_to(880, yy + 120)
    ctx.close_path()
    fillstroke(ctx, SUN, 10)


@shot("h8", 2)
def h8_2(ctx, t, d):
    # subscribe: a bell ringing
    with cam(ctx, t, d, 1.05, 1.0):
        bright(ctx, t, hexc("FF8FD1"), hexc("E2367B"), a=0.08)
        sw = 0.25 * math.sin(t * 9)
        ctx.save()
        ctx.translate(960, 380)
        ctx.rotate(sw)
        ctx.new_path()
        ctx.move_to(-150, 220)
        ctx.curve_to(-150, -60, -100, -160, 0, -160)
        ctx.curve_to(100, -160, 150, -60, 150, 220)
        ctx.close_path()
        fillstroke(ctx, SUN, 10)
        circle(ctx, 0, 250, 40)
        fillstroke(ctx, SUN, 8)
        ctx.restore()
        big(ctx, t, "SUBSCRIBE", W / 2, 900, 150, WHITE, 0.3)


@shot("end", 0)
def end_0(ctx, t, d):
    end_card(ctx, t, d)



