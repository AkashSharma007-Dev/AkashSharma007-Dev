"""Things that come back in every reel: Matka the clay pot (our target), the smooth and rifled barrels, the POV gun."""
import math

from kit import *  # noqa: F401,F403

POT = [(-63, 27), (-58, 30), (-54, 27), (-49, 19), (-43, 20), (-35, 32), (-21, 46), (-2, 52), (15, 49), (29, 39), (40, 25), (46, 14)]


def face(g, mood, t=0.0, look=(0, 0)):
    """Eyes, mouth and sweat. Moods: smug, laugh, worry, panic, cool."""
    lx, ly = look
    ink = CLAY[0]
    if mood in ("smug", "worry", "panic"):
        big = {"smug": 9.5, "worry": 11, "panic": 13.5}[mood]
        pup = {"smug": 4.6, "worry": 3.2, "panic": 2.1}[mood]
        jit = math.sin(t * 60) * 1.2 if mood == "panic" else 0
        for m in (-1, 1):
            ex = m * 17
            g.disc(ex, 2, big, WHITE, ink, 1.6)
            g.disc(ex + lx * (big - pup - 1.5) + jit, 2 + ly * (big - pup - 1.5), pup, BLACK)
            g.disc(ex + lx * (big - pup - 1.5) + jit - 1.3, 0.6 + ly * (big - pup - 1.5), 1.1, WHITE)
            if mood == "smug":  # heavy eyelids, one brow up
                with g.clip(oval(ex, 2, big + 0.6)):
                    g.poly(box(ex - 14, -14, ex + 14, -0.5), CLAY[3])
                    g.line([(ex - 12, -0.5), (ex + 12, -0.5)], ink, 1.8)
                g.line([(ex - 9, -12 - (5 if m > 0 else 0)), (ex + 9, -12 - (2 if m > 0 else 0))], ink, 2.6)
            else:
                g.line([(ex - 9 * m, -13 - big * .3), (ex + 8 * m, -9 - big * .3)], ink, 2.4)
        if mood == "smug":
            g.line(curve([(-10, 22), (0, 25), (12, 20), (17, 14)], 6), ink, 2.6)
        elif mood == "worry":
            g.line([(-13 + i * 3.2, 23 + (2.2 if i % 2 else -2.2)) for i in range(9)], ink, 2.4)
        else:
            g.disc(0, 26, 8, "#4a0d0d", ink, 1.6, ry=10 + 1.5 * math.sin(t * 50))
    elif mood == "laugh":
        b = 1.5 * math.sin(t * 28)
        for m in (-1, 1):
            g.line(curve([(m * 17 - 9, 6 + b), (m * 17, -3 + b), (m * 17 + 9, 6 + b)], 6), ink, 3)
        g.poly(oval(0, 17 + b, 15, 13, a0=0, a1=180), "#5c1010", ink, 1.6)
        g.poly(oval(0, 27 + b, 8, 4), "#e8636b")
    elif mood == "cool":
        for m in (-1, 1):
            g.poly([(m * 4, -5), (m * 30, -7), (m * 28, 7), (m * 18, 11), (m * 7, 8)], BLACK, None)
            g.line([(m * 10, -2), (m * 16, 5)], "#6079ad", 2.4)
        g.line([(-30, -6), (30, -6)], BLACK, 3)
        g.line(curve([(-10, 22), (0, 25), (13, 19)], 6), ink, 2.6)
    if mood in ("worry", "panic"):  # sweat
        for i, (sx, sy) in enumerate(((-39, -10), (41, -16), (-28, -30), (33, 12))):
            v = (t * 1.6 + i * 0.27) % 1
            g.poly([(sx, sy + v * 26 - 6), (sx + 3.4, sy + v * 26 + 1), (sx, sy + v * 26 + 4.5), (sx - 3.4, sy + v * 26 + 1)], WATER[4], WATER[1], 1)


def matka(g, x, y, s=1.0, mood="smug", t=0.0, look=(0, 0), rot=0.0, crack=0.0):
    """Matka. Moods: smug, laugh, worry, panic, cool."""
    with g.at(x, y, s, rot):
        turned(g, POT, CLAY, ((0, .06, 1), (.06, .18, 2), (.18, .36, 3), (.36, .5, 4), (.5, .74, 3), (.74, .9, 2), (.9, 1, 1)), lw=2)
        g.disc(-19, -22, 7, CLAY[5], ry=4)
        g.poly(oval(0, -61, 26, 4.5), "#1c0806", CLAY[0], 1.4)
        if s > 0.45:  # painted border
            for i in range(-5, 6):
                a = math.radians(i * 15)
                px, r = math.sin(a), radius_at(POT, -31)
                g.disc(px * r, -29 + 3 * math.cos(a), 1.7, CREAM)
            pts = []
            for i in range(-12, 13):
                a = math.radians(i * 6.9)
                r = radius_at(POT, -18)
                pts.append((math.sin(a) * r, -20 + 3 * math.cos(a) + (3 if i % 2 else -2)))
            g.line(pts, CREAM, 1.6)
        face(g, mood, t, look)
        if crack > 0:
            for seed in range(5):
                q = rnd(40 + seed, 12)
                a, pts = seed * 1.257 + 0.4, [(0, 6)]
                for i in range(6):
                    r = 9 * (i + 1) * crack
                    pts.append((r * math.cos(a + (q[i] - .5) * .9), 6 + r * math.sin(a + (q[i] - .5) * .9)))
                g.line(pts, CLAY[0], 2)


def smash(g, x, y, t, s=1.0, seed=8, n=26, ramp=CLAY, water=True):
    """Matka in pieces: water jumps out, shards fly. With another ramp and no water it makes splinters."""
    if t < 0:
        return
    q = rnd(seed, n * 6)
    for i in range(46 if water else 0):
        w = rnd(seed + 1, 46 * 3)
        a, v = -math.pi / 2 + (w[i * 3] - 0.5) * 4.6, 70 + 210 * w[i * 3 + 1]
        px, py = x + v * math.cos(a) * t * s, y + (v * math.sin(a) * t + 330 * t * t) * s
        r = (3 + 6.5 * w[i * 3 + 2]) * s * (1 - clamp(t / 1.6))
        g.disc(px, py, r + 1, WATER[1])
        g.disc(px, py, r, WATER[2 + i % 2])
        g.disc(px - r * .3, py - r * .3, r * .45, WATER[4])
    for i in range(n):  # shards
        a, v = q[i * 6] * 2 * math.pi, 60 + 220 * q[i * 6 + 1]
        px = x + (22 * math.cos(a) + v * math.cos(a) * t) * s
        py = y + (22 * math.sin(a) + v * math.sin(a) * t - 60 * t + 380 * t * t) * s
        with g.at(px, py, s * (0.7 + 0.9 * q[i * 6 + 2]), 720 * (q[i * 6 + 3] - 0.5) * t * 2 + 360 * q[i * 6 + 4]):
            k = i % 3
            g.solid([(-9, -5), (2, -9), (10, -2), (4, 8), (-6, 6)] if k == 0 else [(-7, 7), (0, -9), (8, 5)] if k == 1 else [(-10, -3), (0, -7), (11, -1), (1, 5)],
                    ramp, 1.6, 2.4, base=3 if q[i * 6 + 5] > .3 else 2)


def post(g, x, y, h=90, w=9):
    g.solid(box(x - w, y, x + w, y + h), WOOD, 2, 4)
    for i, yy in enumerate(range(int(y) + 8, int(y + h), 13)):
        g.line([(x - w + 3, yy), (x - w + 3 + 6 + i % 3 * 2, yy + 4)], WOOD[1], 1)
    g.solid(box(x - w - 9, y - 5, x + w + 9, y + 3), WOOD, 1.6, 2.6)


# ---------- barrels cut open, standing upright, axis at x = 0 ----------
HOLLOW = ((0, .08, 0), (.08, .2, 1), (.2, .42, 1), (.42, .62, 2), (.62, .8, 3), (.8, .92, 2), (.92, 1, 1))


def barrel(g, half, y0, y1, wall=150, scroll=0.0, inside=BLUED, grooves=None, cut=CUT):
    """Cut-open barrel. half = half the width of the hole. grooves = dict for spiral(), or None for a smooth barrel."""
    turned(g, [(y0, half), (y1, half)], inside, HOLLOW, line=False)
    if grooves:
        spiral(g, [(y0, half), (y1, half)], far=True, **grooves)
    for m in (-1, 1):
        a, b = sorted((m * half, m * (half + wall)))
        g.hatch(box(a, y0, b, y1), cut[2], cut[1], 11, m, scroll, 2)
        e0, e1 = sorted((m * half, m * (half + 5)))
        g.poly(box(e0, y0, e1, y1), cut[4])
        g.line([(m * half, y0), (m * half, y1)], cut[0], 2)
        g.line([(m * (half + 6), y0), (m * (half + 6), y1)], cut[1], 1.4)


def lead_ball(g, x, y, r, turn):
    g.solid(oval(x, y, r), LEAD, r * .1, r * .16, lw=2)
    with g.clip(oval(x, y, r - 1)):
        a = math.radians(turn)
        c = math.cos(a)
        g.poly(oval(x + r * .9 * math.sin(a), y, max(1.2, r * .12 * abs(c)), r * .98), LEAD[2] if c > 0 else LEAD[3])
        for i in range(5):  # dents, so the rolling shows
            b = a + i * 1.3
            if math.cos(b) > 0:
                g.disc(x + r * .75 * math.sin(b), y + r * (.62 * math.sin(i * 2.4)), r * .1 * math.cos(b) + .5, LEAD[2])
    g.disc(x - r * .38, y - r * .42, r * .17, LEAD[5])


def pov_gun(g, kick=0.0, ramp=BLUED, sway=(0, 0)):
    """Looking along an old long gun. World units are screen pixels here (cam 135, 240)."""
    with g.at(sway[0], sway[1] + kick, 1):
        g.solid([(80, 500), (113, 352), (123, 316), (147, 316), (157, 352), (190, 500)], WOOD, 4, 6, lw=2)
        for x0, x1 in ((90, 119), (98, 122), (178, 152), (170, 148)):
            g.line([(x0, 498), (x1, 330)], WOOD[2], 1.4)
        bx0, bx1, tx0, tx1 = 101, 169, 124, 146
        for a, b, k in ROUND:
            g.poly([(lerp(tx0, tx1, a), 304), (lerp(tx0, tx1, b), 304), (lerp(bx0, bx1, b), 500), (lerp(bx0, bx1, a), 500)], ramp[k])
        g.poly([(tx0, 304), (tx1, 304), (bx1, 500), (bx0, 500)], None, ramp[0], 2)
        for y, h in ((346, 9), (424, 15)):  # brass bands
            u = (y - 304) / 196
            wl, wr = lerp(tx0, bx0, u) - 6 - 5 * u, lerp(tx1, bx1, u) + 6 + 5 * u
            g.solid([(wl, y), (wr, y), (wr + 2, y + h), (wl - 2, y + h)], BRASS, 2, 3, lw=1.6)
            g.poly(box(lerp(wl, wr, .34), y + 1, lerp(wl, wr, .44), y + h - 1), BRASS[5])
        g.disc(135, 304, 11, ramp[3], ramp[0], 1.6, ry=4.6)
        g.disc(135, 304, 7.4, BLACK, ry=2.8)
        g.solid(box(132.6, 294, 137.4, 304), BRASS, 1, 1.4)
        # left hand round the wood
        for i, y in enumerate((388, 401, 414, 427)):
            r = 8.4 - i * .5
            g.solid(rbox(166 + i * 3.4, y - r, 196 + i * 4 - (3 if i == 3 else 0), y + r, r), SKIN, 2, 3, lw=1.6)
        g.solid([(78, 446), (70, 420), (82, 396), (97, 384), (106, 389), (104, 404), (95, 420), (97, 446)], SKIN, 2.4, 3.4, lw=1.6)


# ---------- shared scenery, props and tricks ----------
def rays(g, t, x=135, y=240, a="#1f2c63", b="#27377a", n=14):
    """Slowly turning beams behind a hero object."""
    g.d.rectangle([0, 0, W, H], fill=rgb(a))
    for i in range(n):
        r0, r1 = math.radians(t * 14 + i * 360 / n), math.radians(t * 14 + (i + .5) * 360 / n)
        g.d.polygon([(x, y), (x + 420 * math.cos(r0), y + 420 * math.sin(r0)), (x + 420 * math.cos(r1), y + 420 * math.sin(r1))], fill=rgb(b))


def xray(g):
    g.sky(("#0a1a2c", "#0e2740", "#123352"))
    for i in range(0, W, 18):
        g.d.line([(i, 0), (i, H)], fill=rgb("#16405f"))
    for i in range(6, H, 18):
        g.d.line([(0, i), (W, i)], fill=rgb("#16405f"))


def spotlight(g):
    """One lit circle in a dark room."""
    g.sky(("#0b0713", "#1a0d1c", "#2b1420"), 0, 330)
    g.sky(("#4a2417", "#5d2f1c", "#3a1b10"), 330, H)
    for r, col in ((118, "#3b1c22"), (96, "#52282a"), (72, "#6d3932")):
        g.d.ellipse([135 - r, 366 - r * .34, 135 + r, 366 + r * .34], fill=rgb(col))
    g.d.polygon([(120, 0), (150, 0), (228, 366), (42, 366)], fill=rgb("#2f1822"))


BULLET = [(-118, 2.5), (-108, 9), (-92, 18.5), (-74, 27.5), (-54, 36), (-34, 42.5), (-14, 46.5), (4, 48), (38, 48), (40, 45.5),
          (46, 45.5), (48, 48), (80, 48), (112, 38)]


def bullet(g, turn, marks=True):
    turned(g, BULLET, COPPER)
    if marks:
        spiral(g, BULLET, 6, 79, turn, 6, 17, 0.42, COPPER[1], COPPER[5])
        g.line([(-45, 39.5), (45, 39.5)], COPPER[0], 1)
        g.line([(-45, 47), (45, 47)], COPPER[0], 1)
    g.poly([(-38, 112), (38, 112), (34, 116), (-34, 116)], COPPER[1], COPPER[0])


def spin_ring(g, y, rx, ry, turn, front, col=YELLOW, w=4):
    """Arrow that runs round the bullet. Call once before the bullet (front=False) and once after it."""
    for off in (0, 180):
        a0 = turn + off
        pts = [a0 + d for d in range(0, 121, 8)]
        run = []
        for a in pts + [None]:
            ok = a is not None and ((math.sin(math.radians(a)) > 0) == front)
            if ok:
                run.append((rx * math.cos(math.radians(a)), y + ry * math.sin(math.radians(a))))
            elif len(run) > 1:
                g.line(run, BLACK, w + 2.4)
                g.line(run, col, w)
                run = []
            else:
                run = []
        a = a0 - 4
        if (math.sin(math.radians(a)) > 0) == front:
            c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
            x0, y0 = rx * c, y + ry * s
            tx, ty = rx * s, -ry * c
            n = math.hypot(tx, ty) or 1
            tx, ty = tx / n, ty / n
            tri = [(x0 + tx * 12, y0 + ty * 12), (x0 - ty * 8, y0 + tx * 8), (x0 + ty * 8, y0 - tx * 8)]
            g.poly(tri, col, BLACK, 1.2)


def air(g, t, base=0):
    """Dark sky rushing past a bullet that flies up the screen."""
    g.sky((NIGHT[0], NIGHT[1], NIGHT[2], NIGHT[3], NIGHT[2]))
    streaks(g, t, NIGHT[4], 26, 900, 9 + base, 70)
    streaks(g, t, NIGHT[5], 9, 1300, 21 + base, 110)


def counter(g, t, num, unit, cx, cy, bg="#1d2b53"):
    """Rolling number."""
    m = latin(num, 4)
    q = latin(unit, 2)
    w = m.width + q.width + 26
    x, y = int(cx - w / 2), int(cy - 20)
    Log.box(num, x - 3, y - 3, x + w + 2, y + 42)
    g.d.rectangle([x - 3, y - 3, x + w + 2, y + 42], fill=rgb(BLACK))
    g.d.rectangle([x, y, x + w - 1, y + 39], fill=rgb(bg))
    g.d.line([(x, y), (x + w - 1, y)], fill=rgb(NIGHT[5]))
    g.stamp_mask(m, x + 9, y + 6, YELLOW, BLACK)
    g.stamp_mask(q, x + 17 + m.width, y + 20, WHITE, BLACK)


