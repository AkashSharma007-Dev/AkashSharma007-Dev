"""EP10 The needle gun, in the pixel style. Usage: python pixel/ep10.py stills [t,t,...] | sound | video | cover | all"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cast import *  # noqa: E402,F403

OUT = ROOT / "out" / "px10"
Hindi.load(OUT / "text.json")
POKES = (.34, .8, 1.26)
POT_X, POT_Y, POT_S = 74, 262, 1.2
EDGE = POT_X + 62  # where the needle touches the pot


# ---------- can a needle break it? ----------
def meadow():
    g = G()
    g.cam(135, 240)
    field(g, 330, (214, 286))
    post(g, POT_X, 345, 150, 13)
    return g


def pinch(g, x, y):
    """Thumb and finger holding something, coming in from the right."""
    g.solid([(x + 62, y - 40), (x + 200, y - 60), (x + 200, y + 66), (x + 70, y + 44)], ["#0f1b30", "#1d3558", "#2f5486", "#4a79b5", "#7da8dc", "#c2dcf7"], 4, 6, lw=2)
    g.solid(curve([(x + 80, y - 30), (x + 40, y - 34), (x + 6, y - 16), (x - 4, y - 6), (x + 4, y + 1), (x + 30, y - 6), (x + 80, y + 2)], 5, True), SKIN, 2.4, 4, lw=1.8)
    g.solid(curve([(x + 80, y + 34), (x + 40, y + 30), (x + 8, y + 16), (x - 3, y + 8), (x + 3, y - 1), (x + 34, y + 6), (x + 80, y + 4)], 5, True), SKIN, 2.4, 4, lw=1.8)
    g.solid(rbox(x + 1, y - 13, x + 12, y - 4, 3), ["#7c3a26", "#e8a987", "#f0c0a0", "#fbd9c0", "#fff0e2", "#ffffff"], 1, 1.4, lw=1)


def poke(g, x, gleam, T):
    """The needle with a red thread, its point at x, held from below."""
    y = POT_Y + 6
    eye = x + 107
    thread = curve([(eye, y), (eye + 16, y - 26 + 3 * math.sin(T * 7)), (eye - 14, y - 52), (eye + 12, y - 84 + 4 * math.sin(T * 5)), (eye + 60, y - 96)], 6)
    g.line(thread, "#3a0a14", 4.4)
    g.line(thread, "#ff4d5e", 2.4)
    with g.at(x + 57, y, .38, 90):
        needle(g, gleam)
    with g.at(x + 62, y, .8, 52):
        pinch(g, 0, 0)


def shot_poke(t, u, T):
    g = meadow()
    p = max(ease(1 - abs(t - q) / .17) for q in POKES)
    wob = 4 * math.sin(T * 30) if t > .5 else 0
    matka(g, POT_X - 5 * p, POT_Y, POT_S, "laugh" if t > .46 else "smug", T, (.9, .1), -2.4 * p + wob * .5)
    poke(g, EDGE + 15 * (1 - p), (t * 1.4) % 1, T)
    for i, q in enumerate(POKES):
        burst(g, EDGE, POT_Y + 6, t - q, 30, 9, WHITE, .18, i, 2)
        plate(g, t - q, "टिंग!", 196, 180, 24, YELLOW, BLACK, hold=.36)
    plate(g, T + .2, "सुई से फूटेगा?", W / 2, 88, 34, sub="CAN A NEEDLE BREAK IT?", shake=False)
    return g.im


def shot_yes(t, u, T):
    go = .66
    if t < go:  # inside the gun
        g = G()
        xray(g)
        g.cam(lerp(-34, 2, ease(t / go)), 6, 2.3 + .5 * t, -4)
        dreyse(g, cut=True, load=0, glow=True, pin=ease_in(seg(t, .46, .62)), t=T)
        burst(g, 26, 0, t - .6, 26, 12, YELLOW, .2, 3, 1.4)
        chip(g, 1, "X-RAY", CYAN)
        label(g, t - .02, "इस बंदूक में?", "INSIDE THIS GUN?", 13, 80)
        return g.im
    b = t - go
    g = meadow()
    if b < .03:
        matka(g, POT_X, POT_Y, POT_S, "panic", T, (1, 0))
    kick = 30 * math.exp(-b * 9)
    with g.at(EDGE + 276 + kick, POT_Y + 2, 1.1, 0, -1):
        dreyse(g)
    smash(g, POT_X, POT_Y, b * .9, POT_S)
    smoke(g, EDGE + 10, POT_Y, b, 12, 18, 46, 40, .9, 6, 180, 150)
    blast(g, EDGE + 20 + kick, POT_Y + 2, b, 58, 180)
    burst(g, POT_X, POT_Y, b, 130, 18, WHITE, .24, 5, 3)
    plate(g, b, "हाँ!", W / 2, 96, 60, GREEN, WHITE, sub="YES!")
    return g.im


# ---------- where the needle hides ----------
def shot_inside(t, u, T):
    g = G()
    xray(g)
    near, side = ease(seg(t, .6, 1.05)), ease(seg(t, 2.25, 2.62))
    g.cam(lerp(lerp(18, -34, near), 27, side), lerp(20, 3, near), lerp(lerp(.63, 2.9, near), 3.7, side), -52 * (1 - ease(seg(t, 0, .46))))
    scan = lerp(-210, 250, seg(t, .34, .66))
    if t < .66:
        dreyse(g)
    if t > .34:
        with g.clip(box(-400, -300, scan, 300)):
            if t < .7:
                xray(g)
            dreyse(g, cut=True, load=0, glow=t < 2.3, pin=.04 + .04 * math.sin(T * 9), t=T)
        if t < .66:
            g.line([(scan, -90), (scan, 90)], CYAN, 3)
    if t > 4.0:
        k = 9 + 1.6 * math.sin(T * 14)
        g.poly(oval(26.4, 0, k * .62, k * .7), None, YELLOW, .9)
    chip(g, 1, "X-RAY", CYAN)
    label(g, t - 1.05, "लंबी सुई", "A LONG NEEDLE", 13, 80, g.p(-26, -1), hold=1.2)
    label(g, t - 2.66, "गोली", "BULLET", 13, 80, g.p(46, -3), hold=1.3)
    label(g, t - 3.1, "बारूद", "POWDER", 13, 330, g.p(12, 5))
    label(g, t - 4.0, "छुपी हुई टोपी", "THE HIDDEN CAP", 13, 80, g.p(26, -4))
    return g.im


# ---------- slow motion ----------
THROUGH = ((0, -3), (.62, -1), (.74, 3), (1.5, 6), (2.86, 18.6), (3.56, 22), (3.62, 22), (3.7, 25))


def tip_at(t):
    for (a, x0), (b, x1) in zip(THROUGH, THROUGH[1:]):
        if t < b:
            return lerp(x0, x1, seg(t, a, b))
    return THROUGH[-1][1]


def shot_pierce(t, u, T):
    tip, hit = tip_at(t), 3.7
    g = G()
    xray(g)
    g.cam(lerp(4, 20, ease(seg(t, .3, 3.2))), 0, 5.0, -90)
    dreyse(g, cut=True, load=0, pin=(tip + 3) / 28, t=T)
    b = t - .7
    burst(g, 0, 0, b, 13, 12, PAPER[4], .3, 5, .8)
    if b > 0:  # torn paper round the hole
        for m in (-1, 1):
            g.poly([(0, m * 1.8), (3.6, m * 3.6), (1.6, m * 5.4), (-.4, m * 5)], PAPER[4], PAPER[0], .5)
    if tip > 3:  # grains pushed out of the way
        q = rnd(77, 60)
        for i in range(16):
            x = 3 + (tip - 3) * q[i]
            y = (2.6 + 1.6 * abs(math.sin(T * 12 + i))) * (1 if i % 2 else -1)
            g.dot(x, y, "#c9c9d6" if i % 3 else "#8f8f9c", 3)
    c = t - hit
    if c >= 0:
        k = ease_out(c / .2)
        for col, z in ((FIRE[2], 1), (FIRE[3], .78), (FIRE[4], .56), (FIRE[6], .32)):
            g.poly([(24 + (15 if i % 2 else 7.4) * k * z * math.cos(i * math.pi / 9), (15 if i % 2 else 7.4) * k * z * .82 * math.sin(i * math.pi / 9)) for i in range(18)], col)
    chip(g, 1, "SLOW MOTION", CYAN)
    label(g, t - .1, "सुई चली...", "THE NEEDLE MOVES", 13, 80, None, hold=.56)
    label(g, t - .72, "कागज़ चीरा", "THROUGH THE PAPER", 13, 80, g.p(1, 4), hold=.8)
    label(g, t - 1.6, "बारूद के पार", "THROUGH THE POWDER", 13, 80, g.p(tip - 2, 2), hold=1.3)
    label(g, t - 2.98, "टोपी पर...", "TO THE CAP", 13, 80, g.p(27, 2), hold=.68)
    plate(g, c, "ठक!", 196, 340, 38)
    return g.im


def shot_burn(t, u, T):
    off = 150 * ease_in(seg(t, .1, .62))
    g = G()
    xray(g)
    g.cam(20 + off * .92, 0, 5.0, -90)
    dreyse(g, cut=True, pin=1, t=T)
    gas(g, lerp(24, .6, ease(seg(t, 0, .16))), 28 + off, 8.6, T)
    with g.at(off, 0):
        acorn(g)
    streaks(g, T, FIRE[5], 12, 1500, 15, 70, True, (90, 180))
    chip(g, 1, "SLOW MOTION", CYAN)
    label(g, t - .02, "बारूद जला!", "THE POWDER BURNS", 13, 80)
    return g.im


def shot_hit(t, u, T):
    hit = .16
    g = G()
    g.cam(135, 240, 1.0 + .05 * u)
    field(g, 330, (60, 286))
    post(g, 186, 340, 150, 12)
    b = t - hit
    if b < 0:
        matka(g, 186, 262, 1.4, "panic", T, (-1, 0))
        x = lerp(-60, 118, t / hit)
        for i in range(5):
            g.line([(x - 150, 250 + i * 6), (x - 30, 250 + i * 6)], WHITE, 1.4)
        with g.at(x - 60, 262, 1.9):
            g.solid(curve([(30, -7), (40, -7.6), (49, -5), (54, 0), (49, 5), (40, 7.6), (30, 7)], 5, True), LEAD, 1.4, 2.2, lw=1)
    smash(g, 186, 262, b * .9, 1.4, 9)
    burst(g, 186, 262, b, 120, 18, WHITE, .24, 5, 3)
    plate(g, b, "धाँय!", W / 2, 104, 52)
    return g.im


# ---------- loading: like a door latch ----------
def shot_ask(t, u, T):
    g = G()
    rays(g, T, 135, 240)
    g.cam(-20, 4, 1.24 + .1 * u, -14 + 3 * math.sin(T * 7))
    dreyse(g)
    label(g, t - .04, "और भरना?", "AND LOADING IT?", 13, 80)
    return g.im


def latch(g, k):
    """An old blue door with a sliding brass bolt. k = 1 shut, 0 open. Origin in the middle of the bolt."""
    door = ["#0c2a3a", "#1c4f66", "#2a6d86", "#3b8ca6", "#62b2c8", "#a6dde8"]
    for i in range(-3, 3):
        g.solid(box(i * 46, -300, i * 46 + 46, 300), door, 1.6, 3, lw=1.6)
        for j in range(5):
            g.line([(i * 46 + 9 + 5 * j, -290 + 97 * ((i + j) % 4)), (i * 46 + 8 + 5 * j, -250 + 97 * ((i + j) % 4))], door[2], 1.2)
    for y in (-92, 92):
        g.solid(box(-150, y - 15, 92, y + 15), door, 2, 3, lw=1.8)
        for x in (-104, -58, -12, 34, 78):
            g.solid(oval(x, y, 4), STEEL, 1, 1.4, lw=1.2)
    g.solid(box(92, -300, 260, 300), WOOD, 4, 6, lw=2)  # the frame
    for y in range(-280, 300, 44):
        g.line([(112, y), (116, y + 28)], WOOD[2], 1.6)
    g.solid(rbox(-96, -23, 74, 23, 3), BRASS, 2, 3, lw=1.8)
    for x in (-88, 66):
        for y in (-16, 16):
            g.solid(oval(x, y, 3), STEEL, .8, 1, lw=1)
    g.solid(rbox(98, -19, 126, 19, 3), BRASS, 2, 3, lw=1.8)
    x = -52 * (1 - k)
    lying(g, -78 + x, 118 + x, 0, 8, STEEL, lw=1.8)
    for a in (-66, 26):
        g.solid(rbox(a, -14, a + 16, 14, 4), BRASS, 1.6, 2.4, lw=1.6)
    if k > .8:
        g.solid(rbox(100, -14, 116, 14, 4), BRASS, 1.6, 2.4, lw=1.6)
    g.solid(box(-22 + x, 2, -12 + x, 26), STEEL, 1.4, 2, lw=1.6)
    g.solid(oval(-17 + x, 32, 10), STEEL, 2, 3, lw=1.6)


SLIDES = (.34, .86, 1.3)


def shot_latch(t, u, T):
    k = 1 - ease(seg(t, .2, SLIDES[0])) + ease(seg(t, .72, SLIDES[1])) - ease(seg(t, 1.16, SLIDES[2]))
    g = G()
    g.cam(6, 0, 1.28 + .06 * u)
    latch(g, k)
    x = -17 - 52 * (1 - k)
    with g.at(x, 38):  # the hand on the knob
        g.solid([(-16, 40), (26, 34), (60, 260), (-20, 260)], ["#4a1430", "#8a2450", "#b8386a", "#dc5a86", "#f58fae", "#ffd0dc"], 4, 6, lw=2)
        g.solid(rbox(-24, 4, 32, 48, 16), SKIN, 3, 5, lw=1.8)
        for i in range(3):
            g.solid(rbox(-22 + i * 16, -16, -8 + i * 16, 16, 7), SKIN, 2, 3, lw=1.6)
    for q in SLIDES:
        burst(g, 100 if q == SLIDES[1] else -80, 0, t - q, 50, 12, YELLOW, .2, 4, 2.4)
    label(g, t - .04, "दरवाज़े की कुंडी जैसा!", "JUST LIKE A DOOR LATCH", 13, 80)
    return g.im


def shot_load(t, u, T):
    land, shut = 1.28, 2.42
    lift = ease(seg(t, .02, .16)) - ease(seg(t, 2.28, shut))
    pull = ease(seg(t, .18, .62)) - ease(seg(t, 1.92, 2.26))
    g = G()
    rays(g, T, 135, 270, "#123a3a", "#184a48")
    g.cam(-24, -4, 1.98 + .08 * u)
    dreyse(g, lift, pull, load=None if t < land else -44 * pull)
    if t < land:
        h = 92 * (1 - ease_in(seg(t, .96, land)))
        if t > .9:
            with g.at(0, -3 - h, .9):
                dround(g, -44)
    if t < .62 or 1.9 < t < 2.3:  # which way it goes
        m = 1 if t > 1 else -1
        for i in range(3):
            x = -34 + m * (((T * 2 + i / 3) % 1) * 44 - 22)
            g.poly([(x + m * 5, -46), (x - m * 4, -52), (x - m * 4, -40)], YELLOW, BLACK, 1)
    for q, x, y in ((.62, -76, -20), (land, -26, -10), (shut, -32, 26)):
        burst(g, x, y, t - q, 30, 12, WHITE if q != shut else YELLOW, .22, 4, 1.6)
    mini = G("#2a6d86", (84, 84))
    mini.cam(-6, 6, .42)
    latch(mini, 1 - pull)
    inset(g, mini.im, 102, 318, 84, 84, 1)
    n = 1 if t < .92 else 2 if t < 1.86 else 3
    chip(g, 1, f"STEP {n} OF 3", YELLOW)
    label(g, t - .06, "पीछे खींचो", "PULL IT BACK", 13, 80, hold=.84)
    label(g, t - .94, "कारतूस रखो", "DROP THE CARTRIDGE", 13, 80, hold=.9)
    label(g, t - 1.88, "बंद करो", "SHUT IT", 13, 80)
    plate(g, t - shut, "खट!", 135, 160, 40, sub="LOADED")
    return g.im


# ---------- 1866 ----------
A_SHOTS, P_SHOTS = (2.86, 3.92), (4.5, 4.85, 5.2, 5.55, 5.9)
A_GO, P_GO = 1.4, 4.3


def row(g, x, y, left):
    """Five little pots, some of them gone."""
    for i in range(5):
        if i < 5 - left:
            for a, b in (((-4, -4), (4, 4)), ((-4, 4), (4, -4))):
                g.line([(x + i * 16 + a[0], y + a[1]), (x + i * 16 + b[0], y + b[1])], BLACK, 4)
                g.line([(x + i * 16 + a[0], y + a[1]), (x + i * 16 + b[0], y + b[1])], RED, 2)
        else:
            matka(g, x + i * 16, y, .13, "smug")


def standing(t, T):
    """Top half: Austria loads from the front, standing up."""
    g = G(size=(W, 190))
    g.sky(("#241a4a", "#4a2560", "#8a3a68", "#c94f5f"), 0, 190)
    g.cam(0, 0)
    n = sum(t >= q for q in A_SHOTS)
    b = min([t - q for q in A_SHOTS if t >= q] or [9])
    again = .36  # how long he keeps aiming after a shot
    on = A_GO <= t < A_SHOTS[1] and b > again
    if on:
        beat = (T % .4) / .4
        down = 1 - abs(2 * beat - 1)
        ramming(g, T, down, 4 * down, AUSTRIAN)
    else:
        with g.at(-86, 40, .76):
            soldier(g, T, 0, True, (1, .3), AUSTRIAN, False)
        with g.at(-31 - 8 * math.exp(-b * 14), 43, .36):
            enfield(g)
            for x in (-66, 40):
                g.solid(rbox(x - 13, -9, x + 13, 15, 8), SKIN, 3, 5, lw=4)
    g.cam(135, 95)
    row(g, 187, 138, 5 - n)
    burst(g, 171 + 16 * n, 138, b, 26, 9, WHITE, .16, n, 2)
    smoke(g, 178, 134, b, 8, 9, 22, 22, .8, 8, -50, 120)
    blast(g, 172, 138, b, 24, 0)
    a0 = A_GO if n == 0 else A_SHOTS[0] + again
    g.d.rectangle([146, 158, 254, 174], fill=rgb(BLACK))
    g.d.rectangle([148, 160, 251, 171], fill=rgb("#3a1f4a"))
    if on:
        g.d.rectangle([148, 160, 148 + int(103 * clamp((t - a0) / (A_SHOTS[n] - a0))), 171], fill=rgb(YELLOW))
    g.text(200, 163, "LOADING" if on else "FIRE!" if b < again else "READY", WHITE, 1, "c", BLACK)
    return g, n


def lying_down(t, T):
    """Bottom half: Prussia works the bolt, lying in the grass."""
    h = H - 190
    g = G(size=(W, h))
    g.cam(135, h / 2)
    field(g, 128, (120, 104))
    n = sum(t >= q for q in P_SHOTS)
    b = min([t - q for q in P_SHOTS if t >= q] or [9])
    post(g, 226, 236, 80, 6)
    if n < 5:
        y = 214 - (70 * (1 - ease_in(seg(b, .06, .2))) if n else 0)
        if b > .05:
            matka(g, 226, y, .42, "panic" if t > P_GO - .4 else "laugh", T, (-1, .1))
    if n:
        smash(g, 226, 214, b * .9, .5, 8 + n, 12)
        burst(g, 226, 214, b, 40, 10, WHITE, .16, n, 2)
    kick = 14 * math.exp(-b * 16)
    work = seg(b, .08, .3)  # bolt back and shut again between the shots
    pull = math.sin(math.pi * work) if n < 5 else 0
    with g.at(48, 236, .56):
        prone(g, T, kick, look=.6, bolt=(1.0 if .1 < work < .95 and n < 5 else 0.0, pull))
    mx, my = 48 + (120 + 232 * .61) * .56, 236 - 34 * .56
    smoke(g, mx, my, b, 6, 9, 22, 20, .5, n, -30, 120)
    blast(g, mx, my, b, 24, 0, n)
    g.solid([(-10, 246)] + [(x, 242 + 4 * math.sin(x * .7) - (6 if (x // 9) % 2 else 0)) for x in range(-5, 280, 9)] + [(280, 246), (280, 330), (-10, 330)], GRASS, 3, 5, lw=2)
    row(g, 150, 264, 5 - n)
    return g, n


def shot_war(t, u, T):
    top, a = standing(t, T)
    low_, p = lying_down(t, T)
    if t >= P_GO - .1:
        top.tint("#05060d", .4)
    elif t >= A_GO:
        low_.tint("#05060d", .4)
    g = G()
    g.im.paste(top.im, (0, 0))
    g.im.paste(low_.im, (0, 190))
    g.d.rectangle([0, 188, W, 193], fill=rgb(BLACK))
    g.d.rectangle([0, 190, W, 191], fill=rgb(CREAM))
    label(g, t - .3, "ऑस्ट्रिया: खड़े होकर", "AUSTRIA: STANDING UP", 13, 50)
    label(g, t - (.5 if t < P_GO - .1 else 0), "प्रशिया: लेटकर", "PRUSSIA: LYING DOWN", 13, 204)
    score(g, 236, 86, a, "#8a3a68")
    score(g, 236, 236, p, "#1f9d55")
    plate(g, t - .12, "1866", 120, 266, 6, YELLOW, BLACK, hold=1.1)
    if t > A_GO - .1 and t < 6.08:
        clock(g, 135, 191, 19, seg(t, A_GO, A_SHOTS[1] + .16) if t < P_GO - .1 else seg(t, P_GO, P_SHOTS[-1] + .1))
        g.text(158, 197, "1 MINUTE", WHITE, 1, "l", BLACK)
    plate(g, t - 6.08, "5 - 2", 120, 266, 6, YELLOW, BLACK)
    return g.im


# ---------- seven weeks ----------
def page(g, x, y, n, rot=0.0, s=1.0):
    with g.at(x, y, s, rot):
        g.solid(box(-66, -80, 66, 80), PAPER, 2, 4, lw=2)
        g.solid(box(-66, -80, 66, -48), REDCOAT, 2, 3, lw=2)
        for m in (-34, 34):
            g.solid(rbox(m - 5, -92, m + 5, -66, 3), STEEL, 1.4, 2, lw=1.6)
    if rot == 0:
        g.text(x, y - 71, "WEEK", WHITE, 2, "c")
        g.text(x + 5, y - 34, str(n), "#2a0613", 14, "c")


def shot_weeks(t, u, T):
    flips = [.2 + i * .15 for i in range(6)]
    g = G()
    rays(g, T, 135, 262, "#7a2036", "#912a40")
    g.cam(135, 240)
    n = 1 + sum(t >= q for q in flips)
    page(g, 135, 238, n)
    for i, q in enumerate(flips):
        b = t - q
        if 0 <= b < .2:
            page(g, 135 + 1300 * b, 238 - 700 * b, i + 1, 260 * b + .1)
    label(g, t - .02, "जंग कितनी चली?", "HOW LONG WAS THE WAR?", 13, 80, hold=1.2)
    plate(g, t - 1.0, "7 हफ़्ते में ख़त्म!", W / 2 - 8, 362, 29, sub="OVER IN 7 WEEKS")
    return g.im


def shot_victory(t, u, T):
    g = G()
    rays(g, T, 135, 262, "#1c2c60", "#26397a")
    q = rnd(47, 160)
    for i in range(44):  # paper confetti
        y = (q[i] * 520 + t * (110 + 90 * q[i + 50])) % 520 - 20
        x = q[i + 100] * W + 9 * math.sin(T * 4 + i)
        g.d.rectangle([x, y, x + 3 + i % 3, y + 3], fill=rgb((YELLOW, WHITE, RED, "#5fc6f2")[i % 4]))
    hop = -3 * abs(math.sin(T * 9))
    with g.at(120, 322 + hop, 1.85, 2 * math.sin(T * 5)):
        soldier(g, T, 0, False, (.8 * math.sin(T * 3), -.2), PRUSSIAN, False)
        spike(g)
    with g.at(222, 300 + hop, .86, 8 * math.sin(T * 5)):  # and the needle that did it
        needle(g, (t * .9) % 1)
        for i in range(3):
            g.solid(rbox(-15, 52 + i * 13, 17, 64 + i * 13, 6), ["#3a1512", "#a8432c", "#d0603e", "#ee8a5c", "#ffb184", "#ffd9ab"], 2, 3, lw=1.8)
    z = 9 + 5 * math.sin(T * 14)
    x, y = 222 + 9 * math.sin(T * 5) * .86, 168 + hop
    g.poly([(x, y - z), (x + 2, y - 2), (x + z, y), (x + 2, y + 2), (x, y + z), (x - 2, y + 2), (x - z, y), (x - 2, y - 2)], WHITE)
    plate(g, t - .14, "प्रशिया जीता!", W / 2, 100, 38, YELLOW, BLACK, sub="PRUSSIA WON")
    return g.im


# ---------- the flaw ----------
def shot_leak(t, u, T):
    bang_ = 2.36
    b = t - bang_ if t < 3.26 else t - 3.26
    done = t > bang_ + .07
    g = G()
    g.cam(135, 240)
    field(g, 300, (228, 262))
    g.cam(lerp(70, 84, ease(seg(t, 0, 2))), -60, 1.56)
    kick = 11 * math.exp(-b * 12) if b > 0 else 0
    prone(g, T, kick, done, 0 if not done else 1.6 * math.sin(T * 26) if b < .5 else -1.4, hop=26 * math.sin(math.pi * seg(b, .05, .5)) if done else 0)
    x, y = 113 - kick, -36
    leak(g, x, y, b, T)
    smoke(g, 104, -44, b - .05, 14, 13, 44, 34, 1.4, 15, 230, 150)
    if done:
        for i in range(4):  # his moustache smokes
            v = (T * .8 + i / 4) % 1
            puff(g, 49 + 9 * v + 3 * math.sin(T * 3 + i * 2), -46 - 54 * v, 4.4 * (1 - v) + 1, 1)
    turf(g)
    if 1.0 < t < bang_:
        s = G("#0e2740", (100, 76))
        s.cam(16, 0, 1.62)
        dreyse(s, cut=True, load=0, t=T)
        s.poly(box(.4, -9, 26, 9), None, YELLOW if int(T * 7) % 2 else WHITE, 1.6)
        inset(g, s.im, 158, 62, 100, 76, t - 1.0)
    label(g, t - .1, "पर एक कमी थी...", "BUT IT HAD ONE FLAW", 13, 80, hold=.84)
    label(g, t - 1.04, "कागज़ का कारतूस", "PAPER CARTRIDGE", 13, 80, None, hold=1.3)
    if b >= 0:
        blast(g, 120 + 232 * .61, -34, b, 40, 0)
    plate(g, t - bang_ - .1, "आग पीछे से भी!", W / 2, 104, 33, sub="FIRE CAME OUT THE BACK")
    return g.im


# ---------- tomorrow ----------
def shot_case(t, u, T):
    land = 1.32
    g = G()
    spotlight(g)
    g.cam(135, 240)
    if t < land:  # the paper one burns away
        k = seg(t, .15, 1.2)
        with g.at(135, 262, 1.7):
            with g.clip(box(-60, -120 + 190 * k, 60, 90)):
                cartridge(g)
            for i in range(5):
                flame(g, -14 + i * 7, -88 + 158 * k + 3 * math.sin(i * 2), .75 + .2 * math.sin(i + T * 9), T, i)
        for i in range(10):
            v = (T * .7 + i / 10) % 1
            g.dot(110 + 50 * rnd(48, 10)[i] + 6 * math.sin(T * 4 + i), 330 - 260 * v, FIRE[3 if i % 2 else 5], 2)
        if t > land - .16:
            with g.at(135, lerp(-120, 262, ease_in(seg(t, land - .16, land))), 1.55):
                brass_case(g)
    else:
        b = t - land
        y = 262 - 26 * abs(math.sin(b * 9)) * math.exp(-b * 5)
        with g.at(135, y, 1.55, 9 * math.exp(-b * 4) * math.sin(b * 16)):
            brass_case(g)
            v = (T * .7) % 1  # a gleam runs down it
            if v < .5:
                with g.clip(box(-24, -60, 24, 54)):
                    g.line([(-30, -74 + 300 * v), (30, -96 + 300 * v)], WHITE, 7)
        for m in (-1, 1):
            puff(g, 135 + m * (46 + 90 * b), 374, 13 * (1 - b / .4), 1)
        burst(g, 135, 262, b, 150, 20, YELLOW, .3, 5, 3)
        z = 13 + 5 * math.sin(T * 9)
        g.poly([(172, 164 - z), (174, 162), (172 + z, 164), (174, 166), (172, 164 + z), (170, 166), (172 - z, 164), (170, 162)], WHITE)
    label(g, t - .06, "इसका इलाज?", "THE CURE?", 13, 80, hold=1.2)
    plate(g, t - 2.0, "पीतल का डिब्बा!", W / 2, 100, 34, YELLOW, BLACK, sub="A LITTLE BRASS CASE")
    return g.im


def shot_end(t, u, T):
    return endcard(t, T, "EP 11 - THE BRASS CASE", "डिब्बे से?!")


def build():
    r = Reel(OUT, 38.0)
    for a, b, fn in ((0.0, 1.8, shot_poke), (1.8, 3.2, shot_yes), (3.2, 8.0, shot_inside), (8.0, 12.0, shot_pierce), (12.0, 12.6, shot_burn), (12.6, 13.2, shot_hit),
                     (13.2, 13.9, shot_ask), (13.9, 15.4, shot_latch), (15.4, 18.2, shot_load), (18.2, 24.6, shot_war), (24.6, 26.2, shot_weeks), (26.2, 27.8, shot_victory),
                     (27.8, 32.2, shot_leak), (32.2, 35.4, shot_case), (35.4, 38.0, whip(shot_end, 2.35, .25))):
        r.shot(a, b, fn)
    for t, amp in ((2.46, 9), (8.7, 4), (11.7, 7), (12.76, 8), (14.24, 3), (14.76, 4), (15.2, 3), (16.02, 3), (16.68, 3), (17.82, 5), (30.16, 9), (31.06, 8), (25.6, 6), (33.52, 6)):
        r.kick(t, amp, .22)
    for q in A_SHOTS + P_SHOTS:
        r.kick(18.2 + q, 5, .16)
    for t in (2.46, 12.76, 30.16, 31.06):
        r.flash(t, .12)
    for t in (3.2, 8.0, 13.2, 13.9, 15.4, 18.2, 24.6, 26.2, 27.8, 32.2, 35.4):
        r.flash(t, .08, WHITE, .45)
    return r


STARTS = dict(l1=0, l2=3.2, l3=8.0, l4=13.2, l5=18.2, l6=24.6, l7=27.8, l8=32.2)

MUSIC = [(0, 1.8, "bounce"), (1.8, 2.4, "rise"), (2.4, 3.2, "crash"), (3.2, 8.0, "groove"), (8.0, 9.6, "inside"), (9.6, 11.6, "heart"), (11.6, 12.6, "riser"), (12.6, 13.2, "crash"),
         (13.2, 18.2, "bounce"), (18.2, 19.6, "march"), (19.6, 22.4, "plod"), (22.4, 24.6, "drive"), (24.6, 26.2, "climb"), (26.2, 27.8, "hero"), (27.8, 30.0, "tense"), (30.0, 32.2, "fail"),
         (32.2, 33.4, "sad"), (33.4, 35.4, "hero"), (35.4, 38.0, "drive")]

FXS = [(q, "tak", .7, (1.9 + .15 * i,), .3) for i, q in enumerate(POKES)] + [(1.8, "whoosh", .3), (2.3, "slide", .2, (500, 2400, .14)), (2.46, "bang", 1.7), (2.5, "shatter", 1.0, (), -.3)]
FXS += [(3.24, "whoosh", .35, (.4, 400, 2400)), (3.54, "slide", .16, (400, 1700, .3)), (3.85, "whoosh", .25, (.4, 1600, 500)), (5.46, "whoosh", .25, (.36, 700, 2200)), (7.2, "chime", .4),
        (8.1, "scrape", .3, (51,)), (8.7, "tear", 1.2, (.3,)), (9.5, "scratch", .32, (1.4, 52)), (11.0, "slide", .12, (300, 900, .6)), (11.7, "tak", 1.4, (1.1,)), (11.72, "fire", .7, (.5,)),
        (12.0, "fire", .9, (.7,)), (12.1, "whoosh", .5, (.5, 400, 4200)), (12.76, "bang", 1.5), (12.8, "shatter", 1.0, (), .3)]
FXS += [(13.9 + q, "click", 1.4) for q in SLIDES] + [(13.9 + q, "knock", .7, (1.2,)) for q in SLIDES] + [(13.9 + q - .14, "scrape", .4, (53 + i,)) for i, q in enumerate(SLIDES)]
FXS += [(15.44, "click", .8), (15.6, "scrape", .5, (56,)), (16.02, "click", 1.4), (16.02, "knock", .7, (1.1,)), (16.68, "knock", .9, (1.5,)), (17.34, "scrape", .5, (57,)), (17.68, "click", 1.2), (17.82, "click", 1.8), (17.82, "knock", 1.0, (.9,))]
FXS += [(19.6 + .4 * i, "knock", .35, (1.2,), -.3) for i in range(3)] + [(21.4 + .4 * i, "knock", .35, (1.2,), -.3) for i in range(2)] + [(18.2 + q, "bang", 1.0) for q in A_SHOTS] + [(18.2 + q, "bang", .8 + .06 * i) for i, q in enumerate(P_SHOTS)]
FXS += [(18.2 + q + .04, "shatter", .4, (), .5) for q in P_SHOTS] + [(18.2 + q + .14, "click", .5) for q in P_SHOTS[:4]] + [(24.28, "chime", .5)]
FXS += [(24.8 + .15 * i, "tear", .5, (.12,)) for i in range(6)] + [(25.6, "stamp", 1.0), (26.2, "crash", .4), (26.34, "chime", .5), (27.8, "whoosh", .25), (30.16, "bang", 1.6), (30.18, "fire", 1.0, (.8,)),
        (30.4, "slide", .2, (500, 1500, .3)), (30.66, "knock", .5, (1.6,)), (31.06, "bang", 1.0), (31.08, "fire", .7, (.7,)), (31.56, "knock", .5, (1.6,)), (32.35, "fire", .6, (1.1,)), (33.38, "slide", .14, (2200, 500, .14)), (33.52, "bell", .9, (880,)), (33.52, "knock", .8, (1.3,)), (33.87, "bell", .3, (1100,)),
        (35.4, "slide", .16, (1500, 700, .28)), (35.68, "knock", .6, (1.3,)), (35.95, "pop", .4), (37.7, "whoosh", .5, (.3, 400, 5200))]


def cover():
    g = meadow()
    matka(g, POT_X, POT_Y, POT_S, "laugh", .1, (.9, .1))
    poke(g, EDGE, .4, .1)
    burst(g, EDGE, POT_Y + 6, .08, 34, 10, WHITE, .18, 1, 2.4)
    plate(g, 9, "सुई से फूटेगा?", W / 2, 104, 38)
    plate(g, 9, "इसी ने जंग जिताई", 126, 366, 26, YELLOW, BLACK)
    g.text(W / 2, 402, "EP 10 - THE NEEDLE GUN", YELLOW, 1, "c", BLACK)
    return g.im


if __name__ == "__main__":
    main(build, "PX10", STARTS, MUSIC, FXS, cover)
