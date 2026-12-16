"""Whyforia ep. 002 — every shot, keyed by the narrator line it sits on (and the piece of the line).

A shot is fn(ctx, t, d) drawn in 1920x1080. @shot("b19") is the line's first piece; @shot("b19", 1) the
second piece when the line is cut on a sentence. Rules (checked in ep002.check()): no shot over 5 s,
every character has a mouth and never stands still, anything that travels faces where it goes,
no design is used twice. No sources on screen (they are in the description).
"""
import math
import random

from engine import W, H, rgba, text, rrect, clamp, ease_in_out, ease_out, text_width
from kit02 import *  # noqa: F401,F403
from kit02 import (INK, CREAM, WHITE, NIGHT, NIGHT2, DUSK, PLUM, AMBER, GOLD, CORAL, ROSE, MINT, TEAL, SKYB,
                   BLUE, SAND, SAND2, SWAMP, SWAMP2, GREY, PAPER, WOOD, WOOD2, BRICK, Char, walk, mini, label,
                   big, count, chapter, grad, glowc, stars, moon, night_sky, day_sky, skyline, room, bed, sofa,
                   cafe, steam, table, chair, laptop, phone, screen_clip, face_icon, heart, bubble, coin,
                   bill_note, bars, ring, spotlight, confetti, bokeh, stamp, card)
from kit27 import hexc, mix, line, circle, ellipse, fillstroke, outline, noise1, pop, cam, TAU

SHOTS = {}


def shot(lid, part=0):
    def deco(fn):
        SHOTS[(lid, part)] = fn
        return fn
    return deco


DAN = Char("dan", seed=1, skin=hexc("F1C9A5"))
MAYA = Char("maya", seed=2, skin=hexc("B07A55"))
SCI = Char("scientist", seed=5, skin=hexc("EAC6A0"))
SCI2 = Char("scientist", seed=8, skin=hexc("8A5A3C"), hair=hexc("1F1B2E"), hair_style="short")
JUDGE = Char("judge", seed=4, skin=hexc("D9A77F"))
BAR = Char("barista", seed=6, skin=hexc("F1C9A5"))
BANK = Char("banker", seed=7, skin=hexc("EAC6A0"))
DAN_T = Char("dan", seed=1, skin=hexc("F1C9A5"), scale=0.5)
MAYA_T = Char("maya", seed=2, skin=hexc("B07A55"), scale=0.5)
DAN_S = Char("dan", seed=1, skin=hexc("F1C9A5"), scale=0.72)
MAYA_S = Char("maya", seed=2, skin=hexc("B07A55"), scale=0.72)
SKINS = Char.SKINS
HAIRS = [hexc("2A2A33"), hexc("6B3E26"), hexc("D9A441"), hexc("C0392B"), hexc("1F1B2E"), hexc("8E5B3A")]


def k_(t, a, dur=0.5):
    return ease_out(clamp((t - a) / dur))


def dan_room(ctx, t):
    room(ctx, t, wall=hexc("3B4A7A"), floor=hexc("5A4A3A"), wx=1420, lamp=None, poster=[TEAL, AMBER])
    sofa(ctx, 620, 840, 520, hexc("5C7AEA"))


def maya_room(ctx, t):
    room(ctx, t, wall=hexc("7A4E8C"), floor=hexc("6B4A3A"), wx=160, lamp=1560, poster=None)
    for k, c in enumerate((GOLD, MINT, ROSE)):
        rrect(ctx, 640 + k * 150, 210 + 26 * (k % 2), 110, 140, 8)
        fillstroke(ctx, c, 6)
    bed(ctx, 820, 850, 620, CORAL)


# ======================================================================== A  cold open
@shot("a1")
def a1(ctx, t, d):
    with cam(ctx, t, d, 1.0, 1.35, (960, 540), (700, 470)):
        night_sky(ctx, t)
        moon(ctx, t, 1560, 190, 70)
        skyline(ctx, t, 800, 3, lit=0.3, hi=[(2, 1, 2, SKYB)])
        ctx.rectangle(-200, 800, W + 400, 400)
        rgba(ctx, mix(NIGHT, INK, 0.5))
        ctx.fill()
    card(ctx, 330, 150, 480, 130, INK, 30)
    label(ctx, "FRIDAY  9:47 PM", 330, 172, 70, AMBER, face="Bebas Neue", bold=False, shadow=False)


@shot("a1", 1)
def a1b(ctx, t, d):
    with cam(ctx, t, d, 1.12, 1.2, (880, 560), (900, 520)):
        dan_room(ctx, t)
        glowc(ctx, 940, 560, 330, SKYB, 0.35)
        DAN.draw(ctx, t, 860, 850, 1, "phone", look=(1, 1), mouth="flat", prop="phone", glow=SKYB, seat=True)
    label(ctx, "DAN, 24", 420, 960, 84, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.3))


@shot("a2")
def a2(ctx, t, d):
    with cam(ctx, t, d, 1.2, 1.1, (1080, 560), (1000, 540)):
        maya_room(ctx, t)
        glowc(ctx, 1010, 560, 330, SKYB, 0.3)
        MAYA.draw(ctx, t, 1100, 860, -1, "phone", look=(1, 1), mouth="flat", prop="phone", glow=SKYB, seat=True)
    label(ctx, "MAYA, 24", 1500, 960, 84, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.3))
    label(ctx, "two streets away", 1500, 1010, 40, AMBER, a=k_(t, 0.6))


@shot("a3")
def a3(ctx, t, d):
    # split screen: the same wish over both heads; it cracks on "neither"
    brk = t > d * 0.55
    for side, ch, colw in ((0, DAN, hexc("3B4A7A")), (1, MAYA, hexc("7A4E8C"))):
        ctx.save()
        ctx.rectangle(side * 960, 0, 960, H)
        ctx.clip()
        ctx.rectangle(side * 960, 0, 960, H)
        rgba(ctx, colw)
        ctx.fill()
        ctx.rectangle(side * 960, 860, 960, 300)
        rgba(ctx, hexc("5A4A3A"))
        ctx.fill()
        cx = 480 + side * 960
        glowc(ctx, cx, 520, 300, SKYB, 0.25)
        ch.draw(ctx, t + side, cx - 20 + 40 * side, 1000, 1 - 2 * side, "phone", look=(0, -1), mouth="sad" if brk else "flat",
                prop="phone", glow=SKYB, brow="sad" if brk else None)
        by = 250 + 8 * math.sin(t * 2 + side)
        bubble(ctx, cx, by, 260, 190, WHITE, tail=-1 if side == 0 else 1)
        heart(ctx, cx, by + 6, 1.25 * (1 + 0.06 * math.sin(t * 6)), CORAL if not brk else GREY, broken=brk)
        ctx.restore()
    line(ctx, [(960, -20), (960, H + 20)], 14, INK)


def headline(ctx, x, y, s, rot=0.0, w=820, col=PAPER, a=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    card(ctx, 0, 0, w, 170, col, 18, a)
    rrect(ctx, -w / 2 + 24, -62, 90, 26, 8)
    rgba(ctx, CORAL, a)
    ctx.fill()
    text(ctx, "NEWS", -w / 2 + 34, -42, WHITE, a=a, face="Bebas Neue", size=24, bold=False)
    text(ctx, s, 0, 36, INK, a=a, align="center", face="Bebas Neue", size=84, bold=False)
    ctx.restore()


@shot("a4")
def a4(ctx, t, d):
    bokeh(ctx, t, hexc("3A2E5C"), hexc("7A4E8C"), 4)
    k1, k2 = k_(t, d * 0.3, 0.4), k_(t, d * 0.62, 0.4)
    headline(ctx, 960 - 1400 * (1 - k1), 380, "GEN Z STOPPED DATING", -0.04 + 0.01 * math.sin(t))
    headline(ctx, 960 + 1400 * (1 - k2), 640, "GEN Z GAVE UP ON LOVE", 0.035 - 0.01 * math.sin(t * 1.2), 860)
    for k in range(5):
        a = clamp(k_(t, 0.1 + k * 0.1) * 0.5)
        card(ctx, 300 + k * 330 + 20 * math.sin(t + k), 130 + 60 * (k % 2), 300, 70, mix(PAPER, DUSK, 0.5), 12, a, 5, 0.05 * math.sin(k))
        card(ctx, 280 + k * 340 - 20 * math.sin(t + k), 930 - 50 * (k % 2), 300, 70, mix(PAPER, DUSK, 0.5), 12, a, 5, -0.05 * math.sin(k))


@shot("a5")
def a5(ctx, t, d):
    bokeh(ctx, t, hexc("3A2E5C"), hexc("5B4B8A"), 5)
    headline(ctx, 960, 190, "GEN Z STOPPED DATING", -0.02, 760)
    stamp(ctx, t, "TRUE", 1400, 210, 0.35, MINT, 110)
    for k in range(3):
        on = k == 1
        g = k_(t, 0.8 + k * 0.15)
        mini(ctx, 620 + k * 340, 900 + 200 * (1 - g), 2.6, MINT if on else GREY, on, 1 if on else 0, t=t, seed=k)
    if t > 1.5:
        heart(ctx, 960, 470 + 8 * math.sin(t * 5), 0.9 * pop(t, 1.5), CORAL)
    label(ctx, "1 in 3 is actively dating", 960, 1030, 56, WHITE, a=k_(t, 1.4))


@shot("a6")
def a6(ctx, t, d):
    bokeh(ctx, t, hexc("4A2E5C"), hexc("7A4E8C"), 6)
    headline(ctx, 960, 190, "GEN Z GAVE UP ON LOVE", 0.02, 800)
    stamp(ctx, t, "LIE", 1440, 200, 0.4, CORAL, 120, 0.14)
    g = ring(ctx, t, 620, 660, 210, 0.86, CORAL, at=0.9)
    big(ctx, t, f"{86 * g:.0f}%", 620, 720, 190, WHITE, 0.9)
    # two rings
    for k, dx in enumerate((-70, 70)):
        yy = 600 + 14 * math.sin(t * 2.5 + k)
        circle(ctx, 1280 + dx, yy, 100)
        ctx.set_line_width(34)
        rgba(ctx, INK)
        ctx.stroke()
        circle(ctx, 1280 + dx, yy, 100)
        ctx.set_line_width(22)
        rgba(ctx, GOLD)
        ctx.stroke()
    label(ctx, "still expect to marry", 1280, 830, 60, WHITE, a=k_(t, 1.3))


def chasm(ctx, t, planks_gone=6, show_nums=False):
    grad(ctx, hexc("FFB37A"), hexc("7A4E8C"))
    circle(ctx, 960, 760, 260)
    rgba(ctx, hexc("FFE3A3"), 0.9)
    ctx.fill()
    for sx, x0 in ((-1, 0), (1, W)):
        ctx.new_path()
        ctx.move_to(x0, 620)
        ctx.line_to(x0 - sx * 560, 620)
        ctx.line_to(x0 - sx * 470, H + 50)
        ctx.line_to(x0, H + 50)
        ctx.close_path()
        fillstroke(ctx, hexc("4A3560"), 9)
    # rope + planks
    line(ctx, [(560, 600), (760, 650), (960, 668), (1160, 650), (1360, 600)], 7, WOOD2)
    for k in range(8):
        x = 600 + k * 103
        yy = 632 + 34 * math.sin((k + 0.5) / 8 * math.pi)
        gone = 1 <= k <= 6 and (k - 1) < planks_gone
        if gone:
            fall = ((t * 0.5 + k * 0.13) % 1)
            ctx.save()
            ctx.translate(x + 40, yy + 60 + fall * 500)
            ctx.rotate(fall * 3 + k)
            rrect(ctx, -44, -12, 88, 24, 6)
            fillstroke(ctx, WOOD, 5, 1 - fall)
            if show_nums:
                text(ctx, str(k), 0, 10, WHITE, a=1 - fall, align="center", face="Bebas Neue", size=30, bold=False)
            ctx.restore()
        else:
            rrect(ctx, x, yy, 88, 24, 6)
            fillstroke(ctx, WOOD, 5)


@shot("a7")
def a7(ctx, t, d):
    with cam(ctx, t, d, 1.0, 1.08):
        chasm(ctx, t)
        DAN_S.draw(ctx, t, 360, 624, 1, "reach", look=(1, 0), mouth="sad", brow="sad")
        MAYA_S.draw(ctx, t, 1560, 624, -1, "reach", look=(1, 0), mouth="sad", brow="sad")
    label(ctx, "WANTING", 250, 860, 120, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.5))
    label(ctx, "DOING", 1670, 860, 120, WHITE, face="Bebas Neue", bold=False, a=k_(t, 1.2))


@shot("a8")
def a8(ctx, t, d):
    with cam(ctx, t, d, 1.5, 1.35, (960, 700), (960, 680)):
        chasm(ctx, t, 6, True)
    for k in range(6):
        g = pop(t, 0.3 + k * 0.22) if t > 0.3 + k * 0.22 else 0
        if g:
            circle(ctx, 360 + k * 240, 190, 78 * g)
            fillstroke(ctx, [CORAL, AMBER, MINT, SKYB, ROSE, GOLD][k], 8)
            text(ctx, str(k + 1), 360 + k * 240, 228, INK, align="center", face="Bebas Neue", size=110 * g, bold=False)


@shot("a9")
def a9(ctx, t, d):
    # teaser of the ending: a figure stands up in a spotlight, heart pounding
    grad(ctx, hexc("14122A"), hexc("2E2A5C"))
    spotlight(ctx, 960, 900, 330, (960, -80), CREAM, 0.2 + 0.05 * math.sin(t * 7))
    up = ease_in_out(clamp((t - 0.6) / 1.0))
    chair(ctx, 930, 900, 1)
    DAN.draw(ctx, t, 960, 900, 1, "sit" if up < 0.5 else "idle", look=(1, 0), mouth="oh", fear=0.8, blush=0.6, brow="up")
    beat = abs(math.sin(t * 7))
    heart(ctx, 960 + 16, 560 + 60 * (1 - up), 0.5 + 0.25 * beat, CORAL)
    for k in range(3):
        r = ((t * 0.8 + k / 3) % 1)
        circle(ctx, 976, 560 + 60 * (1 - up), 60 + r * 260)
        ctx.set_line_width(6)
        rgba(ctx, CORAL, 0.5 * (1 - r))
        ctx.stroke()
    big(ctx, t, "?", 1420, 420 + 10 * math.sin(t * 3), 380, AMBER, d * 0.55)


# ======================================================================== B  the app
def fridge(ctx, t, x, y, open_k):
    rrect(ctx, x - 190, y - 640, 380, 640, 26)
    fillstroke(ctx, hexc("DDE6F0"), 9)
    # inside
    rrect(ctx, x - 160, y - 610, 320, 580, 14)
    rgba(ctx, mix(SKYB, WHITE, 0.6))
    ctx.fill_preserve()
    outline(ctx, 6)
    ctx.stroke()
    glowc(ctx, x, y - 330, 520, SKYB, 0.35 * open_k)
    for k in range(3):
        line(ctx, [(x - 160, y - 440 + k * 150), (x + 160, y - 440 + k * 150)], 6, GREY)
    # door swinging open to the left
    w = 380 * (1 - 0.85 * open_k)
    rrect(ctx, x - 190 - (380 - w) * 0.9, y - 640, w, 640, 26)
    fillstroke(ctx, hexc("C9D6E6"), 9)
    rrect(ctx, x - 190 - (380 - w) * 0.9 + w - 40, y - 420, 16, 150, 8)
    fillstroke(ctx, GREY, 5)


@shot("b1")
def b1(ctx, t, d):
    op = ease_in_out(clamp((t - d * 0.45) / 0.8))
    with cam(ctx, t, d, 1.0, 1.12, (960, 560), (1080, 540)):
        ctx.rectangle(-200, -200, W + 400, H + 400)
        rgba(ctx, hexc("3B4A7A"))
        ctx.fill()
        ctx.rectangle(-200, 900, W + 400, 400)
        rgba(ctx, hexc("5A4A3A"))
        ctx.fill()
        line(ctx, [(-200, 900), (W + 200, 900)], 8, INK)
        fridge(ctx, t, 1250, 900, op)
        # the fridge is the app: a heart logo on its door / inside
        heart(ctx, 1250, 560, 0.9 * op, CORAL, op)
        DAN.draw(ctx, t, 760, 900, 1, "reach" if op > 0.1 else "idle", look=(1, 0), mouth="flat", glow=SKYB if op > 0.5 else None)
    chapter(ctx, t, d, 1, "THE APP", CORAL)


@shot("b2")
def b2(ctx, t, d):
    with cam(ctx, t, d, 1.25, 1.4, (1200, 560), (1220, 540)):
        ctx.rectangle(-200, -200, W + 400, H + 400)
        rgba(ctx, mix(SKYB, WHITE, 0.55))
        ctx.fill()
        for k in range(3):
            rrect(ctx, 700, 330 + k * 230, 1000, 20, 8)
            fillstroke(ctx, GREY, 6)
        # one sad leftover: a jar with a tiny heart in it
        rrect(ctx, 1130, 400, 140, 160, 22)
        fillstroke(ctx, mix(WHITE, SKYB, 0.3), 7)
        heart(ctx, 1200, 500 + 4 * math.sin(t * 3), 0.45, ROSE)
        rrect(ctx, 1120, 378, 160, 30, 10)
        fillstroke(ctx, AMBER, 6)
        # a moth flutters out
        mx, my = 900 + 300 * math.sin(t * 1.3), 300 + 60 * math.sin(t * 3.1)
        for sx in (-1, 1):
            ellipse(ctx, mx + sx * 14, my, 16, 9 * abs(math.sin(t * 22)) + 3)
            fillstroke(ctx, CREAM, 3)
        # Dan's face peering in from the left edge
        DAN.draw(ctx, t, 560, 1180, 1, "idle", look=(1, -0.3), mouth="flat", glow=SKYB, brow="sad")


def swipe_phone(ctx, t, x, y, s, rate=3.2, like=True, seed=0):
    phone(ctx, x, y, s, 0.0, INK, hexc("F6EFE3"))
    with screen_clip(ctx, x, y, s):
        n = int(t * rate)
        ph = (t * rate) % 1
        for j in (1, 0):
            rnd = random.Random(seed + n + j)
            dx = (ease_in_out(ph) * 460 if j == 0 else 0) * (1 if like else -1)
            rot = dx / 900
            ctx.save()
            ctx.translate(dx, -30)
            ctx.rotate(rot)
            rrect(ctx, -128, -230, 256, 400, 22)
            fillstroke(ctx, [ROSE, AMBER, MINT, SKYB, hexc("C9B6FF")][rnd.randrange(5)], 6)
            face_icon(ctx, 0, -60, 84, SKINS[rnd.randrange(5)], HAIRS[rnd.randrange(6)], 1, long_hair=rnd.random() < 0.6)
            rrect(ctx, -96, 96, 150, 18, 9)
            rgba(ctx, INK, 0.7)
            ctx.fill()
            rrect(ctx, -96, 126, 100, 14, 7)
            rgba(ctx, INK, 0.4)
            ctx.fill()
            if j == 0 and ph > 0.15:
                heart(ctx, -50, -170, 0.5, MINT if like else GREY, ph)
            ctx.restore()
        for k, (c, sym) in enumerate(((GREY, "x"), (CORAL, "h"))):
            circle(ctx, -70 + k * 140, 250, 44)
            fillstroke(ctx, WHITE, 6)
            if sym == "h":
                heart(ctx, 70, 254, 0.42 * (1 + 0.25 * (1 - ph)), CORAL)
            else:
                line(ctx, [(-86, 234), (-54, 266)], 9, GREY)
                line(ctx, [(-54, 234), (-86, 266)], 9, GREY)


@shot("b3")
def b3(ctx, t, d):
    bokeh(ctx, t, hexc("2E2A5C"), hexc("5B4B8A"), 7)
    with cam(ctx, t, d, 1.0, 1.08):
        swipe_phone(ctx, t, 1200, 560, 1.25, 3.4)
        DAN.draw(ctx, t, 560, 1060, 1, "point", look=(1, 0), mouth="flat")
        # hearts fly off to the right: every card is a "yes"
        for k in range(9):
            ph = ((t * 1.7 + k / 9) % 1)
            heart(ctx, 1400 + ph * 600, 420 + 60 * math.sin(k * 2.1) - ph * 120, 0.35, MINT, 1 - ph)