def field(g, horizon=236, sun=(206, 216)):
    g.sky(("#1b1440", "#3a1f5e", "#7b2f6b", "#c94f5f", "#f58a4b", "#ffc96b"), 0, horizon)
    g.disc(sun[0], sun[1], 24, "#ffe9a0")
    g.disc(sun[0], sun[1], 19, "#fff8d8")
    for i in range(4):
        y = 60 + i * 34
        x = (i * 97 + 30) % 250
        g.poly(oval(x, y, 44, 4), "#a8486a" if i > 1 else "#5a2a66")
        g.poly(oval(x + 26, y + 6, 30, 3), "#c9605f" if i > 1 else "#6d3069")
    g.poly(curve([(-20, horizon + 4), (0, horizon - 22), (48, horizon - 34), (96, horizon - 14), (150, horizon - 26), (214, horizon - 10), (290, horizon - 30), (290, horizon + 4)], 6), "#5b2a5e")
    g.poly(curve([(-20, horizon + 6), (0, horizon - 8), (70, horizon - 14), (140, horizon - 5), (210, horizon - 12), (290, horizon - 4), (290, horizon + 6)], 6), "#3b1f4a")
    g.sky(("#7a7a34", "#5c662b", "#424e22", "#2c371a"), horizon, H)
    for i in range(-14, 15):
        x0, x1 = 135 + i * 7, 135 + i * 70
        g.poly([(x0, horizon), (x0 + 1, horizon), (x1 + 16, H), (x1, H)], "#39431d")


def pot_face(mood, t, look=(0, 0), bg="#c94f5f"):
    """Close-up of Matka for an inset."""
    g = G(bg, (92, 92))
    g.sky(("#7b2f6b", "#c94f5f", "#f58a4b"), 0, 92)
    g.cam(0, -4, 0.8)
    matka(g, 0, 0, 1, mood, t, look)
    return g.im


def score(g, x, y, n, col):
    m = latin(str(n), 5)
    g.d.rectangle([x - 21, y - 25, x + 20, y + 24], fill=rgb(BLACK))
    g.d.rectangle([x - 19, y - 23, x + 18, y + 22], fill=rgb(col))
    g.stamp_mask(m, x - m.width / 2, y - 17, WHITE, BLACK)


def plate_box(g, cx, cy, w, h, bg):
    g.d.rectangle([cx - w / 2 - 2, cy - h / 2 - 2, cx + w / 2 + 1, cy + h / 2 + 1], fill=rgb(BLACK))
    g.d.rectangle([cx - w / 2, cy - h / 2, cx + w / 2 - 1, cy + h / 2 - 1], fill=rgb(bg))


def moon(g, x, y, r, t, hurt):
    g.disc(x, y, r + 13, "#26386f")
    g.disc(x, y, r + 6, "#3a4f8f")
    g.solid(oval(x, y, r, n=44), ["#7a6420", "#c7a544", "#e3c869", "#f8e9a4", "#fffbe0", "#ffffff"], r * .07, r * .13, lw=2)
    for a, b, q in ((-.48, -.5, .13), (.5, -.42, .1), (-.62, .3, .1), (.3, .66, .14), (.66, .2, .07)):
        g.solid(oval(x + a * r, y + b * r, q * r), ["#c7a544", "#c7a544", "#d4b454", "#e3c869", "#f1da8a", "#ffffff"], -1.4, -1.4, line=False)
    ink = "#4a3a10"
    for m in (-1, 1):
        ex = x + m * .27 * r
        if hurt:
            g.line([(ex - .11 * r, y - .22 * r * 1), (ex + .11 * r * 1, y - .08 * r)] if m < 0 else [(ex + .11 * r, y - .22 * r), (ex - .11 * r, y - .08 * r)], ink, 4)
            g.line([(ex - .11 * r, y + .04 * r), (ex + .11 * r, y - .08 * r)] if m < 0 else [(ex + .11 * r, y + .04 * r), (ex - .11 * r, y - .08 * r)], ink, 4)
        else:
            g.line(curve([(ex - .12 * r, y - .12 * r), (ex, y - .04 * r), (ex + .12 * r, y - .12 * r)], 5), ink, 4)
    if hurt:
        g.disc(x, y + .3 * r, .15 * r, "#5c1010", ink, 2, ry=.2 * r)
    else:
        g.line(curve([(x - .14 * r, y + .24 * r), (x, y + .32 * r), (x + .14 * r, y + .24 * r)], 5), ink, 4)


GROOVE = dict(turn=0, n=6, width=25, twist=0.62, col=BLUED[0], edge=STEEL[4])


def tunnel(g, turn, cx=135, cy=240, glow="#ffd98a", R=330.0, twist=9.0):
    """Looking through a rifled barrel to the daylight at the far end."""
    f, n = 0.86, 19
    for i in range(n):
        r0, r1 = R * f ** i, R * f ** (i + 1)
        tone = i / (n - 1)
        land, groove = STEEL[min(5, 1 + int(tone * 4.2))], STEEL[min(4, int(tone * 3.4))]
        g.d.ellipse([cx - r0, cy - r0, cx + r0, cy + r0], fill=rgb(land))
        for k in range(6):
            a0 = math.radians(turn + twist * i + k * 60)
            a1, b0 = a0 + math.radians(30), a0 + math.radians(twist)
            b1 = b0 + math.radians(30)
            pts = [(cx + r0 * math.cos(lerp(a0, a1, j / 5)), cy + r0 * math.sin(lerp(a0, a1, j / 5))) for j in range(6)]
            pts += [(cx + r1 * math.cos(lerp(b1, b0, j / 5)), cy + r1 * math.sin(lerp(b1, b0, j / 5))) for j in range(6)]
            g.d.polygon(pts, fill=rgb(groove))
            g.d.line([pts[0], pts[-1]], fill=rgb(STEEL[min(5, 2 + int(tone * 4))]), width=2)
    r = R * f ** n
    g.d.ellipse([cx - r - 2, cy - r - 2, cx + r + 2, cy + r + 2], fill=rgb(BLACK))
    g.d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=rgb(glow))


LATTU = [(-58, 5), (-46, 6), (-44, 13), (-38, 26), (-26, 37), (-10, 42), (6, 39), (22, 27), (36, 13), (44, 5), (58, 2)]
PAINT = [(-58, -44, STEEL), (-44, -30, ["#2a0613", "#7c1224", "#b81c2e", "#e2403a", "#ff8a6c", "#ffd0b8"]),
         (-30, -12, ["#2b1306", "#8a5a10", "#c98a16", "#fbcb4b", "#ffe68a", "#fff7cf"]),
         (-12, 8, ["#0a2a18", "#0f5a34", "#17834a", "#2fb868", "#7be39a", "#d2ffdd"]),
         (8, 28, ["#2b1306", "#8a5a10", "#c98a16", "#fbcb4b", "#ffe68a", "#fff7cf"]),
         (28, 44, ["#2a0613", "#7c1224", "#b81c2e", "#e2403a", "#ff8a6c", "#ffd0b8"]), (44, 58, STEEL)]


def lattu(g, x, y, s, rot, turn=None):
    """A wooden top. (x, y) is its point on the floor."""
    with g.at(x, y, s, rot):
        with g.at(0, -58):
            for a, b, ramp in PAINT:
                ys = [a] + [q for q, _ in LATTU if a < q < b] + [b]
                turned(g, [(q, radius_at(LATTU, q)) for q in ys], ramp, line=False)
            g.poly([(-r, q) for q, r in LATTU] + [(r, q) for q, r in reversed(LATTU)], None, BLACK, 2)
            if turn is not None:
                spiral(g, LATTU, -38, 30, turn, 3, 16, 1.4, WHITE)


def halves(g, left, right):
    """Two pictures side by side with a bright line between them."""
    g.im.paste(left.crop((67, 0, 202, H)), (0, 0))
    g.im.paste(right.crop((67, 0, 202, H)), (135, 0))
    g.d.rectangle([132, 0, 137, H], fill=rgb(BLACK))
    g.d.rectangle([134, 0, 135, H], fill=rgb(CREAM))


def tag(g, t, x, hi, en, col, y=74):
    plate(g, t, hi, x, y, 19, col, sub=en, shake=False)


def shako(g, push=0.0):
    dark = ["#05060d", "#10142a", "#1b2140", "#2a3260", "#4a568c", "#8392c4"]
    g.solid([(-30, -24 + push), (-27, -72 + push), (27, -72 + push), (30, -24 + push)], dark, 3, 5)
    g.poly(box(-31, -30 + push, 31, -22 + push), BLACK)
    g.solid(oval(0, -50 + push, 11), BRASS, 2, 3)


def soldier(g, t, push, hat=True, look=None, coat=None, sweat=True, tache=None):
    """A tired soldier with a big moustache. look opens his eyes, coat is another colour ramp than red."""
    red = coat or REDCOAT
    g.solid([(-52, 74), (-46, 44), (-20, 34), (20, 34), (46, 44), (52, 74)], red, 2, 4)
    g.poly(box(-8, 34, 8, 74), CREAM, red[0])
    g.solid(rbox(-26, -28 + push, 26, 38 + push, 14), ["#3a1512", "#a8432c", "#d0603e", "#ee8a5c", "#ffb184", "#ffd9ab"], 3, 5)
    if hat:
        shako(g, push)
    else:
        for i in range(5):  # a few hairs standing up
            g.line([(-10 + i * 5, -27 + push), (-14 + i * 7, -38 + push - 3 * (i % 2))], "#3a2115", 2.4)
    for m in (-1, 1):
        if look:
            g.disc(m * 12, -4 + push, 7.4, WHITE, "#3a1512", 1.6)
            g.disc(m * 12 + 3.4 * look[0], -4 + push + 3.4 * look[1], 3, BLACK)
        else:
            g.line([(m * 19, -9 + push), (m * 6, -4 + push), (m * 19, 1 + push)], "#3a1512", 3)
        g.solid([(m * 1, 11 + push), (m * 14, 8 + push), (m * 33, 13 + push), (m * 38, 4 + push), (m * 30, 23 + push), (m * 12, 22 + push)],
                tache or ["#0e0806", "#22130d", "#3a2115", "#54301c", "#7a4a2c", "#a06a40"], 1.4, 2.4)
    g.solid(oval(0, 6 + push, 6, 7), ["#3a1512", "#c8553a", "#e07850", "#f59a6c", "#ffc09a", "#ffe0c4"], 1.4, 2)
    g.line([(-9, 28 + push), (9, 28 + push)], "#3a1512", 3)
    for i in range(4 if sweat else 0):
        v = (t * 1.5 + i * .25) % 1
        x = (-31, 32, -24, 27)[i]
        g.poly([(x, v * 40 - 26), (x + 3.6, v * 40 - 18), (x, v * 40 - 14), (x - 3.6, v * 40 - 18)], WATER[4], WATER[1], 1)


def ramming(g, T, down, nod=0.0, coat=None):
    """A soldier who rams a load down his long gun. down 0..1 is the stroke."""
    with g.at(-86, 40, .76):
        soldier(g, T, nod, coat=coat)
    with g.at(22, 0):  # his long gun, muzzle up
        turned(g, [(-8, 14), (130, 15)], BLUED, lw=1.8)
        g.poly(oval(0, -8, 14, 4.5), BLACK, BLUED[0], 1.6)
        g.poly(oval(0, -8, 14, 4.5), None, BLUED[4], 1)
        k = 34 * down
        turned(g, [(-96 + k, 3), (-8, 3)], WOOD)
        turned(g, [(-104 + k, 6), (-94 + k, 5)], BRASS)
        for i in range(3):
            g.solid(rbox(-13, -78 + k + i * 10, 11, -68 + k + i * 10, 5), SKIN, 1.6, 2.6)


def whip(fn, start, length):
    """Let the shot end in a fast upward pan, which runs straight into the first frame again."""
    def go(t, u, T):
        im = fn(t, u, T)
        if t > start:
            k = ease_in((t - start) / length)
            im = shift(im, 0, H * k)
            d = ImageDraw.Draw(im)
            d.rectangle([0, 0, W, int(H * k)], fill=rgb(NIGHT[1]))
            q = rnd(2, 90)
            for i in range(30):
                x, yy = int(q[i] * W), int(q[i + 30] * H)
                d.line([(x, yy), (x, yy + 40 + 90 * k)], fill=rgb(NIGHT[4 + i % 2]))
        return im
    return go


def dive(fn, start, length, cx, cy, by):
    """Let the shot end by falling into one point of the picture."""
    def go(t, u, T):
        im = fn(t, u, T)
        return zoom(im, cx, cy, by ** ease_in((t - start) / length)) if t > start else im
    return go


# ---------- the percussion revolver ----------
SOOT = ["#050509", "#12121a", "#1e1e29", "#2c2c3a", "#41414f", "#5d5d6c"]
AXIS, RING = 13, 14  # height of the cylinder's axis below the bore, and how far the chambers sit from it


def lying(g, x0, x1, y, r, ramp, line=True, lw=1.4, r1=None):
    """A round bar lying on its side."""
    with g.at(0, y, 1, -90):  # local y runs along the screen's x
        turned(g, [(x0, r), (x1, r if r1 is None else r1)], ramp, tuple((1 - b, 1 - a, k) for a, b, k in reversed(ROUND)), line, lw)


def chamber(g, y, dim, state, t=0.0, fire=0.0, ball=None):
    """One chamber of the cut-open cylinder. state: 'full', 'empty', 'fire'."""
    r = 7.2
    g.poly(rbox(-45, y - r, 3, y + r, 3), "#3a0c18" if dim else "#160510", CUT[0], 1.2)
    g.poly(box(-52, y - 2.2, -44, y + 2.2), STEEL[2 if dim else 4], STEEL[0], 1)
    if state == "full":
        g.solid(rbox(-57, y - 4, -50.5, y + 4, 1.6), COPPER, .8, 1.2, base=2 if dim else 3)
    if state in ("full", "fire") and fire < 1:
        g.poly(rbox(-43, y - r + 1, -14, y + r - 1, 2), "#24242e" if dim else "#33333f")
        q = rnd(71, 60)
        for i in range(26):
            g.dot(-42 + 27 * q[i], y - r + 2 + (2 * r - 4) * q[i + 26], SOOT[1] if i % 2 else "#6a6a78" if not dim else SOOT[4], 1)
    if state == "fire" and fire > 0:
        x1 = lerp(-43, -12 if ball is None else ball - 5, clamp(fire))
        for col, k in ((FIRE[2], 1), (FIRE[3], .8), (FIRE[4], .58), (FIRE[6], .3)):
            pts = [(-44, y - (r - 1) * k)]
            for i in range(7):
                pts.append((lerp(-44, x1, i / 6), y - (r - 1) * k * (1 - .18 * math.sin(i * 2.4 + t * 30))))
            for i in range(6, -1, -1):
                pts.append((lerp(-44, x1, i / 6), y + (r - 1) * k * (1 - .18 * math.sin(i * 1.9 + t * 26))))
            g.poly(pts, col)
    if state == "full" or ball is not None:
        g.solid(oval(-7 if ball is None else ball, y, 6.8), LEAD, 1.4, 2, base=2 if dim else 3)


