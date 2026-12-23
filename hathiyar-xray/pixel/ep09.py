"""EP09 The 1857 cartridge, in the pixel style. Usage: python pixel/ep09.py stills [t,t,...] | sound | video | cover | all"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cast import *  # noqa: E402,F403

OUT = ROOT / "out" / "px09"
Hindi.load(OUT / "text.json")


# ---------- bite it ----------
BITE, RIP, SPIT = .58, 1.06, 1.3


def bitten(t):
    """The cartridge in his teeth: its twisted end stays behind when it is pulled away."""
    x = 70 * (1 - ease_out((t + .12) / .34))
    if BITE <= t < RIP:
        x = 3 * math.sin(t * 75)
    pull = 330 * ease_in((t - RIP + .06) / .32) if t >= RIP else 0

    def go(g):
        with g.at(64 + x + pull, 2, 1.5, -90):
            with g.at(0, 52):
                cartridge(g, torn=1 if t >= RIP else 0, reach=2.1)
        if RIP <= t < SPIT:
            with g.at(34, 2, 1.5, -90):
                tail(g, 1.5)
    return go


def shot_bite(t, u, T):
    g = G()
    g.cam(0, -26, 1.02 + .08 * u, 1.4 * math.sin(T * 3))
    o = 1 - .9 * ease_in(seg(t, BITE - .2, BITE)) if t < SPIT else .1 + .4 * ease(seg(t, SPIT, SPIT + .1))
    mouth(g, o, T, clench=1.0 if BITE <= t < SPIT else 0, prop=lambda: bitten(t)(g))
    burst(g, 30, 0, t - BITE, 90, 14, WHITE, .2, 3, 3)
    b = t - RIP
    if 0 <= b < .5:  # paper bits and powder
        q = rnd(61, 120)
        for i in range(28):
            a, v = -1.2 + 2.4 * q[i], 120 + 260 * q[i + 30]
            x, y = 48 + v * math.cos(a) * b, v * math.sin(a) * b + 500 * b * b
            if i % 3:
                g.poly(oval(x, y, 2.6), SOOT[2])
            else:
                with g.at(x, y, 1, 700 * b * (q[i + 60] - .5)):
                    g.solid([(-7, -4), (5, -6), (7, 4), (-4, 6)], PAPER, 1, 1.6)
    b = t - SPIT
    if b >= 0:  # and spits it out
        with g.at(10 - 60 * b, 8 + 60 * b + 900 * b * b, 1.5 + 7 * b, -90 - 700 * b):
            tail(g, 1.5)
    plate(g, T + .2, "दाँत से काटो!", W / 2, 86, 40, sub="BITE IT WITH YOUR TEETH", shake=False)
    return g.im


def shot_click(t, u, T):
    click = 1.0
    g = G()
    g.cam(135, 240)
    field(g, 262, (214, 236))
    post(g, 135, 262, 70, 5)
    fun = t > click + .12
    matka(g, 135, 230 - (3 * abs(math.sin(T * 14)) if fun else 0), .6, "laugh" if fun else "smug", T, (0, .5))
    b = t - click
    pov_gun(g, 9 * math.exp(-b * 16) * math.cos(b * 60) if b > 0 else 0, STEEL, (2 * math.sin(T * 3.1), 1.6 * math.sin(T * 4.3)))
    with g.at(184, 470, 1.5, -52 * (1 - ease_in(seg(t, click - .07, click)))):  # the hammer at his thumb
        g.solid([(-5, 8), (5, 8), (4, -14), (-4, -24), (-14, -26), (-16, -20), (-8, -14)], STEEL, 1.6, 2.4, lw=1.6)
    burst(g, 176, 444, b, 40, 10, YELLOW, .2, 4, 2.4)
    label(g, t - .1, "कागज़ नहीं काटा?", "PAPER NOT TORN?", 13, 80, hold=click - .14)
    plate(g, b, "खाली क्लिक!", 135, 112, 38, sub="JUST A CLICK")
    return g.im


# ---------- what is inside ----------
def unpacked(g, k, t):
    """The cartridge taken apart: paper, powder, bullet. k 0 = still together, 1 = apart."""
    x, w = 58 * k, lerp(14.5, 40, k)
    curl = 5 * k * math.sin(t * 4)
    g.solid(curve([(x - w, -52), (x, -55 - curl), (x + w, -50), (x + w + 3 * k, 8), (x + w, 68), (x, 72 + curl), (x - w, 70), (x - w - 3 * k, 8)], 4, True), PAPER, 2, 3, lw=1.8)
    for i in range(3):
        g.line([(x - w * .7, -34 + i * 34), (x + w * .7, -33 + i * 34)], PAPER[2], 1.2)
    with g.at(16 * k, -52 - 30 * k, 1, 24 * k):
        tail(g)
    q = rnd(72, 240)
    with g.at(-20 * k, -6 * k):
        g.poly(rbox(-11, -40, 11, 28, 4), "#26262f", BLACK, 1.4)
        for i in range(90):
            dx, dy = 7 * k * math.sin(t * 3 + i), 5 * k * math.cos(t * 2.6 + i * 2)
            g.dot(-10 + 20 * q[i] + dx, -38 + 64 * q[i + 100] + dy, "#6a6a78" if i % 3 else "#a3a3b4", 1 if i % 4 else 2)
    with g.at(-20 * k, 33 * k):
        g.solid(curve([(-10.5, 66), (-10.5, 48), (-7, 38), (0, 33), (7, 38), (10.5, 48), (10.5, 66)], 5), LEAD, 1.8, 3, lw=1.6)
        for y in (54, 60):
            g.line([(-10, y), (10, y)], LEAD[1], 1.4)


def shot_cart(t, u, T):
    pack = 2.3
    g = G()
    rays(g, T, 135, 250)
    k = ease_out(seg(t, .16, .5)) * (1 - ease_in(seg(t, pack - .36, pack)))
    g.cam(28 * k, 8 + 4 * k, lerp(2.3, 1.72, k), 3 * math.sin(T * 2.4) * (1 - k))
    if k < .02:
        cartridge(g)
    else:
        unpacked(g, k, T)
    burst(g, 0, 10, t - pack, 110, 18, WHITE, .26, 5, 2)
    label(g, t - .38, "गोली", "BULLET", 13, 306, g.p(-20, 82), hold=pack - .75)
    label(g, t - .82, "बारूद", "POWDER", 13, 92, g.p(-20, -30), hold=pack - 1.19)
    label(g, t - 1.1, "कागज़", "PAPER", 170, 92, g.p(62, -30), hold=pack - 1.47)
    plate(g, t - pack, "एक कागज़ में बंद!", W / 2, 96, 29, YELLOW, BLACK, sub="SEALED IN ONE PAPER")
    return g.im


# ---------- loading in three steps ----------
def fist(g, x, y, s=1.0):
    """A hand closed round something upright, seen from the front."""
    with g.at(x, y, s):
        g.solid([(-20, 30), (26, 26), (44, 170), (-16, 170)], REDCOAT, 4, 6, lw=2)
        g.solid(rbox(-24, 26, 32, 42, 6), CREAMY, 2, 3, lw=1.6)
        g.solid(curve([(-18, 30), (-24, 6), (-20, -16), (-8, -26), (-2, -18), (-6, 0), (4, 30)], 5, True), BROWN, 2, 3, lw=1.6)
        for i in range(4):
            g.solid(rbox(-9 + i, -22 + i * 13, 26 - i * 2, -8 + i * 13, 7), BROWN, 2, 3, lw=1.6)


CREAMY = ["#3d3a2a", "#a59a70", "#d6cda4", "#f3ecd0", "#ffffff", "#ffffff"]


def shot_tear(t, u, T):
    g = G()
    rays(g, T, 135, 240, "#5d3018", "#70401f")
    k = ease_out(seg(t, .24, .6))
    g.cam(0, 2, 2.35 + .15 * u, -5 + 3 * math.sin(T * 5))
    cartridge(g, torn=k)
    b = t - .24
    if b > 0:
        q = rnd(62, 90)
        for i in range(22):
            a, v = math.radians(-90 + 150 * (q[i] - .5)), 40 + 90 * q[i + 30]
            g.poly(oval(v * math.cos(a) * b, -46 + v * math.sin(a) * b + 130 * b * b, 1.3), SOOT[1] if i % 3 else PAPER[3])
    fist(g, 4, 46)
    burst(g, 0, -48, b, 40, 12, WHITE, .2, 4, 1.4)
    chip(g, 1, "STEP 1 OF 3", YELLOW)
    label(g, t - .05, "सिरा फाड़ो", "TEAR THE TOP", 13, 80)
    return g.im


BREECH, PILE = 900, 44


def rifle_tube(g, t):
    """The whole barrel standing up, cut open. Muzzle at y = 0, closed end at BREECH."""
    g.sky(("#0a1a2c", "#0e2740", "#123352"))
    turned(g, [(0, 30), (BREECH, 30)], STEEL, HOLLOW, line=False)
    spiral(g, [(0, 30), (BREECH, 30)], 0, BREECH - 60, 0, 6, 25, 1.1, STEEL[1], STEEL[4], far=True, step=6)
    for m in (-1, 1):
        a, b = sorted((m * 30, m * 52))
        g.hatch(box(a, 0, b, BREECH + 60), CUT[2], CUT[1], 6, m, 0, 1.2)
        g.poly(box(a, 0, b, BREECH + 60), None, CUT[0], 1.6)
        e = sorted((m * 30, m * 33))
        g.poly(box(e[0], 0, e[1], BREECH), CUT[4])
    g.hatch(box(-52, BREECH, 52, BREECH + 60), CUT[2], CUT[1], 6, 1, 0, 1.2)
    g.line([(-30, BREECH), (30, BREECH)], CUT[0], 2)


def heap(g, h, flat=0.0):
    """Powder lying at the closed end."""
    if h > 0:
        top = BREECH - h
        g.poly([(-30, BREECH), (30, BREECH), (30, top + 9 * (1 - flat)), (0, top - 9 * (1 - flat)), (-30, top + 9 * (1 - flat))], SOOT[2], BLACK, 1.4)
        q = rnd(73, 160)
        for i in range(70):
            g.dot(-28 + 56 * q[i], BREECH - 2 - (h - 8) * q[i + 80], "#70707e" if i % 3 else "#a3a3b4", 1 if i % 4 else 2)


def shot_pour(t, u, T):
    g = G()
    g.cam(0, lerp(-6, BREECH - 78, ease(seg(t, .5, 1.3))), 1.95)
    rifle_tube(g, T)
    front = 960 * ease_in(seg(t, .08, 1.3)) ** .7 - 18
    stop = 1.5  # the last grains leave the paper
    q = rnd(74, 400)
    for i in range(190):
        y = (q[i] * 900 + t * 1500) % 960 - 18
        if y < min(front, BREECH - 10) and y > (t - stop) * 2200:
            g.poly(box(-13 + 26 * q[i + 200], y, -11 + 26 * q[i + 200], y + 9), "#8f8f9c" if i % 3 else "#c9c9d6")
    heap(g, PILE * ease_out(seg(t, 1.15, 2.0)))
    if t < 1.2:
        with g.at(-20, -58, 1.15, 158 + 3 * math.sin(T * 30)):
            cartridge(g, torn=1)
    chip(g, 1, "STEP 2 OF 3", YELLOW)
    label(g, t - .12, "बारूद डालो", "POUR THE POWDER", 13, 80)
    return g.im


HOME = 819  # where the bullet sits when it is rammed home


def shot_ram(t, u, T):
    hit = .76
    y = lerp(60, 330, ease(seg(t, .02, .26))) if t < .3 else lerp(330, 600, ease(seg(t, .3, .5))) if t < .52 else lerp(600, HOME, ease_in(seg(t, .52, hit)))
    if t > hit:
        y = HOME - 10 * math.sin(math.pi * seg(t, hit + .16, hit + .36))
    g = G()
    g.cam(0, min(y - 10, BREECH - 86), 1.95)
    rifle_tube(g, T)
    heap(g, PILE - 4 * seg(t, hit - .03, hit), 1)
    rod = HOME - 54 if t > hit else y - 54  # taps once more
    rod -= 60 * math.sin(math.pi * seg(t, hit + .08, hit + .36)) if t > hit else 0
    with g.at(0, y):
        with g.at(0, 0, .56):
            minie(g)
    turned(g, [(rod - 700, 5), (rod - 22, 5)], STEEL, lw=1.6)
    turned(g, [(rod - 22, 8), (rod - 14, 16), (rod + 4, 20)], BRASS, lw=1.6)
    b = t - hit
    burst(g, 0, BREECH - 46, b, 70, 16, WHITE, .24, 4, 2.4)
    if 0 <= b < .4:
        for i in range(12):
            q = rnd(75, 30)
            g.poly(oval(-26 + 52 * q[i], BREECH - 48 - 160 * b * q[i + 12] + 300 * b * b, 1.8), SOOT[3])
    chip(g, 1, "STEP 3 OF 3", YELLOW)
    label(g, t - .05, "गोली ठूँसो", "RAM THE BULLET", 13, 80)
    plate(g, b, "ठूँस!", 180, 100, 42)
    return g.im


# ---------- the clever bullet ----------
def shot_hollow(t, u, T):
    g = G()
    rays(g, T, 135, 240)
    g.cam(0, -10, 1.62 + .08 * u, 5 * math.sin(T * 2.2))
    minie(g, xray=False)
    cut = lerp(90, -110, ease(seg(t, .3, .62)))
    if t > .3:
        with g.clip(box(-90, cut, 90, 100)):
            minie(g)
            if t > .62 and int(T * 7) % 2:
                g.line([(-33, 73), (-18, 30), (-8, 4), (8, 4), (18, 30), (33, 73)], YELLOW, 3)
        if t < .66:
            g.line([(-84, cut), (84, cut)], CYAN, 3)
    chip(g, 1, "X-RAY", CYAN)
    label(g, t - .5, "पीछे से खोखली", "HOLLOW BASE", 13, 366, g.p(-6, 46))
    return g.im


def tube(g, turn, y0=-260, y1=260):
    barrel(g, 62, y0, y1, inside=STEEL, grooves=dict(GROOVE, turn=turn, y0=y0, y1=y1, col=STEEL[0]))


def shot_swell(t, u, T):
    on, touch = .28, .86
    g = G()
    g.cam(0, 4, 1.0 + .16 * ease(u))
    tube(g, 0)
    k = ease_in(seg(t, on + .06, touch)) ** .6
    if t > on - .2:
        flames(g, 0, lerp(280, 70, ease_out(seg(t, on - .2, on))), 60, 260, T)
    with g.at(0, -3 * k):
        minie(g, k, None, True, ease(seg(t, on, on + .2)), T)
    if on < t < touch + .3:
        d = 5 * math.sin(T * 22)
        for m in (-1, 1):
            x = m * (74 + d)
            g.poly([(x + m * 18, 40), (x, 26), (x, 34), (x - m * 16, 34), (x - m * 16, 46), (x, 46), (x, 54)], YELLOW, BLACK, 2)
    b = t - touch
    for m in (-1, 1):
        sparks(g, m * 61, 52, b, 14, 150, .5, 6 + m, 200, aim=-90 - m * 30, spread=100)
        burst(g, m * 61, 52, b, 40, 10, WHITE, .2, 7, 2.4)
    chip(g, 1, "SLOW MOTION", CYAN)
    label(g, t - on, "धमाके से फैली", "THE BLAST SPREADS IT", 13, 80, g.p(-34, 40))
    return g.im


def shot_grip(t, u, T):
    way = 900 * t + 500 * t * t
    turn = -GROOVE["twist"] * way
    g = G()
    g.cam(0, 4, 1.16)
    tube(g, turn)
    flames(g, 0, 70, 60, 260, T)
    spin_ring(g, 20, 76, 17, T * 560, False)
    minie(g, 1, turn, True, 1, T)
    spin_ring(g, 20, 76, 17, T * 560, True)
    streaks(g, T, STEEL[5], 10, 1500, 14, 60, True, (76, 194))
    chip(g, 1, "SLOW MOTION", CYAN)
    label(g, t - .05, "लकीरों में फँसी", "IT GRIPS THE GROOVES", 13, 80)
    return g.im


def shot_far(t, u, T):
    fire_, hit = .6, 1.3
    g = G()
    g.cam(135, 240)
    field(g)
    post(g, 135, 229, 16, 2)
    b, c = t - fire_, t - hit
    if c < 0:
        matka(g, 135, 218, .17, "smug")
    if 0 < b < .7:  # straight as a string
        y = lerp(292, 218, ease_out(b / .7))
        g.line([(135, 292), (135, y)], WHITE, 1)
        g.disc(135, y, 5 - 4 * b / .7, LEAD[4], BLACK, 1)
    smash(g, 135, 218, c, .3, 8, 16)
    burst(g, 135, 218, c, 34, 12, WHITE, .24, 4, 2)
    pov_gun(g, 26 * math.exp(-b * 6) if b > 0 else 0, STEEL, (1.4 * math.sin(T * 3.1), 1.2 * math.sin(T * 4.3)))
    smoke(g, 135, 288, b, 16, 20, 60, 46, 1.2, 4)
    blast(g, 135, 292, b, 56)
    if c < 0:
        pic = pot_face("laugh" if b < .1 else "panic", T)
    else:
        s = G(size=(92, 92))
        s.sky(("#7b2f6b", "#c94f5f", "#f58a4b"), 0, 92)
        s.cam(0, -4, .8)
        smash(s, 0, 0, c * .8, 1, 8, 24)
        pic = s.im
    inset(g, pic, 176, 72, 82, 82, t - .06)
    label(g, t - .06, "दूर का मटका", "A POT FAR AWAY", 13, 80, (130, 214), hold=hit - .08)
    plate(g, c, "साफ़!", 92, 112, 44, sub="GONE")
    return g.im


# ---------- the grease ----------
def shot_grease(t, u, T):
    g = G()
    spotlight(g)
    g.cam(0, 8, 2.1 + .14 * u, 4 * math.sin(T * 1.9))
    cartridge(g, grease=True, t=T)
    g.cam(135, 240)
    for i in range(3):  # drops
        d = (T * .9 + i / 3) % 1
        x = 135 + (-18, 6, 20)[i]
        y = 372 + 60 * d * d
        g.solid(curve([(x, y - 9), (x + 4, y), (x, y + 4), (x - 4, y)], 4, True), ["#8a5a10", "#c98a16", "#f0b93c", "#ffd86b", "#ffeaa6", "#ffffff"], 1, 1.4, lw=1)
    label(g, t - .12, "चिकनाई", "GREASE", 13, 300, (114, 352))
    return g.im


def shot_slide(t, u, T):
    y = lerp(120, 640, ease(u))
    g = G()
    g.cam(0, y - 8, 1.95)
    rifle_tube(g, T)
    for m in (-1, 1):  # a greasy film behind it
        g.poly(box(*sorted((m * 25, m * 30))[:1], y - 420, sorted((m * 25, m * 30))[1], y + 20), "#ffd86b")
    with g.at(0, y, .56):
        minie(g, xray=False)
        coat = [(-51 + i * 6, 20 + 5 * math.sin(i * 1.1 + T * 9)) for i in range(18)] + [(51, 76)] + [(45 - i * 9, 76 + 7 * (i % 2) + 3 * math.sin(T * 8 + i)) for i in range(11)] + [(-51, 76)]
        g.solid(coat, ["#8a5a10", "#c98a16", "#f0b93c", "#ffd86b", "#ffeaa6", "#ffffff"], 5, 6, lw=2.4)
    for i in range(6):
        k = (T * 2 + i / 6) % 1
        x, yy = (-1 if i % 2 else 1) * (12 + 4 * i), y - 60 - 130 * k
        g.line([(x - 4 * (1 - k), yy), (x + 4 * (1 - k), yy)], WHITE, 1.6)
        g.line([(x, yy - 4 * (1 - k)), (x, yy + 4 * (1 - k))], WHITE, 1.6)
    label(g, t - .02, "ताकि गोली सरके", "SO THE BULLET SLIDES", 13, 80)
    return g.im


# ---------- word spreads ----------
def shot_rumour(t, u, T):
    g = G()
    g.sky(("#070a1a", "#0d1330", "#1a2148", "#3a2a5e"), 0, 300)
    q = rnd(45, 90)
    for i in range(40):
        g.dot(q[i] * W, q[i + 40] * 230, WHITE if (i + int(T * 6)) % 5 else NIGHT[5], 1 + (i % 9 == 0))
    g.disc(214, 104, 15, "#fff0c0")
    g.disc(208, 100, 13, "#0f1636")
    canvas = ["#1a1626", "#3a3350", "#56496e", "#71608a", "#9a86ae", "#c9b6d6"]
    for x, s in ((30, 1.1), (142, 1.35), (250, 1.05)):
        with g.at(x, 300, s):
            g.solid([(-48, 0), (0, -66), (48, 0)], canvas, 2, 4, lw=1.8)
            g.poly([(-10, 0), (0, -34), (10, 0)], "#ffb347")
    g.sky(("#2b1f38", "#1b1428", "#100c1a"), 298, H)
    g.cam(135, 260, 1.14 - .14 * ease(u))
    who = [(28, 306, .6, 1, 0, (1, 0)), (98, 300, .6, 0, 1, (1, 0)), (172, 300, .6, 1, 0, (-1, 0)), (242, 306, .6, 0, 1, (-1, 0)),
           (44, 398, 1.0, 0, 1, (1, -.1)), (140, 404, 1.0, 1, 0, (-1 if t < .3 else 1, 0)), (232, 398, 1.0, 0, 0, (-1, 0))]
    for i, (x, y, s, beard, tilak, look) in enumerate(who):
        with g.at(x, y, s):
            sepoy(g, T, look, bool(beard), bool(tilak), -.6, push=1.4 * math.sin(T * 11 + i * 2))
    g.tint("#0b1030", .36)
    for i, (at, words) in enumerate(((.62, "?"), (.5, "!"), (.72, "?!"), (.82, "!"), (0, "..."), (.18, "?!"), (.36, "!!"))):
        x, y, s = who[i][:3]
        px, py = g.p(x + 12 * s, y - 72 * s)
        bubble(g, min(244, max(26, px)), py, t - at, words)
    label(g, t - .04, "खबर फैली...", "WORD SPREAD", 13, 80)
    return g.im


DARK = "#3a1f12"


def cow(g):
    g.poly(rbox(-21, -14, 27, 10, 7), DARK)
    g.poly(oval(-13, -14, 8, 7), DARK)  # hump
    g.poly([(-18, -14), (-29, -22), (-34, -9), (-22, 9), (-14, 9)], DARK)
    g.poly([(-27, -25), (-35, -24), (-46, -11), (-45, -5), (-38, -4), (-28, -12)], DARK)
    g.poly([(-28, -20), (-18, -24), (-22, -16)], DARK)
    for pts in (((-33, -23), (-37, -29), (-34, -36)), ((-28, -24), (-26, -31), (-30, -37))):
        g.line(curve(pts, 4), DARK, 2.4)
    for x, y in ((-18, 27), (-9, 25), (13, 25), (20, 27)):
        g.poly(box(x, 6, x + 5, y), DARK)
    g.poly(oval(8, 11, 5, 4), DARK)
    g.line(curve([(26, -10), (32, 0), (31, 14)], 5), DARK, 2)
    g.poly(oval(31, 16, 2.6, 4.4), DARK)


def pig(g):
    g.poly(oval(3, -3, 26, 15), DARK)
    g.poly(oval(-23, -2, 12, 11), DARK)
    g.poly(box(-40, -3, -32, 6), DARK)
    g.poly([(-29, -10), (-19, -20), (-15, -7)], DARK)
    for x, y in ((-15, 22), (-6, 20), (11, 20), (18, 22)):
        g.poly(box(x, 6, x + 6, y), DARK)
    g.line(curve([(28, -6), (34, -11), (37, -6), (33, -3), (34, -8)], 4), DARK, 2)


def drop(g, x, y, t, shape, en, hi):
    """A drop of grease with a dark shape in it."""
    if t < 0:
        return
    k = ease_out(t / .22)
    with g.at(x, y - 60 * (1 - k), .3 + .7 * k):
        g.solid(curve([(0, -66), (13, -34), (40, 2), (38, 32), (0, 52), (-38, 32), (-40, 2), (-13, -34)], 6, True), ["#6b430a", "#b87a12", "#e3a92e", "#ffd86b", "#ffeaa6", "#ffffff"], 3, 5, lw=2)
        g.line(curve([(-26, 0), (-28, 14), (-20, 28)], 5), WHITE, 3)
        with g.at(4, 14, .82):
            shape(g)
    label(g, t - .1, hi, en, int(x - 46), y + 62)


def shot_fat(t, u, T):
    g = G()
    spotlight(g)
    g.cam(135, 240)
    with g.at(126, 134, 1.42, 90 + 2 * math.sin(T * 2)):
        cartridge(g, grease=False)
    for i, x in enumerate((72, 192)):  # it drips from the bullet's end and along the paper
        for j in range(2):
            d = (T * 1.2 + i * .3 + j * .5) % 1
            g.disc(x, 160 + 50 * d * d, 3.4 * (1 - .3 * d), "#ffd86b", "#8a5a10", 1, ry=5)
    drop(g, 72, 268, t - .8, cow, "COW FAT?", "गाय की चर्बी?")
    drop(g, 192, 268, t - 1.3, pig, "PIG FAT?", "सूअर की चर्बी?")
    label(g, t - .06, "किसकी चर्बी?", "WHOSE FAT IS IT?", 13, 56, hold=.8)
    return g.im


# ---------- a matter of faith ----------
def shot_faith(t, u, T):
    g = G()
    g.sky(("#1a1f3f", "#3d3560", "#7d5672", "#c98a76", "#f0c08a"), 0, 360)
    g.sky(("#6b4a3a", "#4a3228", "#2e1f1b"), 356, H)
    g.disc(135, 300, 62, "#f7d79a")
    g.cam(135, 262, 1.0 + .07 * u)
    look = 1.0 if t < 1.35 else 0.0
    side = ease(seg(t, 1.35, 1.6)) * (1 - ease(seg(t, 2.45, 2.65)))
    front = ease(seg(t, 2.45, 2.65))
    for m, beard in ((-1, False), (1, True)):
        with g.at(135 + m * 62, 268, 1.16):
            sepoy(g, T, (-m * side - m * .2 * look, look), beard, not beard, -.4 + 1.4 * front, push=.8 * math.sin(T * 2.4 + m))
    g.solid(box(-20, 392, 290, 500), WOOD, 3, 5, lw=2)  # a table between them and us
    for yy in (418, 446):
        g.line([(-20, yy), (290, yy)], WOOD[1], 1.6)
    off = max(0, t - 2.72)
    with g.at(135 + 40 * off, 398 + 520 * off * off, 1.0, 90 + 200 * off):
        cartridge(g)
    label(g, t - .1, "हिंदू और मुसलमान सिपाही", "HINDU AND MUSLIM SEPOYS", 13, 80, hold=2.5)
    plate(g, t - 2.72, "धर्म का सवाल", W / 2, 104, 36, "#1f2c63", sub="A MATTER OF FAITH")
    return g.im


# ---------- the fire ----------
def town(lon, lat):
    return 20 + (lon - 76) * 17, 330 - (lat - 21.5) * 18.7


BARRACKPORE, MEERUT = town(88.4, 22.8), town(77.7, 29.0)
TOWNS = [("", 77.7, 29.0, -9, 0, 0), ("DELHI", 77.2, 28.6, .1, -6, 7), ("", 79.4, 28.35, .32, 0, 0), ("", 78.2, 26.2, .5, 0, 0), ("KANPUR", 80.35, 26.45, .62, -2, 8),
         ("LUCKNOW", 80.95, 26.85, .78, 32, -12), ("JHANSI", 78.57, 25.45, .92, 0, 8), ("", 81.85, 25.45, 1.06, 0, 0), ("", 83.0, 25.3, 1.18, 0, 0), ("", 84.66, 25.55, 1.3, 0, 0)]


@lru_cache(None)
def fade(w, h):
    """Dither mask: nothing at the top, solid at the bottom."""
    yy, xx = np.mgrid[0:h, 0:w]
    return Image.fromarray(((yy / h > BAYER[yy % 4, xx % 4]) * 255).astype(np.uint8), "L")


def plains(g):
    """The Ganga plain on old paper: mountains, rivers, sea. No borders."""
    g.poly(box(-300, -300, 700, 900), "#dfc083")
    for i in range(-3, 9):
        g.line([(-300, 60 + i * 45), (700, 60 + i * 45)], "#cfae72", 1)
        g.line([(i * 45, -300), (i * 45, 900)], "#cfae72", 1)
    sea = [town(*q) for q in ((86.4, 17), (86.9, 20.6), (87.3, 21.5), (88.2, 21.7), (89.2, 21.8), (90.4, 22.2), (91.4, 22.6), (97, 21), (97, 15), (86, 15))]
    g.poly([(x, y - 3) for x, y in sea], "#a9814a")
    g.poly(sea, "#8fb0a8")
    for i in range(6):
        x, y = town(88 + i * .9, 20.8 - (i % 3) * .8)
        g.line([(x, y), (x + 9, y)], "#b9d3c6", 1.4)
    for pts, w in (([(77.6, 31.0), (77.3, 29.6), (77.25, 28.5), (78.0, 27.2), (79.2, 26.6), (80.6, 25.8), (81.85, 25.4)], 2.4),
                   ([(78.6, 30.6), (78.1, 29.5), (78.4, 28.4), (79.6, 27.3), (80.4, 26.5), (81.85, 25.4), (83.0, 25.35), (84.6, 25.7), (86.4, 25.4), (87.9, 24.8), (88.2, 23.6), (88.35, 22.6), (88.1, 21.7)], 3.4),
                   ([(80.4, 28.6), (81.0, 27.0), (82.6, 26.8), (84.6, 25.8)], 1.8), ([(87.9, 24.8), (89.4, 23.9), (90.6, 23.0), (90.7, 22.3)], 2.4)):
        q = curve([town(a, b) for a, b in pts], 5)
        g.line(q, "#5f8f96", w + 1.4)
        g.line(q, "#9cc4c0", w)
    rock = ["#4a3826", "#7d6444", "#9a7f59", "#b89a70", "#d9c096", "#fff6de"]
    for i in range(15):  # the Himalaya
        x, y = town(74.6 + i * 1.12, 32.1 - 3.9 * (i / 14) ** .8)
        y += (i % 2) * 10
        g.solid([(x - 15, y + 12), (x - 3, y - 17), (x + 2, y - 11), (x + 15, y + 12)], rock, 2, 6, lw=1.4)
        g.poly([(x - 3, y - 17), (x - 8, y - 5), (x - 3, y - 8), (x, y - 4), (x + 3, y - 8), (x + 5, y - 5)], WHITE)


def burn(g, x, y, t, T, s=1.0, seed=0):
    """The paper chars and catches fire."""
    if t < 0:
        return
    k = ease_out(t / .3)
    g.disc(x, y, 9 * s * k + 1.4 * math.sin(T * 5 + seed), "#8a4a1c", ry=6 * s * k)
    g.disc(x, y, 6.6 * s * k, "#2a120b", ry=4.4 * s * k)
    flame(g, x, y + 1, s * k * .8, T, seed)


def shot_map(t, u, T):
    pan = ease(seg(t, 1.86, 2.24))
    g = G()
    g.cam(lerp(BARRACKPORE[0] - 14, MEERUT[0] + 30, pan), lerp(BARRACKPORE[1] - 34, MEERUT[1] - 26, pan), 1.9 + .12 * (t % 2) / 2)
    plains(g)
    for (x, y), at, name in ((BARRACKPORE, .9, "BARRACKPORE"), (MEERUT, 2.4, "MEERUT")):
        rings(g, x, y, t - at + .5, 15, "#a3161d", 2, 1.6)
        burn(g, x, y, t - at, T, 1.25, int(x))
        burst(g, x, y - 8, t - at, 34, 12, WHITE, .24, 3, 1.4)
        px, py = g.p(x, y + 10)
        g.text(min(px, W - 8 - len(name) * 3), py, name, WHITE, 1, "c", BLACK)
    chip(g, t if t < 1.95 else t - 1.95, "29 मार्च 1857" if t < 1.95 else "10 मई 1857", YELLOW)
    label(g, t - 1.0, "मंगल पांडे, बैरकपुर", "MANGAL PANDEY, BARRACKPORE", 13, 80, hold=.92)
    label(g, t - 2.45, "मेरठ", "MEERUT", 13, 80)
    return g.im


def shot_spread(t, u, T):
    g = G()
    s = lerp(1.9, 1.06, ease_out(t / .5))
    g.cam(lerp(MEERUT[0] + 30, 126, ease_out(t / .5)), lerp(MEERUT[1] - 26, 252, ease_out(t / .5)), s)
    plains(g)
    burn(g, *BARRACKPORE, 9, T, .8, 5)
    for i, (_, lon, lat, at, _, _) in enumerate(TOWNS):
        x, y = town(lon, lat)
        burn(g, x, y, t - at, T, 1.15, i * 3)
        burst(g, x, y - 6, t - at, 26, 10, WHITE, .2, i, 1.4)
    for name, lon, lat, at, dx, dy in TOWNS:
        if name and t > at:
            px, py = g.p(*town(lon, lat))
            g.text(px + dx, py + dy, name, WHITE, 1, "c", BLACK)
    # the men on the march, in front of the glow
    for y, h, col in ((336, 60, FIRE[3]), (368, 44, FIRE[2]), (394, 40, FIRE[1])):
        g.im.paste(rgb(col), (0, y), fade(W, h))
        g.d.rectangle([0, y + h, W, H], fill=rgb(col))
    g.d.rectangle([0, 452, W, H], fill=rgb("#1a0509"))
    g.cam(135, 240)
    for i in range(9):
        marcher(g, (i * 38 - t * 46) % 342 - 30, 456 + (i % 2) * 5, .92, T + i * .37, "#1a0509")
    plate(g, t - .3, "आग फैलती गई!", W / 2, 104, 36, sub="THE FIRE SPREAD")
    return g.im


# ---------- many reasons, one spark ----------
KEGS = [(70, 232, "भारी लगान", "HEAVY TAX", 0), (200, 232, "कम वेतन", "LOW PAY", .16), (70, 356, "छीनी रियासतें", "SEIZED STATES", .32), (200, 356, "धर्म का डर", "FEAR FOR FAITH", .48)]


def cellar(g, glow=0.0):
    g.sky(("#0b0713", "#1a0d1c", "#2b1420", "#3b1c22"))
    for i in range(12):
        for j in range(6):
            x, y = j * 54 - (i % 2) * 27, i * 40
            g.d.rectangle([x, y, x + 52, y + 38], outline=rgb("#2b1420"))
    if glow:
        g.tint("#c9401f", glow)


def shot_causes(t, u, T):
    g = G()
    cellar(g)
    g.cam(135, 250, 1.0 + .04 * u)
    for x, y, hi, en, at in KEGS:
        if t > at - .14:
            keg(g, x, y - 260 * (1 - ease_in(seg(t, at - .14, at))), 1.12, hi, en)
            for m in (-1, 1):
                puff(g, x + m * (44 + 60 * (t - at)), y + 52, 11 * (1 - (t - at) / .3) if at <= t < at + .3 else 0, 1)
    label(g, t - .1, "वजहें कई थीं", "THERE WERE MANY REASONS", 13, 80)
    return g.im


def shot_spark(t, u, T):
    hit = 1.02
    g = G()
    b = t - hit
    if b < 0:
        cellar(g)
        g.cam(135, 250, 1.04)
        for x, y, hi, en, _ in KEGS:
            keg(g, x, y, 1.12, hi, en)
        g.tint("#05060d", .42)
        k = ease(t / hit)
        x, y = lerp(150, 135, k), lerp(20, 290, k * k)
        with g.at(x, y, 1.0, 30 + 330 * k):
            cartridge(g)
            flame(g, 0, -76, .8, T)
        px, py = x + 76 * math.sin(math.radians(30 + 330 * k)), y - 76 * math.cos(math.radians(30 + 330 * k))
        for i in range(3):
            sparks(g, px, py, (T + i * .13) % .4, 12, 120, .4, int(T * 5) + i, 200)
        label(g, t - .06, "चिंगारी", "THE SPARK", 13, 80, g.p(x, y - 20))
        return g.im
    g.sky(("#4a0a14", "#a3161d", "#e2401f", "#fb8b1e", "#ffd23f"))
    g.cam(135, 240)
    up = ease_out(b / .35)
    for row, (s, y) in enumerate(((8.6, 520), (6.2, 530), (4.4, 520))):
        for i in range(7):
            flame(g, i * 52 - 20 + row * 17, y, s * up * (.86 + .22 * math.sin(i * 2.7 + row)), T * (.7 + .1 * row), i * 1.7 + row)
    q = rnd(46, 90)
    for i in range(26):  # embers
        v = (T * (.5 + q[i]) + q[i + 30]) % 1
        g.dot(q[i + 60] * W + 8 * math.sin(T * 5 + i), H - v * H, FIRE[5 if i % 3 else 6], 2)
    for r, col in ((92, FIRE[4]), (78, FIRE[5])):
        g.disc(135, 262, r + 3 * math.sin(T * 12), col)
    with g.at(135, 254, 1.7 + .5 * math.exp(-b * 8), 5 * math.sin(T * 2)):
        cartridge(g)
    burst(g, 135, 262, b, 170, 22, WHITE, .3, 6, 3)
    plate(g, b - .12, "एक कारतूस!", W / 2, 100, 40, sub="ONE PAPER CARTRIDGE")
    return g.im


# ---------- the next problem ----------
SHOTS = ((.3, 196, 1), (.72, 238, -1), (1.12, 172, 1), (1.62, 262, -1), (2.1, 206, 1), (2.45, 232, -1))
HAT = 1.62


def shot_prone(t, u, T):
    g = G()
    g.cam(135, 240)
    field(g, 306, (52, 268))
    with g.at(196, 0):  # the long rifle has to stand up to be loaded
        turned(g, [(92, 9), (400, 11)], STEEL, lw=1.8)
        g.solid([(-15, 150), (15, 150), (19, 400), (-19, 400)], WOOD, 3, 5, lw=2)
        turned(g, [(92, 9), (170, 9.4)], STEEL, lw=1.8)
        for y in (160, 250):
            g.solid(box(-17, y, 17, y + 10), BRASS, 1.6, 2.4, lw=1.6)
        g.poly(oval(0, 92, 9, 3.6), BLACK, STEEL[0], 1.6)
        if t < 1.5 and int(T * 6) % 2:
            g.poly(oval(0, 92, 17, 8), None, YELLOW, 2.4)
    lift = 5 * abs(math.sin(T * 7)) if t < HAT else -14 * ease_out((t - HAT) / .12)
    for x0, y0, x1, y1 in ((112, 392, 176, 236 - lift),):  # his arm is too short
        with g.at(x0, y0, 1, math.degrees(math.atan2(x1 - x0, y0 - y1))):
            n = math.hypot(x1 - x0, y1 - y0)
            g.solid(rbox(-13, -n + 14, 13, 10, 6), REDCOAT, 3, 4, lw=2)
            g.solid(rbox(-14, -n + 8, 14, -n + 20, 4), CREAMY, 2, 3, lw=1.6)
            g.solid(rbox(-10, -n - 12, 10, -n + 9, 8), ["#3a1512", "#a8432c", "#d0603e", "#ee8a5c", "#ffb184", "#ffd9ab"], 2, 3, lw=1.6)
            with g.at(2, -n - 26, .62, 14):
                cartridge(g, torn=1)
    if t < 1.5:
        for i in range(5):
            y = 204 - i * 18 - lift
            if y > 112:
                g.line([(196, y), (196, y - 9)], YELLOW if (i + int(T * 8)) % 2 else WHITE, 2.4)
    duck = 0 if t < HAT else 12 * ease_out((t - HAT) / .1)
    with g.at(92, 350 + duck, 1.12, -4):
        soldier(g, T, 0, t < HAT, (.8, -.9) if t < HAT else (math.sin(T * 40) * .4, .7))
    if t >= HAT:
        b = t - HAT
        with g.at(92 - 210 * b, 350 - 130 * b + 260 * b * b, 1.12, -520 * b):
            shako(g)
    grass = ["#1c2611", "#2c371a", "#3b4a22", "#4d602c", "#6f8740", "#9db562"]
    g.solid([(-10, 382)] + [(x, 380 + 5 * math.sin(x * .7) - (6 if (x // 9) % 2 else 0)) for x in range(-5, 280, 9)] + [(280, 382), (280, 500), (-10, 500)], grass, 3, 5, lw=2)
    for i in range(22):
        x, y = (i * 61) % 276, 402 + (i * 37) % 74
        for d in (-4, 0, 4):
            g.line([(x, y), (x + d, y - 9 + abs(d) * .6)], grass[2 if i % 3 else 4], 1.6)
    for at, y, way in SHOTS:  # bullets overhead
        b = t - at
        if -.06 < b < .1:
            x = lerp(-60, 330, (b + .06) / .16)
            x = x if way > 0 else W - x
            g.line([(x - way * 90, y), (x, y)], WHITE, 2)
            g.disc(x, y, 3.4, LEAD[4], BLACK, 1)
        if y == 172 or y == 206:
            burst(g, 190, y, b, 26, 8, YELLOW, .16, 3, 2)
    label(g, t - .08, "लेटकर भरो?", "LOAD IT LYING DOWN?", 13, 80, hold=1.42)
    plate(g, t - 1.7, "नामुमकिन!", 97, 104, 36, sub="ALMOST IMPOSSIBLE")
    return g.im


def shot_needle(t, u, T):
    ting = 1.3
    g = G()
    rays(g, T, 135, 240, "#0d1330", "#151e48")
    k = ease(seg(t, 0, 1.12))
    o = ease_out(seg(t, 1.16, ting))
    if t < 1.16:  # along the needle, from the eye to the point
        g.cam(0, lerp(-118, 128, k), 5.2, 0)
        needle(g, (t * 1.1) % 1)
    else:
        g.cam(0, -44 * o, lerp(5.2, .98, o), 24 * o)
        needle(g, .5 + .5 * seg(t, ting, ting + .3))
        burst(g, 0, 150, t - ting, 60, 14, YELLOW, .3, 5, 2.4)
        with g.at(0, 150):
            z = 16 * (1 - .4 * abs(math.sin(T * 6)))
            g.poly([(0, -z), (3, -3), (z, 0), (3, 3), (0, z), (-3, 3), (-z, 0), (-3, -3)], WHITE)
    label(g, t - .06, "इसका हल?", "THE ANSWER?", 13, 80, hold=1.1)
    plate(g, t - ting, "एक सुई!", 150, 104, 40, YELLOW, BLACK, sub="A NEEDLE")
    return g.im


def shot_end(t, u, T):
    return endcard(t, T, "EP 10 - THE NEEDLE GUN", "सुई से?!")


def build():
    r = Reel(OUT, 44.0)
    for a, b, fn in ((0.0, 1.6, shot_bite), (1.6, 3.6, shot_click), (3.6, 7.0, shot_cart), (7.0, 7.8, shot_tear), (7.8, 9.9, shot_pour), (9.9, 11.2, shot_ram),
                     (11.2, 12.8, shot_hollow), (12.8, 14.3, shot_swell), (14.3, 15.6, shot_grip), (15.6, 17.6, shot_far), (17.6, 19.2, shot_grease), (19.2, 20.2, shot_slide),
                     (20.2, 21.4, shot_rumour), (21.4, 23.6, shot_fat), (23.6, 27.8, shot_faith), (27.8, 31.0, shot_map), (31.0, 33.0, shot_spread), (33.0, 34.2, shot_causes),
                     (34.2, 36.8, shot_spark), (36.8, 39.7, shot_prone), (39.7, 41.7, shot_needle), (41.7, 44.0, whip(shot_end, 2.05, .25))):
        r.shot(a, b, fn)
    for t, amp in ((BITE, 6), (RIP, 8), (2.6, 3), (5.9, 4), (7.24, 4), (10.66, 9), (13.66, 7), (16.2, 9), (16.9, 5), (28.7, 4), (30.2, 5), (33.0, 4), (33.16, 4), (33.32, 4), (33.48, 4), (35.22, 10), (38.42, 5), (41.0, 5)):
        r.kick(t, amp, .24)
    for t in (16.2, 35.22):
        r.flash(t, .14)
    for t in (1.6, 3.6, 7.0, 7.8, 11.2, 12.8, 15.6, 17.6, 27.8, 31.0, 36.8, 41.7):
        r.flash(t, .08, WHITE, .45)
    return r


STARTS = dict(l1=0, l2=3.6, l3=7.0, l4=11.2, l5=17.6, l6=23.6, l7=27.8, l8=33.0, l9=36.8)

MUSIC = [(0, 1.6, "drive"), (1.6, 2.6, "tense"), (2.6, 3.6, "fail"), (3.6, 7.0, "groove"), (7.0, 9.8, "bounce"), (9.8, 10.6, "rise"), (10.6, 11.2, "crash"), (11.2, 12.8, "tense"),
         (12.8, 14.4, "inside"), (14.4, 16.2, "build"), (16.2, 17.6, "crash"), (17.6, 20.2, "groove"), (20.2, 23.6, "tense"), (23.6, 27.8, "sad"), (27.8, 31.0, "march"), (31.0, 33.0, "march"),
         (33.0, 34.2, "tense"), (34.2, 35.2, "riser"), (35.2, 36.8, "hero"), (36.8, 39.7, "plod"), (39.7, 41.0, "rise"), (41.0, 41.7, "crash"), (41.7, 44.0, "drive")]

FXS = [(0, "whoosh", .3, (.3, 700, 2600)), (BITE, "knock", 1.3, (1.5,)), (BITE, "tear", .7, (.12,)), (RIP, "tear", 1.3, (.35,)), (SPIT + .02, "pop", .6, (.6,)),
       (1.62, "whoosh", .25), (2.6, "click", 2.0), (2.6, "knock", .8, (1.7,)), (3.76, "whoosh", .35, (.35, 500, 2600)), (5.54, "whoosh", .35, (.36, 2600, 500)), (5.9, "stamp", .7),
       (7.24, "tear", 1.4, (.4,)), (7.9, "scratch", .5, (1.5, 31)), (8.3, "whoosh", .3, (.8, 1800, 300)), (9.1, "scrape", .5, (41,)),
       (9.92, "slide", .2, (500, 260, .26)), (9.92, "scrape", .7, (42,)), (10.2, "scrape", .7, (43,)), (10.42, "scrape", .7, (44,)), (10.66, "thud", 1.9), (10.66, "knock", 1.0, (.7,)), (11.02, "knock", .8, (.8,)),
       (11.5, "slide", .16, (400, 1500, .32)), (12.88, "fire", .8, (1.4,)), (13.1, "slide", .2, (200, 520, .56)), (13.66, "tak", 1.1, (.7,)), (13.66, "grind", .2, (.6,)),
       (14.3, "whirr", .35, (1.3, 90, 460)), (14.3, "grind", .14, (1.3, 33)), (16.2, "bang", 1.9), (16.3, "whoosh", .4, (.55, 3000, 900)), (16.9, "shatter", 1.1, (), .2),
       (17.7, "splash", .22), (18.5, "pop", .16, (.6,)), (19.2, "slide", .22, (1500, 380, .9)), (20.2, "murmur", .6, (1.3,)), (20.2, "pop", .3), (20.38, "pop", .3, (1.2,)), (20.56, "pop", .3, (1.4,)),
       (20.7, "pop", .25, (1.1,)), (20.82, "pop", .25, (1.3,)), (20.92, "pop", .25, (1.5,)), (21.02, "pop", .25, (1.7,)), (22.2, "splash", .35), (22.7, "splash", .35, (.7,)),
       (26.32, "bell", .35, (310,)), (26.75, "thud", .8, (1.3,)), (28.7, "fire", .6, (1.0,)), (29.66, "whoosh", .4), (30.2, "fire", .8, (1.0,)), (31.0, "murmur", .35, (2.0,)), (31.0, "fire", .7, (2.0,)),
       (33.0, "thud", 1.2, (1.1,), -.4), (33.16, "thud", 1.2, (1.2,), .4), (33.32, "thud", 1.2, (1.0,), -.4), (33.48, "thud", 1.2, (.9,), .4), (34.2, "fire", .3, (1.0,)), (35.22, "bang", 1.4, (1.0,)), (35.3, "fire", .9, (1.5,)),
       (41.0, "chime", .9), (41.0, "tak", .5, (1.9,)), (41.7, "slide", .16, (1500, 700, .28)), (41.98, "knock", .6, (1.3,)), (42.25, "pop", .4), (43.7, "whoosh", .5, (.3, 400, 5200))]
FXS += [(31.0 + at, "pop", .3, (.7 + i * .08,)) for i, (_, _, _, at, _, _) in enumerate(TOWNS) if at > 0]
FXS += [(36.8 + at - .05, "slide", .3, (2900, 900, .16), -.6 * way) for at, _, way in SHOTS] + [(37.92, "tak", .6, (1.6,)), (38.9, "tak", .6, (1.5,)), (36.8 + HAT, "knock", .9, (1.4,)), (36.8 + HAT + .06, "slide", .2, (500, 1500, .4))]


def cover():
    g = G()
    g.cam(0, -14, 1.04)
    mouth(g, 1.0, .2, prop=lambda: bitten(.4)(g))
    plate(g, 9, "दाँत से काटो!", W / 2, 104, 40)
    plate(g, 9, "1857 की चिंगारी", 130, 366, 30, YELLOW, BLACK)
    g.text(W / 2, 402, "EP 09 - THE 1857 CARTRIDGE", YELLOW, 1, "c", BLACK)
    return g.im


if __name__ == "__main__":
    main(build, "PX09", STARTS, MUSIC, FXS, cover)