def cutout(ctx, t, x, y, skin, hair, female, wob=0.0, s=1.0):
    """A cardboard fake profile on a stick."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(0.06 * math.sin(t * 2 + wob))
    ctx.scale(s, s)
    line(ctx, [(0, 0), (0, -150)], 14, WOOD2)
    rrect(ctx, -110, -420, 220, 290, 18)
    fillstroke(ctx, hexc("E8D3A8"), 8)
    face_icon(ctx, 0, -300, 72, skin, hair, 1, long_hair=female)
    rrect(ctx, -60, -196, 120, 40, 8)
    fillstroke(ctx, CORAL, 5)
    text(ctx, "FAKE", 0, -166, WHITE, align="center", face="Bebas Neue", size=36, bold=False)
    ctx.restore()


@shot("b4")
def b4(ctx, t, d):
    grad(ctx, hexc("DDEBF5"), hexc("B9CCE0"))
    ctx.rectangle(-100, 880, W + 200, 300)
    rgba(ctx, hexc("8FA3BD"))
    ctx.fill()
    line(ctx, [(-100, 880), (W + 100, 880)], 8, INK)
    with cam(ctx, t, d, 1.0, 1.06):
        for k in range(4):
            g = k_(t, 0.2 + k * 0.25)
            cutout(ctx, t, 760 + k * 250, 880 + 500 * (1 - g), SKINS[k], HAIRS[k + 1], k % 2 == 1, k)
        SCI.draw(ctx, t, 400, 880, 1, "talk", look=(1, 0), mouth="smile", talk=0.0)
        SCI2.draw(ctx, t + 1, 1780, 880, -1, "hold", look=(1, 0), mouth="smirk")
    # they "like everyone": hearts raining from the cut-outs
    for k in range(12):
        ph = ((t * 0.9 + k / 12) % 1)
        heart(ctx, 700 + (k * 97) % 1000, 300 - ph * 260, 0.3, CORAL, (1 - ph) * k_(t, d * 0.5))


@shot("b5")
def b5(ctx, t, d):
    bokeh(ctx, t, hexc("1E2247"), hexc("3B4A7A"), 8)
    # 170 dots, one lights up
    cols, rows = 17, 10
    for r in range(rows):
        for c in range(cols):
            k = r * cols + c
            g = k_(t, 0.1 + k * 0.006, 0.3)
            x, y = 1010 + c * 50, 300 + r * 62
            hit = (r, c) == (6, 11) and t > 2.0
            heart(ctx, x, y, 0.27 * g * (1.7 + 0.3 * math.sin(t * 8) if hit else 1), MINT if hit else mix(GREY, WHITE, 0.25), g, 3)
            if hit:
                glowc(ctx, x, y, 90, MINT, 0.6)
    cutout(ctx, t, 300, 1000, SKINS[0], HAIRS[1], False, 1, 1.1)
    big(ctx, t, "0.6%", 600, 330, 250, CORAL, 0.5)
    label(ctx, "of his likes matched", 560, 420, 52, WHITE, a=k_(t, 1.0))


@shot("b6")
def b6(ctx, t, d):
    bokeh(ctx, t, hexc("2A2450"), hexc("4A3D7A"), 9)
    # a funnel: 170 hearts go in, one match drops out
    ctx.new_path()
    ctx.move_to(560, 250)
    ctx.line_to(1360, 250)
    ctx.line_to(1010, 640)
    ctx.line_to(1010, 760)
    ctx.line_to(910, 760)
    ctx.line_to(910, 640)
    ctx.close_path()
    fillstroke(ctx, mix(SKYB, WHITE, 0.2), 10, 0.9)
    for k in range(40):
        ph = ((t * 0.7 + k / 40) % 1)
        x = 620 + (k * 173) % 680
        heart(ctx, x + (960 - x) * ph, 120 + ph * 420, 0.26, CORAL, 1 - 0.6 * ph, 3)
    n = int(count(t, 0.3, d - 1.2, 0, 170))
    big(ctx, t, str(n), 340, 420, 230, WHITE, 0.2)
    label(ctx, "likes", 340, 500, 60, WHITE)
    if t > d - 1.3:
        g = pop(t, d - 1.3)
        yy = 780 + 110 * ease_out(clamp((t - (d - 1.3)) / 0.6))
        glowc(ctx, 960, yy, 160, MINT, 0.6)
        heart(ctx, 960, yy, 0.8 * g, MINT)
        big(ctx, t, "1", 1560, 900, 260, MINT, d - 1.2)
        label(ctx, "match", 1560, 980, 60, WHITE, a=k_(t, d - 1.0))


@shot("b7")
def b7(ctx, t, d):
    bokeh(ctx, t, hexc("3A2450"), hexc("7A4E8C"), 10)
    cutout(ctx, t, 520, 1010, SKINS[3], HAIRS[4], True, 2, 1.0)
    cutout(ctx, t, 1500, 1010, SKINS[0], HAIRS[1], False, 3, 1.0)
    g = k_(t, 0.5, 0.9)
    rrect(ctx, 760, 900 - 560 * g, 200, 560 * g + 6, 16)
    fillstroke(ctx, ROSE, 8)
    rrect(ctx, 1040, 900 - 32 * g, 200, 32 * g + 6, 10)
    fillstroke(ctx, SKYB, 8)
    big(ctx, t, "10.5%", 860, 300, 120, WHITE, 0.9)
    big(ctx, t, "0.6%", 1140, 840, 100, WHITE, 1.3)
    if t > d * 0.6:
        stamp(ctx, t, "17x", 960, 600, d * 0.6, AMBER, 200, -0.1)


def chat_phone(ctx, t, x, y, s, msgs, typing=False, title="", seen=None):
    """msgs = [(side, text, at)], side 1 = mine (right)."""
    phone(ctx, x, y, s, 0.0, INK, hexc("F6EFE3"))
    with screen_clip(ctx, x, y, s):
        ctx.rectangle(-150, -316, 300, 84)
        rgba(ctx, WHITE)
        ctx.fill()
        line(ctx, [(-150, -232), (150, -232)], 4, GREY)
        text(ctx, title, -70, -262, INK, face="Fredoka", size=30)
        yy = -200
        for side, s_, at in msgs:
            if t < at:
                continue
            g = pop(t, at, 0.25)
            wdt = min(250, text_width(ctx, s_, face="Fredoka", size=26) + 36)
            bx = 140 - wdt if side == 1 else -140
            rrect(ctx, bx, yy, wdt * g, 48, 20)
            rgba(ctx, BLUE if side == 1 else hexc("E3DCEE"))
            ctx.fill()
            if g > 0.9:
                text(ctx, s_, bx + 18, yy + 33, WHITE if side == 1 else INK, face="Fredoka", size=26, bold=False)
            yy += 62
        if seen is not None and t > seen:
            text(ctx, "Delivered", 140, yy + 12, GREY, align="right", face="Fredoka", size=20, bold=False)


@shot("b8")
def b8(ctx, t, d):
    bokeh(ctx, t, hexc("2E2A5C"), hexc("3B4A7A"), 11)
    with cam(ctx, t, d, 1.0, 1.07, (960, 540), (1000, 540)):
        chat_phone(ctx, t, 1240, 560, 1.3, [(1, "hey! love that band too", 1.2), (1, "seen them live?", 2.0)], title="Jess", seen=2.4)
        with screen_clip(ctx, 1240, 560, 1.3):
            face_icon(ctx, -112, -274, 26, SKINS[0], HAIRS[3], 1, long_hair=True)
            if t < 1.1:
                rrect(ctx, -150, -232, 300, 548, 0)
                rgba(ctx, CORAL, 0.95)
                ctx.fill()
                text(ctx, "IT'S A", 0, -30, WHITE, align="center", face="Bebas Neue", size=70, bold=False)
                text(ctx, "MATCH!", 0, 60, WHITE, align="center", face="Bebas Neue", size=110 * pop(t, 0.1), bold=False)
        happy = t < 2.6
        DAN.draw(ctx, t, 560, 1060, 1, "cheer" if t < 1.2 else "phone", look=(1, 0), mouth="grin" if happy else "sad",
                 brow="up" if happy else "sad", prop=None if t < 1.2 else "phone")
        # tumbleweed of silence
        if t > 2.8:
            tx = 1900 - (t - 2.8) * 420
            ctx.save()
            ctx.translate(tx, 980 - 30 * abs(math.sin(t * 5)))
            ctx.rotate(-t * 4)
            for k in range(7):
                ctx.new_path()
                ctx.arc(0, 0, 44 - k * 3, k, k + 4.2)
                ctx.set_line_width(5)
                rgba(ctx, SAND2)
                ctx.stroke()
            ctx.restore()


@shot("b9")
def b9(ctx, t, d):
    bokeh(ctx, t, hexc("1E2247"), hexc("2E2A5C"), 12)
    g = ring(ctx, t, 1300, 520, 230, 0.64, SKYB, at=0.3)
    big(ctx, t, f"{64 * g:.0f}%", 1300, 590, 210, WHITE, 0.3)
    label(ctx, "of men on the apps felt insecure", 1300, 860, 50, WHITE, a=k_(t, 1.0))
    label(ctx, "about the silence", 1300, 920, 50, AMBER, a=k_(t, 1.3))
    # Dan under his own small rain cloud
    cx = 520 + 10 * math.sin(t)
    for dx, r in ((-70, 50), (0, 70), (70, 54)):
        circle(ctx, cx + dx, 250, r)
        fillstroke(ctx, GREY, 6)
    for k in range(10):
        ph = ((t * 1.6 + k / 10) % 1)
        xx = cx - 110 + (k * 53) % 220
        line(ctx, [(xx, 320 + ph * 300), (xx - 6, 350 + ph * 300)], 6, SKYB, 1 - ph)
    DAN.draw(ctx, t, 520, 1040, 1, "slump", look=(0, 1), mouth="sad", brow="sad", prop="phone")


@shot("b10")
def b10(ctx, t, d):
    with cam(ctx, t, d, 1.0, 1.15, (960, 540), (1060, 560)):
        room(ctx, t, wall=hexc("F2B8A0"), floor=hexc("6B4A3A"), wx=160, night=False, lamp=None)
        glowc(ctx, 320, 360, 700, hexc("FFE9A8"), 0.5)
        bed(ctx, 820, 850, 620, CORAL)
        MAYA.draw(ctx, t, 1100, 860, -1, "phone", look=(1, 1), mouth="oh" if t > 1.2 else "flat", prop="phone", seat=True,
                  brow="up" if t > 1.2 else None)
        # the phone buzzes, the badge pops
        if t > 0.8:
            bx, by = 800 + 6 * math.sin(t * 60), 380
            circle(ctx, bx, by, 86 * pop(t, 0.8))
            fillstroke(ctx, CORAL, 8)
            text(ctx, "53", bx, by + 34, WHITE, align="center", face="Bebas Neue", size=110, bold=False)
        for k in range(14):
            ph = ((t * 0.8 + k / 14) % 1)
            an = k * TAU / 14
            bxx, byy = 800 + math.cos(an) * (120 + ph * 520), 380 + math.sin(an) * (100 + ph * 300)
            if t > 1.0 and math.hypot(bxx - 1100, byy - 470) > 170:   # never across her face
                bubble(ctx, bxx, byy, 90, 50,
                       WHITE, -1 if k % 2 else 1, 1 - ph, 4)


@shot("b11")
def b11(ctx, t, d):
    bokeh(ctx, t, hexc("7A4E8C"), hexc("4A2E5C"), 13)
    x, y, s = 1180, 560, 1.3
    phone(ctx, x, y, s, 0.0, INK, hexc("F6EFE3"))
    with screen_clip(ctx, x, y, s):
        sc = (t * 130) % 96
        rnd = random.Random(4)
        for k in range(12):
            yy = -320 + k * 96 - sc
            face_icon(ctx, -108, yy + 40, 30, SKINS[k % 5], HAIRS[(k * 2) % 6], 1)
            nasty = k % 4 == 2
            rrect(ctx, -64, yy + 14, 200, 54, 22)
            rgba(ctx, CORAL if nasty else hexc("E3DCEE"))
            ctx.fill()
            if nasty:
                # pixelated: nobody needs to see it
                for i in range(8):
                    for j in range(2):
                        rrect(ctx, -52 + i * 22, yy + 20 + j * 20, 20, 18, 3)
                        rgba(ctx, mix(CORAL, [WHITE, INK, ROSE][(i + j + k) % 3], 0.4))
                        ctx.fill()
            else:
                text(ctx, ["hey", "heyy", "hey :)", "hey u"][k % 4], -44, yy + 51, INK, face="Fredoka", size=30, bold=False)
    MAYA.draw(ctx, t, 520, 1060, 1, "cower" if (t % 1.6) > 1.0 else "idle", look=(1, 0), mouth="grit", brow="down", fear=0.5)
    label(ctx, "40 x  \"hey\"", 500, 220, 70, WHITE, a=k_(t, 0.5))
    label(ctx, "6 x  things nobody asked for", 520, 310, 50, CORAL, a=k_(t, d * 0.55))


@shot("b12")
def b12(ctx, t, d):
    grad(ctx, hexc("F6EFE3"), hexc("E8D8C0"))
    # a pollster with a clipboard walks along a row of women
    for k in range(6):
        w = Char("woman", seed=20 + k, skin=SKINS[k % 5], body=[ROSE, AMBER, MINT, SKYB, hexc("C9B6FF"), CORAL][k],
                 hair=HAIRS[k], hair_style=["bob", "long", "bun", "pony", "long", "bob"][k], scale=0.62)
        w.draw(ctx, t + k, 520 + k * 240, 900, -1, "phone" if k % 2 else "idle", look=(1, 0), mouth="flat", prop="phone" if k % 2 else None)
    walk(SCI2, ctx, t, d, 120, 420, 930, mouth="smile", prop="book")
    ctx.rectangle(-10, 900, W + 20, 200)
    rgba(ctx, hexc("D9C5A5"))
    ctx.fill()
    line(ctx, [(-10, 930), (W + 10, 930)], 8, INK)
    card(ctx, 960, 180, 760, 150, WHITE, 26)
    label(ctx, "PEW RESEARCH SURVEY", 960, 205, 76, INK, face="Bebas Neue", bold=False, shadow=False)


@shot("b13")
def b13(ctx, t, d):
    bokeh(ctx, t, hexc("4A2E5C"), hexc("7A4E8C"), 14)
    big(ctx, t, "57%", 520, 560, 330, CORAL, 0.3)
    label(ctx, "were sent one", 520, 680, 60, WHITE, a=k_(t, 0.8))
    label(ctx, "they never asked for", 520, 750, 60, WHITE, a=k_(t, 1.1))
    for k in range(10):
        hit = k in (0, 2, 3, 5, 8, 9)
        g = k_(t, 0.3 + k * 0.08)
        x, y = 1080 + (k % 5) * 160, 520 + (k // 5) * 300
        mini(ctx, x, y + 80 * (1 - g), 1.5, ROSE if hit else GREY, True, -1 if hit and t > 1.5 else 0, t=t, seed=k)
        if hit and t > 1.2 + k * 0.05:
            pp = pop(t, 1.2 + k * 0.05)
            rrect(ctx, x + 14, y - 210, 70 * pp, 50 * pp, 8)
            fillstroke(ctx, WHITE, 5)
            text(ctx, "!", x + 14 + 35 * pp, y - 172, CORAL, align="center", face="Bebas Neue", size=44 * pp, bold=False)


@shot("b14")
def b14(ctx, t, d):
    # the flood: message bubbles rise like water around Maya
    grad(ctx, hexc("7A4E8C"), hexc("3A2450"))
    level = 1080 - 620 * ease_in_out(clamp(t / (d * 0.9)))
    MAYA.draw(ctx, t, 960, 1000, 1, "arms_up", look=(0, -1), mouth="oh", fear=0.9, brow="up")
    rnd = random.Random(3)
    for k in range(70):
        x = rnd.uniform(-60, W + 60)
        y = level + rnd.uniform(-10, 700) + 14 * math.sin(t * 2 + k)
        if y < H + 60:
            bubble(ctx, x, y, rnd.uniform(110, 200), 64, [WHITE, hexc("E3DCEE"), ROSE][k % 3], -1 if k % 2 else 1, 0.96, 5)
    big(ctx, t, "54%", 1560, 300, 220, WHITE, 0.6)
    label(ctx, "of women: overwhelmed", 1500, 380, 48, AMBER, a=k_(t, 1.0))


def comment_card(ctx, t, x, y, w, lines_, likes, a=1.0, s=1.0, col=WHITE):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    h = 130 + 70 * len(lines_)
    card(ctx, 0, 0, w, h, col, 28, a)
    face_icon(ctx, -w / 2 + 70, -h / 2 + 70, 36, SKINS[1], HAIRS[0], 1, a=a)
    rrect(ctx, -w / 2 + 126, -h / 2 + 50, 200, 22, 10)
    rgba(ctx, GREY, a * 0.7)
    ctx.fill()
    for k, s_ in enumerate(lines_):
        text(ctx, s_, -w / 2 + 126, -h / 2 + 130 + k * 68, INK, a=a, face="Fredoka", size=50, bold=True)
    # thumbs-up + likes
    ty = h / 2 - 44
    rrect(ctx, -w / 2 + 126, ty - 22, 30, 30, 6)
    fillstroke(ctx, SKYB, 4, a)
    text(ctx, likes, -w / 2 + 170, ty + 6, GREY, a=a, face="Fredoka", size=34)
    ctx.restore()


@shot("b15")
def b15(ctx, t, d):
    grad(ctx, hexc("2E2A5C"), hexc("1E2247"))
    # a tower of dusty studies; one small comment outshines them
    for k in range(7):
        rrect(ctx, 180 + 14 * math.sin(k), 880 - k * 86, 520, 76, 8)
        fillstroke(ctx, [hexc("8FA3BD"), hexc("A69CC9"), hexc("7FA89A")][k % 3], 7)
        line(ctx, [(220, 918 - k * 86), (560, 918 - k * 86)], 6, WHITE, 0.4)
    g = k_(t, 0.5, 0.6)
    glowc(ctx, 1260, 520, 620, AMBER, 0.35 * g)
    comment_card(ctx, t, 1280, 520 + 300 * (1 - g) + 8 * math.sin(t * 2), 760, ["...a desert for men,", "a swamp for women."], "5.2K", g, 1.3)


def desert(ctx, t):
    grad(ctx, hexc("FFD98A"), hexc("FFB36B"))
    circle(ctx, 300, 220, 110)
    fillstroke(ctx, hexc("FFF1B8"), 8)
    for k in range(12):
        an = k * TAU / 12 + t * 0.3
        line(ctx, [(300 + 140 * math.cos(an), 220 + 140 * math.sin(an)), (300 + 180 * math.cos(an), 220 + 180 * math.sin(an))], 8, hexc("FFF1B8"))
    for k, (yy, c) in enumerate(((700, SAND2), (800, SAND), (900, hexc("F7DBA7")))):
        ctx.new_path()
        ctx.move_to(-50, H + 50)
        for x in range(-50, W + 100, 60):
            ctx.line_to(x, yy + 50 * math.sin(x / 260 + k * 2))
        ctx.line_to(W + 50, H + 50)
        ctx.close_path()
        fillstroke(ctx, c, 7)
    # cactus
    for cx in (1500, 180):
        rrect(ctx, cx, 560, 60, 260, 30)
        fillstroke(ctx, hexc("5FA777"), 7)
        rrect(ctx, cx - 60, 620, 50, 110, 24)
        fillstroke(ctx, hexc("5FA777"), 7)


def swamp(ctx, t):
    grad(ctx, hexc("4B6B5A"), hexc("27473A"))
    for k in range(6):
        x = 100 + k * 340
        line(ctx, [(x, -20), (x + 40 * math.sin(t * 0.8 + k), 260 + 80 * (k % 2))], 12, SWAMP2)
    ctx.rectangle(-100, 760, W + 200, 400)
    rgba(ctx, hexc("3F6B4F"))
    ctx.fill()
    for k in range(10):
        x = (k * 230 + t * 30) % (W + 200) - 100
        ellipse(ctx, x, 800 + 40 * (k % 3), 110, 16)
        rgba(ctx, hexc("5C8F6B"), 0.7)
        ctx.fill()
    for k in range(8):
        x = 80 + k * 250
        for j in range(3):
            line(ctx, [(x + j * 16, 780), (x + j * 16 + 20 * math.sin(t * 1.5 + k + j), 600 - 30 * j)], 8, hexc("8FBF7A"))


def frog(ctx, t, x, y, seed=0, word="hey"):
    hop = abs(math.sin(t * 2.2 + seed)) * 26
    ellipse(ctx, x, y - hop, 54, 36)
    fillstroke(ctx, hexc("7BC67B"), 6)
    for ex in (-22, 22):
        circle(ctx, x + ex, y - hop - 34, 15)
        fillstroke(ctx, WHITE, 5)
        circle(ctx, x + ex, y - hop - 34, 5)
        rgba(ctx, INK)
        ctx.fill()
    ctx.new_path()
    ctx.move_to(x - 26, y - hop + 4)
    ctx.curve_to(x - 10, y - hop + 20, x + 10, y - hop + 20, x + 26, y - hop + 4)
    outline(ctx, 4)
    ctx.stroke()
    if math.sin(t * 2.2 + seed) > 0.3:
        bubble(ctx, x + 70, y - hop - 100, 120, 60, WHITE, -1, 1, 5)
        text(ctx, word, x + 70, y - hop - 88, INK, align="center", face="Fredoka", size=34)


@shot("b16")
def b16(ctx, t, d):
    ctx.save()
    ctx.rectangle(0, 0, 960, H)
    ctx.clip()
    desert(ctx, t)
    walk(DAN, ctx, t, d, 240, 620, 900, mouth="open", brow="sad", fear=0.3)
    # heat shimmer + one bleached skull of a phone
    rrect(ctx, 700, 860, 60, 100, 12)
    fillstroke(ctx, hexc("EDE3CF"), 6)
    ctx.restore()
    ctx.save()
    ctx.rectangle(960, 0, 960, H)
    ctx.clip()
    swamp(ctx, t)
    for k in range(4):
        frog(ctx, t, 1080 + k * 230, 830 + 30 * (k % 2), k, ["hey", "heyy", "u up?", "hey"][k])
    MAYA.draw(ctx, t, 1450, 980, -1, "arms_up", look=(1, 0), mouth="grit", brow="down")
    ctx.rectangle(960, 900, 960, 300)
    rgba(ctx, hexc("3F6B4F"), 0.92)
    ctx.fill()
    ctx.restore()
    line(ctx, [(960, -20), (960, H + 20)], 14, INK)
    for s_, x_, at_ in (("DESERT", 230, 0.8), ("SWAMP", 1690, d * 0.55)):
        if t > at_:
            card(ctx, x_, 1000, 330 * pop(t, at_), 110, INK, 24)
            label(ctx, s_, x_, 1034, 96, WHITE, face="Bebas Neue", bold=False, shadow=False)


@shot("b17")
def b17(ctx, t, d):
    ctx.save()
    ctx.rectangle(0, 0, 960, H)
    ctx.clip()
    desert(ctx, t)
    ctx.restore()
    ctx.save()
    ctx.rectangle(960, 0, 960, H)
    ctx.clip()
    swamp(ctx, t)
    ctx.restore()
    with cam(ctx, t, d, 1.0, 1.25, (960, 540), (960, 600)):
        glowc(ctx, 960, 560, 300, SKYB, 0.6)
        # the glass
        gy = 600 + 6 * math.sin(t * 2)
        rrect(ctx, 900, gy - 110, 120, 170, 14)
        fillstroke(ctx, mix(WHITE, SKYB, 0.2), 8, 0.9)
        rrect(ctx, 908, gy - 50, 104, 102, 10)
        rgba(ctx, SKYB, 0.9)
        ctx.fill()
        rrect(ctx, 880, gy + 60, 160, 300, 12)
        fillstroke(ctx, hexc("EDE3CF"), 8)
        DAN.draw(ctx, t, 600, 960, 1, "reach", look=(1, 0), mouth="open", brow="sad")
        MAYA.draw(ctx, t, 1320, 960, -1, "reach", look=(1, 0), mouth="open", brow="sad")


@shot("b18")
def b18(ctx, t, d):
    bokeh(ctx, t, hexc("2E2A5C"), hexc("4A3D7A"), 15)
    # a carousel of faces spins past; the pickiness needle climbs
    spd = 1 + t * 0.8
    for k in range(9):
        x = ((k * 280 - t * 260 * spd) % 2520) - 300
        sc = 1 - abs(x - 960) / 2400
        card(ctx, x, 420, 220 * sc, 280 * sc, [ROSE, AMBER, MINT, SKYB, hexc("C9B6FF")][k % 5], 20)
        face_icon(ctx, x, 400, 70 * sc, SKINS[k % 5], HAIRS[k % 6], 1, long_hair=k % 2 == 0)
    g = ease_in_out(clamp(t / (d * 0.9)))
    ctx.new_path()
    ctx.arc(960, 980, 250, math.pi, TAU)
    ctx.set_line_width(46)
    rgba(ctx, INK)
    ctx.stroke()
    for k, c in enumerate((MINT, AMBER, CORAL)):
        ctx.new_path()
        ctx.arc(960, 980, 250, math.pi + k * math.pi / 3, math.pi + (k + 1) * math.pi / 3)
        ctx.set_line_width(32)
        rgba(ctx, c)
        ctx.stroke()
    an = math.pi + 0.2 + g * (math.pi - 0.4) + 0.03 * math.sin(t * 20)
    line(ctx, [(960, 980), (960 + 220 * math.cos(an), 980 + 220 * math.sin(an))], 14, WHITE)
    circle(ctx, 960, 980, 26)
    fillstroke(ctx, WHITE, 7)
    label(ctx, "PICKY", 1330, 1010, 64, CORAL, face="Bebas Neue", bold=False)
    label(ctx, "OPEN", 600, 1010, 64, MINT, face="Bebas Neue", bold=False)


@shot("b19")
def b19(ctx, t, d):
    grad(ctx, hexc("DDEBF5"), hexc("B9CCE0"))
    ctx.rectangle(-10, 900, W + 20, 200)
    rgba(ctx, hexc("8FA3BD"))
    ctx.fill()
    line(ctx, [(-10, 900), (W + 10, 900)], 8, INK)
    # tulips on the sill: we are in the Netherlands
    for k in range(5):
        x = 1440 + k * 80
        line(ctx, [(x, 900), (x + 6 * math.sin(t * 2 + k), 760)], 8, hexc("5FA777"))
        ellipse(ctx, x + 6 * math.sin(t * 2 + k), 740, 24, 32)
        fillstroke(ctx, [CORAL, GOLD, ROSE][k % 3], 6)
    SCI.draw(ctx, t, 420, 900, 1, "point", look=(1, 0), mouth="smile", talk=0.6)
    swipe_phone(ctx, t, 1000, 520, 0.95, 2.6, like=False, seed=30)
    label(ctx, "profile 1 ... profile 45", 1000, 990, 46, INK, shadow=False, a=k_(t, 0.6))


@shot("b19", 1)
def b19b(ctx, t, d):
    bokeh(ctx, t, hexc("1E2247"), hexc("3B4A7A"), 16)
    g = k_(t, 0.2, 1.6)
    pts = [(380 + k * 60, 360 + 300 * (k / 20) ** 0.8 + 16 * math.sin(k * 1.7)) for k in range(21)]
    n = max(2, int(len(pts) * g))
    line(ctx, [(340, 280), (340, 760), (1640, 760)], 9, WHITE, 0.6)
    line(ctx, pts[:n], 14, CORAL)
    circle(ctx, pts[n - 1][0], pts[n - 1][1], 20)
    fillstroke(ctx, WHITE, 6)
    label(ctx, "first profile", 420, 830, 44, WHITE)
    label(ctx, "last profile", 1560, 830, 44, WHITE)
    label(ctx, "chance of a \"yes\"", 560, 250, 44, AMBER)
    big(ctx, t, "-27%", 1380, 420, 230, CORAL, 1.3)


@shot("b20")
def b20(ctx, t, d):
    # a corridor of doors closing one after another
    grad(ctx, hexc("2E2A5C"), hexc("14122A"))
    for k in range(7, -1, -1):
        z = 1 / (1 + k * 0.45)
        w, h = 560 * z, 760 * z
        x, y = 960 - w / 2, 560 - h / 2
        rrect(ctx, x - 20 * z, y - 20 * z, w + 40 * z, h + 40 * z, 10 * z)
        if k == 7:
            fillstroke(ctx, mix(AMBER, NIGHT, 0.3), 8 * z + 2)
        else:
            ctx.set_line_width(22 * z + 4)
            rgba(ctx, mix(DUSK, NIGHT, k / 8))
            ctx.stroke_preserve()
            outline(ctx, 5)
            ctx.stroke()
        cl = ease_in_out(clamp((t - 0.3 - (7 - k) * 0.28) / 0.35))
        if True:
            rrect(ctx, x, y, max(2, w * cl), h, 6 * z)
            fillstroke(ctx, mix(WOOD, NIGHT, k / 10), 6 * z + 2)
            if cl > 0.9:
                circle(ctx, x + w * 0.85, y + h * 0.52, 14 * z)
                fillstroke(ctx, GOLD, 3)
    label(ctx, "REJECTION MIND-SET", 960, 1010, 96, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.6))


@shot("b20", 1)
def b20b(ctx, t, d):
    bokeh(ctx, t, hexc("3A2E5C"), hexc("1E2247"), 17)
    # a head whose shutters come down
    circle(ctx, 960, 560, 300)
    fillstroke(ctx, SKINS[0], 10)
    g = ease_in_out(clamp(t / (d * 0.7)))
    ctx.save()
    circle(ctx, 960, 560, 294)
    ctx.clip()
    for k in range(9):
        yy = 260 + k * 68 * g
        if k * 68 * g < 600 * g:
            rrect(ctx, 640, yy, 640, 60, 6)
            fillstroke(ctx, GREY, 6)
    ctx.restore()
    for ex in (-110, 110):
        if g < 0.6:
            ellipse(ctx, 960 + ex, 520, 40, 48 * (1 - g))
            fillstroke(ctx, WHITE, 7)
            circle(ctx, 960 + ex, 524, 16)
            rgba(ctx, INK)
            ctx.fill()
    label(ctx, "CLOSED", 960, 600, 150, CORAL, face="Bebas Neue", bold=False, a=k_(t, d * 0.65))


@shot("b21")
def b21(ctx, t, d):
    day_sky(ctx, t, hexc("FFB37A"), hexc("FFE3C0"))
    ctx.rectangle(-100, 900, W + 200, 300)
    rgba(ctx, hexc("C98F5E"))
    ctx.fill()
    line(ctx, [(-100, 900), (W + 100, 900)], 8, INK)
    # the carrot on a stick: a glowing "someone better" always one step ahead
    x = walk(DAN, ctx, t, d, 300, 1100, 900, mouth="open", look=(1, -0.4), brow="up")
    hx, hy = x + 360, 420 + 16 * math.sin(t * 4)
    line(ctx, [(x + 10, 470), (x + 120, 300), (hx, 330)], 9, WOOD2)
    line(ctx, [(hx, 330), (hx, hy - 60)], 4, INK)
    glowc(ctx, hx, hy, 170, GOLD, 0.7)
    card(ctx, hx, hy, 150, 190, GOLD, 18)
    face_icon(ctx, hx, hy - 10, 46, SKINS[4], HAIRS[2], 1, long_hair=True)
    label(ctx, "someone better", hx, hy + 150, 44, INK, shadow=False)
    # the people he walks straight past
    for k in range(4):
        px = 200 + k * 420
        mini(ctx, px, 900, 1.5, [ROSE, MINT, SKYB, AMBER][k], True, -1 if x > px else 1, 0.9, t, k)


@shot("b22")
def b22(ctx, t, d):
    bokeh(ctx, t, hexc("6A3A4E"), hexc("3A2450"), 18)
    # a burnt-out match (yes, a match)
    burn = clamp(t / (d * 0.6))
    line(ctx, [(520, 880), (760, 330)], 38, INK)
    line(ctx, [(520, 880), (760, 330)], 26, mix(hexc("E8D3A8"), hexc("6B5A4A"), 0.8 * burn))
    hx, hy = 772, 304
    ellipse(ctx, hx, hy, 44, 54)
    fillstroke(ctx, mix(CORAL, INK, burn), 8)
    if burn < 1:
        for k, (c, r) in enumerate(((CORAL, 90), (AMBER, 60), (hexc("FFF1B8"), 32))):
            ellipse(ctx, hx + 6 * math.sin(t * 14 + k), hy - 70 * (1 - burn) - k * 6, r * (1 - burn) * 0.6, r * (1 - burn) * (1.3 + 0.2 * math.sin(t * 20 + k)))
            rgba(ctx, c)
            ctx.fill()
    for k in range(5):
        ph = ((t * 0.5 + k / 5) % 1)
        circle(ctx, hx + 30 * math.sin(ph * 6 + k), hy - 60 - ph * 260, 14 + 30 * ph)
        rgba(ctx, GREY, 0.5 * (1 - ph) * burn)
        ctx.fill()
    big(ctx, t, "79%", 1320, 520, 300, WHITE, 0.5)
    label(ctx, "of Gen Z users:", 1320, 250, 56, AMBER, a=k_(t, 0.3))
    label(ctx, "burned out", 1320, 640, 80, CORAL, face="Bebas Neue", bold=False, a=k_(t, 1.2))


@shot("b23")
def b23(ctx, t, d):
    bokeh(ctx, t, hexc("2E2A5C"), hexc("5B4B8A"), 19)
    # two app icons jiggle, get the x, fall into the bin; the counter says x3
    for side, ch in ((-1, DAN), (1, MAYA)):
        cx = 960 + side * 560
        at = 0.6 + (0.5 if side > 0 else 0)
        fall = ease_in_out(clamp((t - at - 0.5) / 0.7))
        ix = cx + (960 - cx) * fall
        iy = 360 + (820 - 360) * fall ** 2
        ctx.save()
        ctx.translate(ix, iy)
        ctx.rotate(0.07 * math.sin(t * 30) * (1 - fall) + fall * 2 * side)
        ctx.scale(1 - 0.6 * fall, 1 - 0.6 * fall)
        rrect(ctx, -90, -90, 180, 180, 44)
        fillstroke(ctx, CORAL, 9)
        heart(ctx, 0, 6, 1.0, WHITE)
        if t > at - 0.3:
            circle(ctx, -80, -80, 34)
            fillstroke(ctx, GREY, 6)
            line(ctx, [(-94, -94), (-66, -66)], 8, WHITE)
            line(ctx, [(-66, -94), (-94, -66)], 8, WHITE)
        ctx.restore()
        ch.draw(ctx, t + side, cx, 1060, -side, "point", look=(-side * side, -0.5), mouth="flat", brow="down")
    # bin
    ctx.new_path()
    ctx.move_to(860, 800)
    ctx.line_to(1060, 800)
    ctx.line_to(1040, 1010)
    ctx.line_to(880, 1010)
    ctx.close_path()
    fillstroke(ctx, GREY, 9)
    rrect(ctx, 840, 776, 240, 30, 10)
    fillstroke(ctx, mix(GREY, WHITE, 0.3), 8)
    stamp(ctx, t, "x3 THIS YEAR", 960, 200, d * 0.6, AMBER, 110, -0.05)


# ======================================================================== C  the price
def restaurant(ctx, t):
    grad(ctx, hexc("5A2E4A"), hexc("3A2450"))
    for k in range(5):
        glowc(ctx, 200 + k * 400, 140, 220, AMBER, 0.3 + 0.05 * math.sin(t * 3 + k))
        circle(ctx, 200 + k * 400, 140, 22)
        fillstroke(ctx, AMBER, 5)
        line(ctx, [(200 + k * 400, -10), (200 + k * 400, 118)], 4, INK)
    ctx.rectangle(-100, 900, W + 200, 300)
    rgba(ctx, hexc("3A2238"))
    ctx.fill()
    line(ctx, [(-100, 900), (W + 100, 900)], 8, INK)


def dinner_table(ctx, t, x, y):
    rrect(ctx, x - 230, y - 20, 460, 26, 10)
    fillstroke(ctx, WHITE, 7)
    ctx.new_path()
    ctx.move_to(x - 230, y + 4)
    ctx.line_to(x + 230, y + 4)
    ctx.line_to(x + 190, y + 150)
    ctx.line_to(x - 190, y + 150)
    ctx.close_path()
    fillstroke(ctx, CREAM, 7)
    # candle
    rrect(ctx, x - 10, y - 90, 20, 70, 6)
    fillstroke(ctx, WHITE, 5)
    ellipse(ctx, x + 3 * math.sin(t * 9), y - 112, 12, 22 + 4 * math.sin(t * 13))
    fillstroke(ctx, AMBER, 4)
    glowc(ctx, x, y - 110, 170, AMBER, 0.45)
    for sx in (-1, 1):
        ellipse(ctx, x + sx * 130, y - 24, 60, 12)
        fillstroke(ctx, WHITE, 5)


@shot("c1")
def c1(ctx, t, d):
    with cam(ctx, t, d, 1.0, 1.1, (960, 540), (960, 580)):
        restaurant(ctx, t)
        chair(ctx, 560, 900, 1)
        chair(ctx, 1360, 900, -1)
        dinner_table(ctx, t, 960, 720)
        g = ease_in_out(clamp(t / (d * 0.5)))
        DAN.draw(ctx, t, 600 - 700 * (1 - g), 900, 1, "sit" if g >= 1 else "walk", look=(1, 0), mouth="smile", seat=g >= 1,
                 stride=700 * g, cycle=gait_cycle(DAN, 700, d * 0.5))
    chapter(ctx, t, d, 2, "THE PRICE", AMBER)


@shot("c2")
def c2(ctx, t, d):
    grad(ctx, hexc("E9F1EC"), hexc("BFD6CB"))
    ctx.rectangle(-10, 900, W + 20, 200)
    rgba(ctx, hexc("8FB3A3"))
    ctx.fill()
    line(ctx, [(-10, 900), (W + 10, 900)], 8, INK)
    # a bank: columns + a banker with a clipboard asking a queue
    for k in range(4):
        rrect(ctx, 1040 + k * 220, 240, 70, 660, 10)
        fillstroke(ctx, WHITE, 7)
    rrect(ctx, 980, 170, 860, 80, 10)
    fillstroke(ctx, WHITE, 7)
    label(ctx, "BANK", 1410, 232, 70, INK, face="Bebas Neue", bold=False, shadow=False)
    BANK.draw(ctx, t, 760, 900, -1, "talk", look=(1, 0), mouth="smile", talk=0.9, prop="book")
    for k in range(3):
        c = Char(["man", "woman", "man"][k], seed=40 + k, skin=SKINS[(k + 2) % 5], scale=0.8,
                 body=[MINT, ROSE, SKYB][k])
        c.draw(ctx, t + k, 480 - k * 170, 900, 1, "think" if k == 0 else "idle", look=(1, 0), mouth="flat")
    bubble(ctx, 1080, 400, 420, 130, WHITE, -1)
    label(ctx, "One date costs...?", 1080, 418, 46, INK, shadow=False)


@shot("c2", 1)
def c2b(ctx, t, d):
    restaurant(ctx, t)
    # the receipt unrolls
    g = ease_out(clamp(t / 1.6))
    hh = 760 * g
    card(ctx, 700, 140 + hh / 2, 560, hh + 40, WHITE, 10)
    items = [("dinner", "$96"), ("drinks", "$41"), ("ride", "$27"), ("getting ready", "$41")]
    for k, (a_, b_) in enumerate(items):
        yy = 250 + k * 110
        if yy < 140 + hh - 60:
            text(ctx, a_, 460, yy, INK, face="Space Mono", size=42, bold=False)
            text(ctx, b_, 940, yy, INK, align="right", face="Space Mono", size=42, bold=True)
            line(ctx, [(460, yy + 30), (940, yy + 30)], 3, GREY, 0.6)
    if g > 0.92:
        text(ctx, "TOTAL", 460, 760, INK, face="Bebas Neue", size=80, bold=False)
    big(ctx, t, "$205", 1400, 400, 300, AMBER, 1.7)
    DAN_S.draw(ctx, t, 1400, 1040, -1, "head_hands" if t > 1.9 else "idle", look=(1, -1), mouth="oh" if t > 1.9 else "flat",
             fear=0.7 if t > 1.9 else 0, brow="up")


@shot("c3")
def c3(ctx, t, d):
    with cam(ctx, t, d, 1.15, 1.25, (1060, 600), (1120, 590)):
        restaurant(ctx, t)
        chair(ctx, 560, 900, 1)
        chair(ctx, 1360, 900, -1)
        dinner_table(ctx, t, 960, 720)
        DAN.draw(ctx, t, 600, 900, 1, "sit", look=(1, 0), mouth="flat", seat=True)
        # the stranger: a silhouette with a question mark for a face, already fading
        a = 1 - 0.75 * ease_in_out(clamp((t - d * 0.5) / (d * 0.45)))
        st = Char("woman", seed=9, skin=mix(DUSK, NIGHT, 0.4), body=mix(DUSK, NIGHT, 0.2), hair=NIGHT, pants=NIGHT)
        st.draw(ctx, t, 1330, 900, -1, "sit", look=(1, 0), mouth="flat", alpha=a, seat=True)
        text(ctx, "?", 1335, 300 + 8 * math.sin(t * 3), AMBER, a=a, align="center", face="Bebas Neue", size=110, bold=False)


def piggy(ctx, t, x, y, s=1.0, crack=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ellipse(ctx, 0, 0, 220, 160)
    fillstroke(ctx, ROSE, 9)
    for lx in (-120, -50, 60, 130):
        rrect(ctx, lx - 22, 120, 44, 70, 12)
        fillstroke(ctx, ROSE, 8)
    ellipse(ctx, 210, -10, 56, 46)
    fillstroke(ctx, mix(ROSE, CORAL, 0.4), 8)
    for nx in (196, 224):
        circle(ctx, nx, -10, 8)
        rgba(ctx, INK)
        ctx.fill()
    circle(ctx, 120, -70, 12)
    rgba(ctx, INK)
    ctx.fill()
    ctx.new_path()
    ctx.move_to(60, -150)
    ctx.line_to(100, -210)
    ctx.line_to(130, -140)
    ctx.close_path()
    fillstroke(ctx, ROSE, 8)
    rrect(ctx, -50, -166, 100, 16, 6)
    rgba(ctx, INK)
    ctx.fill()
    if crack > 0:
        line(ctx, [(-30, -150), (-60, -60 * crack), (-10, 20 * crack), (-50, 120 * crack)], 7, INK)
        line(ctx, [(-60, -60 * crack), (-130, -20 * crack)], 6, INK)
    ctx.restore()


@shot("c4")
def c4(ctx, t, d):
    bokeh(ctx, t, hexc("3A2450"), hexc("5A2E4A"), 21)
    cr = ease_in_out(clamp((t - d * 0.4) / 0.6))
    piggy(ctx, t, 680 + 6 * math.sin(t * 30) * cr * (1 - cr) * 4, 620, 1.1, cr)
    label(ctx, "GOALS", 680, 650, 110, WHITE, face="Bebas Neue", bold=False)
    # a fork and a cocktail glass poke the pig
    line(ctx, [(1040 - 60 * cr, 300), (900 - 60 * cr, 470)], 16, GREY)
    for k in range(3):
        line(ctx, [(900 - 60 * cr + k * 14 - 14, 470), (880 - 60 * cr + k * 14 - 14, 520)], 7, GREY)
    for k in range(8):
        ph = ((t * 0.9 + k / 8) % 1)
        if cr > 0.5:
            coin(ctx, 620 + k * 30, 780 + ph * 300, 26, 1 - ph, t * 6 + k)
    big(ctx, t, "1 in 2", 1400, 480, 240, AMBER, 0.6)
    label(ctx, "say dating gets in the way", 1400, 580, 46, WHITE, a=k_(t, 1.0))
    label(ctx, "of their financial goals", 1400, 640, 46, WHITE, a=k_(t, 1.2))


@shot("c5")
def c5(ctx, t, d):
    bokeh(ctx, t, hexc("1E2247"), hexc("3A2E5C"), 22)
    label(ctx, "WHAT STOPS YOUNG SINGLES?", 960, 150, 84, WHITE, face="Bebas Neue", bold=False)
    data = [("MONEY", 52, AMBER), ("CONFIDENCE", 49, SKYB), ("BAD PAST DATES", 48, ROSE)]
    for k, (nm, v, c) in enumerate(data):
        g = k_(t, 0.4 + k * 0.35, 0.8)
        yy = 330 + k * 210
        rrect(ctx, 520, yy, 1100 * v / 60 * g + 10, 130, 20)
        fillstroke(ctx, c, 8)
        label(ctx, nm, 500, yy + 86, 60, WHITE, align="right", face="Bebas Neue", bold=False)
        if g > 0.3:
            label(ctx, f"{v * g:.0f}%", 540 + 1100 * v / 60 * g + 90, yy + 100, 110, WHITE, face="Bebas Neue", bold=False)
    if t > 1.8:
        ctx.save()
        ctx.translate(250, 300)
        ctx.rotate(-0.2 + 0.05 * math.sin(t * 4))
        circle(ctx, 0, 0, 90 * pop(t, 1.8))
        fillstroke(ctx, GOLD, 8)
        text(ctx, "#1", 0, 34, INK, align="center", face="Bebas Neue", size=100, bold=False)
        ctx.restore()


@shot("c6")
def c6(ctx, t, d):
    bokeh(ctx, t, hexc("2E3A50"), hexc("1E2247"), 23)
    # a wallet opens: a moth and a zero
    op = ease_in_out(clamp((t - 0.5) / 0.7))
    rrect(ctx, 420, 520, 620, 360, 30)
    fillstroke(ctx, WOOD2, 10)
    ctx.save()
    ctx.translate(420, 520)
    v_ = 1 - 1.7 * op
    ctx.scale(1, v_ if abs(v_) > 0.03 else 0.03)
    rrect(ctx, 0, 0, 620, 340, 30)
    fillstroke(ctx, WOOD, 10)
    ctx.restore()
    if op > 0.6:
        mx, my = 730 + 220 * math.sin(t * 1.7), 330 + 90 * math.sin(t * 3.3)
        for sx in (-1, 1):
            ellipse(ctx, mx + sx * 22, my, 26, 14 * abs(math.sin(t * 24)) + 4)
            fillstroke(ctx, CREAM, 4)
        ellipse(ctx, mx, my, 8, 20)
        fillstroke(ctx, GREY, 3)
    big(ctx, t, "$0", 1420, 560, 380, CORAL, 1.3)
    label(ctx, "a month on dating", 1420, 680, 54, WHITE, a=k_(t, 1.6))
    label(ctx, "(more than half of Gen Z)", 1420, 750, 44, AMBER, a=k_(t, 1.9))


@shot("c7")
def c7(ctx, t, d):
    grad(ctx, hexc("2A2450"), hexc("1E1A3A"))
    # one worker, three uniforms flickering through the day
    k = int(t * 1.4) % 3
    w = Char("man", seed=14, skin=SKINS[2], body=[hexc("E76F51"), hexc("2A9D8F"), hexc("8E8AA3")][k],
             apron=[None, hexc("264653"), None][k], scale=0.9)
    w.draw(ctx, t, 430, 1020, 1, ["hold", "type", "hold"][k], look=(1, 0), mouth="sad", brow="sad", prop=[None, None, "cup"][k])
    for j, nm in enumerate(("6 AM", "2 PM", "10 PM")):
        card(ctx, 250 + j * 180, 160, 150, 80, AMBER if j == k else mix(NIGHT, WHITE, 0.2), 16)
        label(ctx, nm, 250 + j * 180, 182, 48, INK if j == k else WHITE, face="Bebas Neue", bold=False, shadow=False)
    g = k_(t, 0.4, 0.6)
    comment_card(ctx, t, 1290, 480 + 200 * (1 - g), 800, ["When am I supposed", "to date? I have", "three jobs."], "759", g, 1.15)


@shot("c8")
def c8(ctx, t, d):
    day_sky(ctx, t)
    ctx.new_path()
    ctx.move_to(-50, H + 50)
    for x in range(-50, W + 100, 80):
        ctx.line_to(x, 820 + 40 * math.sin(x / 300))
    ctx.line_to(W + 50, H + 50)
    ctx.close_path()
    fillstroke(ctx, hexc("8FD694"), 8)
    for k in range(4):
        x = 200 + k * 520
        line(ctx, [(x, 830), (x, 600)], 22, WOOD2)
        circle(ctx, x, 520 + 6 * math.sin(t * 1.5 + k), 130)
        fillstroke(ctx, hexc("5FA777"), 8)
    a = Char("man", seed=31, skin=SKINS[3], body=SKYB, scale=0.8)
    b = Char("woman", seed=32, skin=SKINS[0], body=ROSE, hair_style="long", scale=0.8)
    xa = walk(a, ctx, t, d, 380, 760, 880, mouth="grin", talk=0.5)
    walk(b, ctx, t, d, 520, 900, 880, mouth="smile", phase=1.5)
    # price tags
    for (tx, ty, s_, at) in ((560, 250, "WALK: $0", 0.5), (1360, 300, "COFFEE: $4", d * 0.55)):
        if t > at:
            ctx.save()
            ctx.translate(tx, ty)
            ctx.rotate(0.08 * math.sin(t * 2 + tx))
            card(ctx, 0, 0, 440 * pop(t, at), 130, GOLD, 22)
            circle(ctx, -180, 0, 14)
            fillstroke(ctx, INK, 4)
            text(ctx, s_, 14, 30, INK, align="center", face="Bebas Neue", size=84, bold=False)
            ctx.restore()


@shot("c9")
def c9(ctx, t, d):
    grad(ctx, hexc("3A2E5C"), hexc("1E2247"))
    # stairs: the first step is a wall; the bill waits small at the top
    steps = [(300, 620, "ASK"), (780, 380, ""), (1140, 300, ""), (1480, 230, "")]
    base = 960
    for k, (x, h, s_) in enumerate(steps):
        rrect(ctx, x, base - h, 460, h + 200, 10)
        fillstroke(ctx, [CORAL, DUSK, DUSK, DUSK][k] if k == 0 else mix(DUSK, WHITE, 0.08 * k), 9)
    label(ctx, "ASK", 530, 720, 240, WHITE, face="Bebas Neue", bold=False, a=k_(t, d * 0.5))
    DAN_S.draw(ctx, t, 150, 960, 1, "think", look=(1, -1), mouth="oh", fear=0.6, brow="up")
    card(ctx, 1700, 610 + 8 * math.sin(t * 2), 150, 190, WHITE, 10, 1, 6, 0.1)
    label(ctx, "$", 1700, 640, 110, INK, face="Bebas Neue", bold=False, shadow=False)
    label(ctx, "the bill", 1700, 480, 44, AMBER)


@shot("c10")
def c10(ctx, t, d):
    # extreme close-up: the mouth opens and nothing comes out
    ctx.rectangle(-10, -10, W + 20, H + 20)
    rgba(ctx, hexc("F1C9A5"))
    ctx.fill()
    for ex in (-430, 430):
        ellipse(ctx, 960 + ex, 150, 230, 250)
        fillstroke(ctx, WHITE, 14)
        circle(ctx, 960 + ex + 40 * math.sin(t * 1.3), 190, 110)
        rgba(ctx, INK)
        ctx.fill()
        circle(ctx, 960 + ex + 40 * math.sin(t * 1.3) + 34, 150, 30)
        rgba(ctx, WHITE)
        ctx.fill()
    op = 0.15 + 0.85 * abs(math.sin(clamp((t - 0.4) / 1.4) * math.pi))
    ellipse(ctx, 960, 760, 300, 30 + 150 * op)
    rgba(ctx, hexc("5A1F2B"))
    ctx.fill_preserve()
    outline(ctx, 18)
    ctx.stroke()
    ellipse(ctx, 960, 760 + 90 * op, 170, 50 * op)
    rgba(ctx, ROSE)
    ctx.fill()
    # sweat
    for k in range(3):
        ph = ((t * 0.7 + k / 3) % 1)
        ellipse(ctx, 300 + k * 660, 430 + ph * 200, 20, 30)
        rgba(ctx, SKYB, 0.9 * (1 - ph))
        ctx.fill()


# ======================================================================== D  the ask
def cafe_two(ctx, t, dan_kw=None, maya_kw=None, day=True, hp=True):
    """The coffee shop with both tables: Dan left with his laptop, Maya right by the window with a book."""
    cafe(ctx, t, day)
    # Maya's table by the window
    chair(ctx, 1560, 850, -1)
    kw = dict(action="read", look=(1, 1), mouth="smile", prop="book", seat=True, hp=hp)
    kw.update(maya_kw or {})
    MAYA.draw(ctx, t, 1530, 850, -1, **kw)
    table(ctx, 1380, 700, 240)
    rrect(ctx, 1320, 640, 34, 40, 6)
    fillstroke(ctx, WHITE, 5)
    steam(ctx, t, 1337, 630, 0.5)
    # Dan's table
    chair(ctx, 640, 850, 1)
    kw = dict(action="type", look=(1, 0), mouth="flat", seat=True)
    kw.update(dan_kw or {})
    DAN.draw(ctx, t, 670, 850, 1, **kw)
    table(ctx, 840, 700, 260)
    laptop(ctx, t, 850, 676, 1.0, -1, sticker=CORAL)


@shot("d1")
def d1(ctx, t, d):
    up = t > d * 0.6
    with cam(ctx, t, d, 1.0, 1.12, (960, 540), (860, 560)):
        cafe_two(ctx, t, dan_kw=dict(action="type" if not up else "chin", look=(1, -0.2) if up else (0.3, 1), mouth="flat" if not up else "oh"))
    chapter(ctx, t, d, 3, "THE ASK", MINT)
    label(ctx, "TUESDAY, 3 PM", 1640, 990, 70, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.6))


@shot("d2")
def d2(ctx, t, d):
    with cam(ctx, t, d, 1.5, 1.7, (1440, 520), (1470, 500)):
        cafe_two(ctx, t)
        glowc(ctx, 1500, 420, 420, hexc("FFE9A8"), 0.35)


@shot("d2", 1)
def d2b(ctx, t, d):
    with cam(ctx, t, d, 1.08, 1.0, (1000, 540), (960, 540)):
        cafe_two(ctx, t, dan_kw=dict(action="chin", look=(1, -0.2), mouth="oh", blush=0.5))
    if t > 0.5:
        card(ctx, 1560, 110, 330 * pop(t, 0.5), 110, INK, 24)
        label(ctx, "MAYA", 1560, 146, 100, AMBER, face="Bebas Neue", bold=False, shadow=False)
    if t > 1.1:
        card(ctx, 1560, 208, 520, 64, INK, 20)
        label(ctx, "(he doesn't know that yet)", 1560, 220, 38, WHITE, shadow=False)
    heart(ctx, 760, 270 + 8 * math.sin(t * 5), 0.5 * k_(t, 0.3), CORAL, k_(t, 0.3))


def court(ctx, t, light=0.2):
    grad(ctx, hexc("1A1730"), hexc("2E2A5C"))
    # wood panels
    for k in range(9):
        rrect(ctx, -40 + k * 230, 120, 200, 520, 8)
        rgba(ctx, mix(hexc("4A3560"), hexc("2A2148"), k % 2))
        ctx.fill()
    ctx.rectangle(-10, 860, W + 20, 240)
    rgba(ctx, hexc("241F3D"))
    ctx.fill()
    line(ctx, [(-10, 860), (W + 10, 860)], 8, INK)


def bench(ctx, t, x, y, bang=0.0):
    rrect(ctx, x - 300, y - 300, 600, 320, 16)
    fillstroke(ctx, WOOD2, 9)
    rrect(ctx, x - 330, y - 330, 660, 50, 12)
    fillstroke(ctx, WOOD, 9)
    circle(ctx, x, y - 150, 60)
    fillstroke(ctx, GOLD, 7)
    line(ctx, [(x - 30, y - 150), (x + 30, y - 150)], 7, INK)
    line(ctx, [(x, y - 180), (x, y - 120)], 7, INK)


def jury_box(ctx, t, x, y, empty=False, mood="flat", paddles=0.0, s=1.0):
    """12 seats in two rows of six. empty=True draws only the chairs."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for r in range(2):
        for c in range(6):
            cx, cy = c * 130 - 325, -r * 150
            rrect(ctx, cx - 50, cy - 250, 100, 150, 16)
            fillstroke(ctx, hexc("6B4A3A"), 7)
            if not empty:
                k = r * 6 + c
                j = Char("juror", seed=50 + k, skin=SKINS[k % 5], body=[hexc("4A4468"), hexc("5C4A72"), hexc("3F4A6B")][k % 3],
                         hair=HAIRS[k % 6], hair_style=["short", "bob", "side", "bun", "long", "short"][k % 6], scale=0.5)
                j.draw(ctx, t + k * 0.7, cx, cy + 40, 1, "idle", look=(-1, 0), mouth=mood, brow="down" if mood in ("flat", "smirk") else None)
                if paddles > 0:
                    py = cy - 250 - 90 * paddles
                    line(ctx, [(cx + 30, cy - 150), (cx + 30, py + 30)], 8, WOOD2)
                    circle(ctx, cx + 30, py, 36)
                    fillstroke(ctx, CORAL, 6)
                    line(ctx, [(cx + 14, py - 16), (cx + 46, py + 16)], 7, WHITE)
                    line(ctx, [(cx + 46, py - 16), (cx + 14, py + 16)], 7, WHITE)
        rrect(ctx, -420, -r * 150 - 60, 840, 90, 12)
        fillstroke(ctx, WOOD2, 8)
    ctx.restore()