def colt(g, metal=BLUED, frame=STEEL, brass=BRASS, grip=WOOD, cock=0.0, turn=0.0, trig=0.0, cut=False, state=None, t=0.0, fire=0.0, ball=None, bolt=True):
    """Side view of a cap-and-ball revolver, muzzle to the right, bore on y = 0. cut=True opens it like a drawing.
    turn in degrees: the chamber at angle 0 stands behind the barrel."""
    state = state or ["full"] * 5
    # grip
    g.solid(curve([(-74, 32), (-60, 46), (-62, 64), (-74, 90), (-83, 116), (-90, 130), (-108, 131), (-119, 122), (-112, 102), (-101, 76), (-92, 52), (-86, 38)], 5, True), grip, 3, 5, lw=1.8)
    if cut:  # the mainspring inside it
        b = 7 * cock
        for w, col in ((5.4, BLACK), (3, BRASS[4])):
            g.line(curve([(-78, 42), (-88 + b * .4, 62), (-92 + b, 88), (-100, 118)], 6), col, w)
    # trigger and guard
    with g.at(-32, 48, 1, 24 * trig):
        g.solid([(-3, 0), (4, 0), (2, 10), (-3, 19), (-8, 22), (-5, 12)], frame, 1, 1.6)
    loop = curve([(-54, 48), (-52, 66), (-36, 78), (-18, 71), (-12, 50)], 7)
    g.line(loop, brass[0], 6.6)
    g.line(loop, brass[3], 4)
    g.line([(x - .8, y - 1) for x, y in loop[3:-6]], brass[5], 1)
    # hammer
    with g.at(-70, 34, 1, -46 * cock):
        g.solid([(-7, 4), (7, 4), (7, -18), (13, -26), (13.5, -40), (5, -42), (-2, -49), (-13, -56), (-24, -56), (-17, -46), (-9, -37), (-7, -20)], frame, 1.8, 2.6, lw=1.6)
        for i in range(4):
            g.line([(-21 + i * 4, -55 + i), (-18 + i * 4, -51 + i)], frame[0], 1)
    # frame
    g.solid([(-60, -13), (-52, -17), (-51, 40), (6, 40), (24, 41), (24, 49), (-36, 53), (-74, 52), (-86, 40), (-80, 24), (-64, 14)], frame, 2, 3.4, lw=1.8)
    for x, y in ((-68, 40), (-44, 46), (12, 45)):
        g.solid(oval(x, y, 2.8), brass, .8, 1)
        g.line([(x - 1.6, y - 1), (x + 1.6, y + 1)], brass[0], 1)
    # barrel, its lug and the loading lever
    lying(g, 26, 116, 19, 3.2, metal)
    g.solid([(4, 9), (4, 40), (20, 41), (30, 32), (44, 14), (44, 7), (4, 7)], metal, 2, 3, lw=1.6)
    g.solid(box(9, 13, 16, 23), brass, 1, 1.6)
    g.solid([(108, 7), (118, 7), (118, 22), (112, 24)], metal, 1.4, 2)
    if cut:
        g.poly(box(4, -10, 128, 10), "#0a0c1c")
        g.poly(box(4, -4, 128, 1), BLUED[1])
        for i in range(9):
            g.line([(10 + i * 14, 6), (17 + i * 14, -6)], BLUED[3], 1.4)
        for m in (-1, 1):
            a, b = sorted((m * 6.8, m * 11))
            g.hatch(box(4, a, 128, b), CUT[2], CUT[1], 6, m, 0, 1)
            g.poly(box(4, a, 128, b), None, CUT[0], 1.4)
    else:
        lying(g, 4, 128, 0, 10.5, metal, lw=1.8)
        g.line([(5, -3.4), (127, -3.4)], metal[0], 1)
        g.line([(5, 5), (127, 5)], metal[1], 1)
    g.solid([(118, -11), (122, -17), (125, -17), (125, -11)], brass, .8, 1)
    # cylinder
    ring = [(turn + k * 72, k) for k in range(5)]
    if cut:
        g.hatch(rbox(-50, AXIS - 26, 2, AXIS + 26, 3), CUT[2], CUT[1], 6, 1, 0, 1)
        g.poly(rbox(-50, AXIS - 26, 2, AXIS + 26, 3), None, CUT[0], 1.8)
        g.poly(box(-50, AXIS - 3, 2, AXIS + 3), STEEL[3], STEEL[0], 1)
        for a, k in sorted(ring, key=lambda q: (math.cos(math.radians(q[0])) > .95, math.sin(math.radians(q[0])))):
            c, z = math.cos(math.radians(a)), math.sin(math.radians(a))
            top = c > .95
            if z > -.35 or top:
                chamber(g, AXIS - RING * c, not top, state[k], t, fire if top else 0, ball if top else None)
        # the pawl that pushes the cylinder round, and the bolt that stops it
        up = 11 * cock
        with g.at(-66, 26 - up, 1, 10 - 12 * cock):
            g.solid([(-4, 14), (3, 14), (5, -8), (9, -15), (4, -18), (-2, -10)], brass, 1, 1.4, lw=1.6)
        dy = 0 if bolt else 6
        g.solid([(-28, 42 + dy), (-24, 34 + dy), (-17, 34 + dy), (-14, 42 + dy), (-14, 47), (-28, 47)], brass, 1, 1.4, lw=1.6)
    else:
        for a, k in ring:
            c, z = math.cos(math.radians(a)), math.sin(math.radians(a))
            if z > -.3 or c > .8:
                g.poly(box(-52, AXIS - RING * c - 2, -47, AXIS - RING * c + 2), frame[4], frame[0], 1)
                if state[k] == "full":
                    g.solid(rbox(-57, AXIS - RING * c - 3.6, -51, AXIS - RING * c + 3.6, 1.4), COPPER if metal is not WOOD else WOOD, .8, 1.2)
        lying(g, -49, 2, AXIS, 26, metal, lw=1.8)
        for a, k in ring:  # stop notches run past as it turns
            b = math.radians(a + 36)
            if math.sin(b) > 0.05:
                y = AXIS - 26 * math.cos(b)
                hh = 3.4 * math.sin(b)
                g.poly([(-16, y - hh), (-6, y - hh), (-3, y), (-6, y + hh), (-16, y + hh)], metal[1], metal[0], 1)
        g.line([(-43, AXIS - 25), (-43, AXIS + 25)], metal[1], 1)


def cylinder(g, x, y, r, turn, state=None):
    """The cylinder seen from the front, five chambers."""
    state = state or ["full"] * 5
    with g.at(x, y, r / 60):
        for k in range(5):
            with g.at(0, 0, 1, turn + 36 + k * 72):
                g.poly(box(-7, -64, 7, -54), STEEL[0])
        g.solid(oval(0, 0, 60, n=40), STEEL, 4, 7, lw=2.4)
        g.poly(oval(0, 0, 52, n=36), None, STEEL[2], 1.6)
        for k in range(5):
            a = math.radians(turn + k * 72 - 90)
            cx, cy = 33 * math.cos(a), 33 * math.sin(a)
            g.disc(cx, cy, 16.5, STEEL[1], STEEL[0], 2)
            g.disc(cx + 1, cy + 1.4, 14.5, "#0a0c1c")
            if state[k] == "full":
                g.solid(oval(cx, cy, 12.6), LEAD, 2.4, 3.4, lw=1.4)
                g.disc(cx - 4, cy - 4.6, 2.6, LEAD[5])
            else:
                g.poly(oval(cx, cy, 15.4), None, SOOT[3], 2)
        g.solid(oval(0, 0, 9), BRASS, 2, 3)
        g.line([(-4, -3), (4, 3)], BRASS[0], 2)


def wheel(g, x, y, r, turn, n=8):
    """A ship's wheel."""
    with g.at(x, y, r / 58, turn):
        for k in range(n):
            with g.at(0, 0, 1, k * 360 / n):
                g.solid(rbox(-3, -58, 3, -8, 2), WOOD, 1, 1.6)
                g.solid(rbox(-3.6, -60, 3.6, -46, 3), WOOD, 1, 1.6)
        for rr, col, w in ((41, WOOD[0], 11), (41, WOOD[3], 8), (43.4, WOOD[4], 2), (38, WOOD[2], 2)):
            g.poly(oval(0, 0, rr, n=40), None, col, w)
        for k in range(n):
            a = math.radians(k * 360 / n + 180 / n)
            g.disc(41 * math.cos(a), 41 * math.sin(a), 1.8, BRASS[4], WOOD[0], 1)
        g.solid(oval(0, 0, 12), WOOD, 2, 3)
        g.solid(oval(0, 0, 6.4), BRASS, 1.4, 2)


def pov_colt(g, x, y, aim=0.0, kick=0.0, cocked=0.0, s=1.0, turn=0.0, ramp=BLUED):
    """The revolver as its shooter sees it. (x, y) is where the hammer sits."""
    with g.at(x, y + kick * .5, s, aim):
        # sleeve and hand
        g.solid([(-27, 74), (31, 70), (58, 240), (-34, 240)], ["#0f1b30", "#1d3558", "#2f5486", "#4a79b5", "#7da8dc", "#c2dcf7"], 5, 8, lw=2)
        g.solid(rbox(-31, 66, 36, 82, 6), ["#3d3a2a", "#a59a70", "#d6cda4", "#f3ecd0", "#ffffff", "#ffffff"], 2, 3, lw=1.6)
        for m, w in ((-1, 0), (1, 0)):
            g.solid([(m * 9, 8), (m * 17, 16), (m * 19, 60), (m * 8, 74)], WOOD, 2, 3, lw=1.6)
        with g.at(0, -kick * .6, 1 + kick * .004):
            # barrel
            for a, b, k in ROUND:
                g.poly([(lerp(-8, 8, a), -124), (lerp(-8, 8, b), -124), (lerp(-14, 14, b), -40), (lerp(-14, 14, a), -40)], ramp[k])
            g.poly([(-8, -124), (8, -124), (14, -40), (-14, -40)], None, ramp[0], 1.8)
            g.solid(box(-2, -133, 2, -123), BRASS, .8, 1.2)
            # cylinder
            with g.at(0, -24):
                turned(g, [(-24, 25), (-20, 30), (14, 32), (22, 31)], ramp, lw=1.8)
                for k in range(5):
                    b = math.radians(turn + 36 + k * 72)
                    if math.cos(b) > .1:
                        c = 31 * math.sin(b)
                        g.poly([(c - 4 * math.cos(b), -8), (c + 4 * math.cos(b), -8), (c + 4 * math.cos(b), 3), (c, 8), (c - 4 * math.cos(b), 3)], ramp[1], ramp[0], 1)
            for k in range(5):  # copper caps behind the chambers
                b = math.radians(turn + k * 72 - 90)
                if math.sin(b) < .4:
                    g.solid(oval(20 * math.cos(b), 4 + 15 * math.sin(b), 4), COPPER, 1, 1.4)
            g.solid([(-33, 2), (-29, -9), (-15, -9), (-9, 2), (9, 2), (15, -9), (29, -9), (33, 2), (30, 17), (16, 27), (-16, 27), (-30, 17)], STEEL, 2.4, 4, lw=1.8)
            # hammer
            with g.at(0, 13 + 15 * cocked, 1 + .22 * cocked):
                g.solid([(-5, 12), (5, 12), (5, -10), (10, -18), (9, -27), (-9, -27), (-10, -18), (-5, -10)], STEEL, 1.8, 2.6, lw=1.6)
                for i in range(3):
                    g.line([(-7, -24 + i * 3.4), (7, -24 + i * 3.4)], STEEL[0], 1)
        # thumb and fingers
        g.solid(curve([(20, 24), (34, 26), (40, 44), (35, 68), (12, 74), (8, 58), (14, 40)], 5, True), SKIN, 2.6, 4, lw=1.8)
        for i in range(3):
            g.solid(rbox(-26 + i * 1.5, 26 + i * 14, -6 + i, 39 + i * 14, 6), SKIN, 2, 3, lw=1.6)
        tx, ty = lerp(-18, -6, cocked), lerp(20, -2, cocked)
        g.solid(curve([(tx - 9, 30), (tx - 10, ty + 6), (tx - 2, ty - 5), (tx + 6, ty), (tx + 4, ty + 12), (tx + 2, 32)], 5, True), SKIN, 2, 3, lw=1.6)


def shooter(g, pots, now, shots, t, y=300, bottom=436, s=1.0, scale=0.42, xs=(35, 85, 135, 185, 235), mood="worry"):
    """Five pots on a fence and the revolver in front of them. shots = times of the five shots, pots = who is still there at the start."""
    g.solid(box(-10, y, 280, y + 9), WOOD, 2, 3)
    for x in (12, 60, 110, 160, 210, 258):
        g.solid(box(x - 4, y + 9, x + 4, y + 70), WOOD, 1.4, 2.4)
    nxt = next((i for i, q in enumerate(shots) if t < q), len(shots) - 1)
    for i, x in enumerate(xs):
        if i in pots and t < shots[i]:
            m = "panic" if i == nxt and t > 0 else mood
            matka(g, x + (math.sin(now * 60 + i) * .7 if m == "panic" else 0), y - 40 * scale - 2, scale, m, now + i * .3, (0, .7))
    done = [q for q in shots if t >= q]
    ang = lambda i: math.degrees(math.atan2(xs[i] - 135, bottom - y + 24))
    last = done[-1] if done else -9
    a0 = ang(len(done) - 1) if done else ang(0)
    aim = lerp(a0, ang(nxt), ease((t - last - .06) / .16)) if nxt < len(shots) and t < shots[-1] else a0
    b = t - last
    kick = 26 * math.exp(-b * 9) if b >= 0 else 0
    left = shots[nxt] - t if t < shots[nxt] else 9
    cocked = ease((b - .1) / .1) if left < 9 and b > 0 else 1.0 if left < 9 else 0
    turn = 72 * (len(done) + ease((b - .1) / .1) - 1) if done else 0
    for i, q in enumerate(shots):
        if t >= q and i in pots:
            smash(g, xs[i], y - 18, (t - q) * .9, scale * 1.05, 8 + i, 14)
            burst(g, xs[i], y - 18, t - q, 44, 12, WHITE, .2, i)
    rad = math.radians(aim)
    mx, my = 135 + 136 * s * math.sin(rad), bottom - 136 * s * math.cos(rad)
    if 0 <= b < .07:  # the ball's path
        g.line([(mx, my), (xs[len(done) - 1], y - 18)], WHITE, 2)
    if b >= 0:
        smoke(g, mx, my, b, 10, 12, 34, 30, .9, 5 + len(done))
    pov_colt(g, 135, bottom, aim, kick, cocked, s, turn)
    if b >= 0:
        blast(g, mx, my, b, 34 * s, aim - 90, 2 + len(done))
    return len(done)


def boy(g, t, look=(0, 0), mood="smile", push=0.0):
    """Sam, sixteen, on his first voyage."""
    shirt = ["#1a2440", "#8fa6c8", "#c4d3e8", "#eef4fb", "#ffffff", "#ffffff"]
    g.solid([(-56, 92), (-50, 56), (-22, 44), (22, 44), (50, 56), (56, 92)], shirt, 2, 4, lw=1.8)
    with g.clip([(-56, 92), (-50, 56), (-22, 44), (22, 44), (50, 56), (56, 92)]):
        for i in range(5):
            g.line([(-60, 54 + i * 10), (0, 58 + i * 10), (60, 54 + i * 10)], "#3f6db0", 4)
    face = ["#4a2015", "#c97b50", "#e79a6a", "#ffbe8e", "#ffd7b0", "#fff0dc"]
    g.solid(rbox(-9, 34 + push, 9, 52, 5), face, 1, 2, base=2)
    hair = ["#2b1206", "#5e2c10", "#8a4518", "#b5622a", "#d98a48", "#f3b67c"]
    g.solid(curve([(-34, 4 + push), (-32, -28 + push), (0, -40 + push), (32, -28 + push), (34, 4 + push), (28, 14 + push), (-28, 14 + push)], 5, True), hair, 2, 3)
    for m in (-1, 1):
        g.solid(oval(m * 29, 4 + push, 6, 8), face, 1.4, 2)
    g.solid(rbox(-28, -26 + push, 28, 40 + push, 17), face, 3, 5, lw=1.8)
    g.poly(curve([(-28, -8 + push), (-20, -20 + push), (-8, -12 + push), (4, -22 + push), (16, -13 + push), (28, -8 + push), (27, -28 + push), (-27, -28 + push)], 5, True), hair[2], hair[0], 1.4)
    cap = ["#0a1024", "#16244c", "#223a74", "#3558a6", "#5e86d6", "#a9c6f5"]
    g.solid(curve([(-32, -24 + push), (-36, -40 + push), (-14, -54 + push), (14, -54 + push), (36, -40 + push), (32, -24 + push)], 5, True), cap, 2.4, 4, lw=1.8)
    g.solid(rbox(-32, -29 + push, 32, -19 + push, 3), cap, 1.4, 2, base=2)
    g.solid([(-27, -20 + push), (27, -20 + push), (20, -13 + push), (-20, -13 + push)], ["#05060d", "#0b0f1c", "#151a2c", "#232a42", "#3b4566", "#7181ad"], 1, 1.6)
    lx, ly = look
    wide = mood == "wow"
    for m in (-1, 1):
        r = 9.4 if wide else 8
        g.disc(m * 12, 5 + push, r, WHITE, face[0], 1.6)
        g.disc(m * 12 + lx * 3.4, 5 + push + ly * 3.4, 4.4, "#3a2112")
        g.disc(m * 12 + lx * 3.4 - 1.3, 3.4 + push + ly * 3.4, 1.5, WHITE)
        g.line([(m * 5, -8 + push - 3 * wide), (m * 19, -7 + push - 4 * wide)], hair[1], 2.6)
        for i in range(3):
            g.dot(m * (15 + i * 3), 17 + push + (i % 2) * 2, face[1], 1)
    g.solid(oval(0, 15 + push, 4, 3.6), face, 1, 1.6, base=2)
    if wide:
        g.disc(0, 27 + push, 6, "#5c1010", face[0], 1.6, ry=6.6)
    else:
        g.line(curve([(-9, 26 + push), (0, 30 + push), (11, 24 + push)], 5), face[0], 2.4)


LAND = {  # rough coasts, longitude and latitude
    "north": [(-95, 62), (-78, 62), (-64, 60), (-56, 52), (-66, 45), (-70, 42), (-76, 37), (-81, 31), (-80, 26), (-83, 29), (-95, 30)],
    "south": [(-80, 9), (-72, 12), (-60, 9), (-50, 0), (-35, -6), (-39, -15), (-48, -27), (-58, -38), (-65, -48), (-74, -48), (-71, -20), (-81, -5)],
    "africa": [(-17, 15), (-16, 21), (-9, 31), (-5, 36), (10, 37), (20, 32), (32, 31), (36, 22), (43, 12), (51, 12), (44, 2), (39, -6), (40, -15), (35, -22), (32, -28), (26, -34), (18, -34), (12, -18), (13, -5), (9, 3), (5, 5), (-8, 5), (-14, 10)],
    "madagascar": [(49, -13), (50, -17), (47, -25), (44, -22), (44, -17)],
    "europe": [(-9, 37), (-9, 43), (-1, 44), (-4, 48), (3, 51), (8, 54), (8, 57), (12, 56), (20, 55), (30, 62), (62, 62), (62, 45), (50, 45), (40, 43), (28, 41), (24, 36), (18, 40), (12, 44), (16, 38), (9, 44), (3, 42), (-5, 36)],
    "britain": [(-5, 50), (1, 51), (-2, 55), (-5, 58), (-6, 55), (-3, 53)],
    "asia": [(60, 62), (112, 62), (112, 20), (105, 10), (100, 14), (99, 8), (97, 16), (92, 21), (88, 21.5), (80, 15), (80, 10), (77, 8), (73, 16), (72, 21), (66, 25), (57, 26), (50, 30), (56, 25), (59, 22), (52, 16), (43, 13), (35, 28), (36, 36), (28, 41), (40, 43), (50, 45), (60, 45)],
    "lanka": [(80, 9), (82, 7), (80.5, 6)],
}


def spot(lon, lat):
    """Longitude and latitude to a place on the map picture."""
    return (lon + 92) * 1.36, 86 + (62 - lat) * 2.5


def worldmap(g):
    g.sky(("#e9cf96", "#dfc083", "#cfa968"))
    for i in range(7):
        g.line([(0, 90 + i * 45), (270, 90 + i * 45)], "#cfae72", 1)
        g.line([(i * 45, 60), (i * 45, 400)], "#cfae72", 1)
    for pts in LAND.values():
        q = curve([spot(a, b) for a, b in pts], 3, True)
        g.poly([(x + 2, y + 3) for x, y in q], "#a9814a")
        g.solid(q, ["#5b3216", "#9a6a34", "#b98748", "#cc9c58", "#e4bd7c", "#f6dba6"], 1.6, 2.4, lw=1.2)
    with g.at(38, 330):  # compass
        for k in range(8):
            with g.at(0, 0, 1, k * 45):
                g.poly([(0, -22 if k % 2 == 0 else -13), (4, -4), (-4, -4)], "#8a2f24" if k == 0 else "#5b3216")
        g.disc(0, 0, 4, "#e9cf96", "#5b3216", 1.4)


def brig(g, x, y, s, t):
    """A small two-masted ship."""
    with g.at(x, y + 1.4 * math.sin(t * 6), s, 4 * math.sin(t * 4)):
        sail = ["#4a3a22", "#bca678", "#e2d2a6", "#fbf1d2", "#ffffff", "#ffffff"]
        for mx in (-9, 10):
            g.line([(mx, 6), (mx, -40)], WOOD[1], 2)
            for yy, w, h in ((-36, 7, 9), (-26, 9, 11), (-13, 11, 14)):
                b = 2.5 + math.sin(t * 5 + mx)
                g.solid([(mx - w, yy), (mx + w, yy), (mx + w + b, yy + h), (mx - w + b, yy + h)], sail, 1, 2, lw=1)
        g.solid([(-26, 2), (26, 2), (34, -4), (22, 15), (-20, 15)], WOOD, 1.6, 3, lw=1.4)
        g.line([(-25, 6), (27, 6)], CREAM, 1.6)
        g.poly([(10, -44), (22, -41), (10, -37)], RED)


def deck(t, T, s=1.06):
    """On board: evening sky, sea, planks and railing, all rolling gently."""
    roll = 2.4 * math.sin(T * 1.7)
    g = G()
    g.sky(("#2a1b52", "#7b2f6b", "#d9605a", "#ffa552", "#ffe08a"), 0, 250)
    g.cam(135, 240, s, roll)
    g.disc(70, 226, 30, "#fff0b0")
    g.poly(box(-60, 244, 330, 330), "#1f4f7a")
    for i in range(9):  # sea
        y = 250 + i * 9
        for j in range(8):
            x = (j * 47 + i * 23 + t * (16 + i * 4)) % 380 - 60
            g.line([(x, y), (x + 15 + i * 2, y)], "#ffd08a" if (i + j) % 3 == 0 and i < 5 else "#3f86b5", 1.6)
    g.poly(box(-60, 318, 330, 520), "#6a3a20")  # deck
    for i in range(7):
        g.line([(-60, 326 + i * 26), (330, 326 + i * 26)], "#4b2615", 2)
    for x in (-10, 44, 98, 152, 206, 260):  # railing
        g.solid(box(x - 4, 262, x + 4, 330), WOOD, 1.4, 2)
    g.solid(box(-60, 252, 330, 264), WOOD, 2, 3)
    return g


def endcard(t, T, sub, words):
    """The next pot takes its place and asks its question."""
    g = G()
    g.cam(135, 240)
    field(g, 330, (60, 296))
    post(g, 135, 372, 120, 12)
    q = rnd(3, 60)
    for i in range(16):  # what is left of the last one
        with g.at(40 + q[i] * 190, 438 + q[i + 16] * 26, 0.7 + .5 * q[i + 32], 360 * q[i + 40]):
            g.solid([(-9, -5), (2, -9), (10, -2), (4, 8), (-6, 6)], CLAY, 1.6, 2.4)
    y = 306 - 280 * (1 - ease_out(t / 0.28))
    matka(g, 135, y, 1.16, "worry", T, (0.1, 0.9 if (t % 1.0) < .6 else -.4))
    if t > 0.55:  # speech bubble
        k = ease_out((t - 0.55) / 0.14)
        m = text_mask(words, 17)
        w, h = (m.width + 16) * k, 26 * k
        x0, y0 = 150 - w / 2, 214 - h / 2
        for grow, col in ((2, BLACK), (0, WHITE)):
            g.d.rectangle([x0 - grow, y0 - grow, x0 + w + grow, y0 + h + grow], fill=rgb(col))
            g.d.polygon([(138 - grow, y0 + h - 1), (154 + grow, y0 + h - 1), (142, y0 + h + 9 + grow * 1.6)], fill=rgb(col))
        if k > .95:
            g.stamp_mask(m, x0 + 8, y0 + 4, BLACK)
    plate(g, t - 0.12, "कल शाम 7:30", W / 2, 104, 34, YELLOW, BLACK, sub=sub)
    return g.im


PAPER = ["#4a3a22", "#b59c6a", "#dcc793", "#f3e4b8", "#fff6da", "#ffffff"]


def tail(g, n=1.0):
    """The twisted paper end that is bitten off, n times as long as usual."""
    g.solid([(x, y * n) for x, y in ((-9, 0), (-4, -13), (-10, -30), (-3, -27), (0, -34), (4, -27), (10, -31), (4, -13), (9, 0))], PAPER, 1.6, 2.4, lw=1.6)
    g.line([(-5, -12 * n), (5, -12 * n)], "#8a2f24", 2.4)


def cartridge(g, cut=False, torn=0.0, grease=False, t=0.0, reach=1.0):
    """A paper cartridge standing up: powder above, bullet below, the paper twisted shut at the top. torn 0..1 bites the top off."""
    paper = PAPER
    if torn < 1:
        with g.at(0, -52 - 60 * torn, 1, 50 * torn):
            tail(g, reach)
    top = -52 if torn <= 0 else -46
    prof = [(top, 9 if torn <= 0 else 14), (top + 8, 14.5), (30, 14.5), (34, 15), (66, 15), (72, 12)]
    turned(g, prof, paper, lw=1.8)
    if torn > 0:
        g.poly([(-14, -46), (-10, -52), (-6, -45), (-1, -53), (4, -46), (9, -51), (14, -45), (14, -41), (-14, -41)], paper[3], paper[0], 1.4)
    if cut:
        g.poly(rbox(-11, -40, 11, 28, 4), "#26262f", paper[0], 1.4)
        q = rnd(72, 160)
        for i in range(75):
            g.dot(-10 + 20 * q[i], -38 + 64 * q[i + 80], "#6a6a78" if i % 3 else "#8f8f9c", 1)
        g.solid(curve([(-10.5, 66), (-10.5, 48), (-7, 38), (0, 33), (7, 38), (10.5, 48), (10.5, 66)], 5), LEAD, 1.8, 3, lw=1.6)
        for y in (54, 60):
            g.line([(-10, y), (10, y)], LEAD[1], 1.4)
    else:
        g.line([(-14.5, 31), (14.5, 31)], paper[1], 1.4)
    if grease:
        for i, (x, ln) in enumerate(((-11, 15), (-5, 22), (2, 14), (8, 20), (12, 11))):
            d = 3 * math.sin(t * 3 + i)
            g.poly(rbox(x - 3, 40, x + 3, 40 + ln + d + 6, 3), "#ffd86b", "#8a5a10", 1.2)
            g.dot(x - 1, 44, WHITE, 1)


def fort(g, y, col, lit=None, t=0.0):
    """A red fort on the skyline: walls, two gate towers, domes. Screen-wide silhouette."""
    g.poly(box(-20, y, 290, y + 260), col)
    for i in range(24):
        g.poly([(-18 + i * 13, y), (-18 + i * 13, y - 6), (-14 + i * 13, y - 9), (-10 + i * 13, y - 6), (-10 + i * 13, y)], col)
    for x in (92, 178):
        g.poly(box(x - 17, y - 56, x + 17, y + 10), col)
        g.poly(box(x - 21, y - 60, x + 21, y - 53), col)
        g.poly(curve([(x - 14, y - 60), (x - 15, y - 72), (x, y - 90), (x + 15, y - 72), (x + 14, y - 60)], 5), col)
        g.line([(x, y - 88), (x, y - 100)], col, 2)
        for m in (-1, 1):
            g.poly(curve([(x + m * 18 - 5, y - 60), (x + m * 18 - 5, y - 66), (x + m * 18, y - 72), (x + m * 18 + 5, y - 66), (x + m * 18 + 5, y - 60)], 4), col)
    g.poly(box(109, y - 40, 161, y + 10), col)
    for i in range(5):
        x = 114.5 + i * 10.3
        g.poly(curve([(x - 3.6, y - 40), (x - 4, y - 46), (x, y - 51), (x + 4, y - 46), (x + 3.6, y - 40)], 4), col)
    if lit:
        g.poly(curve([(122, y + 14), (122, y - 14), (135, y - 28), (148, y - 14), (148, y + 14)], 5), lit)
        for x in (92, 178):
            for yy in (-42, -22):
                if (int(t * 9) + x + yy) % 5:
                    g.poly(box(x - 3, y + yy, x + 3, y + yy + 9), lit)


# ---------- the muzzle-loading rifle and the men of 1857 ----------
def enfield(g, cock=1.0, trig=0.0, wood=WOOD, metal=STEEL, ramrod=True, col=None):
    """Long muzzle-loading rifle lying flat, muzzle to the right. Bore on y = 0. col draws it as a flat silhouette."""
    stock = [(-60, -9), (-76, -7), (-96, 2), (-168, 14), (-172, 20), (-168, 52), (-160, 54), (-104, 30), (-78, 20), (-60, 15), (-20, 12), (140, 10), (158, 6), (158, 0), (-60, 0)]
    if col:
        g.poly(stock, col)
        g.poly(box(-52, -5, 190, 4), col)
        g.line(curve([(-64, 16), (-56, 28), (-40, 28), (-34, 14)], 5), col, 3)
        return
    g.solid(stock, wood, 2.4, 4, lw=1.8)
    g.solid([(-168, 12), (-172, 20), (-168, 52), (-162, 54), (-165, 20)], BRASS, 1, 2, lw=1.4)
    if ramrod:
        lying(g, 100, 186, 8, 1.8, metal, lw=1)
    lying(g, -52, 190, 0, 5.4, metal, lw=1.6)
    for x in (4, 66, 126):
        g.solid(box(x, -7, x + 7, 13), BRASS, 1.2, 2, lw=1.4)
    g.solid([(182, -6), (186, -11), (189, -11), (189, -6)], metal, .6, 1, lw=1)
    g.solid([(-22, -6), (-20, -12), (-6, -9), (-6, -6)], metal, .8, 1, lw=1.2)
    loop = curve([(-66, 17), (-60, 29), (-44, 30), (-36, 14)], 6)
    g.line(loop, BRASS[0], 5)
    g.line(loop, BRASS[3], 2.8)
    with g.at(-52, 14, 1, 20 * trig):
        g.line(curve([(0, 0), (1, 6), (-3, 11)], 4), metal[0], 4)
        g.line(curve([(0, 0), (1, 6), (-3, 11)], 4), metal[4], 2)
    g.solid([(-74, -3), (-62, -7), (-34, -6), (-30, 2), (-36, 9), (-64, 9), (-76, 4)], metal, 1.4, 2, lw=1.4)
    g.solid(box(-46, -10, -39, -4), metal, .8, 1, lw=1.2)
    with g.at(-52, 1, 1, -50 * cock):
        g.solid([(-4, 4), (4, 4), (4, -7), (11, -13), (11, -18), (3, -17), (-3, -21), (-12, -25), (-9, -18), (-5, -10)], metal, 1.2, 1.8, lw=1.4)
    g.solid(oval(-52, 1, 2.6), BRASS, .6, 1, lw=1)


BROWN = ["#2a120b", "#5e3220", "#8a4d30", "#b06b43", "#cf8a5c", "#edb384"]
REDCOAT = ["#2a0613", "#7c1224", "#a81a2b", "#cf2a34", "#f0564c", "#ff9c86"]
INK = ["#0e0806", "#1c100b", "#2c1a12", "#42281a", "#5f3c28", "#85583c"]


def sepoy(g, t, look=(0, 0), beard=False, tilak=False, brow=1.0, skin=BROWN, push=0.0):
    """A soldier of the Bengal army, 1857."""
    g.solid([(-60, 96), (-54, 58), (-24, 44), (24, 44), (54, 58), (60, 96)], REDCOAT, 2.4, 4, lw=1.8)
    with g.clip([(-60, 96), (-54, 58), (-24, 44), (24, 44), (54, 58), (60, 96)]):
        for m in (-1, 1):
            g.line([(m * 44, 40), (-m * 34, 110)], "#8f97ad", 10)
            g.line([(m * 44, 39), (-m * 34, 109)], CREAM, 8)
        g.solid(oval(4, 77, 6), BRASS, 1.4, 2)
    g.solid(rbox(-13, 32, 13, 52, 5), skin, 1, 2, base=2)
    g.solid(rbox(-21, 43, 21, 52, 3), ["#0a1024", "#16244c", "#223a74", "#3558a6", "#5e86d6", "#a9c6f5"], 1, 2)
    for m in (-1, 1):
        g.solid(oval(m * 29, 4 + push, 6, 8), skin, 1.4, 2)
    g.solid(rbox(-28, -28 + push, 28, 38 + push, 16), skin, 3, 5, lw=1.8)
    if beard:
        g.solid(curve([(-28, 4 + push), (-27, 26 + push), (-14, 43 + push), (0, 47 + push), (14, 43 + push), (27, 26 + push), (28, 4 + push), (21, 16 + push), (10, 18 + push), (0, 16 + push), (-10, 18 + push), (-21, 16 + push)], 5, True), INK, 2, 3)
    cap = ["#070b18", "#111a33", "#1b294f", "#283c70", "#405a9a", "#7e98cf"]
    g.solid(curve([(-31, -19 + push), (-33, -36 + push), (-18, -47 + push), (18, -47 + push), (33, -36 + push), (31, -19 + push)], 5, True), cap, 2.4, 4, lw=1.8)
    g.solid(box(-31, -27 + push, 31, -18 + push), ["#4a1016", "#8f1c28", "#b8252f", "#de4038", "#ff7a5c", "#ffc09a"], 1.2, 2)
    if tilak:
        g.poly([(-2.4, -16 + push), (2.4, -16 + push), (1.6, -5 + push), (-1.6, -5 + push)], "#ffb02e", "#a3360f", 1)
    lx, ly = look
    for m in (-1, 1):
        g.disc(m * 12, 3 + push, 6.8, WHITE, skin[0], 1.6, ry=5.6)
        g.disc(m * 12 + lx * 3, 3 + push + ly * 2.4, 3.6, "#22120a")
        g.dot(m * 12 + lx * 3 - 1, 1.6 + push + ly * 2.4, WHITE, 1)
        g.line([(m * 4, -6 + push + 3 * brow), (m * 20, -9 + push - 1 * brow)], INK[1], 3.4)
    g.solid(curve([(0, 2 + push), (-5, 14 + push), (0, 17 + push), (5, 14 + push)], 4, True), skin, 1, 1.6, base=3)
    for m in (-1, 1):
        g.solid(curve([(0, 18 + push), (m * 10, 17 + push), (m * 22, 20 + push), (m * 31, 11 + push), (m * 25, 26 + push), (m * 11, 26 + push)], 4, True), INK, 1.2, 2, lw=1.4)
    g.line([(-7, 30 + push), (7, 30 + push)], skin[0], 2.4)