PROS = Char("banker", seed=11, skin=hexc("F1C9A5"), hair=hexc("4A2E1F"), hair_style="short", body=hexc("2B2540"), tie=CORAL)


@shot("d3")
def d3(ctx, t, d):
    # push into Dan's head; the cafe dims, the courtroom rises inside
    g = ease_in_out(clamp(t / (d * 0.75)))
    with cam(ctx, t, d, 1.0, 2.6, (960, 540), (690, 330)):
        cafe_two(ctx, t, dan_kw=dict(action="chin", look=(1, -0.2), mouth="oh", fear=0.5))
    ctx.rectangle(0, 0, W, H)
    rgba(ctx, hexc("1A1730"), 0.9 * g)
    ctx.fill()
    if g > 0.3:
        a = clamp((g - 0.3) / 0.6)
        ctx.save()
        ctx.translate(0, 300 * (1 - a))
        bench(ctx, t, 960, 900)
        JUDGE.draw(ctx, t, 960, 840, 1, "hold", look=(0, 1), mouth="flat", brow="down", prop="gavel", alpha=a)
        ctx.restore()
        spotlight(ctx, 960, 880, 420, (960, -60), CREAM, 0.15 * a)
        card(ctx, 960, 985, 900, 110, INK, 24, a)
        label(ctx, "THE COURT OF DAN'S HEAD", 960, 1015, 84, WHITE, face="Bebas Neue", bold=False, a=a, shadow=False)