def minie(g, swell=0.0, turn=None, xray=True, fire=0.0, t=0.0):
    """Hollow-based rifle bullet, nose up. swell 0..1 spreads its skirt from 50 to 61 units."""
    f = lambda y: 50 + 11 * swell * seg(y, -20, 55)
    prof = [(-96, 3), (-86, 17), (-68, 31), (-46, 42), (-20, 50)] + [(y, f(y)) for y in (0, 20, 38)] + [(41, f(41) - 3), (46, f(46) - 3)] + [(49, f(49)), (72, f(72))]
    turned(g, prof, LEAD, lw=2)
    if turn is not None:
        spiral(g, prof, 4, 72, turn, 6, 25, 0.62, LEAD[1], LEAD[5])
    if xray:
        w = 33 + 12 * swell
        cav = [(-w, 73), (-w * .55, 30), (-8, 4), (8, 4), (w * .55, 30), (w, 73)]
        g.poly(cav, "#0c0d16", LEAD[0], 2)
        if fire > 0:
            for col, k in ((FIRE[2], 1), (FIRE[3], .8), (FIRE[4], .6), (FIRE[6], .36)):
                g.poly([(-w * k + 2, 73), (-w * .5 * k, 73 - 40 * fire * k), (-5 * k + 3 * math.sin(t * 40), 73 - 66 * fire * k), (6 * k, 73 - 60 * fire * k), (w * .5 * k, 73 - 38 * fire * k), (w * k - 2, 73)], col)


def mouth(g, open_, t=0.0, skin=BROWN, clench=0.0, prop=None):
    """The lower half of a face, very close: nose, moustache, lips, teeth. Origin in the middle of the lips.
    prop() draws what is between the teeth."""
    g.poly(box(-200, -300, 200, 300), skin[3])
    for m in (-1, 1):  # cheeks in shadow
        g.poly(curve([(m * 96, -300), (m * 84, -120), (m * 104, 0), (m * 84, 110), (m * 40, 190), (m * 60, 300), (m * 220, 300), (m * 220, -300)], 6), skin[2])
        g.poly(curve([(m * 120, -300), (m * 112, -110), (m * 126, 10), (m * 104, 130), (m * 70, 300), (m * 220, 300), (m * 220, -300)], 6), skin[1])
    g.poly(oval(-6, 128, 46, 24), skin[4])
    g.line(curve([(-30, 158), (0, 168), (30, 158)], 6), skin[2], 4)
    q = rnd(91, 160)
    for i in range(70):  # stubble
        x, y = -90 + 180 * q[i], 70 + 110 * q[i + 80]
        g.dot(x, y, skin[1], 1)
    h = 8 + 34 * open_
    lip = ["#3a120e", "#6e2c22", "#93422f", "#b65b41", "#d9805f", "#f2ad88"]
    g.solid(curve([(-78, 0), (-52, -h - 6), (-18, -h - 13), (0, -h - 8), (18, -h - 13), (52, -h - 6), (78, 0), (54, h + 13), (0, h + 20), (-54, h + 13)], 6, True), lip, 3, 5, lw=2.4)
    hole = curve([(-66, 0), (-46, -h + 2), (0, -h - 1), (46, -h + 2), (66, 0), (46, h), (0, h + 4), (-46, h)], 6, True)
    g.poly(hole, "#2a070b", "#1a0406", 2)
    with g.clip(hole):
        if open_ > .3:
            g.poly(oval(0, h + 4, 40, 20), "#a8343c")
            g.poly(oval(-4, h + 1, 28, 11), "#cf5a5a")
        if prop:
            prop()
        jit = clench * math.sin(t * 60)
        for i in range(-4, 5):
            w = 14.6
            k = 1 - abs(i) * .07
            for up in (True, False):
                y0 = -h - 6 if up else h + 9
                y1 = (-h + 19 * k + jit) if up else (h - 15 * k + jit)
                if clench:
                    y1 = -1.4 if up else 1.4
                a, b = min(y0, y1), max(y0, y1)
                g.solid(rbox(i * w - 7, a, i * w + 7, b, 3), ["#5a4030", "#b8a888", "#ded2b4", "#f8f1dc", "#ffffff", "#ffffff"], 1.6, 2.4, lw=1.6)
    if prop:
        with g.clip(hole, invert=True):
            prop()
    nose = [skin[1]] + skin[1:]
    g.solid(curve([(-20, -170), (-26, -112), (-44, -88), (-30, -68), (0, -62), (30, -68), (44, -88), (26, -112), (20, -170)], 6, True), nose, 4, 7, lw=2)
    for m in (-1, 1):
        g.poly(oval(m * 17, -74, 9, 5), "#2a0f0a")
    for m in (-1, 1):  # moustache
        g.solid(curve([(0, -h - 38), (m * 34, -h - 42), (m * 74, -h - 24), (m * 104, -h - 44), (m * 116, -h - 70), (m * 122, -h - 38), (m * 96, -h - 4), (m * 54, -h - 6), (m * 18, -h - 12), (0, -h - 18)], 6, True), INK, 4, 6, lw=2.4)
        for i in range(5):
            g.line([(m * (12 + i * 16), -h - 34 + i * 2), (m * (26 + i * 17), -h - 16 + i * 2)], INK[4], 1.6)


# ---------- fire, powder kegs, marching men, a needle ----------
def flame(g, x, y, s, t, seed=0):
    """One lick of fire standing on (x, y)."""
    with g.at(x, y, s):
        for k, col in ((1, FIRE[1]), (.82, FIRE[2]), (.62, FIRE[3]), (.42, FIRE[4]), (.22, FIRE[6])):
            w, h = 4 * math.sin(t * 13 + seed) * k, (31 + 5 * math.sin(t * 17 + seed * 2)) * k
            g.poly(curve([(0, 3 * k), (-10 * k, -3 * k), (-9 * k, -12 * k), (-3 * k + w * .4, -18 * k), (w, -h), (4 * k + w * .5, -17 * k), (10 * k, -11 * k), (9 * k, -2 * k)], 4, True), col)


def keg(g, x, y, s, hi, en):
    """A powder keg with a paper tag."""
    with g.at(x, y, s):
        turned(g, [(-52, 37), (-34, 43), (-12, 46), (12, 46), (34, 43), (52, 37)], WOOD, lw=2)
        for a in (-.7, -.35, .05, .45, .78):  # staves
            g.line([(37 * a, -51), (46 * a, -10), (46 * a, 10), (37 * a, 51)], WOOD[1], 1.2)
        for yy, r in ((-40, 41.5), (32, 44)):
            turned(g, [(yy, r), (yy + 9, r + 1)], BLUED, lw=1.6)
        a, b = text_mask(hi, 16), text_mask(en, 1)
        px, py = g.p(0, -1)
        w = max(a.width, b.width) + 12
        g.d.rectangle([px - w / 2 - 1, py - 18, px + w / 2 + 1, py + 18], fill=rgb(PAPER[0]))
        g.d.rectangle([px - w / 2, py - 17, px + w / 2, py + 17], fill=rgb(PAPER[4]))
        g.stamp_mask(a, px - a.width / 2, py - 15, BLACK)
        g.stamp_mask(b, px - b.width / 2, py + 7, "#8a2f24")


def marcher(g, x, y, s, t, col):
    """A man with a rifle on his shoulder, as a flat dark shape. Walks to the left."""
    st = math.sin(t * 8)
    with g.at(x, y - 1.6 * abs(st), s):
        for m in (-1, 1):
            g.line([(m * 2, -20), (m * 2 - 7 * m * st, -9), (m * 2 - 10 * m * st + 2, 2)], col, 5.4)
        g.poly(rbox(-8, -47, 7, -17, 3), col)
        g.disc(-1, -53, 6.4, col)
        g.poly(rbox(-9, -62, 7, -55, 2.6), col)
        g.line([(-9, -28), (9, -78)], col, 2.8)
        g.line([(9, -78), (13, -90)], col, 1.4)
        g.line([(2, -42), (-9, -30)], col, 4.4)


def needle(g, gleam=0.5):
    """A sewing needle standing up, eye at the top, point at y = 150. gleam 0..1 runs along it."""
    prof = [(-152, 2.4), (-147, 6.4), (-128, 7.6), (-104, 7), (60, 5.6), (120, 3), (150, .6)]
    turned(g, prof, STEEL, lw=1.6)
    g.poly(oval(0, -130, 3, 11), "#0a0c1c", STEEL[1], 1.2)
    y = lerp(-150, 150, gleam)
    with g.clip([(-r, y_) for y_, r in prof] + [(r, y_) for y_, r in reversed(prof)]):
        g.line([(-12, y + 9), (12, y - 9)], WHITE, 3)


# ---------- 1866: the needle gun and the two armies ----------
PRUSSIAN = ["#05081a", "#101a3e", "#1c2c60", "#2c4488", "#4c6cb8", "#8fb0e8"]
AUSTRIAN = ["#3a3648", "#9a96ac", "#c6c2d2", "#ecebf2", "#ffffff", "#ffffff"]
LEATHER = ["#040408", "#0e0f18", "#1a1c28", "#2a2d3c", "#4a5066", "#8d96b0"]
BOARD = ["#2b1d12", "#6e5236", "#94714c", "#b89467", "#d8bb8d", "#f0dcb4"]


def acorn(g):
    """Its bullet, sitting in a cardboard cup."""
    g.solid(curve([(30, -7), (40, -7.6), (49, -5), (54, 0), (49, 5), (40, 7.6), (30, 7)], 5, True), LEAD, 1.4, 2.2, lw=1)
    g.solid([(25, -9.4), (38, -9.4), (35, -5), (33, 0), (35, 5), (38, 9.4), (25, 9.4)], BOARD, 1, 1.6, lw=1)


def dround(g, x=0.0):
    """The needle gun's cartridge lying down, base at x: paper, powder, then the cap in the cup, then the bullet."""
    with g.at(x, 0):
        acorn(g)
        g.solid(box(0, -9.4, 27, 9.4), PAPER, 1.2, 2, lw=1)
        g.poly(box(1.6, -7.8, 25, 7.8), "#26262f")
        near = g.s > 3.6
        q = rnd(76, 300)
        for i in range(130 if near else 36):
            g.dot(2.6 + 21 * q[i], -7 + 14 * q[i + 150], "#70707e" if i % 3 else "#a3a3b4", 2 + i % 2 if near else 1)
        g.solid(box(24.4, -3, 28.4, 3), COPPER, .8, 1, lw=1)


def dreyse(g, lift=0.0, pull=0.0, trig=0.0, pin=0.0, cut=False, glow=False, load=None, t=0.0):
    """The Prussian needle gun, muzzle to the right, bore on y = 0. lift and pull work the bolt, pin drives the needle forward.
    load is where the cartridge lies (0 = in the chamber), None for no cartridge. cut=True opens the gun like a drawing."""
    g.solid([(-88, 3), (-108, 8), (-186, 22), (-194, 28), (-188, 66), (-178, 68), (-124, 42), (-100, 32), (-72, 22), (150, 16), (172, 9), (172, 2)], WOOD, 2.6, 4, lw=1.8)
    g.solid([(-186, 22), (-194, 28), (-188, 66), (-181, 67), (-187, 31)], BRASS, 1, 1.6, lw=1.4)
    loop = curve([(-66, 24), (-60, 38), (-42, 39), (-32, 22)], 6)
    g.line(loop, BRASS[0], 5.4)
    g.line(loop, BRASS[3], 3)
    with g.at(-50, 20, 1, 22 * trig):
        g.line(curve([(0, 0), (2, 8), (-3, 14)], 4), STEEL[0], 4.4)
        g.line(curve([(0, 0), (2, 8), (-3, 14)], 4), STEEL[4], 2.2)
    back = -44 * pull
    if not cut:
        lying(g, 126, 226, 11, 1.7, STEEL, lw=1)
        lying(g, 2, 232, 0, 8.4, BLUED, lw=1.6, r1=6.6)
        for x in (52, 118):
            g.solid(box(x, -9.6, x + 7, 17), BRASS, 1.2, 2, lw=1.4)
        g.solid([(222, -6), (227, -13), (230, -13), (230, -6)], STEEL, .6, 1, lw=1)
        g.solid([(16, -8), (18, -15), (28, -12), (30, -8)], STEEL, .8, 1, lw=1.2)
        lying(g, -100 + back, -80, 0, 7, STEEL, lw=1.4)
        g.solid(rbox(-107 + back, -6, -99 + back, 6, 2.4), BRASS, 1, 1.4, lw=1.2)
        lying(g, -86, 8, 0, 12, STEEL, lw=1.8)
        hole = box(-80, -9.6, -3, 3)
        g.poly(hole, "#0a0c1c", STEEL[0], 1.4)
        with g.clip(hole):
            if load is not None:
                with g.at(0, -3, .9):
                    dround(g, load)
            lying(g, -120 + back, -4 + back, -1, 9, ["#1a1d33", "#5a6b92", "#8296bd", "#a9bbd8", "#d4e1f0", "#ffffff"], lw=1.2)
            g.line([(-10 + back, -9), (-10 + back, 4)], STEEL[1], 1.4)
        a = math.radians(lerp(58, -88, lift))
        hx, hy = -32 + back, 27 * math.sin(a)
        g.line([(hx, -3), (hx + 5 * math.cos(a), hy)], STEEL[0], 7.4)
        g.line([(hx, -3), (hx + 5 * math.cos(a), hy)], STEEL[4], 4.4)
        g.solid(oval(hx + 6 * math.cos(a), hy + (4 if hy > 0 else -4), 6.4), STEEL, 1.4, 2.2, lw=1.6)
        return
    # ---- opened: barrel walls red, bolt blue, needle bright
    g.poly(box(-4, -10, 236, 10), "#0a0c1c")
    for i in range(12):
        g.line([(58 + i * 15, 9), (66 + i * 15, -9)], BLUED[3], 1.4)
    for y0, y1 in ((-19, -10), (10, 19)):
        g.hatch(box(-4, y0, 236, y1), CUT[2], CUT[1], 6, 1, 0, 1)
        g.poly(box(-4, y0, 236, y1), None, CUT[0], 1.4)
    if load is not None:
        dround(g, load)
    for y0, y1 in ((-20, -15), (15, 20)):
        g.solid(box(-92, y0, 0, y1), STEEL, 1, 1.4, lw=1.4)
    with g.at(back, 0):
        g.poly(box(-92, -15, -2, 15), "#10152b")
        for m in (-1, 1):
            y0, y1 = sorted((m * 5.4, m * 14.6))
            g.hatch(box(-92, y0, -12, y1), "#3f5a92", "#27396a", 6, -1, 0, 1)
            g.poly(box(-92, y0, -12, y1), None, STEEL[0], 1.4)
            g.solid([(-13, m * 14.6), (-2, m * 14.6), (3, m * 9.6), (-7, m * 7.6), (-13, m * 7.6)], STEEL, 1, 1.6, lw=1.2)
        g.solid(box(-16, -5.4, -11, 5.4), BRASS, .8, 1, lw=1)
        xs = -56 + 28 * pin
        n = 9
        g.line([(lerp(-90, xs, i / n), 4 * (1 if i % 2 else -1)) for i in range(n + 1)], BLACK, 3.2)
        g.line([(lerp(-90, xs, i / n), 4 * (1 if i % 2 else -1)) for i in range(n + 1)], BRASS[4], 1.6)
        tip = xs + 53
        col = (YELLOW if int(t * 8) % 2 else WHITE) if glow else STEEL[5]
        g.poly([(xs + 6, -1.9), (tip - 5, -1.9), (tip, 0), (tip - 5, 1.9), (xs + 6, 1.9)], col, BLACK, 1)
        g.solid(rbox(xs - 2, -4.6, xs + 9, 4.6, 1.4), BRASS, 1, 1.4, lw=1.2)


def spike(g, push=0.0):
    """Prussian helmet from the front."""
    g.solid(curve([(-31, -22 + push), (-32, -42 + push), (-20, -58 + push), (0, -63 + push), (20, -58 + push), (32, -42 + push), (31, -22 + push)], 6, True), LEATHER, 3, 5, lw=1.8)
    g.solid([(-4, -62 + push), (0, -90 + push), (4, -62 + push)], BRASS, 1, 1.4, lw=1.4)
    g.solid(rbox(-9, -66 + push, 9, -60 + push, 2), BRASS, 1, 1.4, lw=1.4)
    g.solid([(0, -34 + push), (-17, -50 + push), (-13, -36 + push), (-18, -32 + push), (-6, -27 + push), (0, -23 + push), (6, -27 + push), (18, -32 + push), (13, -36 + push), (17, -50 + push)], BRASS, 1.2, 2, lw=1.4)
    g.solid([(-33, -25 + push), (33, -25 + push), (27, -17 + push), (-27, -17 + push)], LEATHER, 1.4, 2, lw=1.6)
    g.line([(-31, -24 + push), (31, -24 + push)], BRASS[4], 1.6)


def prone(g, t, kick=0.0, soot=False, look=0.0, bolt=(0.0, 0.0), hop=0.0):
    """A Prussian lying in the grass with his needle gun, from the side, facing right. The ground is y = 0."""
    g.solid(curve([(4, -40), (-40, -42), (-92, -30), (-150, -20), (-250, -14), (-250, 8), (4, 8)], 5, True), PRUSSIAN, 3, 5, lw=2)
    g.solid([(-96, -30), (-150, -20), (-250, -14), (-250, 8), (-104, 8)], ["#0a0b14", "#23263a", "#383d56", "#525a78", "#7d87a8", "#b4bdd6"], 3, 5, lw=2)
    g.line([(-14, -38), (-22, 4)], CREAM, 6)
    with g.at(120 - kick, -34, .61):
        dreyse(g, *bolt, trig=1.0 if kick > 1 else 0)
    face = ["#17120f", "#2a2320", "#3b332f", "#4c433e", "#645a54", "#8a7f78"] if soot else ["#3a1512", "#a8432c", "#d0603e", "#ee8a5c", "#ffb184", "#ffd9ab"]
    with g.at(-kick * .7, 0):
        g.solid([(2, -40), (22, -36), (18, -20), (-8, -20)], PRUSSIAN, 1.4, 2, lw=1.6)
        g.solid(curve([(2, -78), (34, -80), (41, -68), (45, -62), (54, -53), (45, -48), (44, -40), (34, -31), (12, -32), (0, -44)], 4, True), face, 2.4, 4, lw=1.8)
        g.solid(oval(10, -58, 5, 7), face, 1, 1.6, lw=1.4)
        g.disc(35, -64, 5.4, WHITE, face[0], 1.6)
        g.disc(36.6 + look, -63.6, 2.4, BLACK)
        if not soot:
            g.line([(28, -72), (42, -71)], INK[1], 3)
        g.solid(curve([(47, -48), (38, -50), (24, -44), (12, -48), (18, -38), (32, -37), (44, -41)], 4, True), INK if not soot else SOOT, 1.4, 2, lw=1.4)
        with g.at(18, -80 - hop, 1, -.8 * hop):  # helmet
            g.solid([(-19, 3), (-31, 15), (-14, 11)], LEATHER, 1.4, 2, lw=1.6)
            g.solid(curve([(-20, 5), (-19, -12), (-6, -25), (10, -25), (23, -12), (25, 5)], 6, True), LEATHER, 2.4, 4, lw=1.8)
            g.solid([(21, -2), (41, 6), (22, 7)], LEATHER, 1.4, 2, lw=1.6)
            g.solid([(-3, -24), (2, -52), (7, -24)], BRASS, 1, 1.4, lw=1.4)
            g.solid(box(-6, -27, 10, -22), BRASS, 1, 1.4, lw=1.4)
            g.solid(oval(18, -9, 5, 7), BRASS, 1.2, 1.8, lw=1.4)
    # arms
    for pts, w in ((((-4, -22), (30, 0), (66, -20)), 17), ):
        g.line(pts, PRUSSIAN[0], w + 3)
        g.line(pts, PRUSSIAN[3], w)
        g.line([(x - 1, y - 4) for x, y in pts], PRUSSIAN[4], 3)
    skin = ["#3a1512", "#a8432c", "#d0603e", "#ee8a5c", "#ffb184", "#ffd9ab"]
    g.solid(rbox(60, -34, 82, -16, 7), skin, 2, 3, lw=1.6)
    for i in range(3):
        g.line([(66 + i * 5, -33), (67 + i * 5, -24)], skin[1], 1.2)


def brass_case(g, swell=0.0):
    """An empty brass case standing up. swell blows it up like a balloon."""
    side = [(-70 + 9 * i, 25 + i / 7 + 48 * swell * math.sin(math.pi * i / 14) ** .8) for i in range(15)] if swell else [(-70, 25), (56, 27)]
    turned(g, side + [(60, 25), (64, 31), (74, 31)], BRASS, lw=2)
    g.poly(oval(0, -70, 25, 7), "#2b1306", BRASS[0], 2)
    g.poly(oval(0, -70, 25, 7), None, BRASS[4], 1.4)


def clock(g, x, y, r, k):
    """A stopwatch. k 0..1 is how much of the minute has passed."""
    g.d.rectangle([x - 3, y - r - 7, x + 3, y - r], fill=rgb(BLACK))
    g.d.ellipse([x - r - 2, y - r - 2, x + r + 2, y + r + 2], fill=rgb(BLACK))
    g.d.ellipse([x - r, y - r, x + r, y + r], fill=rgb(CREAM))
    if k > 0:
        g.d.pieslice([x - r + 2, y - r + 2, x + r - 2, y + r - 2], -90, -90 + 360 * min(k, .999), fill=rgb("#f58a4b"))
    a = 2 * math.pi * k - math.pi / 2
    g.d.line([(x, y), (x + (r - 3) * math.cos(a), y + (r - 3) * math.sin(a))], fill=rgb(BLACK), width=2)


GRASS = ["#1c2611", "#2c371a", "#3b4a22", "#4d602c", "#6f8740", "#9db562"]