def easel(ctx, t, x, y, title, draw_icon, at=0.0):
    g = pop(t, at) if t > at else 0
    if not g:
        return
    line(ctx, [(x - 120, y + 330), (x, y - 220), (x + 120, y + 330)], 12, WOOD2)
    card(ctx, x, y, 420 * g, 440 * g, CREAM, 14)
    rrect(ctx, x - 150 * g, y - 200 * g, 300 * g, 60 * g, 10)
    fillstroke(ctx, CORAL, 6)
    text(ctx, title, x, y - 156 * g, WHITE, align="center", face="Bebas Neue", size=50 * g, bold=False)
    if g > 0.9:
        draw_icon(x, y + 30)


@shot("d4")
def d4(ctx, t, d):
    with cam(ctx, t, d, 1.0, 1.08):
        court(ctx, t)
        def hp_icon(x, y):
            ctx.new_path()
            ctx.arc(x, y, 90, math.pi, TAU)
            ctx.set_line_width(22)
            rgba(ctx, INK)
            ctx.stroke()
            for sx in (-1, 1):
                rrect(ctx, x + sx * 90 - 28, y - 10, 56, 100, 22)
                fillstroke(ctx, CORAL, 8)
        easel(ctx, t, 1250, 500, "EXHIBIT A", hp_icon, 0.3)
        PROS.draw(ctx, t, 640, 900, 1, "point", look=(1, 0), mouth="talk", brow="down")
        spotlight(ctx, 1250, 880, 320, (1250, -60), CREAM, 0.12)


@shot("d4", 1)
def d4b(ctx, t, d):
    with cam(ctx, t, d, 1.1, 1.0, (1050, 540), (960, 540)):
        court(ctx, t)
        def sign_icon(x, y):
            rrect(ctx, x - 150, y - 70, 300, 150, 16)
            fillstroke(ctx, INK, 8)
            text(ctx, "DO NOT", x, y - 4, WHITE, align="center", face="Bebas Neue", size=60, bold=False)
            text(ctx, "DISTURB", x, y + 60, CORAL, align="center", face="Bebas Neue", size=60, bold=False)
        easel(ctx, t, 760, 500, "EXHIBIT B", sign_icon, 0.2)
        PROS.draw(ctx, t, 1380, 900, -1, "talk", look=(1, 0), mouth="talk", brow="down")
        jury_box(ctx, t, 1500, 1150, mood="flat", s=0.7)


@shot("d5")
def d5(ctx, t, d):
    court(ctx, t)
    PROS.draw(ctx, t, 330, 920, 1, "talk", look=(1, -0.5), mouth="talk", brow="down")
    # the imagined disaster, in a thought cloud: a giant NO, every head turning
    g = k_(t, 0.4, 0.6)
    for (cx, cy, r) in ((560, 640, 24), (640, 560, 40)):
        circle(ctx, cx, cy, r * g)
        fillstroke(ctx, WHITE, 6)
    card(ctx, 1200, 430, 1100 * g, 640 * g, WHITE, 120)
    if g > 0.9:
        ctx.save()
        rrect(ctx, 650, 110, 1100, 640, 120)
        ctx.clip()
        ctx.rectangle(650, 110, 1100, 640)
        rgba(ctx, hexc("F3D9B1"))
        ctx.fill()
        MAYA_S.draw(ctx, t, 1500, 800, -1, "talk", look=(1, 0), mouth="open", brow="down")
        DAN_S.draw(ctx, t, 900, 800, 1, "cower", look=(1, 0), mouth="grit", fear=1.0)
        bang = pop(t, d * 0.5) if t > d * 0.5 else 0
        if bang:
            text(ctx, "NO.", 1200, 330, CORAL, align="center", face="Bebas Neue", size=260 * bang, bold=False)
        for k in range(6):
            turn = 1 if t > d * 0.55 else -1
            mini(ctx, 760 + k * 170, 760, 1.0, [ROSE, MINT, SKYB, AMBER, GREY, PLUM][k], True, 0, t=t, seed=k)
        ctx.restore()


@shot("d6")
def d6(ctx, t, d):
    court(ctx, t)
    # the mugshot
    card(ctx, 960, 520, 560, 700, hexc("D8D3E8"), 10)
    for k in range(6):
        line(ctx, [(700, 250 + k * 90), (1220, 250 + k * 90)], 4, GREY, 0.7)
    DAN.draw(ctx, t, 960, 1000, 1, "hold", look=(0, 0), mouth="grit", fear=0.8, brow="sad")
    rrect(ctx, 800, 760, 320, 90, 8)
    fillstroke(ctx, INK, 7)
    label(ctx, "DAN  #0001", 960, 824, 60, WHITE, face="Bebas Neue", bold=False, shadow=False)
    stamp(ctx, t, "CREEP?", 1380, 360, d * 0.35, CORAL, 170, 0.18)


@shot("d6", 1)
def d6b(ctx, t, d):
    grad(ctx, hexc("14122A"), hexc("2E2A5C"))
    spotlight(ctx, 960, 940, 300, (960, -60), CREAM, 0.2)
    DAN_S.draw(ctx, t, 960, 940, 1, "cower", look=(0, 0), mouth="grit", fear=1.0)
    # a ring of phones, all recording
    for k in range(9):
        an = math.pi + k * math.pi / 8
        px, py = 960 + 760 * math.cos(an), 900 + 640 * math.sin(an)
        g = pop(t, 0.1 + k * 0.08) if t > 0.1 + k * 0.08 else 0
        if g:
            ctx.save()
            ctx.translate(px, py)
            ctx.rotate(an + math.pi / 2 + 0.1 * math.sin(t * 3 + k))
            ctx.scale(g, g)
            rrect(ctx, -60, -110, 120, 220, 18)
            fillstroke(ctx, INK, 7)
            rrect(ctx, -50, -96, 100, 192, 10)
            rgba(ctx, mix(SKYB, WHITE, 0.3))
            ctx.fill()
            circle(ctx, 0, 60, 16)
            rgba(ctx, CORAL, 0.5 + 0.5 * math.sin(t * 8 + k))
            ctx.fill()
            ctx.restore()
    if int(t * 2) % 2 == 0:
        circle(ctx, 150, 130, 26)
        rgba(ctx, CORAL)
        ctx.fill()
    label(ctx, "REC", 270, 158, 90, WHITE, face="Bebas Neue", bold=False)


@shot("d7")
def d7(ctx, t, d):
    court(ctx, t)
    p = ease_out(clamp((t - 0.6) / 0.4))
    jury_box(ctx, t, 700, 900, mood="flat", paddles=p, s=1.05)
    bang = clamp((t - d * 0.6) / 0.15)
    bench(ctx, t, 1520, 900)
    JUDGE.draw(ctx, t, 1520, 840, -1, "hold" if bang < 1 else "point", look=(1, 0), mouth="open" if bang > 0.5 else "flat", brow="down", prop="gavel")
    big(ctx, t, "GUILTY", 960, 250, 260, CORAL, d * 0.62)
    n = max(0, 4 - int(t / 0.25)) if t < 1.0 else 0
    if n:
        card(ctx, 1180, 330, 200, 120, INK, 20)
        label(ctx, f"0:0{n}", 1180, 375, 110, AMBER, face="Bebas Neue", bold=False, shadow=False)


@shot("d7", 1)
def d7b(ctx, t, d):
    with cam(ctx, t, d, 1.3, 1.2, (760, 560), (740, 570)):
        cafe_two(ctx, t, dan_kw=dict(action="type", look=(0, 1), mouth="sad", brow="sad"))
    # the heart that was over his head deflates
    heart(ctx, 640, 150 + 100 * ease_in_out(clamp(t / 1.2)), 0.5 * (1 - 0.6 * clamp(t / 1.2)), GREY, 1 - clamp(t / 1.5))


@shot("d8")
def d8(ctx, t, d):
    bokeh(ctx, t, hexc("1E2247"), hexc("3A2E5C"), 24)
    for k in range(4):
        on = k == 2
        step = 140 * ease_out(clamp((t - 1.0) / 0.6)) if on else 0
        mini(ctx, 520 + k * 300, 760 + step * 0.4, 2.7 + (0.3 if on else 0) * clamp(t - 1), MINT if on else GREY, on, 1 if on else -1, t=t, seed=k)
    big(ctx, t, "1 in 4", 960, 240, 220, WHITE, 0.3)
    label(ctx, "feels confident approaching someone they like", 960, 990, 50, AMBER, a=k_(t, 1.2))


@shot("d9")
def d9(ctx, t, d):
    bokeh(ctx, t, hexc("3A2450"), hexc("1E2247"), 25)
    g = ring(ctx, t, 1340, 500, 230, 0.56, CORAL, at=0.3)
    big(ctx, t, f"{56 * g:.0f}%", 1340, 570, 210, WHITE, 0.3)
    label(ctx, "fear of rejection", 1340, 840, 60, WHITE, a=k_(t, 1.0))
    label(ctx, "stopped them going after someone", 1340, 900, 44, AMBER, a=k_(t, 1.3))
    # a small figure and the huge shadow the fear throws
    sh = 1 + 0.06 * math.sin(t * 2)
    ctx.save()
    ctx.translate(560, 980)
    ctx.scale(sh, sh)
    ctx.new_path()
    ctx.move_to(-260, 0)
    ctx.curve_to(-300, -500, -120, -760, 0, -760)
    ctx.curve_to(120, -760, 300, -500, 260, 0)
    ctx.close_path()
    rgba(ctx, hexc("0F0D1F"), 0.75)
    ctx.fill()
    for ex in (-80, 80):
        ellipse(ctx, ex, -520, 44, 30)
        rgba(ctx, CORAL)
        ctx.fill()
    line(ctx, [(-90, -400), (-45, -370), (0, -400), (45, -370), (90, -400)], 10, CORAL)
    ctx.restore()
    DAN_S.draw(ctx, t, 560, 990, 1, "cower", look=(0, -1), mouth="grit", fear=1.0)


@shot("d10")
def d10(ctx, t, d):
    with cam(ctx, t, d, 1.9, 2.1, (1500, 470), (1480, 460)):
        cafe_two(ctx, t, maya_kw=dict(look=(1, -0.6) if (t % 2.2) > 0.8 else (1, 1), mouth="smile", blush=0.7))
    heart(ctx, 420, 300 + 8 * math.sin(t * 5), 0.7 * k_(t, 0.5), CORAL, k_(t, 0.5))


@shot("d11")
def d11(ctx, t, d):
    with cam(ctx, t, d, 2.4, 2.9, (860, 650), (850, 645)):
        cafe_two(ctx, t)
    # her view: the sticker glows
    glowc(ctx, 925, 440, 360, CORAL, 0.35 + 0.1 * math.sin(t * 4))
    for k in range(5):
        ph = ((t * 0.8 + k / 5) % 1)
        text(ctx, "♪" if False else "~", 1100 + k * 120, 300 - ph * 160, WHITE, a=1 - ph, face="Fredoka", size=90)
    if t > 0.6:
        card(ctx, 1440, 880, 640 * pop(t, 0.6), 110, INK, 26)
        label(ctx, "her favourite band", 1440, 900, 64, WHITE, shadow=False)


@shot("d12")
def d12(ctx, t, d):
    with cam(ctx, t, d, 1.7, 1.6, (1480, 500), (1460, 510)):
        cafe_two(ctx, t, maya_kw=dict(action="read", look=(1, 1), mouth="flat", blush=1.0, lean=0.06))
    big(ctx, t, "57%", 420, 420, 260, CORAL, d * 0.45)
    if t > d * 0.45 + 0.4:
        card(ctx, 420, 500, 560, 90, INK, 24)
        label(ctx, "hide how they feel", 420, 520, 56, WHITE, shadow=False)


@shot("d13")
def d13(ctx, t, d):
    with cam(ctx, t, d, 1.0, 1.05):
        cafe_two(ctx, t, dan_kw=dict(action="type", look=(1, 0), mouth="flat"), maya_kw=dict(look=(1, 0), mouth="flat"))
    # 3 metres, measured
    y = 330
    line(ctx, [(760, y), (1420, y)], 8, WHITE)
    for x in (760, 1420):
        line(ctx, [(x, y - 26), (x, y + 26)], 8, WHITE)
    card(ctx, 1090, y, 210, 90, INK, 20)
    label(ctx, "3 m", 1090, y + 30, 80, AMBER, face="Bebas Neue", bold=False, shadow=False)
    for x, tail in ((640, -1), (1560, 1)):
        g = k_(t, 0.8 + (0.4 if tail > 0 else 0))
        bubble(ctx, x, 170, 320 * g + 2, 100 * g + 2, WHITE, tail)
        if g > 0.9:
            label(ctx, "you first...", x, 186, 46, INK, shadow=False)


@shot("d14")
def d14(ctx, t, d):
    grad(ctx, hexc("2E2A5C"), hexc("1E2247"))
    # a tiny "no" enters the ear and lands in the brain as a boulder
    circle(ctx, 1200, 560, 360)
    fillstroke(ctx, SKINS[0], 12)
    ellipse(ctx, 840, 600, 50, 80)
    fillstroke(ctx, SKINS[0], 10)
    g = clamp(t / (d * 0.5))
    if g < 1:
        x = 200 + 620 * ease_in_out(g)
        bubble(ctx, x, 560, 110, 70, WHITE, -1)
        label(ctx, "no", x, 574, 40, INK, shadow=False)
    else:
        k = pop(t, d * 0.5, 0.5)
        sh = 8 * math.sin(t * 40) * max(0, 1 - (t - d * 0.5) * 2)
        rrect(ctx, 1200 - 250 * k + sh, 560 - 150 * k, 500 * k, 300 * k, 60)
        fillstroke(ctx, CORAL, 10)
        text(ctx, "NO", 1200 + sh, 560 + 80 * k, WHITE, align="center", face="Bebas Neue", size=260 * k, bold=False)
        for an in range(8):
            a2 = an * TAU / 8
            line(ctx, [(1200 + 300 * math.cos(a2), 560 + 200 * math.sin(a2)), (1200 + 350 * math.cos(a2), 560 + 240 * math.sin(a2))], 9, AMBER)
    # two drawers
    for k, (nm, c) in enumerate((("SMALL", MINT), ("DANGER", CORAL))):
        rrect(ctx, 120, 780 + k * 130, 420, 110, 14)
        fillstroke(ctx, mix(c, NIGHT, 0.3 if not (k == 1 and g >= 1) else 0), 8)
        label(ctx, nm, 330, 856 + k * 130, 70, WHITE, face="Bebas Neue", bold=False)


@shot("d15")
def d15(ctx, t, d):
    grad(ctx, hexc("DDEBF5"), hexc("B9CCE0"))
    ctx.rectangle(-10, 880, W + 20, 220)
    rgba(ctx, hexc("8FA3BD"))
    ctx.fill()
    line(ctx, [(-10, 880), (W + 10, 880)], 8, INK)
    # MRI scanner
    circle(ctx, 1200, 560, 330)
    fillstroke(ctx, WHITE, 12)
    circle(ctx, 1200, 560, 170)
    fillstroke(ctx, mix(SKYB, NIGHT, 0.5), 10)
    g = ease_in_out(clamp(t / (d * 0.6)))
    bx = 500 + 420 * g
    rrect(ctx, bx - 60, 600, 620, 40, 14)
    fillstroke(ctx, GREY, 8)
    # the patient lying down: head + body bar
    rrect(ctx, bx + 60, 540, 380, 64, 30)
    fillstroke(ctx, MINT, 8)
    circle(ctx, bx + 480, 560, 46)
    fillstroke(ctx, SKINS[3], 8)
    line(ctx, [(bx + 470, 578), (bx + 496, 574)], 5, INK)
    for k in range(4):
        ph = ((t * 1.2 + k / 4) % 1)
        circle(ctx, 1200, 560, 180 + ph * 150)
        ctx.set_line_width(5)
        rgba(ctx, SKYB, 0.6 * (1 - ph))
        ctx.stroke()
    SCI.draw(ctx, t, 300, 880, 1, "hold", look=(1, 0), mouth="flat", prop="book")


@shot("d15", 1)
def d15b(ctx, t, d):
    bokeh(ctx, t, hexc("2A2450"), hexc("1E1A3A"), 26)
    # the photo of the ex, held in shaking hands
    sh = 4 * math.sin(t * 17)
    ctx.save()
    ctx.translate(960 + sh, 520)
    ctx.rotate(-0.05 + 0.02 * math.sin(t * 5))
    card(ctx, 0, 0, 560, 660, WHITE, 12)
    rrect(ctx, -240, -290, 480, 460, 6)
    rgba(ctx, hexc("F3D9B1"))
    ctx.fill()
    face_icon(ctx, 0, -70, 150, SKINS[1], HAIRS[4], 1, long_hair=True)
    heart(ctx, 0, 250, 0.7, CORAL, broken=True)
    ctx.restore()
    for sx in (-1, 1):
        circle(ctx, 960 + sx * 300 + sh, 820, 60)
        fillstroke(ctx, SKINS[3], 9)
    for k in range(2):
        ph = ((t * 0.6 + k / 2) % 1)
        ellipse(ctx, 700 + k * 520, 120 + ph * 300, 16, 26)
        rgba(ctx, SKYB, 0.8 * (1 - ph))
        ctx.fill()