def turf(g):
    """A bank of grass in front of a man who lies on y = 0."""
    g.solid([(-60, 10)] + [(x_, 7 + 3 * math.sin(x_ * .9) - (4 if (x_ // 6) % 2 else 0)) for x_ in range(-55, 240, 6)] + [(240, 10), (240, 200), (-60, 200)], GRASS, 3, 5, lw=2)
    q = rnd(49, 140)
    for i in range(60):
        x_, y_ = -20 + 210 * q[i], 16 + 84 * q[i + 70]
        g.line([(x_ - 3, y_ - 5), (x_, y_), (x_ + 2, y_ - 6)], GRASS[2 if i % 3 else 5], 1.2)


def leak(g, x, y, b, T):
    """Fire out of a gun's joint, straight at the man behind it. b = seconds since the shot."""
    if 0 <= b < .55:
        k = ease_out(b / .07) * (1 - ease(seg(b, .28, .55)))
        for ang, ln in ((184, 62), (205, 54), (232, 38), (150, 34), (300, 26)):
            a = math.radians(ang + 5 * math.sin(T * 50))
            for col, z in ((FIRE[1], 1), (FIRE[2], .86), (FIRE[3], .68), (FIRE[4], .5), (FIRE[6], .28)):
                r, w = ln * k * z, 9 * k * z
                c, s = math.cos(a), math.sin(a)
                g.poly([(x - s * w * .4, y + c * w * .4), (x + c * r * .5 - s * w, y + s * r * .5 + c * w), (x + c * r, y + s * r), (x + c * r * .5 + s * w, y + s * r * .5 - c * w), (x + s * w * .4, y - c * w * .4)], col)
        sparks(g, x, y, b, 26, 170, .5, 12, 220, aim=200, spread=120)


def gas(g, x0, x1, h, t):
    for col, k in ((FIRE[2], 1), (FIRE[3], .8), (FIRE[4], .58), (FIRE[6], .32)):
        n = 9
        g.poly([(lerp(x0, x1, i / n), -h * k * (1 - .16 * math.sin(i * 2.3 + t * 40))) for i in range(n + 1)] + [(lerp(x0, x1, i / n), h * k * (1 - .16 * math.sin(i * 1.9 + t * 34))) for i in range(n, -1, -1)], col)


# ---------- the brass cartridge ----------
def metal(g, swell=0.0, inside="powder", bullet_=True, t=0.0, dent=0.0):
    """Brass cartridge standing up and cut open: cap in the base, powder, bullet on top. swell 0..1 pushes its sides out."""
    ys = [-70 + 9 * i for i in range(14)]
    side = [(y, 25 + 5 * swell * math.sin(math.pi * clamp((y + 76) / 128)) ** .5) for y in ys]
    if bullet_:
        turned(g, [(-122, 3), (-118, 9), (-108, 15), (-94, 20), (-82, 22), (-52, 22)], LEAD, lw=1.6)
    room = [(-r + 3, y) for y, r in side if y >= -52] + [(r - 3, y) for y, r in reversed(side) if y >= -52]
    g.poly(room, "#1a0f16")
    if inside == "powder":
        g.poly(box(-21, -50, 21, 50), "#26262f")
        q = rnd(82, 400)
        for i in range(170):
            g.dot(-20 + 40 * q[i], -48 + 96 * q[i + 200], "#70707e" if i % 3 else "#a3a3b4", 3 if i % 2 else 2)
    elif inside == "fire":
        with g.clip(room):
            flames(g, 0, -96, 34, 56, t)
    for m in (-1, 1):
        g.solid([(m * r, y) for y, r in side] + [(m * (r - 4.4), y) for y, r in reversed(side)], BRASS, 1, 1.4, lw=1.2)
    g.solid([(-25, 47), (25, 47), (26, 60), (31, 64), (31, 74), (-31, 74), (-31, 64), (-26, 60)], BRASS, 1.6, 2.4, lw=1.4)
    g.poly(box(-2.4, 47, 2.4, 63), FIRE[4] if inside == "fire" else "#26262f", BRASS[0], 1)
    g.solid([(-8, 61), (8, 61), (8, 75), (3, 75), (0, 75 - 5 * dent), (-3, 75), (-8, 75)], COPPER, 1, 1.6, lw=1.2)


def brass_round(g):
    """The same cartridge from outside."""
    turned(g, [(-122, 3), (-118, 9), (-108, 15), (-94, 20), (-82, 22), (-66, 22)], LEAD, lw=1.8)
    turned(g, [(-70, 25), (56, 27), (60, 25), (64, 31), (74, 31)], BRASS, lw=2)


def breech(g, seat=0.0, pin=0.0):
    """The back of a gun cut open, muzzle up, sized for metal(). seat = how far below its place the bolt still is, pin 0..1 strikes."""
    g.poly(box(-31, -400, 31, 400), "#0a0c1c")
    for i in range(9):
        g.line([(-22, -92 - i * 34), (22, -108 - i * 34)], BLUED[3], 2)
    for m in (-1, 1):
        wall = [(m * 30.5, 78), (m * 30.5, -72), (m * 23, -80), (m * 23, -400), (m * 80, -400), (m * 80, 78)]
        g.hatch(wall, CUT[2], CUT[1], 9, 1, 0, 1.4)
        g.poly(wall, None, CUT[0], 1.8)
        g.solid([(m * 34, 80), (m * 80, 80), (m * 80, 400), (m * 34, 400)], STEEL, 2, 3, lw=1.8)
    with g.at(0, seat):
        g.hatch(box(-30, 77, 30, 400), "#3f5a92", "#27396a", 9, -1, 0, 1.4)
        g.poly(box(-30, 77, 30, 400), None, STEEL[0], 1.8)
        g.poly(box(-7, 77, 7, 400), "#10152b", STEEL[0], 1.2)
        y = 92 - 21 * pin
        g.solid([(0, y), (3, y + 5), (3, y + 26), (6, y + 28), (6, 400), (-6, 400), (-6, y + 28), (-3, y + 26), (-3, y + 5)], STEEL, 1, 1.4, base=4, lw=1.2)


def claw(g):
    """The hook on the bolt that pulls the empty case out."""
    g.solid([(24, 116), (38, 116), (38, 60), (29, 58), (29, 63), (33.5, 66), (33.5, 78), (24, 84)], BRASS, 1, 1.6, lw=1.4)


def tiffin(g, gap):
    """Steel tiffin carrier with a cap, powder and a bullet for lunch. Bottom at y = 0, gap 0..1 lifts the boxes apart."""
    if gap < .05:
        for m in (-1, 1):
            g.solid(box(m * 67 - 5, -176, m * 67 + 5, -8), STEEL, 1.2, 1.8, lw=1.4)
        g.solid(rbox(-72, -184, 72, -172, 4), STEEL, 1.4, 2, lw=1.6)
        g.line(curve([(-26, -184), (-24, -204), (24, -204), (26, -184)], 6), STEEL[0], 9)
        g.line(curve([(-26, -184), (-24, -204), (24, -204), (26, -184)], 6), BRASS[3], 5.4)
    for i, what in enumerate(("cap", "powder", "bullet")):
        y = -i * (54 + 44 * gap)
        with g.at(0, y):
            g.poly(oval(0, -48, 60, 8), "#20283c", STEEL[0], 1.8)
            if gap > .05:
                with g.clip(box(-60, -130, 60, -44)):
                    up = 34 * (1 - clamp(gap))
                    if what == "cap":
                        with g.at(0, -52 + up, 1.5):
                            turned(g, [(-15, 13), (6, 13), (8, 17), (14, 17)], COPPER, lw=1.4)
                            g.poly(oval(0, -15, 13, 3.4), COPPER[4], COPPER[0], 1.2)
                    elif what == "powder":
                        heap = curve([(-50, -36 + up), (-26, -58 + up), (0, -74 + up), (24, -60 + up), (50, -36 + up)], 6)
                        g.poly(heap, "#26262f", BLACK, 1.8)
                        q = rnd(83, 160)
                        with g.clip(heap):
                            for k in range(70):
                                g.dot(-48 + 96 * q[k], -74 + 34 * q[k + 80] + up, "#8d8d9c" if k % 3 else "#c9c9d6", 2)
                    else:
                        with g.at(0, 12 + up, .92):
                            turned(g, [(-122, 4), (-117, 11), (-106, 19), (-92, 25), (-78, 27), (-40, 27)], LEAD, lw=1.8)
            turned(g, [(-48, 60), (-42, 60), (-41, 58), (-6, 58), (0, 53)], STEEL, lw=1.8)
            g.line([(-59, -42), (59, -42)], STEEL[1], 1.4)
    if gap < .05:
        g.solid(rbox(56, -118, 76, -92, 4), BRASS, 1.4, 2, lw=1.4)


def case_head(g, x, y, r, centre, hit=0.0):
    """The back end of a brass cartridge. centre: the cap sits in the middle, otherwise its powder fills the rim."""
    g.solid(oval(x, y, r, n=44), COPPER if not centre else BRASS, r * .05, r * .09, lw=2)
    g.solid(oval(x, y, r * .8, n=40), BRASS, r * .04, r * .07, lw=1.6)
    g.poly(oval(x, y, r * .62, n=36), None, BRASS[2], 1.4)
    if centre:
        g.solid(oval(x, y, r * .3, n=28), COPPER, r * .04, r * .06, lw=1.8)
        if hit:
            g.solid(oval(x, y, r * .1), ["#5a2413"] * 6, 0, 0, lw=1)
    elif hit:
        g.solid(oval(x + r * .9, y, r * .1), ["#5a2413"] * 6, 0, 0, lw=1)


def fly(t, *keys):
    """Camera (x, y, zoom) that glides through keys of (time, x, y, zoom)."""
    for (a, *p), (b, *q) in zip(keys, keys[1:]):
        if t < b:
            k = ease(seg(t, a, b))
            return tuple(lerp(m, n, k) for m, n in zip(p, q))
    return keys[-1][1:]


def arrows(g, x, y, way, t, n=2, gap=9, r=5, col=YELLOW):
    """Small running arrowheads. way is the direction in degrees."""
    c, s = math.cos(math.radians(way)), math.sin(math.radians(way))
    for i in range(n):
        d = ((t * 2.4 + i / n) % 1) * gap * n
        px, py = x + c * d, y + s * d
        g.poly([(px + c * r, py + s * r), (px - c * r * .6 - s * r, py - s * r * .6 + c * r), (px - c * r * .6 + s * r, py - s * r * .6 - c * r)], col, BLACK, 1)


# ---------- the lever-action rifle ----------
STEP = 14.8  # room one cartridge takes in the tube


def slug(g, x, y, s=1.0, rot=0.0, spent=False):
    """Small brass cartridge lying down, its base at x, bullet to the right. It turns about its middle."""
    with g.at(x + 7 * s, y, s, rot):
        with g.at(-7, 0):
            if spent:
                g.poly(box(7, -3.8, 10.4, 3.8), "#2b1306", BRASS[0], .8)
            else:
                g.solid(curve([(9, -3.8), (12.4, -3), (14.4, 0), (12.4, 3), (9, 3.8)], 4, True), LEAD, .7, 1, lw=.8)
            g.solid(box(1.2, -4.3, 9.4, 4.3), BRASS, .9, 1.3, lw=.8)
            g.solid(box(0, -5, 1.8, 5), BRASS, .5, .6, lw=.8)


def henry(g, lever=0.0, cock=0.0, cut=False, rounds=15.0, lift=0.0, bolt=0.0, load=None, lifted=False, trig=0.0):
    """Lever-action rifle, muzzle to the right, bore on y = 0, tube magazine on y = 12. lever 0..1 swings down, bolt 0..1 slides back,
    lift 0..1 raises the carrier, rounds is how many cartridges the tube holds (-1: open and empty). load: "live" or "spent" in the chamber, lifted: one on the carrier."""
    g.solid([(-66, -8), (-84, -2), (-104, 6), (-176, 22), (-186, 28), (-182, 66), (-172, 68), (-116, 40), (-92, 31), (-66, 28)], WOOD, 2.6, 4, lw=1.8)
    g.solid([(-176, 22), (-186, 28), (-182, 66), (-175, 67), (-179, 30)], BRASS, 1, 1.6, lw=1.4)
    with g.at(-14, 26, 1, -64 * lever):  # lever: trigger guard and the loop for the fingers
        for pts in (curve([(0, 0), (-12, 3), (-16, 13), (-28, 17), (-40, 13), (-43, 5)], 5), curve([(-46, 7), (-60, 4), (-84, 10), (-100, 17), (-94, 27), (-74, 25), (-52, 17)], 5, True)):
            closed = pts + [pts[0]] if len(pts) > 30 else pts
            g.line(closed, STEEL[0], 6.4)
            g.line(closed, STEEL[3], 3.8)
            g.line([(x - .6, y - .9) for x, y in closed], STEEL[4], 1.2)
        g.solid(oval(0, 0, 4), STEEL, .8, 1.2, lw=1.2)
    with g.at(-42, 25, 1, 20 * trig):
        g.line(curve([(0, 0), (2, 6), (-2, 11)], 4), STEEL[0], 4)
        g.line(curve([(0, 0), (2, 6), (-2, 11)], 4), STEEL[4], 2)
    with g.at(-72, 2, 1, -52 * cock):  # hammer
        g.solid([(-4, 5), (4, 5), (6, -9), (1, -17), (-6, -20), (-15, -19), (-9, -14), (-5, -6)], STEEL, 1.2, 1.8, lw=1.4)
    if not cut:
        lying(g, -62 - 40 * bolt, -58, -3, 3.4, STEEL, lw=1.2)
        lying(g, 0, 226, 12, 5.6, BLUED, lw=1.4)
        lying(g, 0, 232, 0, 6.6, BLUED, lw=1.6)
        g.solid(box(178, -8, 186, 19), STEEL, 1.2, 2, lw=1.4)
        g.solid([(222, -6), (226, -12), (229, -12), (229, -6)], STEEL, .6, 1, lw=1)
        g.solid([(22, -6), (24, -12), (36, -9), (38, -6)], STEEL, .8, 1, lw=1.2)
        g.solid([(-70, -9), (-62, -14), (-2, -14), (5, -9), (5, 21), (-2, 27), (-66, 27), (-73, 20)], BRASS, 2, 3, lw=1.8)
        g.line([(-60, -8), (-6, -8), (-6, 20), (-60, 20), (-60, -8)], BRASS[2], 1.2)
        for x, y in ((-52, 13), (-14, 14), (-32, -2)):
            g.solid(oval(x, y, 2.4), BRASS, .6, 1, lw=1)
        return
    # ---- opened
    g.poly(box(0, -7.6, 232, 19.6), "#0a0c1c", STEEL[0], 1.4)
    for i in range(15):
        g.line([(22 + i * 15, 3), (27 + i * 15, -3)], BLUED[3], .8)
    for y0, y1 in ((-7.6, -4), (4, 6.8)):
        g.hatch(box(0, y0, 232, y1), CUT[2], CUT[1], 4, 1, 0, .8)
        g.poly(box(0, y0, 232, y1), None, CUT[0], .8)
    g.solid(box(0, 17.2, 230, 19.8), STEEL, .6, .8, lw=.8)
    if rounds >= 0:
        g.solid(box(226, 6, 231, 19.8), STEEL, .6, .8, lw=1)
    g.solid([(222, -7), (226, -13), (229, -13), (229, -7)], STEEL, .6, 1, lw=1)
    n = math.ceil(rounds)
    slip = (n - rounds) * STEP
    for i in range(n):
        slug(g, 3 + STEP * i - slip, 12)
    f = 3 + STEP * n - slip  # follower and spring
    if rounds >= 0 and f < 220:
        m = 14
        zig = [(lerp(f + 4, 225, i / m), 12 + 4 * (1 if i % 2 else -1)) for i in range(m + 1)]
        g.line(zig, BLACK, 2.6)
        g.line(zig, BRASS[4], 1.4)
        g.solid(rbox(f, 7.4, f + 5, 16.6, 1.4), COPPER, .8, 1, lw=1)
    frame = [(-70, -9), (-62, -14), (-2, -14), (5, -9), (5, 21), (-2, 27), (-66, 27), (-73, 20)]
    room = box(-64, -7.4, 1, 20.6)
    with g.clip(room, True):
        g.solid(frame, BRASS, 2, 3, lw=1.8)
    g.poly(room, "#0d1020", BRASS[0], 1.4)
    y = 12 - 12 * lift
    g.solid(box(-18.6, y - 6.4, .4, y + 8.4), ["#2b1306", "#7a4a0e", "#96601a", "#b0782a", "#cf9a3e", "#f0cf72"], .8, 1.4, lw=1)
    g.poly(box(-18.2, y - 5, 0, y + 5), "#1c0f08")
    if lifted:
        slug(g, -16.4, y)
    b = -40 * bolt
    knee = (-44 + b * .5, 15 - 7 * bolt)
    for p, q in (((-60, 15), knee), (knee, (-46 + b, 0))):  # toggle links
        g.line([p, q], BLACK, 5)
        g.line([p, q], STEEL[3], 3)
    if load:
        slug(g, 2 + (b if load == "spent" else 0), 0, .96, 0, load == "spent")
    lying(g, -62 + b, 1.4 + b, 0, 3.8, STEEL, lw=1.2)
    g.solid([(-10 + b, -4), (3.4 + b, -5.8), (3.4 + b, -4), (-8 + b, -3)], BRASS, .4, .6, lw=.8)


def kepi(g, push=0.0):
    """Grey soldier's cap from the front."""
    grey = ["#15161c", "#4a4e5c", "#666b7c", "#858a9c", "#a9aebf", "#d2d6e2"]
    g.solid([(-28, -22 + push), (-26, -42 + push), (-18, -52 + push), (18, -52 + push), (26, -42 + push), (28, -22 + push)], grey, 2.4, 4, lw=1.8)
    g.line([(-25, -40 + push), (25, -40 + push)], grey[1], 1.6)
    g.solid(curve([(-31, -25 + push), (31, -25 + push), (24, -15 + push), (0, -12 + push), (-24, -15 + push)], 4, True), LEATHER, 1.4, 2, lw=1.6)


def doctor(g, t, look=(0, 0), push=0.0, scope=True):
    """A doctor: white coat, round glasses, grey beard, head mirror, stethoscope."""
    soldier(g, t, push, False, look, AUSTRIAN, False)
    grey = ["#2a2a34", "#7b7b8c", "#9d9dae", "#c0c0ce", "#e2e2ea", "#ffffff"]
    for m in (-1, 1):
        g.solid([(m * 26, -20 + push), (m * 31, -8 + push), (m * 29, 8 + push), (m * 24, 2 + push), (m * 23, -16 + push)], grey, 1.2, 2, lw=1.4)
        g.poly(oval(m * 12, -4 + push, 10), None, BLACK, 2)
    g.line([(-3, -5 + push), (3, -5 + push)], BLACK, 2)
    g.solid(curve([(-13, 33 + push), (13, 33 + push), (8, 47 + push), (0, 56 + push), (-8, 47 + push)], 4, True), grey, 1.6, 2.4, lw=1.6)
    g.line([(-26, -24 + push), (26, -24 + push)], "#2a2a34", 4)
    g.solid(oval(0, -29 + push, 9), STEEL, 1.6, 2.4, lw=1.6)
    g.disc(0, -29 + push, 2.4, "#2a2a34")
    if scope:
        for w, col in ((5, BLACK), (2.8, "#3f6fb0")):
            g.line(curve([(-20, 38), (-24, 58), (-10, 74), (2, 84)], 5), col, w)
            g.line(curve([(20, 38), (24, 58), (12, 74), (2, 84)], 5), col, w)


def umbrella(g, holes=0):
    """Black umbrella, handle at the origin. holes = shots it has taken."""
    g.line([(0, 0), (0, -84)], BLACK, 5)
    g.line([(0, 0), (0, -84)], WOOD[3], 2.6)
    edge = [(-70 + 28 * i, -56) for i in range(6)]
    pts = [(70 * math.cos(a), -58 + 44 * math.sin(a)) for a in [math.pi + math.pi * i / 24 for i in range(25)]]
    low_ = []
    for a, b in zip(reversed(edge[1:]), reversed(edge[:-1])):
        low_ += [a, (lerp(a[0], b[0], .5), -64)]
    ramp = ["#07070d", "#5b1530", "#7d1f42", "#a52d58", "#d2517e", "#f59ab8"]
    g.solid(pts + low_, ramp, 3, 5, lw=2)
    for x in (-42, -14, 14, 42):
        g.line(curve([(x, -57), (x * .8, -84), (0, -102)], 5), ramp[1], 1.4)
    g.solid(oval(0, -104, 3.4), BRASS, .8, 1, lw=1.2)
    q = rnd(91, 40)
    for i in range(holes):
        x = -50 + 100 * q[i]
        g.poly(oval(x, -72 - 18 * q[i + 20] * (1 - (x / 70) ** 2), 3.4), "#e9b0c4", BLACK, 1.2)


def bubble(g, x, y, t, words, size=2):
    """Small speech bubble. size: 2 for Latin, pixels for Hindi."""
    if t < 0:
        return
    k = ease_out(t / .12)
    m = text_mask(words, size)
    w, h = (m.width + 14) * k, max(24, m.height + 8) * k
    for grow, col in ((2, BLACK), (0, WHITE)):
        g.d.rectangle([x - w / 2 - grow, y - h / 2 - grow, x + w / 2 + grow, y + h / 2 + grow], fill=rgb(col))
        g.d.polygon([(x - 5 - grow, y + h / 2 - 1), (x + 6 + grow, y + h / 2 - 1), (x - 3, y + h / 2 + 8 + grow)], fill=rgb(col))
    if k > .9:
        g.stamp_mask(m, x - m.width / 2, y - m.height / 2, BLACK)


# ---------- the six-barrel gun and the self-loading gun ----------
def cartwheel(g, x, y, r, turn, n=10, ramp=WOOD):
    with g.at(x, y, 1, turn):
        for i in range(n):
            c, q = math.cos(2 * math.pi * i / n), math.sin(2 * math.pi * i / n)
            g.line([(c * 6, q * 6), (c * (r - 3), q * (r - 3))], ramp[0], 7)
            g.line([(c * 6, q * 6), (c * (r - 3), q * (r - 3))], ramp[4], 3.6)
        g.poly(oval(0, 0, r, n=44), None, ramp[0], 12)
        g.poly(oval(0, 0, r, n=44), None, ramp[3], 8)
        g.poly(oval(0, 0, r + 3.4, n=44), None, STEEL[2], 2.2)
        g.solid(oval(0, 0, 10), BRASS, 2, 3, lw=1.6)


def handle(g, x, y, turn, arm=30, hand=False):
    """A crank: arm, knob, and the hand that turns it."""
    a = math.radians(turn)
    px, py = x + arm * math.cos(a), y + arm * math.sin(a)
    g.line([(x, y), (px, py)], STEEL[0], 9)
    g.line([(x, y), (px, py)], STEEL[4], 5.6)
    g.solid(oval(x, y, 7), BRASS, 1.4, 2, lw=1.6)
    if hand:
        g.solid(rbox(px - 13, py - 12, px + 13, py + 12, 7), SKIN, 2, 3, lw=1.8)
        for i in range(3):
            g.line([(px - 6 + i * 6, py - 11), (px - 6 + i * 6, py - 1)], SKIN[1], 1.3)
    else:
        g.solid(oval(px, py, 7.5), WOOD, 1.6, 2.4, lw=1.6)


def hopper(g, x, y, feed, n=6):
    """Open box of cartridges above the gun. feed runs up by 1 with every cartridge that drops out at the bottom."""
    g.poly([(x - 14, y), (x + 14, y), (x + 14, y - 12 * n - 6), (x - 14, y - 12 * n - 6)], "#0a0c1c")
    with g.clip(box(x - 14, y - 12 * n - 4, x + 14, y + 2)):
        for i in range(n + 1):
            slug(g, x - 10.5, y - 7 - 12 * (i - feed % 1), 1.42)
    for m in (-1, 1):
        g.solid(box(x + m * 14 - 2, y - 12 * n - 8, x + m * 14 + 2, y), STEEL, .8, 1.2, lw=1.4)


def gatling(g, turn, feed=0.0, hand=True, wheels=True, crank=None):
    """Six barrels round one axis, muzzles to the right, axis on y = 0. turn is their angle in degrees."""
    if wheels:
        g.solid([(-70, 24), (-30, 24), (-150, 128), (-186, 128)], WOOD, 3, 4, lw=1.8)
        cartwheel(g, 4, 66, 58, turn * .02)
        g.solid([(-34, 20), (30, 20), (18, 62), (-10, 62)], STEEL, 2.4, 4, lw=1.8)
    for a in sorted((math.radians(turn + 60 * i) for i in range(6)), key=math.cos):  # far barrels first
        near = math.cos(a) > 0
        lying(g, 0, 196, 15 * math.sin(a), 5.6, BLUED if near else [BLUED[0], BLUED[0], BLUED[1], BLUED[1], BLUED[2], BLUED[3]], lw=1.4)
    for x in (92, 178):
        g.solid(rbox(x, -24, x + 9, 24, 3), BRASS, 1.4, 2.4, lw=1.6)
    hopper(g, -36, -22, feed)
    lying(g, -78, 4, 0, 25, BRASS, lw=1.8)
    for x in (-70, -10):
        lying(g, x, x + 7, 0, 27, BRASS, lw=1.6)
    lying(g, -92, -78, 0, 17, BRASS, lw=1.6)
    handle(g, -92, 0, turn * 1.0 if crank is None else crank, 30, hand)


def six(g, x, y, r, turn, heat=None, ramp=STEEL):
    """The six muzzles from the front. heat = six numbers 0..1, 1 is red hot."""
    g.solid(oval(x, y, r, n=44), BRASS, r * .05, r * .09, lw=2)
    g.solid(oval(x, y, r * .88, n=40), ["#05060d", "#141a34", "#1b2140", "#232a4c", "#2e3760", "#3a4678"], r * .04, r * .06, lw=1.6)
    for i in range(6):
        a = math.radians(turn + 60 * i)
        px, py = x + .56 * r * math.cos(a), y + .56 * r * math.sin(a)
        h = heat[i] if heat else 0
        col = ramp if h < .15 else ["#2a0a10", "#7a2430", "#a8443c", "#d06a4a", "#f09a6a", "#ffd0a0"] if h < .5 else ["#3a0a0a", "#a81a1a", "#e0381c", "#ff6a24", "#ffa24a", "#ffe08a"]
        g.solid(oval(px, py, r * .25, n=26), col, r * .04, r * .06, lw=1.6)
        g.poly(oval(px, py, r * .13, n=20), "#05060d", col[0], 1.4)
    g.solid(oval(x, y, r * .15), BRASS, r * .03, r * .04, lw=1.4)


def gear(g, x, y, r, turn, n=8, ramp=BRASS):
    pts = []
    for i in range(n * 4):
        a = math.radians(turn) + 2 * math.pi * i / (n * 4)
        k = r if i % 4 < 2 else r * .74
        pts.append((x + k * math.cos(a), y + k * math.sin(a)))
    g.solid(pts, ramp, r * .09, r * .13, lw=1.6)
    g.poly(oval(x, y, r * .3), "#10152b", ramp[0], 1.6)


CANE = ["#28330f", "#5f7a26", "#86a336", "#aac64e", "#cfe07c", "#f0f8b8"]


def juicer(g, turn, T):
    """Sugar cane press on a cart: turn the wheel, canes go in, juice runs into the glass."""
    red = ["#2a0613", "#7c1224", "#a81a2b", "#cf2a34", "#f0564c", "#ff9c86"]
    g.solid(box(-150, 62, 130, 78), WOOD, 3, 4, lw=1.8)
    g.solid(box(-130, 78, 112, 200), WOOD, 4, 5, lw=1.8)
    for i in range(3):  # canes
        y = -9 + 9 * i
        x0 = -170 + ((turn * .22 + 24 * i) % 60)
        g.solid(rbox(x0, y - 5, -34, y + 5, 3), CANE, 1.4, 2, lw=1.4)
        for k in range(5):
            if x0 + 14 + 24 * k < -36:
                g.line([(x0 + 14 + 24 * k, y - 5), (x0 + 14 + 24 * k, y + 5)], CANE[1], 1.6)
        g.solid(box(-20, -6 + 5 * i, 24 + 6 * math.sin(T * 9 + i), -3 + 5 * i), CANE, .8, 1, lw=1)
    g.solid(rbox(-62, -64, -50, 62, 3), red, 2, 3, lw=1.8)
    g.solid(rbox(-4, -64, 8, 62, 3), red, 2, 3, lw=1.8)
    g.solid(rbox(-68, -76, 14, -60, 4), red, 2, 3, lw=1.8)
    for y, way in ((-27, 1), (27, -1)):
        with g.at(-27, y, 1, turn * way):
            g.solid(oval(0, 0, 23, n=30), STEEL, 2.4, 4, lw=1.8)
            for i in range(8):
                a = i * math.pi / 4
                g.line([(12 * math.cos(a), 12 * math.sin(a)), (21 * math.cos(a), 21 * math.sin(a))], STEEL[1], 2)
    cartwheel(g, 62, 0, 48, turn, 6, red)
    a = math.radians(turn)
    px, py = 62 + 48 * math.cos(a), 48 * math.sin(a)
    g.solid(rbox(px - 13, py - 12, px + 13, py + 12, 7), SKIN, 2, 3, lw=1.8)
    for i in range(3):
        g.line([(px - 6 + i * 6, py - 11), (px - 6 + i * 6, py - 1)], SKIN[1], 1.3)


def juice_glass(g, fill, T):
    """Glass of cane juice, base at y = 0."""
    g.poly([(-20, -62), (20, -62), (15, 0), (-15, 0)], "#5a6a4a")
    y = -4 - 50 * fill
    w = 15 + 5 * (-y / 62)
    g.solid([(-w, y), (w, y), (14, -3), (-14, -3)], CANE, 1.4, 2, line=False)
    if fill > .1:
        for i in range(5):
            g.disc(-w + 3 + i * (w * 2 - 6) / 4, y, 3.4 + .6 * math.sin(T * 8 + i), "#f4f8d8")
    g.poly([(-20, -62), (20, -62), (15, 0), (-15, 0)], None, "#dfe8f4", 2)


def kulhad(g, x, y, s=1.0, mood="smug", t=0.0, look=(0, 0), tea=1.0, rot=0.0):
    """Matka's little cousin: a clay tea cup, base at y + 36."""
    with g.at(x, y, s, rot):
        turned(g, [(-36, 31), (-31, 32), (-28, 28.5), (24, 20), (30, 21), (36, 21)], CLAY, lw=2)
        g.poly(oval(0, -36, 30, 6), "#2b1009", CLAY[0], 1.6)
        if tea > .05:
            g.poly(oval(0, -30 - 4 * tea, 23 + 3 * tea, 4.2), "#b56a32", "#7a3d18", 1.4)
            g.poly(oval(-6, -30 - 4 * tea, 7, 1.4), "#d89458")
            for i in range(3):  # steam
                px = -13 + 13 * i
                g.line([(px + 4 * math.sin(k * .8 + t * 6 + i), -44 - k * 6 - 3 * math.sin(t * 3 + i)) for k in range(7)], "#e8ecf6", 2)
        with g.at(0, -4, .58):
            face(g, mood, t, look)


def maxim(g, recoil=0.0, feed=0.0, t=0.0, tripod=True, hose=False):
    """Water-cooled machine gun, muzzle to the right, bore on y = 0. recoil 0..1 throws the barrel back, feed counts cartridges."""
    if tripod:
        for x in (-92, 74, 6):
            g.line([(-14, 34), (x, 128)], STEEL[0], 12)
            g.line([(-14, 34), (x, 128)], STEEL[2], 8)
            g.line([(-15, 33), (x - 1, 127)], STEEL[3], 2)
            g.solid(rbox(x - 12, 124, x + 12, 132, 3), STEEL, 1.4, 2, lw=1.4)
        g.solid(oval(-14, 34, 15), STEEL, 3, 4, lw=1.8)
    # the cloth belt comes up from below
    g.solid(box(-32, 24, 0, 118), ["#4a3a22", "#a8905c", "#c9b27a", "#e4d29c", "#f4e8bc", "#ffffff"], 2, 3, lw=1.6)
    with g.clip(box(-32, 20, 0, 118)):
        for i in range(10):
            slug(g, -27, 26 + 12 * (i - feed % 1), 1.5)
    lying(g, 170 - 9 * recoil, 200 - 9 * recoil, 0, 6.4, BLUED, lw=1.6)
    lying(g, 0, 172, 0, 23, BRASS, lw=2)
    for x in (0, 164):
        lying(g, x, x + 9, 0, 25.4, BRASS, lw=1.8)
    for x in (44, 84, 124):
        lying(g, x, x + 4, 0, 23.8, BRASS, lw=1.2)
    g.solid(rbox(74, -34, 92, -22, 3), BRASS, 1.4, 2, lw=1.6)  # filler cap
    g.solid([(-98, -22), (-92, -27), (-4, -27), (2, -22), (2, 28), (-98, 28)], STEEL, 2.4, 4, lw=2)
    g.line([(-92, -14), (-4, -14)], STEEL[2], 1.6)
    for x, y in ((-88, -4), (-88, 20), (-40, 20), (-8, 20)):
        g.solid(oval(x, y, 2.8), STEEL, .8, 1, lw=1)
    with g.at(-56, 2, 1, -70 * recoil):  # the side crank that jumps with every shot
        g.solid(rbox(-6, -6, 32, 6, 5), STEEL, 1.6, 2.4, lw=1.6)
        g.solid(oval(28, 0, 7), BRASS, 1.4, 2, lw=1.6)
    for y in (-16, 14):  # grips
        g.solid(box(-116, y - 2, -98, y + 4), STEEL, 1, 1.6, lw=1.4)
    g.solid(rbox(-122, -22, -110, 24, 5), WOOD, 1.8, 2.6, lw=1.8)
    if hose:
        pts = curve([(150, 24), (152, 52), (176, 66), (170, 98), (150, 112)], 6)
        g.line(pts, BLACK, 9)
        g.line(pts, "#7a4a2c", 6)


def jet(g, turn=0.0, t=0.0, show=True):
    """Fighter plane flying right. show opens the nose: six turning barrels."""
    grey = ["#141826", "#4a546e", "#66718e", "#8791ae", "#aab4cc", "#dbe2f0"]
    for i, col in enumerate((FIRE[2], FIRE[3], FIRE[5])):
        k = (1, .68, .36)[i] * (1 + .12 * math.sin(t * 60))
        g.poly([(-122, -3 * k), (-122 - 62 * k, 5), (-122, 5 + 9 * k)], col)
    g.solid([(-112, -4), (-134, -56), (-108, -56), (-66, -12)], grey, 2, 3, lw=1.8)
    g.solid(curve([(-124, 4), (-104, -9), (-40, -14), (4, -20), (30, -30), (54, -22), (84, -9), (124, 1), (136, 6), (118, 12), (30, 18), (-90, 16)], 4, True), grey, 3, 5, lw=2)
    g.solid([(12, -24), (30, -30), (52, -23), (66, -14), (22, -14)], ["#0c2a3a", "#2a6d86", "#62b2c8", "#a6dde8", "#dff6fa", "#ffffff"], 1.6, 2.4, lw=1.6)
    g.solid([(20, 8), (-52, 44), (-84, 44), (-50, 6)], grey, 2, 4, lw=1.8)
    g.solid([(-92, 4), (-124, 24), (-140, 24), (-120, 2)], grey, 1.6, 3, lw=1.8)
    if show:
        hole = rbox(62, -7, 122, 11, 5)
        g.poly(hole, "#0a0c1c", grey[0], 1.6)
        with g.clip(hole):
            for a in sorted((math.radians(turn + 60 * i) for i in range(6)), key=math.cos):
                lying(g, 66, 130, 2 + 5.4 * math.sin(a), 1.9, STEEL if math.cos(a) > 0 else [STEEL[0], STEEL[0], STEEL[1], STEEL[1], STEEL[2], STEEL[3]], lw=.8)
            g.solid(box(62, -6, 72, 10), BRASS, 1, 1.4, lw=1)


def coil(g, x0, x1, y, r, n=7):
    """A big spring lying down."""
    pts = [(lerp(x0, x1, i / (n * 12)), y - r * math.cos(i * math.pi / 6)) for i in range(n * 12 + 1)]
    g.line(pts, STEEL[0], 8)
    g.line(pts, STEEL[3], 5)
    g.line([(x - 1, y_ - 1) for x, y_ in pts], STEEL[5], 1.6)


def blend(a, b, k):
    """A ramp between two ramps."""
    return ["#%02x%02x%02x" % tuple(int(lerp(p, q, k)) for p, q in zip(rgb(x)[:3], rgb(y)[:3])) for x, y in zip(a, b)]


GLOW = ["#3a0a0a", "#a81a1a", "#e0381c", "#ff6a24", "#ffa24a", "#ffe08a"]


def glove(g, x, y, s=1.0, rot=0.0, stretch=60, servant=0.0, t=0.0, mood="laugh", look=(0, 0)):
    """The kick of a gun: a boxing glove on a spring, punching to the left at rot 0. servant 0..1 puts on the bow tie."""
    red = ["#2a0613", "#7c1224", "#a81a2b", "#cf2a34", "#f0564c", "#ff9c86"]
    with g.at(x, y, s):
        with g.at(0, 0, 1, rot):
            coil(g, 40, 40 + stretch, 0, 13, 5)
            g.solid(curve([(-38, 0), (-33, -25), (-8, -34), (18, -28), (30, -16), (30, 18), (10, 30), (-20, 28), (-35, 16)], 4, True), red, 3, 5, lw=2)
            g.solid(curve([(-14, 22), (-24, 34), (-8, 42), (14, 36), (20, 24)], 4, True), red, 2, 3, lw=1.8)
            g.solid(rbox(26, -22, 42, 22, 4), AUSTRIAN, 2, 3, lw=1.8)
        with g.at(-2, -2, .52):
            face(g, mood, t, look)
        if servant:
            with g.at(0, 50, servant):
                for m in (-1, 1):
                    g.solid([(0, 0), (m * 19, -11), (m * 19, 11)], ["#05060d", "#141a34", "#1b2140", "#2e3760", "#55639c", "#8392c4"], 1.6, 2.4, lw=1.6)
                g.solid(oval(0, 0, 4.6), RED_BOW, 1, 1.4, lw=1.4)


RED_BOW = ["#2a0613", "#7c1224", "#a81a2b", "#cf2a34", "#f0564c", "#ff9c86"]


def hiram(g, t, look=(0, 0), push=0.0):
    """Hiram Maxim: black coat, white hair, big white beard."""
    white = ["#2a2a34", "#a8a8ba", "#c8c8d6", "#e6e6ee", "#f8f8fc", "#ffffff"]
    soldier(g, t, push, False, look, ["#05060d", "#141a34", "#1b2140", "#2e3760", "#55639c", "#8392c4"], False, white)
    for m in (-1, 1):
        g.solid(curve([(m * 26, -22 + push), (m * 33, -10 + push), (m * 31, 10 + push), (m * 25, 14 + push), (m * 23, -10 + push)], 3, True), white, 1.4, 2.2, lw=1.4)
    g.solid(curve([(-28, -14 + push), (-24, -34 + push), (-6, -40 + push), (14, -38 + push), (28, -28 + push), (28, -14 + push), (14, -24 + push), (-12, -24 + push)], 4, True), white, 2, 3, lw=1.6)
    g.solid(curve([(-23, 24 + push), (-10, 20 + push), (0, 25 + push), (10, 20 + push), (23, 24 + push), (20, 46 + push), (0, 66 + push), (-20, 46 + push)], 4, True), white, 2, 3, lw=1.8)
    g.line([(-7, 29 + push), (7, 29 + push)], "#3a1512", 2.6)
    for m in (-1, 1):
        g.solid([(0, 12 + push), (m * 14, 10 + push), (m * 27, 17 + push), (m * 13, 22 + push)], white, 1.2, 2, lw=1.4)
        g.line([(m * 5, -13 + push), (m * 19, -16 + push)], white[3], 3)


def maxim_cut(g, back=0.0, gap=0.0, chamber=None, held=(), water=1.0, heat=0.0, t=0.0, boil=0.0, belt=0.0):
    """The gun cut open. back 0..1: barrel and lock fly back together. gap 0..1: the lock goes on alone.
    chamber: what sits in the barrel (live, spent). held: list of (what, height) on the lock's face."""
    dark = "#0a0c1c"
    off = -15 * back
    # water jacket
    g.poly(box(0, -30, 172, 30), dark)
    with g.clip(box(0, -30, 172, 30)):
        if water > 0:
            top = 30 - 60 * water
            pts = [(x, top + 1.6 * math.sin(x * .16 + t * 8) * (1 + 2 * boil)) for x in range(-2, 176, 4)]
            g.poly(pts + [(176, 34), (-2, 34)], WATER[2])
            g.line(pts, WATER[4], 2)
            q = rnd(12, 90)
            for i in range(int(6 + 24 * boil)):
                v = (t * (.8 + q[i]) * (1 + boil) + q[i + 30]) % 1
                yy = 30 - 60 * water * v
                g.disc(4 + 164 * q[i + 60], yy, 1.4 + 2.4 * v * (.4 + boil), WATER[4], WATER[5], 1)
    for y in (-30, 30):
        g.solid(box(0, y - 4, 172, y + 4), CUT, 1, 1.6, lw=1.6)
        g.hatch(box(0, y - 4, 172, y + 4), CUT[2], CUT[1], 6, 1)
    for x in (0, 168):
        for m in (-1, 1):
            g.solid(box(x, min(m * 9, m * 34), x + 7, max(m * 9, m * 34)), CUT, 1, 1.6, lw=1.6)
    g.solid(rbox(76, -47, 94, -33, 3), BRASS, 1.4, 2, lw=1.6)
    # receiver
    g.solid(box(-104, -38, 2, 38), STEEL, 2.4, 4, lw=2)
    g.poly(box(-97, -31, 0, 31), dark, STEEL[0], 1.6)
    g.solid(rbox(-34, -60, -4, -30, 3), BRASS, 1.6, 2.4, lw=1.8)  # belt runs through here
    g.poly(box(-29, -55, -8, -30), dark)
    with g.clip(box(-29, -55, -8, -12)):
        for i in range(-1, 3):
            slug(g, -28, -22 - 17 * (i + belt), 1.36)
    # barrel
    ramp = blend(BLUED, GLOW, heat)
    lying(g, off - 14, off + 206, 0, 8.4, ramp, lw=1.8)
    lying(g, off - 16, off + 14, 0, 12, ramp, lw=1.8)
    g.poly(box(off - 16, -8.4, off + 12, 8.4), dark, ramp[0], 1.4)
    if chamber:
        slug(g, off - 15, 0, 1.36, 0, chamber == "spent")
    # lock, knee and spring
    x = off - 17 - 34 * gap
    ax = -84 - 6 * back
    reach = 47
    d = clamp((x - 16 - ax) / reach, -1, 1)
    knee = (ax + (x - 16 - ax) / 2, 23.5 * math.sqrt(max(0, 1 - d * d)))
    for a, b in ((knee, (ax, 0)), (knee, (x - 16, 0))):
        g.line([a, b], STEEL[0], 9)
        g.line([a, b], STEEL[4], 5.4)
    g.solid(box(x - 18, -10, x, 10), STEEL, 2, 3, lw=1.8)
    g.solid(box(x - 2.4, -24 if held else -12, x + 1.6, 12), BRASS, .8, 1.2, lw=1.2)
    for p in (knee, (ax, 0), (x - 14, 0)):
        g.solid(oval(*p, 3.8), BRASS, 1, 1.4, lw=1.4)
    for what, y in held:
        slug(g, x + 1, y, 1.36, 0, what == "spent")
    end = -88 - 8 * back - 2 * gap
    n = 9
    pts = [(-3, 25)] + [(lerp(-8, end + 6, i / (2 * n)), 25 + (4.4 if i % 2 else -4.4)) for i in range(2 * n + 1)] + [(end, 25)]
    g.line(pts, YELLOW, 2.2)


def cotton(g, x, y, s=1.0, t=0.0, mood=None, look=(0, 0), husk=True):
    """A ripe cotton boll, with or without a face."""
    ramp = ["#4a5270", "#a9b2cc", "#cdd4e6", "#e8ecf6", "#ffffff", "#ffffff"]
    with g.at(x, y, s):
        if husk:
            g.line([(0, 30), (3, 58)], "#3a2115", 7)
            g.line([(0, 30), (3, 58)], WOOD[3], 4)
            for a in (-62, -24, 24, 62):
                with g.at(0, 26, 1, a):
                    g.solid(curve([(-7, 8), (-9, -10), (0, -40), (9, -10), (7, 8)], 4, True), WOOD, 1.6, 2.4, lw=1.6)
        for px, py, r in ((-24, 6, 21), (24, 6, 21), (-13, -17, 21), (14, -17, 21), (0, 13, 23)):
            g.solid(oval(px, py + .8 * math.sin(t * 3 + px), r, n=24), ramp, 3, 4, lw=1.8)
        g.poly(oval(0, -2, 26, 22), ramp[3])
        for px, py in ((-19, -8), (17, -12), (-2, -24), (22, 8), (-24, 12)):
            g.line(curve([(px - 6, py + 2), (px, py - 3), (px + 6, py + 1)], 4), ramp[1], 1.6)
        if mood:
            with g.at(0, -2, .62):
                face(g, mood, t, look)


def fog(g, t, part=0.0):
    """Powder smoke that fills the picture. part 0..1 drives it out to the sides."""
    q = rnd(41, 400)
    for i in range(64):
        b = t - .032 * i
        if b <= 0:
            continue
        k = ease_out(b / .7)
        x, y = lerp(135, 300 * q[i] - 15, k), lerp(306, 30 + 440 * q[i + 70], k)
        if part:
            d = math.hypot(x - 135, y - 240) + 1
            x, y = x + (x - 135) / d * 330 * part, y + (y - 240) / d * 330 * part
        puff(g, x, y, (14 + 44 * k) * (.8 + .4 * q[i + 140]), int(2 * q[i + 210]))