def brain(ctx, x, y, s=1.0, hot=0.0, t=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for dx, dy, r in ((-120, -40, 130), (0, -90, 150), (130, -40, 130), (-70, 60, 120), (80, 70, 125)):
        circle(ctx, dx, dy, r)
        fillstroke(ctx, ROSE, 9)
    for dx, dy, r in ((-120, -40, 122), (0, -90, 142), (130, -40, 122), (-70, 60, 112), (80, 70, 117)):
        circle(ctx, dx, dy, r)
        rgba(ctx, ROSE)
        ctx.fill()
    for k in range(5):
        ctx.new_path()
        ctx.arc(-150 + k * 75, -20 + 30 * math.sin(k * 2), 50, 0.3, 2.6)
        outline(ctx, 6, 0.5)
        ctx.stroke()
    if hot > 0:
        for (hx, hy) in ((-60, -70), (70, 30)):
            pul = 1 + 0.15 * math.sin(t * 8)
            glowc(ctx, hx, hy, 150 * pul, AMBER, 0.9 * hot)
            circle(ctx, hx, hy, 40 * pul)
            rgba(ctx, CORAL, hot)
            ctx.fill()
    ctx.restore()


@shot("d16")
def d16(ctx, t, d):
    bokeh(ctx, t, hexc("1E1A3A"), hexc("3A2450"), 27)
    hot = k_(t, 0.5, 0.6)
    brain(ctx, 520, 480, 1.0, hot, t)
    label(ctx, "REJECTION", 520, 860, 90, WHITE, face="Bebas Neue", bold=False)
    heart(ctx, 520, 960, 0.5, CORAL, broken=True)
    line(ctx, [(960, 120), (960, 980)], 8, WHITE, 0.4)
    hot2 = k_(t, d * 0.55, 0.6)
    brain(ctx, 1400, 480, 1.0, hot2, t)
    label(ctx, "A BURN", 1400, 860, 90, WHITE, face="Bebas Neue", bold=False)
    ellipse(ctx, 1400, 960, 20, 34 + 6 * math.sin(t * 12))
    fillstroke(ctx, AMBER, 6)
    if hot2 > 0.9:
        stamp(ctx, t, "SAME REGIONS", 960, 220, d * 0.55 + 0.5, AMBER, 100, -0.04)


@shot("d17")
def d17(ctx, t, d):
    grad(ctx, hexc("DDEBF5"), hexc("B9CCE0"))
    ctx.rectangle(-10, 900, W + 20, 200)
    rgba(ctx, hexc("8FA3BD"))
    ctx.fill()
    line(ctx, [(-10, 900), (W + 10, 900)], 8, INK)
    card(ctx, 960, 400, 520, 420, WHITE, 16)
    brain(ctx, 960, 420, 0.6, 1.0, t)
    SCI.draw(ctx, t, 420, 900, 1, "talk", look=(1, 0), mouth="talk", brow="down")
    SCI2.draw(ctx, t + 1, 1500, 900, -1, "shrug", look=(1, 0), mouth="talk", brow="up")
    for x, s_, tail in ((420, "literally!", -1), (1500, "well...", 1)):
        if (t * 1.2 + (0 if tail < 0 else 0.5)) % 1 < 0.6:
            bubble(ctx, x, 200, 300, 100, WHITE, tail)
            label(ctx, s_, x, 216, 46, INK, shadow=False)


@shot("d17", 1)
def d17b(ctx, t, d):
    bokeh(ctx, t, hexc("3A2450"), hexc("5A2E4A"), 28)
    pul = 1 + 0.06 * math.sin(t * 6)
    heart(ctx, 960, 520, 4.2 * pul, CORAL, lw=10)
    # a plaster across it
    ctx.save()
    ctx.translate(960, 500)
    ctx.rotate(-0.5)
    g = k_(t, 0.5, 0.4)
    rrect(ctx, -230 * g, -50, 460 * g, 100, 46)
    fillstroke(ctx, hexc("F1C9A5"), 8)
    if g > 0.8:
        rrect(ctx, -70, -40, 140, 80, 10)
        rgba(ctx, CREAM)
        ctx.fill()
    ctx.restore()
    label(ctx, "you already know", 960, 960, 70, WHITE, a=k_(t, 0.8))


@shot("d18")
def d18(ctx, t, d):
    grad(ctx, hexc("14122A"), hexc("2E2A5C"))
    # curtains open on a wall of eyes
    op = ease_in_out(clamp(t / (d * 0.5)))
    rnd = random.Random(7)
    for k in range(48):
        x, y = 160 + (k % 12) * 150, 250 + (k // 12) * 170 + 30 * ((k % 12) % 2)
        b = 1 if (t * 1.3 + rnd.random() * 5) % 4 > 0.15 else 0.1
        ellipse(ctx, x, y, 52, 34 * b)
        fillstroke(ctx, WHITE, 6)
        if b > 0.5:
            circle(ctx, x + 14 * math.sin(t * 0.8 + k * 0.1), y, 17)
            rgba(ctx, INK)
            ctx.fill()
    for sx in (-1, 1):
        w = 960 * (1 - 0.82 * op)
        x0 = 0 if sx < 0 else W - w
        ctx.rectangle(x0, 0, w, H)
        rgba(ctx, hexc("8E2B43"))
        ctx.fill()
        for j in range(int(w // 90) + 1):
            line(ctx, [(x0 + j * 90, 0), (x0 + j * 90, H)], 6, hexc("6B1F33"))
        line(ctx, [(x0 + (w if sx < 0 else 0), 0), (x0 + (w if sx < 0 else 0), H)], 10, INK)
    big(ctx, t, "AN AUDIENCE", 960, 1000, 150, AMBER, d * 0.5)


@shot("d19")
def d19(ctx, t, d):
    # then: a clumsy hello pops like a soap bubble and is gone
    grad(ctx, hexc("FFD9A0"), hexc("F2B8A0"))
    ctx.rectangle(-10, 900, W + 20, 200)
    rgba(ctx, hexc("C98F5E"))
    ctx.fill()
    line(ctx, [(-10, 900), (W + 10, 900)], 8, INK)
    a = Char("eighties_m", seed=61, skin=SKINS[0], scale=0.85)
    b = Char("eighties", seed=62, skin=SKINS[2], scale=0.85)
    a.draw(ctx, t, 620, 900, 1, "wave", look=(1, 0), mouth="talk" if t < 1.4 else "smile", blush=0.8)
    b.draw(ctx, t, 1300, 900, -1, "idle", look=(1, 0), mouth="smile")
    g = clamp(t / 1.6)
    if g < 1:
        r = 90 + 30 * g
        circle(ctx, 780 + 300 * g, 380 - 60 * g, r)
        rgba(ctx, WHITE, 0.5)
        ctx.fill_preserve()
        outline(ctx, 6)
        ctx.stroke()
        label(ctx, "h-hi!", 780 + 300 * g, 396 - 60 * g, 50, INK, shadow=False)
    else:
        for k in range(10):
            an = k * TAU / 10
            rr = 60 + (t - 1.6) * 300
            line(ctx, [(1080 + rr * math.cos(an), 320 + rr * math.sin(an)), (1080 + (rr + 30) * math.cos(an), 320 + (rr + 30) * math.sin(an))], 6, WHITE, max(0, 1 - (t - 1.6) * 2))
    label(ctx, "1985", 220, 200, 130, INK, face="Bebas Neue", bold=False, shadow=False)


@shot("d19", 1)
def d19b(ctx, t, d):
    bokeh(ctx, t, hexc("1E2247"), hexc("2E2A5C"), 29)
    fl = max(0, 1 - t * 3)
    x, y, s = 960, 560, 1.3
    phone(ctx, x, y, s, 0.03 * math.sin(t * 2), INK, hexc("F6EFE3"))
    with screen_clip(ctx, x, y, s):
        rrect(ctx, -130, -290, 260, 170, 14)
        rgba(ctx, hexc("F3D9B1"))
        ctx.fill()
        face_icon(ctx, -50, -210, 44, hexc("F1C9A5"), hexc("4A2E1F"), -1)
        bubble(ctx, 50, -240, 110, 50, WHITE, -1, 1, 4)
        text(ctx, "h-hi!", 50, -230, INK, align="center", face="Fredoka", size=26)
        for k, (s_, at) in enumerate((("LOL", 0.6), ("who is this guy", 1.0), ("CRINGE", 1.5), ("screenshot'd", 2.0))):
            if t > at:
                g = pop(t, at, 0.25)
                wdt = text_width(ctx, s_, face="Fredoka", size=28) + 36
                rrect(ctx, -130, -90 + k * 66, wdt * g, 52, 22)
                rgba(ctx, hexc("E3DCEE"))
                ctx.fill()
                text(ctx, s_, -112, -54 + k * 66, INK, face="Fredoka", size=28)
        text(ctx, "group chat (14)", 0, 280, GREY, align="center", face="Fredoka", size=26)
    ctx.rectangle(0, 0, W, H)
    rgba(ctx, WHITE, fl)
    ctx.fill()
    label(ctx, "2026", 220, 200, 130, WHITE, face="Bebas Neue", bold=False)


@shot("d20")
def d20(ctx, t, d):
    bokeh(ctx, t, hexc("3A2450"), hexc("1E1A3A"), 30)
    words = [("CRINGE", 520, 330, -0.12, CORAL), ("SIMP", 1380, 420, 0.1, AMBER), ("THE ICK", 960, 760, -0.04, MINT)]
    for k, (s_, x, y, r, c) in enumerate(words):
        at = 0.25 + k * d * 0.27
        if t > at:
            sh = 10 * math.sin(t * 50) * max(0, 1 - (t - at) * 4)
            stamp(ctx, t, s_, x + sh, y, at, c, 230, r)


@shot("d21")
def d21(ctx, t, d):
    grad(ctx, hexc("2E2A5C"), hexc("1E2247"))
    spotlight(ctx, 960, 940, 340, (960, -60), CREAM, 0.16)
    g = Char("man", seed=71, skin=SKINS[2], body=MINT, scale=0.9)
    g.draw(ctx, t, 960, 940, 1, "hold", look=(0, -1), mouth="sad", brow="sad", fear=0.5)
    # flowers in his hand
    for k in range(3):
        fx, fy = 1040 + k * 26, 560 - k * 14
        line(ctx, [(1040, 700), (fx, fy)], 7, hexc("5FA777"))
        circle(ctx, fx, fy, 22)
        fillstroke(ctx, [CORAL, GOLD, ROSE][k], 5)
    # the three words rain down on him
    for k in range(9):
        ph = ((t * 0.7 + k / 9) % 1)
        x = 400 + (k * 197) % 1150
        if abs(x - 960) < 220:
            x = 960 + (260 if x >= 960 else -260)
        s_ = ["CRINGE", "SIMP", "ICK"][k % 3]
        ctx.save()
        ctx.translate(x, -80 + ph * 900)
        ctx.rotate(0.3 * math.sin(k))
        text(ctx, s_, 0, 0, [CORAL, AMBER, MINT][k % 3], a=1 - ph * 0.6, align="center", face="Bebas Neue", size=90, bold=False)
        ctx.restore()
    label(ctx, "the crime: trying", 960, 1030, 60, WHITE, a=k_(t, d * 0.5))


@shot("d22")
def d22(ctx, t, d):
    # a chessboard where nobody moves; the clock runs
    grad(ctx, hexc("2E2A5C"), hexc("1E2247"))
    with cam(ctx, t, d, 1.0, 1.15, (960, 540), (960, 600)):
        for r in range(6):
            for c in range(10):
                x, y = 210 + c * 150, 300 + r * 120
                rrect(ctx, x, y, 150, 120, 0)
                rgba(ctx, mix(DUSK, WHITE, 0.25) if (r + c) % 2 else mix(DUSK, NIGHT, 0.4))
                ctx.fill()
        for k in range(10):
            mini(ctx, 285 + k * 150, 410, 0.95, SKYB, True, 0, t=0, seed=k)
            mini(ctx, 285 + k * 150, 1010, 0.95, ROSE, True, 0, t=0, seed=k)
    an = t * 2.2
    circle(ctx, 1700, 190, 110)
    fillstroke(ctx, WHITE, 9)
    line(ctx, [(1700, 190), (1700 + 80 * math.sin(an), 190 - 80 * math.cos(an))], 9, INK)
    line(ctx, [(1700, 190), (1700 + 50 * math.sin(an / 12), 190 - 50 * math.cos(an / 12))], 11, CORAL)
    label(ctx, "NO MOVE", 330, 210, 130, AMBER, face="Bebas Neue", bold=False, a=k_(t, 0.6))


@shot("d23")
def d23(ctx, t, d):
    with cam(ctx, t, d, 1.0, 1.2, (960, 540), (960, 500)):
        court(ctx, t)
        jury_box(ctx, t, 960, 900, mood="smirk", s=1.5)
    label(ctx, "see you later", 960, 150, 80, AMBER, a=k_(t, d * 0.5))


# ======================================================================== E  no practice
def dumbbell(ctx, x, y, s=1.0, col=GREY, word=None):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -110, -12, 220, 24, 8)
    fillstroke(ctx, mix(GREY, WHITE, 0.3), 6)
    for sx in (-1, 1):
        rrect(ctx, sx * 110 - 26, -60, 52, 120, 12)
        fillstroke(ctx, col, 7)
    if word:
        text(ctx, word, 0, -30, WHITE, align="center", face="Bebas Neue", size=50, bold=False)
    ctx.restore()


@shot("e1")
def e1(ctx, t, d):
    with cam(ctx, t, d, 1.0, 1.08):
        grad(ctx, hexc("3B4A7A"), hexc("2E2A5C"))
        ctx.rectangle(-10, 900, W + 20, 200)
        rgba(ctx, hexc("3A3560"))
        ctx.fill()
        line(ctx, [(-10, 900), (W + 10, 900)], 8, INK)
        # an empty gym with the lights off and a "LOVE GYM" sign
        rrect(ctx, 560, 150, 800, 150, 20)
        fillstroke(ctx, INK, 8)
        fl = 0.6 + 0.4 * math.sin(t * 13) * math.sin(t * 3.1)
        label(ctx, "LOVE GYM", 960, 268, 130, mix(CORAL, WHITE, 0.2 * fl), face="Bebas Neue", bold=False, shadow=False)
        for k in range(4):
            dumbbell(ctx, 460 + k * 330, 860, 1.0, [CORAL, MINT, SKYB, AMBER][k])
            for j in range(3):
                line(ctx, [(430 + k * 330 + j * 20, 780), (450 + k * 330 + j * 20, 740)], 3, WHITE, 0.25)
        DAN_S.draw(ctx, t, 220, 900, 1, "think", look=(1, 0), mouth="flat")
        MAYA_S.draw(ctx, t, 1720, 900, -1, "shrug", look=(1, 0), mouth="flat")
    chapter(ctx, t, d, 4, "NO PRACTICE", SKYB)


@shot("e2")
def e2(ctx, t, d):
    grad(ctx, hexc("FFD9A0"), hexc("F2A07A"))
    ctx.rectangle(-10, 900, W + 20, 200)
    rgba(ctx, hexc("C98F5E"))
    ctx.fill()
    line(ctx, [(-10, 900), (W + 10, 900)], 8, INK)
    a = Char("eighties_m", seed=61, skin=SKINS[0], scale=0.9)
    b = Char("eighties", seed=62, skin=SKINS[2], scale=0.9)
    xa = walk(a, ctx, t, d, 260, 660, 900, mouth="grin", talk=0.4)
    walk(b, ctx, t, d, 440, 840, 900, mouth="smile", phase=1.2)
    heart(ctx, xa + 80, 330 + 10 * math.sin(t * 5), 0.5, CORAL)
    # tally marks: years of reps on the wall
    n = int(count(t, 0.2, d - 0.6, 0, 60))
    for k in range(n):
        gx, gy = 1040 + (k % 20) * 40 + (k % 20 // 5) * 16, 260 + (k // 20) * 130
        if k % 5 == 4:
            line(ctx, [(gx - 170, gy + 80), (gx + 6, gy)], 7, INK)
        else:
            line(ctx, [(gx, gy), (gx, gy + 86)], 7, INK)
    label(ctx, "YEARS OF PRACTICE", 1440, 720, 70, INK, face="Bebas Neue", bold=False, shadow=False, a=k_(t, 1.0))


def lockers(ctx, t, col):
    ctx.rectangle(-10, -10, W + 20, 910)
    rgba(ctx, hexc("F3E3C3"))
    ctx.fill()
    for k in range(13):
        rrect(ctx, -30 + k * 160, 220, 150, 680, 8)
        fillstroke(ctx, mix(col, WHITE, 0.15 * (k % 2)), 7)
        for j in range(3):
            line(ctx, [(10 + k * 160, 270 + j * 16), (80 + k * 160, 270 + j * 16)], 4, INK, 0.6)
        circle(ctx, 95 + k * 160, 560, 9)
        fillstroke(ctx, GOLD, 3)
    ctx.rectangle(-10, 900, W + 20, 200)
    rgba(ctx, hexc("B89A6A"))
    ctx.fill()
    line(ctx, [(-10, 900), (W + 10, 900)], 8, INK)


@shot("e3")
def e3(ctx, t, d):
    lockers(ctx, t, hexc("4D7CFE"))
    for k in range(3):
        a = Char("eighties_m", seed=80 + k, skin=SKINS[(k + 1) % 5], scale=0.72, body=[hexc("F2C037"), hexc("E76F51"), MINT][k])
        b = Char("eighties", seed=90 + k, skin=SKINS[(k + 3) % 5], scale=0.7, body=[hexc("E94F8A"), SKYB, hexc("C9B6FF")][k])
        x = walk(a, ctx, t, d, 60 + k * 560, 330 + k * 560, 900 + 30 * (k % 2), mouth="grin", phase=k * 2.1)
        walk(b, ctx, t, d, 200 + k * 560, 470 + k * 560, 900 + 30 * (k % 2), mouth="smile", phase=k * 2.1 + 2.6)
        heart(ctx, x + 50, 430 + 30 * (k % 2) + 8 * math.sin(t * 5 + k), 0.32, CORAL)
    card(ctx, 330, 120, 420, 130, INK, 26)
    label(ctx, "THE 1980s", 330, 152, 100, AMBER, face="Bebas Neue", bold=False, shadow=False)
    big(ctx, t, "85%", 1560, 300, 240, WHITE, 0.8)


@shot("e4")
def e4(ctx, t, d):
    bokeh(ctx, t, hexc("1E2247"), hexc("3A2E5C"), 31)
    label(ctx, "HIGH-SCHOOL SENIORS WHO DATE", 960, 140, 76, WHITE, face="Bebas Neue", bold=False)
    bars(ctx, t, [85, 46], 560, 880, 800, 640, [AMBER, SKYB], ["1980s", "2024"], at=0.3, gap=160, size=110)
    if t > d * 0.6:
        g = k_(t, d * 0.6, 0.4)
        line(ctx, [(600, 336), (1320, 336 + 294 * g)], 10, CORAL)
        stamp(ctx, t, "NEARLY HALVED", 1560, 420, d * 0.6 + 0.3, CORAL, 90, 0.08)


@shot("e5")
def e5(ctx, t, d):
    grad(ctx, hexc("F6EFE3"), hexc("E8D8C0"))
    # a yearbook page: 9 portraits, 5 of them with a little heart
    card(ctx, 620, 560, 900, 860, WHITE, 14)
    label(ctx, "CLASS OF GEN Z", 620, 210, 70, INK, face="Bebas Neue", bold=False, shadow=False)
    for k in range(9):
        x, y = 360 + (k % 3) * 260, 380 + (k // 3) * 230
        g = k_(t, 0.2 + k * 0.07)
        rrect(ctx, x - 90, y - 100, 180, 200, 8)
        fillstroke(ctx, [mix(SKYB, WHITE, 0.5), mix(ROSE, WHITE, 0.5), mix(MINT, WHITE, 0.5)][k % 3], 6, g)
        on = k in (0, 2, 4, 5, 7)
        face_icon(ctx, x, y - 6, 62, SKINS[k % 5], HAIRS[k % 6], 1 if on else 0, a=g, long_hair=k % 2 == 0)
        if on and t > 1.2:
            heart(ctx, x + 66, y - 80, 0.3 * pop(t, 1.2 + k * 0.05) if t > 1.2 + k * 0.05 else 0.01, CORAL)
    big(ctx, t, "56%", 1480, 520, 300, CORAL, 1.0)
    label(ctx, "had a boyfriend or girlfriend", 1480, 640, 46, INK, shadow=False, a=k_(t, 1.3))
    label(ctx, "as teenagers", 1480, 700, 46, INK, shadow=False, a=k_(t, 1.5))


@shot("e6")
def e6(ctx, t, d):
    grad(ctx, hexc("E8CFA0"), hexc("C9A46A"))
    # an old photo, sepia, wobbling on the wall
    ctx.save()
    ctx.translate(620, 540)
    ctx.rotate(-0.04 + 0.01 * math.sin(t * 2))
    card(ctx, 0, 0, 760, 820, hexc("FBF3E0"), 8)
    rrect(ctx, -330, -360, 660, 600, 4)
    rgba(ctx, hexc("D9BE8E"))
    ctx.fill()
    a = Char("eighties_m", seed=63, skin=hexc("E8C9A0"), body=hexc("B08A5A"), hair=hexc("6B4A2A"), pants=hexc("8A6A42"), scale=0.72)
    b = Char("eighties", seed=64, skin=hexc("E0BE94"), body=hexc("C9A46A"), hair=hexc("7A5A32"), pants=hexc("8A6A42"), scale=0.7)
    a.draw(ctx, t, -90, 240, 1, "hold", look=(1, 0), mouth="grin")
    b.draw(ctx, t, 90, 240, -1, "hold", look=(1, 0), mouth="grin")
    text(ctx, "Prom, 1974", 0, 340, hexc("6B4A2A"), align="center", face="Fredoka", size=54, bold=False)
    ctx.restore()
    label(ctx, "BABY BOOMERS", 1440, 300, 90, INK, face="Bebas Neue", bold=False, shadow=False)
    big(ctx, t, "78%", 1440, 600, 320, WHITE, 0.6)


@shot("e7")
def e7(ctx, t, d):
    night_sky(ctx, t, hexc("2E2A5C"), hexc("7A4E8C"))
    ctx.rectangle(-10, 880, W + 20, 220)
    rgba(ctx, hexc("3A3560"))
    ctx.fill()
    line(ctx, [(-10, 880), (W + 10, 880)], 8, INK)
    # friends on a wall under a streetlight
    line(ctx, [(1500, 880), (1500, 260), (1380, 260)], 14, INK)
    glowc(ctx, 1380, 290, 520, AMBER, 0.5)
    rrect(ctx, 520, 720, 900, 160, 10)
    fillstroke(ctx, BRICK, 8)
    for k in range(5):
        c = Char(["man", "woman"][k % 2], seed=100 + k, skin=SKINS[k % 5], scale=0.7,
                 body=[MINT, ROSE, SKYB, AMBER, hexc("C9B6FF")][k], hair_style=["short", "long", "side", "bob", "short"][k])
        c.draw(ctx, t + k, 620 + k * 180, 790, 1 if k < 2 else -1, "talk" if int(t * 0.8 + k) % 3 == 0 else "sit", look=(1, 0),
               mouth="grin", talk=1.0 if int(t * 0.8 + k) % 3 == 0 else 0, seat=True)
    card(ctx, 380, 190, 560, 180, INK, 30)
    label(ctx, "1 HOUR A DAY", 380, 236, 110, AMBER, face="Bebas Neue", bold=False, shadow=False)


@shot("e7", 1)
def e7b(ctx, t, d):
    night_sky(ctx, t, hexc("1E2247"), hexc("5B4B8A"))
    with cam(ctx, t, d, 1.3, 1.1, (960, 640), (960, 560)):
        ctx.rectangle(-10, 880, W + 20, 220)
        rgba(ctx, hexc("3A3560"))
        ctx.fill()
        rrect(ctx, 300, 520, 1320, 360, 12)
        fillstroke(ctx, hexc("C9A46A"), 9)
        rrect(ctx, 360, 580, 1200, 240, 6)
        fillstroke(ctx, hexc("4A3560"), 7)
        for k in range(6):
            c = Char(["woman", "man"][k % 2], seed=110 + k, skin=SKINS[k % 5], scale=0.6,
                     body=[CORAL, TEAL, GOLD, PLUM, SKYB, ROSE][k], hair_style=["bob", "side", "long", "short", "pony", "side"][k])
            c.draw(ctx, t + k, 460 + k * 200, 880, 1 if k % 2 else -1, "cheer" if k % 3 == 0 else "talk", look=(0, 0), mouth="grin", talk=0.8)
    label(ctx, "the mall, the car park, the corner", 960, 1010, 54, WHITE, a=k_(t, 0.5))


@shot("e8")
def e8(ctx, t, d):
    # the same wall, empty; phones glowing in separate windows behind
    night_sky(ctx, t, hexc("14122A"), hexc("2E2A5C"))
    skyline(ctx, t, 720, 9, lit=0.55)
    ctx.rectangle(-10, 880, W + 20, 220)
    rgba(ctx, hexc("2A2648"))
    ctx.fill()
    line(ctx, [(-10, 880), (W + 10, 880)], 8, INK)
    line(ctx, [(1500, 880), (1500, 260), (1380, 260)], 14, INK)
    glowc(ctx, 1380, 290, 420, AMBER, 0.3 + 0.1 * math.sin(t * 9))
    rrect(ctx, 520, 720, 900, 160, 10)
    fillstroke(ctx, mix(BRICK, NIGHT, 0.4), 8)
    tx = 1700 - t * 260
    ctx.save()
    ctx.translate(tx, 850 - 20 * abs(math.sin(t * 5)))
    ctx.rotate(-t * 4)
    for k in range(7):
        ctx.new_path()
        ctx.arc(0, 0, 44 - k * 3, k, k + 4.2)
        ctx.set_line_width(5)
        rgba(ctx, SAND2)
        ctx.stroke()
    ctx.restore()
    v = count(t, 0.2, 1.4, 60, 35)
    big(ctx, t, f"{v:.0f} MIN", 480, 300, 240, CORAL, 0.1)


@shot("e9")
def e9(ctx, t, d):
    bokeh(ctx, t, hexc("2E2A5C"), hexc("1E2247"), 32)
    x, y, s = 1180, 560, 1.3
    phone(ctx, x, y, s, 0.0, INK, hexc("F6EFE3"))
    seq = ["h", "he", "hey", "hey ", "hey y", "hey", "he", "", "h", "hi", "hi :", "hi :)", "hi :)", ""]
    idx = min(len(seq) - 1, int(t / max(d, 0.1) * len(seq)))
    with screen_clip(ctx, x, y, s):
        face_icon(ctx, 0, -190, 70, SKINS[4], HAIRS[3], 1, long_hair=True)
        text(ctx, "Sophie", 0, -80, INK, align="center", face="Fredoka", size=40)
        rrect(ctx, -130, 170, 260, 66, 30)
        fillstroke(ctx, WHITE, 5)
        text(ctx, seq[idx] + ("|" if int(t * 3) % 2 else ""), -108, 214, INK, face="Fredoka", size=34, bold=False)
        if idx >= len(seq) - 2:
            rrect(ctx, 0, 40, 130 * pop(t, d * 12 / 14, 0.2), 56, 26)
            rgba(ctx, BLUE)
            ctx.fill()
            text(ctx, "hi :)", 26, 78, WHITE, face="Fredoka", size=32)
    teen = Char("dan", seed=1, skin=hexc("F1C9A5"), scale=0.7, body=hexc("E76F51"))
    teen.draw(ctx, t, 520, 1040, 1, "phone", look=(1, 0), mouth="grit" if idx < len(seq) - 2 else "grin", fear=0.5, prop="phone", blush=0.8)
    label(ctx, "age 14", 520, 300, 70, WHITE, face="Bebas Neue", bold=False)


@shot("e10")
def e10(ctx, t, d):
    with cam(ctx, t, d, 1.2, 1.1, (800, 540), (860, 540)):
        cafe_two(ctx, t, dan_kw=dict(action="think", look=(1, -0.6), mouth="grit", fear=0.6))
    # a giant backspace key, crossed out
    g = pop(t, 0.5) if t > 0.5 else 0
    if g:
        ctx.save()
        ctx.translate(1180, 150 + 10 * math.sin(t * 3))
        ctx.scale(g, g)
        rrect(ctx, -230, -80, 460, 160, 26)
        fillstroke(ctx, WHITE, 10)
        text(ctx, "BACKSPACE", 0, 30, INK, align="center", face="Bebas Neue", size=84, bold=False)
        if t > d * 0.55:
            line(ctx, [(-260, -110), (260, 110)], 22, CORAL)
            line(ctx, [(260, -110), (-260, 110)], 22, CORAL)
        ctx.restore()


@shot("e11")
def e11(ctx, t, d):
    restaurant(ctx, t)
    chair(ctx, 560, 900, 1)
    chair(ctx, 1360, 900, -1)
    dinner_table(ctx, t, 960, 720)
    a = Char("man", seed=120, skin=SKINS[1], body=SKYB)
    b = Char("woman", seed=121, skin=SKINS[4], body=ROSE, hair_style="long")
    a.draw(ctx, t, 600, 900, 1, "sit", look=(1, 0), mouth="oh", fear=0.6, seat=True)
    b.draw(ctx, t, 1330, 900, -1, "sit", look=(1, 0), mouth=["smile", "flat", "smirk"][int(t * 1.5) % 3], seat=True)
    # the signals he cannot read: a traffic light going haywire over her head
    rrect(ctx, 1170, 150, 330, 120, 30)
    fillstroke(ctx, INK, 8)
    line(ctx, [(1335, -10), (1335, 150)], 8, INK)
    on = int(t * 4) % 3
    for k, c in enumerate((CORAL, AMBER, MINT)):
        circle(ctx, 1235 + k * 100, 210, 38)
        fillstroke(ctx, c if k == on else mix(c, INK, 0.75), 5)
    for k in range(3):
        text(ctx, "?", 520 + k * 70, 250 - 30 * math.sin(t * 3 + k), WHITE, align="center", face="Bebas Neue", size=110, bold=False)


@shot("e11", 1)
def e11b(ctx, t, d):
    bokeh(ctx, t, hexc("3A2450"), hexc("1E2247"), 33)
    g = ring(ctx, t, 960, 480, 250, 0.36, AMBER, at=0.2)
    big(ctx, t, f"{36 * g:.0f}%", 960, 555, 230, WHITE, 0.2)
    label(ctx, "trust themselves to read the signals", 960, 880, 56, WHITE, a=k_(t, 0.8))


@shot("e12")
def e12(ctx, t, d):
    grad(ctx, hexc("F6EFE3"), hexc("E8D8C0"))
    # a report card: the examiner's red F gets crossed out
    ctx.save()
    ctx.translate(760, 560)
    ctx.rotate(-0.03)
    card(ctx, 0, 0, 760, 880, WHITE, 12)
    text(ctx, "REPORT CARD", 0, -330, INK, align="center", face="Bebas Neue", size=90, bold=False)
    for k, nm in enumerate(("Flirting", "Asking out", "First dates")):
        text(ctx, nm, -320, -180 + k * 150, INK, face="Fredoka", size=58, bold=False)
        line(ctx, [(-320, -150 + k * 150), (320, -150 + k * 150)], 4, GREY)
        if t > 0.4 + k * 0.3:
            text(ctx, "F", 270, -176 + k * 150, CORAL, align="center", face="Bebas Neue", size=110 * pop(t, 0.4 + k * 0.3), bold=False)
        if t > d * 0.6 + k * 0.15:
            line(ctx, [(220, -240 + k * 150), (320, -160 + k * 150)], 12, INK)
    if t > d * 0.6 + 0.5:
        text(ctx, "beginner. still learning.", 0, 330, TEAL, align="center", face="Fredoka", size=56)
    ctx.restore()
    DAN_S.draw(ctx, t, 1380, 1000, -1, "idle", look=(1, 0), mouth="smile" if t > d * 0.6 else "sad")
    MAYA_S.draw(ctx, t, 1620, 1000, -1, "idle", look=(1, 0), mouth="smile" if t > d * 0.6 else "sad")


@shot("e13")
def e13(ctx, t, d):
    bokeh(ctx, t, hexc("3A2E5C"), hexc("1E2247"), 34)
    for k in range(6):
        x = 360 + k * 240
        done = k < 4
        pul = 1 + (0.12 * math.sin(t * 7) if k == 4 else 0)
        circle(ctx, x, 260, 90 * pul)
        fillstroke(ctx, [CORAL, AMBER, MINT, SKYB, ROSE, GOLD][k] if k <= 4 else mix(GOLD, NIGHT, 0.7), 8)
        text(ctx, str(k + 1), x, 304, INK, align="center", face="Bebas Neue", size=130 * pul, bold=False)
        if done and t > 0.2 + k * 0.15:
            line(ctx, [(x - 40, 250), (x - 10, 290), (50, 0) if False else (x + 50, 210)], 16, WHITE)
    DAN.draw(ctx, t, 820, 1060, -1, "hold", look=(1, 0), mouth="flat", brow="down")
    MAYA.draw(ctx, t, 1100, 1060, 1, "hold", look=(1, 0), mouth="flat", brow="down")


# ======================================================================== F  two planets
@shot("f1")
def f1(ctx, t, d):
    grad(ctx, hexc("3F6B4F"), hexc("27473A"))
    ctx.rectangle(-10, 900, W + 20, 200)
    rgba(ctx, WOOD2)
    ctx.fill()
    line(ctx, [(-10, 900), (W + 10, 900)], 8, INK)
    # the phone is the teacher at the blackboard
    rrect(ctx, 700, 150, 1050, 520, 14)
    fillstroke(ctx, hexc("2F4F3F"), 12)
    label(ctx, "LESSON 1: BE AFRAID", 1225, 420, 90, CREAM, face="Bebas Neue", bold=False, shadow=False, a=k_(t, 0.8))
    px, py = 480, 620 + 10 * math.sin(t * 3)
    phone(ctx, px, py, 0.62, 0.05 * math.sin(t * 2), INK, SKYB)
    for ex in (-40, 40):
        circle(ctx, px + ex, py - 60, 20)
        fillstroke(ctx, WHITE, 5)
        circle(ctx, px + ex + 6, py - 58, 8)
        rgba(ctx, INK)
        ctx.fill()
    ellipse(ctx, px, py + 10, 30, 8 + 14 * abs(math.sin(t * 9)))
    fillstroke(ctx, hexc("5A1F2B"), 5)
    line(ctx, [(px + 110, py - 10), (720, 380)], 9, WOOD)
    for k, ch in enumerate((DAN_S, MAYA_S)):
        rrect(ctx, 880 + k * 420, 800, 300, 30, 8)
        fillstroke(ctx, WOOD, 7)
        ch.draw(ctx, t + k, 1030 + k * 420, 1010, -1, "type", look=(1, -0.5), mouth="oh", seat=True)
    chapter(ctx, t, d, 5, "TWO PLANETS", ROSE)


def feed_phone(ctx, t, x, y, s, cards, tint):
    phone(ctx, x, y, s, 0.0, INK, hexc("14122A"))
    with screen_clip(ctx, x, y, s):
        sc = (t * 150) % 320
        for k in range(4):
            yy = -330 + k * 320 - sc + 20
            rrect(ctx, -138, yy, 276, 300, 18)
            rgba(ctx, mix(tint, NIGHT, 0.35 + 0.15 * (k % 2)))
            ctx.fill()
            face_icon(ctx, -90, yy + 60, 34, SKINS[(k * 2) % 5], HAIRS[(k * 3) % 6], -1)
            s_ = cards[(k + int(t * 150 // 320)) % len(cards)]
            for j, part in enumerate(s_.split("|")):
                text(ctx, part, 0, yy + 160 + j * 50, WHITE, align="center", face="Bebas Neue", size=46, bold=False)
            heart(ctx, 104, yy + 262, 0.2, CORAL)


@shot("f2")
def f2(ctx, t, d):
    bokeh(ctx, t, hexc("1E2A50"), hexc("14183A"), 35)
    feed_phone(ctx, t, 520, 560, 1.25, ["WOMEN ONLY|WANT THE|TOP 10%", "AVERAGE GUY|= INVISIBLE", "IT'S OVER|FOR YOU"], BLUE)
    # the pyramid from the video
    ctx.new_path()
    ctx.move_to(1340, 250)
    ctx.line_to(1740, 900)
    ctx.line_to(940, 900)
    ctx.close_path()
    fillstroke(ctx, mix(BLUE, NIGHT, 0.4), 9)
    ctx.new_path()
    ctx.move_to(1340, 250)
    ctx.line_to(1420, 380)
    ctx.line_to(1260, 380)
    ctx.close_path()
    fillstroke(ctx, GOLD, 8)
    label(ctx, "TOP 10%", 1620, 330, 70, GOLD, face="Bebas Neue", bold=False)
    DAN_S.draw(ctx, t, 1340, 890, -1, "slump", look=(-1, -1), mouth="sad", brow="sad")
    label(ctx, "you", 1340, 980, 48, WHITE)


@shot("f3")
def f3(ctx, t, d):
    bokeh(ctx, t, hexc("14183A"), hexc("1E2A50"), 36)
    feed_phone(ctx, t, 300, 560, 0.9, ["TOO SHORT?|SWIPE LEFT", "NO MONEY|NO HONEY", "WHY EVEN|TRY"], BLUE)
    words = ["TOO SHORT", "TOO BROKE", "GIVE UP"]
    for k, s_ in enumerate(words):
        at = 0.2 + k * d * 0.22
        if t > at:
            g = ease_out(clamp((t - at) / 0.5))
            x = 420 + (1150 - 420) * g
            y = 330 + k * 150
            card(ctx, x, y, 520, 110, [CORAL, AMBER, GREY][k], 20, 1, 7, 0.05 * math.sin(k * 2))
            label(ctx, s_, x, y + 34, 90, WHITE, face="Bebas Neue", bold=False, shadow=False)
    DAN.draw(ctx, t, 1620, 1060, -1, "cower", look=(1, 0), mouth="grit", fear=0.8)
    # a wallet with legs trots along the bottom, facing its direction of travel
    wx = 640 + (t / max(d, 0.1)) * 640
    ph = (wx - 640) / 22.0          # legs driven by distance travelled: no skating
    for k in (-1, 1):
        line(ctx, [(wx + k * 30, 960), (wx + k * 30 - 22 * math.sin(ph + (k + 1) * math.pi / 2), 1030)], 10, INK)
    rrect(ctx, wx - 80, 880, 160, 90, 14)
    fillstroke(ctx, WOOD, 7)
    circle(ctx, wx + 50, 912, 8)
    rgba(ctx, INK)
    ctx.fill()
    label(ctx, "\"a wallet with legs\"", wx, 860, 36, WHITE)


@shot("f4")
def f4(ctx, t, d):
    bokeh(ctx, t, hexc("50203A"), hexc("3A1430"), 37)
    feed_phone(ctx, t, 1400, 560, 1.25, ["MEN ARE|A RISK", "40 RED FLAGS|TO WATCH FOR", "HE'S NOT|WORTH IT"], CORAL)
    MAYA.draw(ctx, t, 400, 1060, 1, "think", look=(1, 0), mouth="oh", fear=0.5)
    n = int(count(t, 0.3, d - 0.8, 0, 40))
    for k in range(n):
        x, y = 560 + (k % 8) * 70, 180 + (k // 8) * 110
        line(ctx, [(x, y + 70), (x, y)], 5, WHITE)
        ctx.new_path()
        ctx.move_to(x, y)
        ctx.line_to(x + 44, y + 14 + 4 * math.sin(t * 6 + k))
        ctx.line_to(x, y + 30)
        ctx.close_path()
        fillstroke(ctx, CORAL, 4)
    big(ctx, t, str(n), 800, 840, 160, WHITE, 0.3)
    label(ctx, "red flags", 800, 900, 50, WHITE)


@shot("f5")
def f5(ctx, t, d):
    bokeh(ctx, t, hexc("3A1430"), hexc("50203A"), 38)
    # a bubble shield; a message bounces off; "Read" with two ticks
    MAYA.draw(ctx, t, 760, 1000, 1, "hold", look=(1, 0), mouth="flat", brow="down")
    pul = 1 + 0.02 * math.sin(t * 3)
    circle(ctx, 780, 620, 400 * pul)
    rgba(ctx, SKYB, 0.15)
    ctx.fill_preserve()
    ctx.set_line_width(10)
    rgba(ctx, SKYB, 0.9)
    ctx.stroke()
    label(ctx, "PROTECT YOUR PEACE", 780, 180, 80, WHITE, face="Bebas Neue", bold=False)
    g = (t * 0.6) % 1
    bx = 1800 - 640 * (g * 2 if g < 0.5 else (1 - g) * 2)
    bubble(ctx, bx, 560, 240, 90, WHITE, 1)
    label(ctx, "hey, coffee?", bx, 576, 36, INK, shadow=False)
    card(ctx, 1520, 860, 420, 120, INK, 26, k_(t, d * 0.5))
    label(ctx, "Read", 1470, 888, 60, GREY, shadow=False, a=k_(t, d * 0.5))
    for k in range(2):
        line(ctx, [(1580 + k * 26, 860), (1596 + k * 26, 880), (1630 + k * 26, 836)], 8, SKYB, k_(t, d * 0.5))


@shot("f6")
def f6(ctx, t, d):
    grad(ctx, hexc("14122A"), hexc("2E2A5C"))
    # behind both phones: one machine counting watch time, strings to both
    cx, cy = 960, 300
    rrect(ctx, cx - 260, cy - 180, 520, 330, 30)
    fillstroke(ctx, GREY, 10)
    ellipse(ctx, cx, cy - 40, 120, 70)
    fillstroke(ctx, WHITE, 8)
    circle(ctx, cx + 40 * math.sin(t * 1.5), cy - 40, 40)
    rgba(ctx, INK)
    ctx.fill()
    v = int(count(t, 0, d, 4, 9)), int((t * 37) % 60)
    card(ctx, cx, cy + 90, 480, 80, INK, 14)
    label(ctx, f"WATCH TIME {v[0]}:{v[1]:02d}:00", cx, cy + 104, 34, MINT, face="Space Mono", shadow=False)
    for sx, ch, tint in ((-1, DAN_S, BLUE), (1, MAYA_S, CORAL)):
        px = cx + sx * 560
        line(ctx, [(cx + sx * 200, cy + 150), (px, 520)], 6, WHITE, 0.7)
        feed_phone(ctx, t + sx, px, 700, 0.42, ["KEEP|WATCHING", "YOU WON'T|BELIEVE THIS", "NEXT|VIDEO"], tint)
        ch.draw(ctx, t, px + sx * 190, 1040, -sx, "phone", look=(1, 0), mouth="flat", glow=tint)


@shot("f7")
def f7(ctx, t, d):
    grad(ctx, hexc("14122A"), hexc("1E2247"))
    # a huge eye, the feed reflected in it, unable to look away
    ellipse(ctx, 960, 540, 760, 420)
    fillstroke(ctx, WHITE, 14)
    circle(ctx, 960, 540, 330)
    fillstroke(ctx, hexc("6B4A3A"), 10)
    circle(ctx, 960, 540, 190)
    rgba(ctx, INK)
    ctx.fill()
    ctx.save()
    circle(ctx, 960, 540, 186)
    ctx.clip()
    sc = (t * 260) % 150
    for k in range(5):
        rrect(ctx, 860, 300 + k * 150 - sc, 200, 130, 12)
        rgba(ctx, [CORAL, BLUE, AMBER, CORAL, BLUE][k], 0.9)
        ctx.fill()
        text(ctx, "!", 960, 400 + k * 150 - sc, WHITE, align="center", face="Bebas Neue", size=100, bold=False)
    ctx.restore()
    for k in range(7):
        line(ctx, [(300 + k * 220, 130 - 30 * math.sin(k)), (330 + k * 220, 40)], 10, INK)
    label(ctx, "FEAR IS WATCHABLE", 960, 1030, 90, AMBER, face="Bebas Neue", bold=False, a=k_(t, 0.5))


def planet(ctx, t, x, y, r, col, face_col, label_=None):
    glowc(ctx, x, y, r * 1.9, col, 0.35)
    circle(ctx, x, y, r)
    fillstroke(ctx, col, 10)
    ctx.save()
    circle(ctx, x, y, r - 4)
    ctx.clip()
    for k in range(4):
        ellipse(ctx, x - r + ((k * 150 + t * 20) % (2.6 * r)), y - r * 0.5 + k * r * 0.4, r * 0.45, r * 0.16)
        rgba(ctx, mix(col, WHITE, 0.35))
        ctx.fill()
    ctx.restore()
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(1, 0.3)
    ctx.new_path()
    ctx.arc(0, 0, r * 1.5, 0.1, math.pi - 0.1)
    ctx.set_line_width(22)
    rgba(ctx, mix(col, WHITE, 0.5))
    ctx.stroke()
    ctx.restore()


@shot("f8", 1)
def f8(ctx, t, d):
    night_sky(ctx, t, hexc("0F0D24"), hexc("2E2A5C"))
    drift = 90 * ease_in_out(clamp(t / d))
    planet(ctx, t, 620 - drift, 700, 200, BLUE, WHITE)
    planet(ctx, t, 1300 + drift, 640, 190, ROSE, WHITE)
    DAN_T.draw(ctx, t, 620 - drift, 510, 1, "idle", look=(1, 0), mouth="flat")
    MAYA_T.draw(ctx, t, 1300 + drift, 460, -1, "idle", look=(1, 0), mouth="flat")
    card(ctx, 1300 + drift, 940, 520, 190, INK, 26, k_(t, d * 0.5))
    label(ctx, "52%", 1300 + drift, 950, 110, ROSE, face="Bebas Neue", bold=False, shadow=False, a=k_(t, d * 0.5))
    label(ctx, "Democrats", 1300 + drift, 1006, 44, WHITE, shadow=False, a=k_(t, d * 0.5))


@shot("f8")
def f8a(ctx, t, d):
    bokeh(ctx, t, hexc("1E2247"), hexc("14122A"), 39)
    # a poll: two ballot boxes filling differently
    for k, (c, nm) in enumerate(((ROSE, "GEN Z WOMEN"), (BLUE, "GEN Z MEN"))):
        x = 620 + k * 680
        rrect(ctx, x - 200, 420, 400, 440, 16)
        fillstroke(ctx, mix(c, NIGHT, 0.5), 9)
        rrect(ctx, x - 90, 400, 180, 24, 8)
        fillstroke(ctx, INK, 5)
        ph = (t * 1.2 + k * 0.4) % 1
        card(ctx, x, 180 + ph * 230, 130, 90, WHITE, 8, 1, 5, 0.2 * math.sin(t * 3 + k))
        label(ctx, nm, x, 960, 64, WHITE, face="Bebas Neue", bold=False)
    label(ctx, "THE POLLS", 960, 150, 110, AMBER, face="Bebas Neue", bold=False)


@shot("f9")
def f9(ctx, t, d):
    night_sky(ctx, t, hexc("0F0D24"), hexc("2E2A5C"))
    drift = 90 + 150 * ease_in_out(clamp(t / d))
    planet(ctx, t, 620 - drift, 600, 230, BLUE, WHITE)
    planet(ctx, t, 1300 + drift, 480, 210, ROSE, WHITE)
    card(ctx, 620 - drift + 60, 900, 520, 170, INK, 26)
    label(ctx, "ABOUT 1/3", 620 - drift + 60, 930, 100, SKYB, face="Bebas Neue", bold=False, shadow=False)
    # the widening gap
    x0, x1 = 620 - drift + 250, 1300 + drift - 230
    line(ctx, [(x0, 300), (x1, 300)], 9, AMBER)
    for x, sx in ((x0, 1), (x1, -1)):
        line(ctx, [(x + sx * 30, 275), (x, 300), (x + sx * 30, 325)], 9, AMBER)
    label(ctx, "widest gap of any generation", 960, 250, 50, AMBER, a=k_(t, d * 0.5))


@shot("f10")
def f10(ctx, t, d):
    grad(ctx, hexc("2E2A5C"), hexc("1E2247"))
    # scales held level: no verdict. Below, two people with their fingers in their ears.
    line(ctx, [(960, 150), (960, 560)], 14, GOLD)
    tilt = 0.03 * math.sin(t * 1.5)
    ctx.save()
    ctx.translate(960, 220)
    ctx.rotate(tilt)
    line(ctx, [(-420, 0), (420, 0)], 14, GOLD)
    for sx, c in ((-1, BLUE), (1, ROSE)):
        line(ctx, [(sx * 420, 0), (sx * 420 - 90, 190)], 5, GOLD)
        line(ctx, [(sx * 420, 0), (sx * 420 + 90, 190)], 5, GOLD)
        ctx.new_path()
        ctx.arc(sx * 420, 190, 110, 0, math.pi)
        ctx.close_path()
        fillstroke(ctx, c, 8)
    ctx.restore()
    DAN_S.draw(ctx, t, 620, 1020, -1, "head_hands", look=(1, 0), mouth="talk", brow="down")
    MAYA_S.draw(ctx, t, 1300, 1020, 1, "head_hands", look=(1, 0), mouth="talk", brow="down")
    for k in range(3):
        ph = ((t + k / 3) % 1)
        for sx in (-1, 1):
            ctx.new_path()
            ctx.arc(960 + sx * 200, 700, 60 + ph * 120, -0.6 if sx > 0 else math.pi - 0.6, 0.6 if sx > 0 else math.pi + 0.6)
            ctx.set_line_width(8)
            rgba(ctx, WHITE, 0.6 * (1 - ph))
            ctx.stroke()


def megaphone(ctx, t, x, y, facing, col):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(facing, 1)
    ctx.rotate(0.06 * math.sin(t * 20))
    ctx.new_path()
    ctx.move_to(-60, -30)
    ctx.line_to(120, -110)
    ctx.line_to(120, 110)
    ctx.line_to(-60, 30)
    ctx.close_path()
    fillstroke(ctx, col, 9)
    rrect(ctx, -110, -34, 56, 68, 10)
    fillstroke(ctx, WHITE, 7)
    for k in range(3):
        ph = ((t * 1.5 + k / 3) % 1)
        ctx.new_path()
        ctx.arc(120, 0, 50 + ph * 170, -0.7, 0.7)
        ctx.set_line_width(10)
        rgba(ctx, col, 1 - ph)
        ctx.stroke()
    ctx.restore()


@shot("f11")
def f11(ctx, t, d):
    grad(ctx, hexc("2E2A5C"), hexc("14122A"))
    megaphone(ctx, t, 220, 400, 1, BLUE)
    megaphone(ctx, t, 1700, 400, -1, ROSE)
    for k in range(4):
        s_ = ["ALL MEN!", "ALL WOMEN!", "NEVER!", "ALWAYS!"][k]
        x = 500 + (k % 2) * 920
        label(ctx, s_, x, 230 + (k // 2) * 330 + 10 * math.sin(t * 9 + k), 70, [BLUE, ROSE][k % 2], face="Bebas Neue", bold=False)
    comment_card(ctx, t, 960, 880, 1000, ["the extremes shout the loudest"], "1.6K", k_(t, 0.5), 1.0)


@shot("f11", 1)
def f11b(ctx, t, d):
    grad(ctx, hexc("3A3560"), hexc("1E2247"))
    megaphone(ctx, t, 100, 250, 1, BLUE)
    megaphone(ctx, t, 1820, 250, -1, ROSE)
    ctx.rectangle(-10, 900, W + 20, 200)
    rgba(ctx, hexc("2A2648"))
    ctx.fill()
    for k in range(7):
        c = Char(["man", "woman"][k % 2], seed=130 + k, skin=SKINS[k % 5], scale=0.62,
                 body=[GREY, hexc("9A8FB8"), hexc("7F9AA8")][k % 3], hair_style=["short", "long", "side", "bob", "short", "bun", "side"][k])
        c.draw(ctx, t + k * 0.6, 420 + k * 180, 900, 1 if k % 2 else -1, "slump", look=(0, 1), mouth="open" if int(t * 0.7 + k) % 4 == 0 else "flat", brow="sad")
        if int(t * 0.7 + k) % 4 == 0:
            label(ctx, "z", 450 + k * 180, 500 - 20 * ((t * 0.7) % 1), 60, WHITE)
    label(ctx, "EVERYONE IN THE MIDDLE: TIRED", 960, 1020, 76, WHITE, face="Bebas Neue", bold=False, a=k_(t, 0.4))


@shot("f12")
def f12(ctx, t, d):
    grad(ctx, hexc("F6EFE3"), hexc("E8D8C0"))
    # a dictionary entry
    card(ctx, 960, 380, 1400, 540, WHITE, 18)
    g = k_(t, d * 0.5, 0.4)
    text(ctx, "situationship", 320, 300, INK, a=g, face="Fredoka", size=130)
    text(ctx, "noun", 320, 370, GREY, a=g, face="Fredoka", size=44, bold=False)
    text(ctx, "1. more than friends.", 320, 480, INK, a=k_(t, d * 0.6), face="Fredoka", size=60, bold=False)
    text(ctx, "2. less than anything you can name.", 320, 570, INK, a=k_(t, d * 0.75), face="Fredoka", size=60, bold=False)
    a = Char("man", seed=140, skin=SKINS[1], body=SKYB, scale=0.6)
    b = Char("woman", seed=141, skin=SKINS[0], body=ROSE, hair_style="long", scale=0.6)
    close = 120 * ease_in_out(clamp(t / (d * 0.5)))
    moving = t < d * 0.5
    cyc = gait_cycle(a, 72, d * 0.5)
    a.draw(ctx, t, 1340 - 130 + close * 0.6, 1060, 1, "walk" if moving else "idle", look=(1, 0), mouth="smile",
           stride=close * 0.6, cycle=cyc)
    b.draw(ctx, t, 1620 + 130 - close * 0.6, 1060, -1, "walk" if moving else "idle", look=(1, 0), mouth="smile",
           stride=close * 0.6, cycle=cyc)
    text(ctx, "?", 1480, 840 + 8 * math.sin(t * 4), CORAL, align="center", face="Bebas Neue", size=120, bold=False)


@shot("f13")
def f13(ctx, t, d):
    bokeh(ctx, t, hexc("3A2450"), hexc("1E2247"), 40)
    for k in range(10):
        on = k % 2 == 0
        mini(ctx, 330 + k * 140, 620, 1.7, ROSE if on else GREY, True, 0, t=t, seed=k)
        if on and t > 0.5 + k * 0.05:
            text(ctx, "?", 330 + k * 140, 330, CORAL, align="center", face="Bebas Neue", size=90 * pop(t, 0.5 + k * 0.05), bold=False)
    big(ctx, t, "HALF", 960, 900, 220, WHITE, 0.4)
    label(ctx, "of adults under 35 have been in one", 960, 1000, 50, AMBER, a=k_(t, 0.9))


@shot("f13", 1)
def f13b(ctx, t, d):
    grad(ctx, hexc("F6EFE3"), hexc("E8D8C0"))
    card(ctx, 960, 540, 1100, 700, WHITE, 18)
    text(ctx, "RELATIONSHIP STATUS", 960, 290, INK, align="center", face="Bebas Neue", size=90, bold=False)
    rows = [("Together", "sort of", 0.3), ("Committed", "not really", d * 0.5)]
    for k, (a_, b_, at) in enumerate(rows):
        y = 480 + k * 200
        rrect(ctx, 500, y - 50, 70, 70, 10)
        fillstroke(ctx, WHITE, 7)
        text(ctx, a_, 610, y + 10, INK, face="Fredoka", size=76)
        if t > at:
            g = pop(t, at)
            line(ctx, [(505, y - 10), (585, y - 10)], 9, CORAL)
            text(ctx, "~", 535, y + 16, CORAL, align="center", face="Bebas Neue", size=110 * g, bold=False)
            text(ctx, b_, 1420, y + 10, CORAL, align="right", face="Fredoka", size=64 * g)


@shot("f14")
def f14(ctx, t, d):
    night_sky(ctx, t, hexc("1E2247"), hexc("5B4B8A"))
    # a tightrope; the safety net below has been cut away
    line(ctx, [(-20, 620), (W + 20, 620)], 9, WHITE)
    c = Char("woman", seed=150, skin=SKINS[2], body=AMBER, hair_style="pony", scale=0.72)
    x = walk(c, ctx, t, d, 500, 1200, 620, action="balance", look=(1, 1), mouth="grit", fear=0.8, lean=0.08 * math.sin(t * 3))
    heart(ctx, x + 120, 200 + 8 * math.sin(t * 5), 0.4, CORAL)
    for sx in (-1, 1):
        px = 960 + sx * 620
        line(ctx, [(px, 1100), (px, 840)], 16, WOOD2)
        pts = [(px, 850)]
        for k in range(1, 5):
            pts.append((px - sx * k * 70, 850 + k * 40 + 10 * math.sin(t * 2 + k)))
        line(ctx, pts, 7, WHITE, 0.8)
    label(ctx, "ALL THE RISK.  NO NET.", 960, 1010, 90, WHITE, face="Bebas Neue", bold=False, a=k_(t, d * 0.45))


# ======================================================================== G  the headline
@shot("g1")
def g1(ctx, t, d):
    bokeh(ctx, t, hexc("3A2E5C"), hexc("7A4E8C"), 41)
    with cam(ctx, t, d, 1.0, 1.15):
        headline(ctx, 960, 540, "GEN Z DOESN'T WANT LOVE", 0.02 * math.sin(t), 1060)
        for k in range(6):
            card(ctx, 260 + k * 290, 240 + 40 * (k % 2), 250, 60, mix(PAPER, DUSK, 0.5), 10, 0.5, 5, 0.05 * math.sin(k))
            card(ctx, 250 + k * 290, 840 - 40 * (k % 2), 250, 60, mix(PAPER, DUSK, 0.5), 10, 0.5, 5, -0.05 * math.sin(k))
    chapter(ctx, t, d, 6, "THE HEADLINE", GOLD)


@shot("g1", 1)
def g1b(ctx, t, d):
    bokeh(ctx, t, hexc("3A2E5C"), hexc("7A4E8C"), 42)
    # the paper is torn in two
    g = ease_in_out(clamp((t - 0.6) / 0.6))
    for sx in (-1, 1):
        ctx.save()
        ctx.rectangle(0 if sx < 0 else 960, 0, 960, H)
        ctx.clip()
        ctx.translate(sx * 130 * g, 40 * g)
        ctx.translate(960, 540)
        ctx.rotate(sx * 0.12 * g)
        ctx.translate(-960, -540)
        headline(ctx, 960, 540, "GEN Z DOESN'T WANT LOVE", 0, 1060)
        ctx.restore()
    stamp(ctx, t, "FALSE", 960, 540, 0.25, CORAL, 280, -0.1)


@shot("g2")
def g2(ctx, t, d):
    bokeh(ctx, t, hexc("4A2E5C"), hexc("7A2E5C"), 43)
    g = ring(ctx, t, 620, 540, 260, 0.80, ROSE, at=0.2)
    big(ctx, t, f"{80 * g:.0f}%", 620, 620, 240, WHITE, 0.2)
    for k in range(14):
        ph = ((t * 0.5 + k / 14) % 1)
        heart(ctx, 1050 + (k * 131) % 760, 1000 - ph * 900, 0.3 + 0.2 * (k % 3), [CORAL, ROSE, GOLD][k % 3], 1 - ph)
    label(ctx, "believe they'll find true love", 1400, 560, 54, WHITE, a=k_(t, 0.8))


@shot("g2", 1)
def g2b(ctx, t, d):
    grad(ctx, hexc("2E2A5C"), hexc("1E2247"))
    # the podium of optimism
    gens = [("MILLENNIALS", 360, 2, SKYB), ("GEN Z", 500, 1, ROSE), ("GEN X", 300, 3, MINT), ("BOOMERS", 230, 4, AMBER)]
    xs = [520, 880, 1240, 1560]
    for k, (nm, h, pl, c) in enumerate(gens):
        g = k_(t, 0.2 + k * 0.15, 0.6)
        rrect(ctx, xs[k] - 150, 920 - h * g, 300, h * g + 200, 12)
        fillstroke(ctx, c, 9)
        label(ctx, str(pl), xs[k], 920 - h * g + 130, 140, WHITE, face="Bebas Neue", bold=False)
        label(ctx, nm, xs[k], 1030, 54, INK, face="Bebas Neue", bold=False, shadow=False)
        mini(ctx, xs[k], 920 - h * g - 4, 1.4, c, True, 1 if pl == 1 else 0, t=t, seed=k)
    if t > 1.2:
        heart(ctx, 880, 150 + 8 * math.sin(t * 5), 0.8 * pop(t, 1.2), CORAL)
    label(ctx, "MOST OPTIMISTIC ABOUT LOVE", 960, 120, 76, AMBER, face="Bebas Neue", bold=False, a=k_(t, 1.0))


@shot("g3")
def g3(ctx, t, d):
    bokeh(ctx, t, hexc("5A2E4A"), hexc("3A2450"), 44)
    for k in range(10):
        on = k != 6
        x = 300 + k * 148
        mini(ctx, x, 800, 1.8, ROSE if on else GREY, True, 1 if on else 0, t=t, seed=k)
        if on and t > 0.3 + k * 0.08:
            heart(ctx, x, 480 - 20 * abs(math.sin(t * 3 + k)), 0.45 * pop(t, 0.3 + k * 0.08), CORAL)
    big(ctx, t, "90%", 960, 300, 260, WHITE, 0.6)
    label(ctx, "of Gen Z on Hinge want to find love", 960, 990, 52, AMBER, a=k_(t, 1.0))


def price_tag(ctx, t, x, y, s_, col=GOLD, at=0.0, w=440):
    if t < at:
        return
    g = pop(t, at)
    sw = 0.12 * math.sin(t * 2.5 + x) * (1 + 2 * max(0, 1 - (t - at)))
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(sw)
    line(ctx, [(0, 0), (0, 80)], 5, INK)
    card(ctx, 0, 150, w * g, 130, col, 20)
    circle(ctx, 0, 104, 10)
    fillstroke(ctx, INK, 3)
    text(ctx, s_, 0, 178, INK, align="center", face="Bebas Neue", size=60 * g, bold=False)
    ctx.restore()


@shot("g4")
def g4(ctx, t, d):
    bokeh(ctx, t, hexc("3A2450"), hexc("1E2247"), 45)
    big(ctx, t, "80%", 560, 440, 280, ROSE, 0.0)
    big(ctx, t, "90%", 1360, 440, 280, ROSE, 0.0)
    price_tag(ctx, t, 560, 470, "SOLD BY: DATING APPS", GOLD, d * 0.4, 560)
    price_tag(ctx, t, 1360, 470, "SOLD BY: DATING APPS", GOLD, d * 0.55, 560)
    label(ctx, "a fair warning", 960, 950, 64, WHITE, a=k_(t, 0.3))


@shot("g5")
def g5(ctx, t, d):
    bokeh(ctx, t, hexc("2E3A50"), hexc("1E2247"), 46)
    big(ctx, t, "$205", 620, 440, 280, AMBER, 0.0)
    price_tag(ctx, t, 620, 470, "SURVEY BY: A BANK", MINT, 0.5, 520)
    BANK.draw(ctx, t, 1420, 1040, -1, "shrug", look=(1, 0), mouth="smirk")


@shot("g5", 1)
def g5b(ctx, t, d):
    night_sky(ctx, t, hexc("0F0D24"), hexc("2E2A5C"))
    # the globe: one country lit, the rest unknown
    circle(ctx, 760, 560, 340)
    fillstroke(ctx, mix(BLUE, NIGHT, 0.4), 10)
    ctx.save()
    circle(ctx, 760, 560, 334)
    ctx.clip()
    for k, (dx, dy, rx, ry, lit) in enumerate(((-150, -120, 150, 90, True), (120, -40, 110, 140, False), (-60, 150, 90, 110, False), (220, 160, 80, 60, False))):
        ellipse(ctx, 760 + dx + 10 * math.sin(t * 0.5), 560 + dy, rx, ry)
        rgba(ctx, AMBER if lit else mix(MINT, NIGHT, 0.7))
        ctx.fill()
    ctx.restore()
    glowc(ctx, 610, 440, 240, AMBER, 0.4 + 0.1 * math.sin(t * 4))
    label(ctx, "MOSTLY U.S. DATA", 1420, 420, 90, WHITE, face="Bebas Neue", bold=False)
    # an open hand holding a number loosely
    g = k_(t, d * 0.5)
    label(ctx, "hold it loosely", 1420, 560, 60, AMBER, a=g)
    ellipse(ctx, 1420, 820, 190, 50)
    fillstroke(ctx, SKINS[0], 8, g)
    label(ctx, "%", 1420, 780 - 20 * abs(math.sin(t * 3)), 150, WHITE, face="Bebas Neue", bold=False, a=g)


@shot("g6")
def g6(ctx, t, d):
    grad(ctx, hexc("DDEBF5"), hexc("B9CCE0"))
    # three independent compasses, three needles, one direction
    for k in range(3):
        x = 460 + k * 500
        g = k_(t, 0.2 + k * 0.25)
        circle(ctx, x, 520, 190 * g + 1)
        fillstroke(ctx, WHITE, 10)
        an = -math.pi / 4 + (1 - ease_out(clamp((t - 0.6 - k * 0.2) / 1.2))) * (2.5 + k) * math.sin(t * 6 + k)
        line(ctx, [(x - 120 * math.cos(an), 520 - 120 * math.sin(an)), (x + 150 * math.cos(an), 520 + 150 * math.sin(an))], 16, CORAL)
        circle(ctx, x, 520, 18)
        fillstroke(ctx, INK, 4)
        label(ctx, ["UNIVERSITY", "POLLSTER", "THINK TANK"][k], x, 800, 60, INK, face="Bebas Neue", bold=False, shadow=False)
    label(ctx, "SAME DIRECTION", 960, 190, 110, INK, face="Bebas Neue", bold=False, shadow=False, a=k_(t, d * 0.5))


@shot("g7")
def g7(ctx, t, d):
    bokeh(ctx, t, hexc("1E2247"), hexc("3A2E5C"), 47)
    line(ctx, [(300, 240), (300, 820), (1620, 820)], 9, WHITE, 0.6)
    g = k_(t, 0.2, 1.6)
    want = [(300 + k * 66, 330 + 10 * math.sin(k)) for k in range(21)]
    do = [(300 + k * 66, 380 + 380 * (k / 20) ** 1.4) for k in range(21)]
    n = max(2, int(21 * g))
    line(ctx, want[:n], 16, ROSE)
    line(ctx, do[:n], 16, SKYB)
    heart(ctx, want[n - 1][0] + 50, want[n - 1][1], 0.4, ROSE)
    label(ctx, "WANTING", 1500, 280, 70, ROSE, face="Bebas Neue", bold=False, a=g)
    label(ctx, "DOING", 1500, 720, 70, SKYB, face="Bebas Neue", bold=False, a=g)


@shot("g7", 1)
def g7b(ctx, t, d):
    bokeh(ctx, t, hexc("3A2E5C"), hexc("1E2247"), 48)
    # a loading bar stuck at 55%
    rrect(ctx, 360, 520, 1200, 130, 60)
    fillstroke(ctx, mix(NIGHT, WHITE, 0.15), 10)
    g = ease_out(clamp(t / 1.2))
    rrect(ctx, 372, 532, max(110, 1176 * 0.55 * g), 106, 50)
    rgba(ctx, AMBER)
    ctx.fill()
    label(ctx, f"FEELING READY... {55 * g:.0f}%", 960, 440, 100, WHITE, face="Bebas Neue", bold=False)
    for k in range(3):
        circle(ctx, 900 + k * 60, 760, 14 + 6 * math.sin(t * 6 - k))
        rgba(ctx, WHITE, 0.8)
        ctx.fill()


@shot("g8")
def g8(ctx, t, d):
    grad(ctx, hexc("F3E3C3"), hexc("D9C5A5"))
    # an exam hall: one desk, one paper, a wall clock, and eyes at every window
    for k in range(5):
        rrect(ctx, 120 + k * 360, 120, 260, 300, 10)
        fillstroke(ctx, NIGHT, 9)
        for ex in (-50, 50):
            ellipse(ctx, 250 + k * 360 + ex, 270, 36, 24)
            fillstroke(ctx, WHITE, 5)
            circle(ctx, 250 + k * 360 + ex + 8 * math.sin(t + k), 272, 11)
            rgba(ctx, INK)
            ctx.fill()
    ctx.rectangle(-10, 900, W + 20, 200)
    rgba(ctx, hexc("B89A6A"))
    ctx.fill()
    line(ctx, [(-10, 900), (W + 10, 900)], 8, INK)
    table(ctx, 960, 760, 520)
    DAN.draw(ctx, t, 620, 1000, 1, "think", look=(1, 1), mouth="grit", fear=0.7)
    ctx.save()
    ctx.translate(1000, 690)
    ctx.rotate(-0.06)
    card(ctx, 0, 0, 300, 100, WHITE, 6)
    text(ctx, "LOVE: FINAL EXAM", 0, 16, INK, align="center", face="Bebas Neue", size=40, bold=False)
    ctx.restore()
    stamp(ctx, t, "FAIL?", 1420, 600, d * 0.55, CORAL, 170, 0.12)


# ======================================================================== H  the defence
@shot("h1")
def h1(ctx, t, d):
    # the three metres stretch into a canyon of floor
    grad(ctx, hexc("F3D9B1"), hexc("E8C79A"))
    ctx.new_path()
    ctx.move_to(-200, H + 20)
    ctx.line_to(860, 420)
    ctx.line_to(1060, 420)
    ctx.line_to(W + 200, H + 20)
    ctx.close_path()
    fillstroke(ctx, WOOD, 8)
    for k in range(9):
        z = (k + (t * 0.3) % 1) / 9
        y = 420 + (H - 420) * z ** 2
        line(ctx, [(960 - (y - 420) * 1.6, y), (960 + (y - 420) * 1.6, y)], 4, WOOD2, 0.6)
    MAYA_T.draw(ctx, t, 960, 430, -1, "read", look=(1, 1), mouth="smile", prop="book", hp=True)
    DAN.draw(ctx, t, 420, 1090, 1, "think", look=(1, -1), mouth="flat")
    sw = t > d * 0.55
    card(ctx, 1380, 760, 640, 150, INK, 30)
    label(ctx, "EVIDENCE" if sw else "CONFIDENCE", 1380, 806, 120, MINT if sw else GREY, face="Bebas Neue", bold=False, shadow=False)
    if not sw and t > d * 0.35:
        line(ctx, [(1100, 760), (1660, 760)], 12, CORAL)


DEF = Char("scientist", seed=21, skin=hexc("B07A55"), hair=hexc("2B1D2E"), hair_style="pony", body=hexc("F6EFE3"), collar=MINT)


@shot("h1b")
def h1b(ctx, t, d):
    with cam(ctx, t, d, 1.0, 1.1):
        court(ctx, t)
        bench(ctx, t, 1500, 900)
        JUDGE.draw(ctx, t, 1500, 840, -1, "hold", look=(1, 0), mouth="oh", brow="up", prop="gavel")
        g = ease_out(clamp(t / 0.9))
        DEF.draw(ctx, t, 300 + 360 * g, 900, 1, "walk" if g < 1 else "point", look=(1, 0), mouth="smile", prop="book" if g < 1 else None,
                 stride=360 * g, cycle=gait_cycle(DEF, 360, 0.9))
        spotlight(ctx, 660, 890, 300, (660, -60), CREAM, 0.16 * g)
    big(ctx, t, "THE DEFENCE", 700, 1030, 150, MINT, d * 0.4)


@shot("h2")
def h2(ctx, t, d):
    lockers(ctx, t, hexc("3F6B4F"))
    # a student walks in wearing THE shirt; nobody looks up from their phones
    for k in range(5):
        c = Char(["man", "woman"][k % 2], seed=160 + k, skin=SKINS[k % 5], scale=0.7, body=[SKYB, ROSE, AMBER, hexc("C9B6FF"), GREY][k],
                 hair_style=["short", "long", "side", "bob", "short"][k])
        c.draw(ctx, t + k, 900 + k * 200, 900, -1, "phone", look=(1, 1), mouth="flat", prop="phone")
    st = Char("man", seed=170, skin=SKINS[0], body=WHITE, scale=0.95)
    x = walk(st, ctx, t, d, 120, 560, 920, mouth="grit", fear=0.6, blush=1.0)
    # the shirt print: a big goofy grinning face
    circle(ctx, x + 2, 640, 34)
    fillstroke(ctx, GOLD, 5)
    for ex in (-12, 12):
        circle(ctx, x + 2 + ex, 632, 5)
        rgba(ctx, INK)
        ctx.fill()
    ctx.new_path()
    ctx.arc(x + 2, 644, 18, 0.2, math.pi - 0.2)
    outline(ctx, 4)
    ctx.stroke()
    card(ctx, 420, 140, 700, 120, INK, 26)
    label(ctx, "EXHIBIT 1: THE T-SHIRT", 420, 172, 76, MINT, face="Bebas Neue", bold=False, shadow=False)


@shot("h3")
def h3(ctx, t, d):
    bokeh(ctx, t, hexc("1E2247"), hexc("3A2E5C"), 51)
    # 20 heads: his guess (half turn gold), then the truth (under a quarter)
    truth = t > d * 0.5
    for k in range(20):
        x, y = 360 + (k % 10) * 132, 420 + (k // 10) * 260
        guess = k % 2 == 0
        real = k in (2, 9, 14, 17)
        on = real if truth else guess
        mini(ctx, x, y + 100, 1.5, GOLD if on else GREY, on, 1 if on else 0, t=t, seed=k)
    label(ctx, "HE GUESSED: HALF NOTICED", 960, 200, 90, GOLD if not truth else GREY, face="Bebas Neue", bold=False)
    if truth:
        stamp(ctx, t, "REALLY: FEWER THAN 1 IN 4", 960, 940, d * 0.5, MINT, 100, -0.03)


@shot("h4")
def h4(ctx, t, d):
    grad(ctx, hexc("14122A"), hexc("2E2A5C"))
    # a theatre seen from the stage: rows of seats, almost all empty
    for r in range(5):
        for c in range(12):
            x, y = 150 + c * 148 + (r % 2) * 40, 330 + r * 120
            s_ = 0.8 + r * 0.12
            rrect(ctx, x - 50 * s_, y - 60 * s_, 100 * s_, 110 * s_, 20)
            fillstroke(ctx, hexc("8E2B43"), 6)
            if (r, c) in ((1, 3), (3, 8), (2, 10)):
                mini(ctx, x, y + 40 * s_, 0.9 * s_, GREY, True, 0, t=t, seed=c)
    spotlight(ctx, 960, 1060, 300, (960, -60), CREAM, 0.2)
    DAN_S.draw(ctx, t, 960, 1090, 1, "idle", look=(0, -1), mouth="oh", brow="up")
    card(ctx, 960, 130, 900, 130, INK, 30)
    label(ctx, "THE SPOTLIGHT EFFECT", 960, 168, 100, AMBER, face="Bebas Neue", bold=False, shadow=False)


@shot("h5")
def h5(ctx, t, d):
    grad(ctx, hexc("DDEBF5"), hexc("B9CCE0"))
    ctx.rectangle(-10, 900, W + 20, 200)
    rgba(ctx, hexc("8FA3BD"))
    ctx.fill()
    line(ctx, [(-10, 900), (W + 10, 900)], 8, INK)
    a = Char("man", seed=180, skin=SKINS[3], body=TEAL, scale=0.95)
    b = Char("woman", seed=181, skin=SKINS[0], body=PLUM, hair_style="bun", scale=0.92)
    chair(ctx, 620, 900, 1)
    chair(ctx, 1300, 900, -1)
    table(ctx, 960, 720, 300)
    sp = int(t * 0.9) % 2
    a.draw(ctx, t, 650, 900, 1, "talk" if sp == 0 else "sit", look=(1, 0), mouth="grin", talk=1.0 if sp == 0 else 0, seat=True)
    b.draw(ctx, t, 1270, 900, -1, "talk" if sp == 1 else "sit", look=(1, 0), mouth="grin", talk=1.0 if sp == 1 else 0, seat=True)
    card(ctx, 480, 140, 820, 120, INK, 26)
    label(ctx, "EXHIBIT 2: TWO STRANGERS", 480, 172, 76, MINT, face="Bebas Neue", bold=False, shadow=False)
    # hidden scorecards behind their backs
    if t > d * 0.55:
        for x, rot in ((430, -0.2), (1490, 0.2)):
            card(ctx, x, 620, 130 * pop(t, d * 0.55), 170, WHITE, 12, 1, 6, rot)
            label(ctx, "?", x, 660, 120, CORAL, face="Bebas Neue", bold=False, shadow=False)


@shot("h6")
def h6(ctx, t, d):
    bokeh(ctx, t, hexc("1E2247"), hexc("3A2450"), 52)
    label(ctx, "HOW MUCH DID THEY LIKE ME?", 960, 150, 84, WHITE, face="Bebas Neue", bold=False)
    for k, (nm, v, c, at) in enumerate((("MY GUESS", 4.5, GREY, 0.3), ("THE TRUTH", 7.5, MINT, d * 0.5))):
        g = k_(t, at, 0.8)
        y = 360 + k * 260
        rrect(ctx, 520, y, 1050 * v / 10 * g + 10, 150, 24)
        fillstroke(ctx, c, 9)
        label(ctx, nm, 490, y + 100, 70, WHITE, align="right", face="Bebas Neue", bold=False)
        for j in range(int(v * g)):
            heart(ctx, 590 + j * 100, y + 80, 0.32, WHITE)
    if t > d * 0.5 + 0.6:
        x0, x1 = 520 + 1050 * 0.45, 520 + 1050 * 0.75
        line(ctx, [(x0 + 20, 890), (x1, 890)], 9, AMBER)
        label(ctx, "the gap", (x0 + x1) / 2 + 10, 960, 56, AMBER)


@shot("h7")
def h7(ctx, t, d):
    grad(ctx, hexc("F6EFE3"), hexc("E8D8C0"))
    # five papers land, five ticks
    for k in range(5):
        at = 0.2 + k * 0.35
        if t > at:
            g = ease_out(clamp((t - at) / 0.4))
            x, y = 400 + k * 280, 600 - 500 * (1 - g)
            card(ctx, x, y, 230, 320, WHITE, 8, 1, 6, 0.08 * math.sin(k * 2.3))
            for j in range(5):
                line(ctx, [(x - 80, y - 110 + j * 40), (x + 80 - 30 * (j % 2), y - 110 + j * 40)], 5, GREY, 0.7)
            if g > 0.95:
                circle(ctx, x + 60, y + 100, 44 * pop(t, at + 0.4))
                fillstroke(ctx, MINT, 6)
                line(ctx, [(x + 42, y + 100), (x + 56, y + 116), (x + 82, y + 82)], 9, WHITE)
    card(ctx, 960, 180, 760, 140, INK, 30)
    label(ctx, "THE LIKING GAP", 960, 222, 110, AMBER, face="Bebas Neue", bold=False, shadow=False)
    label(ctx, "study after study", 960, 960, 60, INK, shadow=False, a=k_(t, 1.6))


@shot("h8")
def h8(ctx, t, d):
    day_sky(ctx, t)
    ctx.rectangle(-10, 880, W + 20, 220)
    rgba(ctx, hexc("B9C2CC"))
    ctx.fill()
    line(ctx, [(-10, 880), (W + 10, 880)], 8, INK)
    for k in range(5):
        rrect(ctx, 100 + k * 380, 420 - 60 * (k % 2), 300, 470 + 60 * (k % 2), 8)
        fillstroke(ctx, [BRICK, hexc("E8D3A8"), hexc("9BB7D4"), hexc("C9B6FF"), hexc("8FD694")][k], 8)
        rrect(ctx, 200 + k * 380, 700, 100, 180, 8)
        fillstroke(ctx, WOOD2, 6)
    for k in range(3):
        c = Char(["woman", "man", "woman"][k], seed=190 + k, skin=SKINS[(k * 2) % 5], scale=0.72, body=[CORAL, MINT, GOLD][k],
                 hair_style=["pony", "short", "bob"][k])
        x = walk(c, ctx, t, d, 100 + k * 520, 420 + k * 520, 900, mouth="smile", prop="book", phase=k * 2.1)
    card(ctx, 520, 140, 900, 120, INK, 26)
    label(ctx, "EXHIBIT 3: TALK TO STRANGERS", 520, 172, 76, MINT, face="Bebas Neue", bold=False, shadow=False)


@shot("h8", 1)
def h8b(ctx, t, d):
    bokeh(ctx, t, hexc("2E2A5C"), hexc("1E2247"), 53)
    days = ["M", "T", "W", "T", "F", "S", "S"]
    for k, s_ in enumerate(days):
        x = 300 + k * 220
        done = t > 0.3 + k * (d - 1.0) / 7
        card(ctx, x, 540, 180, 260, MINT if done else mix(NIGHT, WHITE, 0.15), 22)
        label(ctx, s_, x, 520, 110, INK if done else WHITE, face="Bebas Neue", bold=False, shadow=False)
        if done:
            bubble(ctx, x, 590, 90, 50, WHITE, -1 if k % 2 else 1, 1, 4)
    label(ctx, "EVERY DAY, FOR A WEEK", 960, 240, 110, WHITE, face="Bebas Neue", bold=False)


@shot("h9")
def h9(ctx, t, d):
    day_sky(ctx, t, hexc("BFE6FF"), hexc("FFE9C7"))
    ctx.rectangle(-10, 900, W + 20, 200)
    rgba(ctx, hexc("B9C2CC"))
    ctx.fill()
    line(ctx, [(-10, 900), (W + 10, 900)], 8, INK)
    a = Char("woman", seed=190, skin=SKINS[0], body=CORAL, hair_style="pony", scale=0.9)
    b = Char("man", seed=200, skin=SKINS[3], body=hexc("C9B6FF"), scale=0.92)
    a.draw(ctx, t, 700, 900, 1, "point", look=(1, 1), mouth="talk")
    b.draw(ctx, t, 1250, 900, -1, "idle", look=(1, 0.5), mouth="grin" if t > d * 0.5 else "oh", blush=0.7 if t > d * 0.5 else 0)
    # the great shoes, sparkling
    for sx in (0, 46):
        ellipse(ctx, 1228 + sx, 896, 30, 14)
        fillstroke(ctx, GOLD, 5)
    for k in range(5):
        an = t * 3 + k * TAU / 5
        line(ctx, [(1250 + 70 * math.cos(an), 890 + 40 * math.sin(an)), (1250 + 90 * math.cos(an), 890 + 52 * math.sin(an))], 6, GOLD)
    bubble(ctx, 760, 260, 420, 110, WHITE, -1)
    label(ctx, "Great shoes!", 760, 280, 54, INK, shadow=False)
    # the mission card
    ctx.save()
    ctx.translate(1560, 300)
    ctx.rotate(0.06)
    card(ctx, 0, 0, 480, 260, PAPER, 16)
    text(ctx, "MISSION 3", 0, -60, CORAL, align="center", face="Bebas Neue", size=60, bold=False)
    text(ctx, "find great shoes.", 0, 10, INK, align="center", face="Fredoka", size=46)
    text(ctx, "say so.", 0, 70, INK, align="center", face="Fredoka", size=46)
    ctx.restore()


@shot("h10")
def h10(ctx, t, d):
    bokeh(ctx, t, hexc("1E2247"), hexc("2E3A50"), 54)
    g = ease_in_out(clamp(t / (d * 0.7)))
    for k, (nm, v0, v1, c) in enumerate((("FEAR OF REJECTION", 0.85, 0.4, CORAL), ("\"I CAN TALK TO PEOPLE\"", 0.35, 0.8, MINT))):
        x = 620 + k * 680
        v = v0 + (v1 - v0) * g
        rrect(ctx, x - 110, 260, 220, 560, 30)
        fillstroke(ctx, mix(NIGHT, WHITE, 0.12), 9)
        rrect(ctx, x - 98, 272 + 536 * (1 - v), 196, 536 * v, 22)
        rgba(ctx, c)
        ctx.fill()
        label(ctx, nm, x, 900, 54, WHITE, face="Bebas Neue", bold=False)
        ar = -1 if v1 < v0 else 1
        ax = x + 190
        line(ctx, [(ax, 540 + ar * 70), (ax, 540 - ar * 70)], 12, c)
        line(ctx, [(ax - 30, 540 - ar * 40), (ax, 540 - ar * 76), (ax + 30, 540 - ar * 40)], 12, c)
    stamp(ctx, t, "AND IT LASTED", 960, 150, d * 0.7, AMBER, 100, -0.03)


@shot("h11")
def h11(ctx, t, d):
    grad(ctx, hexc("3B4A7A"), hexc("2E2A5C"))
    ctx.rectangle(-10, 900, W + 20, 200)
    rgba(ctx, hexc("3A3560"))
    ctx.fill()
    line(ctx, [(-10, 900), (W + 10, 900)], 8, INK)
    # the gym lights are on now; the weights are tiny and say "hi"
    rrect(ctx, 560, 40, 800, 140, 20)
    fillstroke(ctx, INK, 8)
    label(ctx, "LOVE GYM", 960, 152, 124, CORAL, face="Bebas Neue", bold=False, shadow=False)
    glowc(ctx, 960, 110, 700, CORAL, 0.25)
    lift = 0.5 - 0.5 * math.cos(t * 3)
    DAN.draw(ctx, t, 600, 900, 1, "press", look=(1, -0.3 * lift), mouth="grin", lift=lift, prop=("dumbbell", MINT, "hi"))
    MAYA.draw(ctx, t + 0.5, 1320, 900, -1, "press", look=(1, -0.3 * (1 - lift)), mouth="grin", lift=1 - lift,
              prop=("dumbbell", AMBER, "hi"))
    n = int(t * 3 / math.pi * 2)
    label(ctx, f"REPS: {n}", 960, 1020, 90, WHITE, face="Bebas Neue", bold=False)


@shot("h12")
def h12(ctx, t, d):
    with cam(ctx, t, d, 1.35, 1.45, (740, 500), (745, 495)):
        cafe(ctx, t, True)
        BAR.draw(ctx, t, 330, 850, 1, "hold", look=(1, 0), mouth="grin", prop="cup", blush=0.5 if t > 1 else 0)
        rrect(ctx, -40, 560, 520, 300, 12)
        fillstroke(ctx, WOOD2, 8)
        rrect(ctx, -60, 536, 560, 40, 10)
        fillstroke(ctx, hexc("EAD7B5"), 7)
        rrect(ctx, 296, 598, 80, 36, 6)
        fillstroke(ctx, WHITE, 4)
        text(ctx, "SAM", 336, 626, INK, align="center", face="Bebas Neue", size=30, bold=False)
        DAN.draw(ctx, t, 760, 850, -1, "wave", look=(1, 0), mouth="talk")
    bubble(ctx, 1420, 300, 440, 120, WHITE, -1)
    label(ctx, "Thanks, Sam!", 1420, 322, 60, INK, shadow=False)


@shot("h12", 1)
def h12b(ctx, t, d):
    day_sky(ctx, t, hexc("BFE6FF"), hexc("E9F7E1"))
    ctx.rectangle(-10, 900, W + 20, 200)
    rgba(ctx, hexc("8FD694"))
    ctx.fill()
    line(ctx, [(-10, 900), (W + 10, 900)], 8, INK)
    # a park bench; a question, a smile, and off he goes (facing where he walks)
    rrect(ctx, 1100, 760, 520, 30, 8)
    fillstroke(ctx, WOOD, 7)
    for lx in (1130, 1580):
        line(ctx, [(lx, 790), (lx, 900)], 12, WOOD2)
    r = Char("woman", seed=210, skin=SKINS[4], body=SKYB, hair_style="bob")
    r.draw(ctx, t, 1340, 900, -1, "read", look=(1, 0), mouth="grin" if t > d * 0.35 else "flat", prop="book", seat=True)
    g = clamp((t - d * 0.45) / (d * 0.5))
    if g <= 0:
        DAN.draw(ctx, t, 860, 900, 1, "talk", look=(1, 0), mouth="talk")
        bubble(ctx, 1180, 170, 560, 120, WHITE, -1)
        label(ctx, "What are you reading?", 1180, 192, 50, INK, shadow=False)
    else:
        DAN.draw(ctx, t, 860 - 620 * g, 900, -1, "walk", look=(1, 0), mouth="grin",
                 stride=620 * g, cycle=gait_cycle(DAN, 620, d * 0.5))
    stamp(ctx, t, "THEN WALK AWAY", 520, 1000, d * 0.55, MINT, 90, -0.03)


@shot("h13")
def h13(ctx, t, d):
    # sunset bridge: two silhouettes walking; a bill floats off on the wind
    grad(ctx, hexc("FF9E6B"), hexc("7A4E8C"))
    circle(ctx, 960, 620, 230)
    rgba(ctx, hexc("FFE3A3"))
    ctx.fill()
    ctx.rectangle(-10, 820, W + 20, 300)
    rgba(ctx, hexc("4A3560"))
    ctx.fill()
    for k in range(9):
        line(ctx, [(k * 240, 700), (k * 240, 820)], 10, INK)
    line(ctx, [(-10, 700), (W + 10, 700)], 12, INK)
    a = Char("man", seed=31, skin=mix(SKINS[3], INK, 0.5), body=hexc("3A2E5C"), hair=INK, pants=INK, scale=0.8)
    b = Char("woman", seed=32, skin=mix(SKINS[0], INK, 0.5), body=hexc("4A2E5C"), hair=INK, pants=INK, hair_style="long", scale=0.78)
    xa = walk(a, ctx, t, d, 500, 860, 830, mouth="grin")
    walk(b, ctx, t, d, 640, 1000, 830, mouth="grin", phase=1.3)
    heart(ctx, xa + 70, 420 + 8 * math.sin(t * 4), 0.4, CORAL)
    bx, by = 1300 + t * 110, 330 - t * 30 + 30 * math.sin(t * 3)
    ctx.save()
    ctx.translate(bx, by)
    ctx.rotate(t * 1.3)
    card(ctx, 0, 0, 120, 160, WHITE, 6, 0.9, 5)
    text(ctx, "$", 0, 30, INK, a=0.9, align="center", face="Bebas Neue", size=90, bold=False)
    ctx.restore()
    label(ctx, "nobody ever fell in love with a bill", 960, 1010, 54, WHITE, a=k_(t, d * 0.5))


@shot("h14")
def h14(ctx, t, d):
    grad(ctx, hexc("E9F7E1"), hexc("BFE0C0"))
    # a sprout grows into a heart
    g = ease_out(clamp(t / (d * 0.8)))
    ctx.rectangle(-10, 900, W + 20, 200)
    rgba(ctx, hexc("8A5632"))
    ctx.fill()
    line(ctx, [(-10, 900), (W + 10, 900)], 8, INK)
    x = 420
    top = 900 - 420 * g
    line(ctx, [(x, 900), (x + 16 * math.sin(t * 2), top)], 14, hexc("5FA777"))
    for k in range(int(g * 4)):
        yy = 860 - k * 100
        sx = 1 if k % 2 else -1
        ellipse(ctx, x + sx * 50, yy, 48, 20)
        fillstroke(ctx, hexc("7BC67B"), 6)
    if g > 0.6:
        heart(ctx, x + 16 * math.sin(t * 2), top - 40, 1.3 * (g - 0.6) / 0.4 * (1 + 0.05 * math.sin(t * 6)), CORAL)
    comment_card(ctx, t, 1250, 480, 780, ["Make friends first.", "Let it grow."], "3.5K", k_(t, 0.4), 1.25)


# ======================================================================== K  Friday again
def cafe_eve(ctx, t, **kw):
    cafe_two(ctx, t, **kw)
    ctx.rectangle(-200, -200, W + 400, H + 400)
    rgba(ctx, hexc("FF9E6B"), 0.16)
    ctx.fill()


@shot("k1")
def k1(ctx, t, d):
    with cam(ctx, t, d, 1.0, 1.1, (960, 540), (1000, 540)):
        cafe_eve(ctx, t, dan_kw=dict(action="type", look=(0.3, 1), mouth="flat"))
        glowc(ctx, 1500, 380, 560, hexc("FFB36B"), 0.35)
    card(ctx, 330, 160, 520, 130, INK, 30)
    label(ctx, "FRIDAY, 5:12 PM", 330, 192, 80, AMBER, face="Bebas Neue", bold=False, shadow=False)


@shot("k1", 1)
def k1b(ctx, t, d):
    with cam(ctx, t, d, 1.9, 2.1, (1470, 520), (1460, 525)):
        cafe_eve(ctx, t)
    label(ctx, "last chapter", 1300, 930, 56, WHITE, a=k_(t, 0.4))


@shot("k2")
def k2(ctx, t, d):
    with cam(ctx, t, d, 1.3, 1.5, (760, 520), (720, 480)):
        cafe_eve(ctx, t, dan_kw=dict(action="chin", look=(1, -0.2), mouth="oh", blush=0.6))
    # the courtroom doors creak open above his head
    g = ease_in_out(clamp((t - d * 0.4) / 0.9))
    for sx in (-1, 1):
        ctx.save()
        ctx.translate(520 + sx * 110, 60)
        ctx.scale(1 - 0.75 * g, 1)
        rrect(ctx, -110 if sx < 0 else 0, 0, 110, 230, 6)
        fillstroke(ctx, WOOD2, 7)
        ctx.restore()
    rrect(ctx, 400, 50, 240, 240, 8)
    rgba(ctx, hexc("1A1730"), g)
    ctx.fill()
    if g > 0.5:
        label(ctx, "COURT", 520, 190, 60, AMBER, face="Bebas Neue", bold=False, a=g)


@shot("k3")
def k3(ctx, t, d):
    court(ctx, t)
    # the same exhibits, hurled at him fast
    for k, (s_, at) in enumerate((("A: HEADPHONES", 0.2), ("B: WHAT IF SHE SAYS NO?", d * 0.45))):
        if t > at:
            g = ease_out(clamp((t - at) / 0.35))
            x = -500 + 1500 * g if k == 0 else 2400 - 1400 * g
            card(ctx, x, 330 + k * 260, 900, 170, CREAM, 14, 1, 8, 0.05 * (1 - 2 * k))
            label(ctx, "EXHIBIT " + s_, x, 366 + k * 260, 76, INK, face="Bebas Neue", bold=False, shadow=False)
    PROS.draw(ctx, t, 300, 1040, 1, "point", look=(1, 0), mouth="talk", brow="down")
    DAN_S.draw(ctx, t, 1600, 1040, -1, "cower", look=(1, 0), mouth="grit", fear=0.8)


@shot("k4")
def k4(ctx, t, d):
    with cam(ctx, t, d, 1.25, 1.05, (960, 560), (960, 540)):
        court(ctx, t)
        spotlight(ctx, 960, 900, 620, (960, -60), CREAM, 0.14)
        jury_box(ctx, t, 960, 900, empty=True, s=1.5)
        # dust in the light
        for k in range(30):
            ph = ((t * 0.12 + k / 30) % 1)
            circle(ctx, 500 + (k * 137) % 920, 200 + ph * 600, 3)
            rgba(ctx, CREAM, 0.6 * math.sin(ph * math.pi))
            ctx.fill()


@shot("k4", 1)
def k4b(ctx, t, d):
    grad(ctx, hexc("1A1730"), hexc("2E2A5C"))
    spotlight(ctx, 960, 980, 420, (960, -60), CREAM, 0.18)
    DAN.draw(ctx, t, 620, 1000, 1, "idle", look=(1, 0), mouth="oh" if t < 1 else "smile", brow="up")
    # one empty chair, close
    rrect(ctx, 1180, 460, 300, 420, 30)
    fillstroke(ctx, hexc("6B4A3A"), 10)
    rrect(ctx, 1150, 840, 360, 60, 16)
    fillstroke(ctx, hexc("8A5632"), 10)
    big(ctx, t, "12 EMPTY CHAIRS", 960, 220, 150, AMBER, 0.4)


@shot("k5")
def k5(ctx, t, d):
    g = ease_in_out(clamp(t / 0.9))
    with cam(ctx, t, d, 1.6, 1.75, (820, 500), (820, 495)):
        cafe_eve(ctx, t, dan_kw=dict(action="reach", look=(0.3, 1), mouth="flat"))
        # lid coming down
        ctx.save()
        ctx.translate(850, 668)
        ctx.scale(-1, 1 - 0.95 * g)
        ctx.new_path()
        ctx.move_to(-80, 0)
        ctx.line_to(-104, -122)
        ctx.line_to(60, -122)
        ctx.line_to(84, 0)
        ctx.close_path()
        fillstroke(ctx, mix(GREY, WHITE, 0.3), 7)
        ctx.restore()


@shot("k5", 1)
def k5b(ctx, t, d):
    with cam(ctx, t, d, 1.25, 1.35, (760, 520), (780, 500)):
        cafe_two(ctx, t, dan_kw=dict(action="idle", seat=False, look=(1, 0), mouth="grit", fear=0.5, blush=0.8))
        ctx.rectangle(-200, -200, W + 400, H + 400)
        rgba(ctx, hexc("FF9E6B"), 0.16)
        ctx.fill()
    beat = abs(math.sin(t * 8))
    heart(ctx, 620, 440, 0.5 + 0.3 * beat, CORAL)
    for k in range(3):
        r = ((t * 1.1 + k / 3) % 1)
        circle(ctx, 620, 440, 50 + r * 200)
        ctx.set_line_width(6)
        rgba(ctx, CORAL, 0.5 * (1 - r))
        ctx.stroke()


@shot("k6")
def k6(ctx, t, d):
    # five footprints across a floor that stretches like a runway
    grad(ctx, hexc("F3D9B1"), hexc("FFB37A"))
    ctx.new_path()
    ctx.move_to(-200, H + 20)
    ctx.line_to(820, 300)
    ctx.line_to(1100, 300)
    ctx.line_to(W + 200, H + 20)
    ctx.close_path()
    fillstroke(ctx, WOOD, 8)
    MAYA_T.draw(ctx, t, 960, 330, -1, "read", look=(1, 1), mouth="smile", prop="book", hp=True)
    n = min(5, int(t / max(d, 0.1) * 6))
    for k in range(n):
        z = 1 - k / 5.5
        y = 380 + (H - 420) * z ** 1.6
        sx = -1 if k % 2 else 1
        ellipse(ctx, 960 + sx * 60 * z, y, 46 * z, 80 * z)
        fillstroke(ctx, hexc("8A5632"), 6)
        label(ctx, str(k + 1), 960 + sx * 60 * z + 150 * z * sx, y + 20, 110 * z, WHITE, face="Bebas Neue", bold=False)
    for k in range(4):
        ph = ((t + k / 4) % 1)
        circle(ctx, 960, 900, 100 + ph * 600)
        ctx.set_line_width(5)
        rgba(ctx, CORAL, 0.25 * (1 - ph))
        ctx.stroke()


@shot("k7")
def k7(ctx, t, d):
    with cam(ctx, t, d, 1.3, 1.4, (1350, 470), (1360, 470)):
        cafe(ctx, t, True, counter=False)
        chair(ctx, 1560, 850, -1)
        MAYA.draw(ctx, t, 1530, 850, -1, "read", look=(1, -0.5) if t > 1.2 else (1, 1), mouth="flat" if t < 1.2 else "oh", prop="book", seat=True, hp=True,
                  brow="up" if t > 1.2 else None)
        table(ctx, 1380, 700, 240)
        DAN.draw(ctx, t, 1130, 850, 1, "wave" if t < 1.0 else "shrug", look=(1, 0), mouth="talk", blush=1.0, fear=0.3)
        ctx.rectangle(-200, -200, W + 400, H + 400)
        rgba(ctx, hexc("FF9E6B"), 0.16)
        ctx.fill()
    bubble(ctx, 1020, 120, 640, 130, WHITE, -1)
    label(ctx, "Hi. Sorry." if t < d * 0.4 else "Is that book any good?", 1020, 142, 56, INK, shadow=False)


@shot("k8")
def k8(ctx, t, d):
    off = t > d * 0.45
    with cam(ctx, t, d, 2.3, 2.6, (1490, 470), (1490, 460)):
        cafe(ctx, t, True, counter=False)
        chair(ctx, 1560, 850, -1)
        MAYA.draw(ctx, t, 1530, 850, -1, "head_hands" if not off else "read", look=(1, -0.5), mouth="flat" if not off else "smile",
                  prop=None if not off else "book", seat=True, hp=not off, blush=0.8 if off else 0.2)
        table(ctx, 1380, 700, 240)
        ctx.rectangle(-200, -200, W + 400, H + 400)
        rgba(ctx, hexc("FF9E6B"), 0.16)
        ctx.fill()


@shot("k9")
def k9(ctx, t, d):
    with cam(ctx, t, d, 1.2, 1.25, (1300, 540), (1300, 540)):
        cafe(ctx, t, True, counter=False)
        chair(ctx, 1560, 850, -1)
        MAYA.draw(ctx, t, 1530, 850, -1, "talk", look=(1, -0.5), mouth="talk", seat=True, hp=False)
        table(ctx, 1380, 700, 240)
        DAN.draw(ctx, t, 1130, 850, 1, "idle", look=(1, 0), mouth="oh", blush=0.8)
        ctx.rectangle(-200, -200, W + 400, H + 400)
        rgba(ctx, hexc("FF9E6B"), 0.16)
        ctx.fill()
    # her answer is taped over
    bubble(ctx, 1500, 130, 620, 170, WHITE, 1)
    ctx.save()
    ctx.translate(1500, 130)
    ctx.rotate(-0.05)
    rrect(ctx, -280, -46, 560, 92, 6)
    fillstroke(ctx, INK, 5)
    text(ctx, "NOT TELLING YOU", 0, 26, AMBER, align="center", face="Bebas Neue", size=70, bold=False)
    ctx.restore()


@shot("k10")
def k10(ctx, t, d):
    bokeh(ctx, t, hexc("1E2247"), hexc("2E2A5C"), 61)
    # a comment section scrolling; one comment stops and glows
    sc = 300 * (1 - ease_out(clamp(t / 1.4)))
    for k in range(6):
        y = 140 + k * 170 + sc
        hit = k == 2
        if hit:
            glowc(ctx, 960, y + 20, 520, AMBER, 0.5 * k_(t, 1.3))
        card(ctx, 960, y, 1200, 140, WHITE if hit else mix(WHITE, NIGHT, 0.35), 20)
        face_icon(ctx, 430, y, 40, SKINS[k % 5], HAIRS[k % 6], 1)
        for j in range(2):
            rrect(ctx, 500, y - 30 + j * 40, 760 - j * 220 - 60 * (k % 3), 22, 10)
            rgba(ctx, GREY, 0.8 if not hit else 0.0)
            ctx.fill()
        if hit:
            text(ctx, "I got rejected today...", 500, y + 16, INK, face="Fredoka", size=48)
            heart(ctx, 1420, y - 4, 0.3, CORAL)
            text(ctx, "2.3K", 1450, y + 12, INK, face="Fredoka", size=40)


@shot("k11")
def k11(ctx, t, d):
    grad(ctx, hexc("2E2A5C"), hexc("1E2247"))
    glowc(ctx, 960, 520, 900, AMBER, 0.25)
    g = k_(t, 0.1, 0.5)
    comment_card(ctx, t, 960, 500 + 6 * math.sin(t * 2), 1020, ["I got rejected today.", "But at least", "I asked her out."], "2.3K", g, 1.45)


@shot("k12")
def k12(ctx, t, d):
    # a football pitch at dusk; the bench is empty because he is ON the field.
    # The camera runs with him: the pitch slides past, so his feet stay locked to the grass.
    grad(ctx, hexc("FF9E6B"), hexc("5B4B8A"))
    ctx.rectangle(-10, 620, W + 20, 500)
    rgba(ctx, hexc("3F8F5F"))
    ctx.fill()
    line(ctx, [(-10, 620), (W + 10, 620)], 8, INK)
    ox = 430 * t                                   # how far the camera has travelled
    sx = 420 + 100 * ease_in_out(clamp(t / d))     # his position on screen
    def wx(x):
        return x - ox
    # stripes mown into the grass (they move with the ground)
    for k in range(-1, 12):
        x0 = wx(k * 360)
        if -400 < x0 < W + 400:
            ctx.new_path()
            ctx.move_to(x0, 620)
            ctx.line_to(x0 + 180, 620)
            ctx.line_to(x0 + 180 + 120, H)
            ctx.line_to(x0 + 120, H)
            ctx.close_path()
            rgba(ctx, hexc("47A06A"), 0.55)
            ctx.fill()
    ellipse(ctx, wx(960), 860, 300, 90)
    ctx.set_line_width(8)
    rgba(ctx, WHITE, 0.8)
    ctx.stroke()
    line(ctx, [(wx(960), 620), (wx(960), H)], 8, WHITE, 0.8)
    rrect(ctx, 120 - ox, 700, 420, 30, 8)
    fillstroke(ctx, WOOD, 7)
    g = Char("man", seed=71, skin=SKINS[2], body=MINT, scale=0.9)
    travelled = ox + (sx - 420)
    g.draw(ctx, t, sx, 900, 1, "run", look=(1, 0), mouth="grin",
           stride=travelled, cycle=gait_cycle(g, 430 + 100 / d, 1.0, "run"))
    # scoreboard: lost, and smiling
    card(ctx, 1500, 260, 560, 280, INK, 20)
    label(ctx, "RESULT", 1500, 220, 60, GREY, face="Bebas Neue", bold=False, shadow=False)
    label(ctx, "LOST 0 - 1", 1500, 320, 110, CORAL, face="Bebas Neue", bold=False, shadow=False)
    stamp(ctx, t, "BUT HE PLAYED", 620, 150, d * 0.5, MINT, 120, -0.06)


@shot("k13")
def k13(ctx, t, d):
    bokeh(ctx, t, hexc("3A2E5C"), hexc("7A4E8C"), 62)
    # the first headline again; "stopped caring" gets crossed out by hand
    headline(ctx, 960, 400, "GEN Z STOPPED CARING", -0.02, 980)
    g = k_(t, d * 0.4, 0.6)
    line(ctx, [(780, 440), (780 + 620 * g, 420)], 16, CORAL)
    for k in range(10):
        ph = ((t * 0.4 + k / 10) % 1)
        heart(ctx, 200 + k * 170, 1000 - ph * 320, 0.4, [CORAL, ROSE][k % 2], 1 - ph)
    DAN_S.draw(ctx, t, 760, 1040, 1, "idle", look=(1, -1), mouth="smile")
    MAYA_S.draw(ctx, t, 1160, 1040, -1, "idle", look=(1, -1), mouth="smile")


@shot("k14")
def k14(ctx, t, d):
    bokeh(ctx, t, hexc("1E2247"), hexc("3A2450"), 63)
    heart(ctx, 960, 330 + 8 * math.sin(t * 3), 1.6, CORAL)
    tags = [("MONEY", AMBER, 480), ("COURAGE", SKYB, 960), ("REPUTATION", ROSE, 1440)]
    for k, (s_, c, x) in enumerate(tags):
        price_tag(ctx, t, x, 470, s_, c, 0.3 + k * d * 0.22, 420)
    label(ctx, "it got expensive", 960, 1000, 70, WHITE, a=k_(t, 0.3))


@shot("k15")
def k15(ctx, t, d):
    bokeh(ctx, t, hexc("2E2A5C"), hexc("14122A"), 64)
    # the app icon sinks and fades; behind it a door of warm light opens
    g = ease_in_out(clamp(t / d))
    glowc(ctx, 1300, 540, 700 * g + 50, AMBER, 0.5 * g)
    rrect(ctx, 1180, 240, 240, 600, 10)
    fillstroke(ctx, mix(AMBER, WHITE, 0.3 * g), 10)
    ctx.save()
    ctx.translate(560, 500 + 260 * g)
    ctx.rotate(0.3 * g)
    rrect(ctx, -130, -130, 260, 260, 60)
    fillstroke(ctx, mix(CORAL, NIGHT, 0.7 * g), 10, 1 - 0.6 * g)
    heart(ctx, 0, 8, 1.5, WHITE, 1 - 0.7 * g)
    ctx.restore()


@shot("k16")
def k16(ctx, t, d):
    bokeh(ctx, t, hexc("3A2450"), hexc("1E2247"), 65)
    # a stopwatch: five seconds
    g = clamp(t / (d * 0.75))
    circle(ctx, 960, 560, 330)
    fillstroke(ctx, WHITE, 16)
    rrect(ctx, 920, 170, 80, 70, 14)
    fillstroke(ctx, GREY, 9)
    ctx.new_path()
    ctx.move_to(960, 560)
    ctx.arc(960, 560, 300, -math.pi / 2, -math.pi / 2 + TAU * g * 5 / 60 * 12)
    ctx.close_path()
    rgba(ctx, CORAL, 0.85)
    ctx.fill()
    an = -math.pi / 2 + TAU * g * 5 / 60 * 12
    line(ctx, [(960, 560), (960 + 270 * math.cos(an), 560 + 270 * math.sin(an))], 14, INK)
    circle(ctx, 960, 560, 24)
    fillstroke(ctx, INK, 4)
    big(ctx, t, f"{min(5, int(g * 5) + 1)}", 1560, 620, 420, AMBER, 0.0)
    label(ctx, "awkward seconds", 1560, 760, 60, WHITE)


@shot("k16", 1)
def k16b(ctx, t, d):
    # the door, wide open
    grad(ctx, hexc("2E2A5C"), hexc("14122A"))
    glowc(ctx, 960, 540, 1100, AMBER, 0.6)
    rrect(ctx, 700, 160, 520, 840, 12)
    fillstroke(ctx, hexc("FFE9B8"), 12)
    walk(DAN_S, ctx, t, d, 700, 1000, 1000, mouth="smile")
    for k in range(12):
        an = k * TAU / 12 + t * 0.2
        line(ctx, [(960 + 480 * math.cos(an), 560 + 480 * math.sin(an)), (960 + 900 * math.cos(an), 560 + 900 * math.sin(an))], 26, AMBER, 0.12)


@shot("k17")
def k17(ctx, t, d):
    with cam(ctx, t, d, 1.35, 1.0, (700, 470), (960, 540)):
        night_sky(ctx, t)
        moon(ctx, t, 1560, 190, 70)
        skyline(ctx, t, 800, 3, lit=0.3, hi=[(5, 1, 1, ROSE)])
        ctx.rectangle(-200, 800, W + 400, 400)
        rgba(ctx, mix(NIGHT, INK, 0.5))
        ctx.fill()
    card(ctx, 330, 150, 480, 130, INK, 30)
    label(ctx, "FRIDAY  9:47 PM", 330, 172, 70, AMBER, face="Bebas Neue", bold=False, shadow=False)


@shot("k17", 1)
def k17b(ctx, t, d):
    ctx.save()
    boxes = skyline(ctx, t, 800, 3, lit=0.3)
    ctx.restore()
    wx, wy = [(x, y) for k2, c, r, x, y in boxes if (k2, c, r) == (2, 1, 2)][0]
    with cam(ctx, t, d, 2.2, 3.0, (wx + 17, wy + 23), (wx + 17, wy + 23)):
        night_sky(ctx, t)
        skyline(ctx, t, 800, 3, lit=0.3)
        rrect(ctx, wx - 3, wy - 3, 40, 52, 6)
        fillstroke(ctx, hexc("14122A"), 5)
        circle(ctx, wx + 17, wy + 23, 50 + 3 * math.sin(t * 4))
        ctx.set_line_width(3)
        rgba(ctx, WHITE, 0.8)
        ctx.stroke()


@shot("k18")
def k18(ctx, t, d):
    # the street below: two small figures walking away together under the lamps
    night_sky(ctx, t, hexc("14122A"), hexc("3A2E5C"))
    skyline(ctx, t, 620, 11, lit=0.4)
    ctx.rectangle(-10, 860, W + 20, 240)
    rgba(ctx, hexc("2A2648"))
    ctx.fill()
    line(ctx, [(-10, 860), (W + 10, 860)], 8, INK)
    for k in range(4):
        lx = 200 + k * 520
        line(ctx, [(lx, 860), (lx, 420)], 12, INK)
        glowc(ctx, lx, 420, 300, AMBER, 0.5)
        circle(ctx, lx, 420, 24)
        fillstroke(ctx, AMBER, 5)
    xa = walk(DAN_S, ctx, t, d, 700, 1000, 880, mouth="grin", talk=0.6)
    walk(MAYA_S, ctx, t, d, 830, 1130, 880, mouth="grin", phase=1.4, hp=False)


@shot("end")
def end(ctx, t, d):
    grad(ctx, hexc("2E2A5C"), hexc("14122A"))
    for k in range(10):
        ph = ((t * 0.25 + k / 10) % 1)
        heart(ctx, 150 + k * 180, 1100 - ph * 1200, 0.5, [CORAL, ROSE, AMBER][k % 3], 0.5 * (1 - ph))
    g = k_(t, 0.3, 0.8)
    label(ctx, "WHYFORIA", 960, 480, 220, WHITE, face="Bebas Neue", bold=False, a=g)
    label(ctx, "why the world works the way it does", 960, 570, 54, AMBER, a=k_(t, 0.9))
