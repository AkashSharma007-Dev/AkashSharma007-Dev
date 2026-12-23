"""EP11 The brass case, in the pixel style. Usage: python pixel/ep11.py stills [t,t,...] | sound | video | cover | all"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cast import *  # noqa: E402,F403

OUT = ROOT / "out" / "px11"
Hindi.load(OUT / "text.json")


# ---------- a brass balloon ----------
HIT, LAND, POP = .14, .86, 3.3


def shot_balloon(t, u, T, words=True):
    g = G()
    g.cam(135, 240)
    field(g, 330, (140, 286))
    px, cx, rest = 74, 202, 345 - 74 * .72
    post(g, px, 345, 150, 13)
    post(g, cx, 345, 150, 13)
    b = t - HIT
    rock = 9 * math.exp(-b * 5) * math.sin(b * 26) if b > 0 else 0
    lean = ease(seg(t, 2.4, 3.0))
    mood = "panic" if 0 < b < .5 or t > 2.45 else "worry" if t > 1.3 else "smug"
    matka(g, px - 6 * lean, 262, 1.15, mood, T, (1, .1) if t > .6 else (.7, -.9), rock - 6 * lean)
    size = 0
    if t < HIT:
        k = t / HIT
        x, y, r = lerp(262, 122, k), lerp(150, 212, k), 260 * k
    elif t < LAND:
        k = seg(t, HIT, LAND)
        x, y, r = lerp(122, cx, k), lerp(212, rest, k) - 280 * k * (1 - k), 360 * k
    else:
        x, y, r = cx, rest, 5 * math.exp(-(t - LAND) * 9) * math.sin((t - LAND) * 40)
        size = ease(seg(t, 2.3, 3.2)) * (1 + .04 * math.sin(T * 44)) if t < POP else .4 * math.exp(-(t - POP) * 12) * math.cos((t - POP) * 45)
    with g.at(x, y, .72, r):
        brass_case(g, size)
        if size > .3:  # shine and stretch marks
            g.poly(oval(-30 * size, -24, 6, 13), "#fff6c8")
    if words and .1 < size and t < POP:
        for m in (-1, 1):
            arrows(g, cx + m * (22 + 40 * size), rest - 6, 0 if m > 0 else 180, t, 2, 7, 4.6)
    burst(g, 120, 214, b, 46, 12, YELLOW, .24, 2, 2.4)
    burst(g, cx, rest, t - POP, 110, 18, WHITE, .24, 5, 3)
    if words:
        plate(g, b, "टन!", 100, 158, 26, YELLOW, BLACK, hold=.5)
        plate(g, T + .2, "पीतल का गुब्बारा?!", W / 2, 88, 29, sub="A BRASS BALLOON?!", shake=False)
    return g.im


# ---------- yesterday's gun ----------
def shot_face(t, u, T):
    fire, black = 2.72, 3.3
    b = t - fire
    g = G()
    g.cam(135, 240)
    field(g, 300, (228, 262))
    g.cam(*fly(t, (0, 80, -62, 1.36), (2.2, 78, -60, 1.5), (2.7, 58, -62, 2.1)))
    kick = 11 * math.exp(-b * 12) if b > 0 else 0
    done = t > black
    prone(g, T, kick, done, 1.6 * math.sin(T * 26) if done else -1.8 if b > 0 else 0, hop=26 * math.sin(math.pi * seg(t, black, black + .5)) if done else 0)
    leak(g, 113 - kick, -36, b * .62, T)
    smoke(g, 92, -48, b - .1, 14, 13, 40, 34, 1.5, 15, 230, 150)
    turf(g)
    if 1.5 < t < fire:
        s = G("#0e2740", (100, 76))
        s.cam(16, 0, 1.62)
        dreyse(s, cut=True, load=0, t=T)
        s.poly(box(.4, -9, 26, 9), None, YELLOW if int(T * 7) % 2 else WHITE, 1.6)
        inset(g, s.im, 158, 62, 100, 76, t - 1.5)
    if t < 3.3:
        chip(g, t, "EP 10 - YESTERDAY", CYAN)
    label(g, t - .1, "कल वाली बंदूक", "YESTERDAY'S GUN", 13, 80, hold=1.4)
    label(g, t - 1.54, "कागज़ का कारतूस", "PAPER CARTRIDGE", 13, 80, None, hold=1.1)
    plate(g, t - 3.36, "सीधी मुँह पर!", W / 2, 104, 38, sub="RIGHT IN THE FACE")
    return g.im


# ---------- like a tiffin ----------
def shot_tiffin(t, u, T):
    shut = 2.86
    g = G()
    rays(g, T, 135, 270, "#7a3214", "#8c3e1a")
    if t < shut:
        gap = ease_out(seg(t, .9, 1.3)) * (1 - ease_in(seg(t, shut - .16, shut - .02)))
        g.cam(-34 * gap, lerp(-96, -118, gap), lerp(1.34, 1.03, gap))
        with g.at(0, -330 * (1 - ease_in(seg(t, 0, .2)))):
            tiffin(g, gap)
        burst(g, 0, 0, t - .2, 90, 14, CREAM, .22, 4, 2.4)
        label(g, t - .3, "टिफ़िन जैसा!", "LIKE A LUNCH BOX", 13, 64, hold=.98)
        if gap > .9:
            label(g, t - 1.42, "टोपी", "CAP", 13, 316, g.p(-12, -60))
            label(g, t - 1.84, "बारूद", "POWDER", 13, 214, g.p(-24, -156))
            label(g, t - 2.3, "गोली", "BULLET", 13, 112, g.p(-12, -270))
    else:
        b = t - shut
        g.cam(0, -22, 1.72 + .1 * b)
        hop = -22 * abs(math.sin(b * 9)) * math.exp(-b * 5)
        with g.at(0, 14 + hop, 1, 6 * math.exp(-b * 5) * math.sin(b * 20)):
            metal(g)
        burst(g, 0, 0, b, 130, 20, YELLOW, .28, 5, 2)
        plate(g, b - .06, "सब एक डिब्बे में!", W / 2, 88, 32, YELLOW, BLACK, sub="ALL IN ONE BOX")
    return g.im


# ---------- inside, slowly ----------
STRIKE, LIT, STUCK = 1.6, 2.2, 3.98


def shot_inside(t, u, T):
    g = G()
    xray(g)
    g.cam(*fly(t, (0, 0, 0, 1.3), (1.0, 0, 10, 1.5), (1.5, 0, 66, 2.5), (2.2, 0, 66, 2.5), (2.8, 0, -4, 1.75), (3.3, 0, -4, 1.75), (4.0, 12, -14, 2.6), (5.6, 14, -16, 2.8)))
    seat = 240 * (1 - ease(seg(t, .05, .72)))
    pin = ease_in(seg(t, STRIKE - .12, STRIKE))
    size = ease(seg(t, 3.2, STUCK))
    breech(g, seat, pin)
    with g.at(0, seat):
        metal(g, size, "powder", True, T, pin)
        if t > LIT:
            with g.clip(box(-60, lerp(60, -60, ease_in(seg(t, LIT, 2.95))), 60, 90)):
                metal(g, size, "fire", True, T, pin)
    burst(g, 0, 76, t - STRIKE, 22, 14, YELLOW, .24, 4, 1.4)
    if 3.15 < t < STUCK:
        for m in (-1, 1):
            for y in (-34, -6, 22):
                arrows(g, m * 6, y, 0 if m > 0 else 180, t, 1, 13, 4.4, WHITE)
    if t > STUCK:
        for m in (-1, 1):
            g.line([(m * 30.6, -52), (m * 30.6, 34)], YELLOW if int(T * 9) % 2 else WHITE, 1.6)
    chip(g, 1, "X-RAY" if t < STRIKE - .2 else "SLOW MOTION", CYAN)
    label(g, t - .1, "नली के अंदर", "INSIDE THE BARREL", 13, 80, hold=.9)
    label(g, t - 1.1, "टोपी पर चोट", "THE PIN HITS THE CAP", 13, 80, g.p(0, 68), hold=.98)
    label(g, t - 2.16, "बारूद जला", "THE POWDER BURNS", 13, 80, hold=.98)
    label(g, t - 3.2, "पीतल फूला...", "THE BRASS SWELLS...", 13, 80, g.p(28, -14), hold=.9)
    plate(g, t - 4.16, "चिपक गया!", W / 2, 104, 40, YELLOW, BLACK, sub="STUCK TO THE WALL")
    return g.im


def shot_sealed(t, u, T):
    go = 1.2
    off = 420 * ease_in(seg(t, go, 1.8))
    g = G()
    xray(g)
    x, y, z = fly(t, (0, 25, -44, 3.5), (.95, 25, -44, 3.5), (1.25, 0, -40, 1.8), (1.8, 0, -100, 1.5))
    g.cam(x, y, z)
    breech(g, 0, 1)
    with g.at(0, 0, 1, -90):
        gas(g, 50, 60 + off, 21, T)
    metal(g, 1, "fire", t < go, T, 1)
    if t >= go:
        with g.at(0, -off):
            turned(g, [(-122, 3), (-118, 9), (-108, 15), (-94, 20), (-82, 22), (-52, 22)], LEAD, lw=1.6)
        streaks(g, T, FIRE[5], 10, 1500, 16, 70, True, (100, 170))
    else:
        for m in (-1, 1):  # gas looks for a way back and finds none
            for i in range(3):
                v = (t * 1.9 + i / 3) % 1
                d = 1 - abs(2 * v - 1)
                g.disc(m * (26.6 + 1.6 * math.sin(i * 3 + T * 9)), -92 + 21 * d, 2.7 - .6 * d, FIRE[4 if i % 2 else 5], FIRE[1], 1)
            g.line([(m * 30.6, -66), (m * 30.6, 34)], YELLOW if int(T * 9) % 2 else WHITE, 1.4)
            if t > .5:
                for a, b in (((-4, -4), (4, 4)), ((-4, 4), (4, -4))):
                    g.line([(m * 27 + a[0], -60 + a[1]), (m * 27 + b[0], -60 + b[1])], BLACK, 3)
                    g.line([(m * 27 + a[0], -60 + a[1]), (m * 27 + b[0], -60 + b[1])], RED, 1.8)
    chip(g, 1, "SLOW MOTION", CYAN)
    label(g, t - .04, "गैस पीछे जाए?", "CAN THE GAS GO BACK?", 13, 80, hold=1.0)
    plate(g, t - 1.08, "रास्ता बंद!", W / 2, 104, 40, sub="NO WAY BACK", hold=.72)
    return g.im


def shot_three(t, u, T):
    """All the force goes to the bullet: three pots with one shot."""
    g = G()
    g.cam(135, 240, 1.0 + .05 * u)
    field(g, 320, (60, 280))
    xs = (62, 135, 208)
    g.solid(box(-10, 306, 280, 318), WOOD, 2, 3, lw=1.8)
    for x in xs:
        post(g, x, 312, 190, 8)
    x = lerp(-60, 420, t / .5)
    for i, px in enumerate(xs):
        b = t - (px + 40) / 960
        if b < 0:
            matka(g, px, 306 - 46 * .74, .74, "panic", T, (-1, 0))
        else:
            smash(g, px, 272, b * .85, .8, 8 + i, 20)
            burst(g, px, 272, b, 62, 12, WHITE, .2, i, 2.4)
    if x < 300:
        for i in range(5):
            g.line([(x - 170, 260 + i * 6), (x - 30, 260 + i * 6)], WHITE, 1.4)
        with g.at(x, 272, .42, 90):
            turned(g, [(-122, 3), (-118, 9), (-108, 15), (-94, 20), (-82, 22), (-52, 22)], LEAD, lw=1.6)
    plate(g, t - .1, "सारी ताक़त!", W / 2, 104, 42, sub="ALL THE FORCE")
    return g.im


# ---------- out it comes ----------
def shot_shrink(t, u, T):
    g = G()
    xray(g)
    size = 1 - ease(seg(t, .25, 1.1))
    pull = 360 * ease_in(seg(t, 1.55, 2.3))
    g.cam(*fly(t, (0, 14, -8, 2.6), (1.1, 14, -8, 2.6), (1.5, 0, 34, 1.6), (2.4, 0, 34, 1.6)))
    breech(g, pull)
    with g.at(0, pull):
        metal(g, size, "empty", False, T, 1)
        claw(g)
    for i in range(6):  # last wisps of smoke
        v = (t * .5 + i / 6) % 1
        puff(g, 9 * math.sin(i * 2.4 + t * 3), 30 - 150 * v + pull * .4, 9 * (1 - v), 1)
    if .2 < t < 1.2:
        for m in (-1, 1):
            for y in (-34, -6, 22):
                arrows(g, m * 24, y, 180 if m > 0 else 0, t, 1, 13, 4.4, WHITE)
    chip(g, 1, "SLOW MOTION", CYAN)
    label(g, t - .1, "पीतल सिकुड़ा", "IT SHRINKS BACK", 13, 80, g.p(28, -14), hold=1.3)
    label(g, t - 1.5, "हुक ने खींचा", "THE HOOK PULLS IT OUT", 13, 80, g.p(34, 70 + pull) if pull < 60 else None)
    return g.im


def shot_clang(t, u, T):
    land = .22
    g = G()
    g.cam(135, 240)
    field(g, 330, (216, 286))
    post(g, 128, 366, 130, 13)
    b = t - land
    dip = 6 * math.exp(-b * 9) if b > 0 else 0
    matka(g, 128, 284 + dip, 1.5, "smug" if b < 0 else "panic" if b < .4 else "worry", T, (0, -.95))
    y = lerp(-90, 158, t / land) if b < 0 else 158 + dip - 20 * abs(math.sin(b * 12)) * math.exp(-b * 6)
    with g.clip(box(-20, -200, 300, 194 + dip)):
        with g.at(128, y, .92, 9 * math.exp(-b * 4) * math.sin(b * 30) if b > 0 else 0):
            brass_case(g)
    burst(g, 128, 186, b, 120, 18, YELLOW, .28, 5, 3)
    plate(g, b, "टन!", 214, 130, 38, YELLOW, BLACK, sub="CLANG!")
    return g.im


# ---------- edge or middle ----------
def striker(g, x, y, k):
    """The firing pin comes in from the right. k 0..1."""
    d = 46 * (1 - k)
    with g.at(x + d * .8, y - d * .6, 1, 53):
        g.solid([(0, 0), (4, -9), (4, -30), (8, -34), (8, -120), (-8, -120), (-8, -34), (-4, -30), (-4, -9)], STEEL, 1.4, 2, lw=1.6)


def head(t, T, centre, hit, a, b, hi, en, year, big=False):
    g = G(size=(W, H if big else 240))
    x, y, full = (146, 268, 92) if big else (178, 132, 58)
    rays(g, T, x, y, a, b)
    r = full * ease_out(seg(t, 0, .2))
    k = t - hit
    push = 2 * math.exp(-k * 10) if k > 0 else 0
    if r > 4:
        case_head(g, x + push, y + push, r, centre, k > 0)
    if 0 < k < .5:  # the cap goes off
        col = YELLOW if int(k * 24) % 2 else WHITE
        g.poly(oval(x, y, (17 + 40 * k) if centre else r + 3, n=40), None, col, 5 * (1 - k * 1.6))
    sx = x if centre else x + r * .9
    if t > .5:
        striker(g, sx, y, ease_in(seg(t, hit - .14, hit)) - .5 * ease(seg(t, hit + .3, hit + .8)))
    burst(g, sx, y, k, 60, 14, YELLOW, .26, 5, 2.6)
    if k >= 0:
        blast(g, sx, y, k, 26, 180)
    return g, (lambda q, y0: (chip(q, t, year, YELLOW, 13, y0), label(q, t - .3, hi, en, 13, y0 + 26)))


def shot_heads(t, u, T):
    g = G()
    both = t > 3.0
    top, words = head(t, T, False, 2.24, "#3a1f5e", "#472a70", "टोपी किनारे में", "RIMFIRE", "1857", not both)
    if both:
        top.tint("#05060d", .45)
    g.im.paste(top.im, (0, 0))
    words(g, 54)
    if both:
        low_, words = head(t - 3.04, T, True, 1.96, "#123a3a", "#184a48", "टोपी ठीक बीच में", "CENTREFIRE", "1866")
        g.im.paste(low_.im, (0, 240))
        words(g, 256)
        g.d.rectangle([0, 238, W, 243], fill=rgb(BLACK))
        g.d.rectangle([0, 240, W, 241], fill=rgb(CREAM))
    return g.im


# ---------- sixteen at once ----------
def shot_sixteen(t, u, T):
    t0, step, suck = .95, .085, 2.62
    n = sum(t >= t0 + step * i for i in range(16))
    k = ease_in(seg(t, suck, suck + .3))
    g = G()
    spotlight(g)
    g.cam(135, 240)
    if n < 16 and t < 1.0:  # a long gun, still in the dark
        with g.at(128, 250, .66, -8):
            enfield(g, col="#05060d")
    for i in range(n):
        x, y = 57 + 52 * (i % 4), 160 + 66 * (i // 4)
        b = t - t0 - step * i
        z = .32 * (1 + .5 * math.exp(-b * 16)) * (1 - .7 * k)
        if k < 1:
            with g.at(lerp(x, 135, k), lerp(y, 262, k), z):
                brass_round(g)
        burst(g, x, y, b, 24, 8, WHITE, .12, i, 1.6)
    burst(g, 135, 262, t - suck - .3, 170, 24, YELLOW, .3, 5, 3)
    label(g, t - .06, "एक राइफ़ल...", "ONE RIFLE...", 13, 80, hold=.86)
    if n:
        counter(g, t, str(n), "SHOTS", 128, 96)
    plate(g, t - suck - .3, "सब एक साथ!", 128, 262, 37, YELLOW, BLACK, sub="ALL IN ONE GO")
    return g.im


def shot_end(t, u, T):
    return endcard(t, T, "EP 12 - THE 16-SHOT RIFLE", "सोलह?!")


def build():
    r = Reel(OUT, 36.4)
    for a, b, fn in ((0.0, 3.8, shot_balloon), (3.8, 8.2, shot_face), (8.2, 12.6, shot_tiffin), (12.6, 18.2, shot_inside), (18.2, 20.0, shot_sealed), (20.0, 21.2, shot_three),
                     (21.2, 23.5, shot_shrink), (23.5, 24.6, shot_clang), (24.6, 30.2, shot_heads), (30.2, 33.7, shot_sixteen), (33.7, 36.4, whip(shot_end, 2.45, .25))):
        r.shot(a, b, fn)
    for t, amp in ((.14, 5), (3.3, 5), (6.52, 8), (8.4, 5), (11.06, 6), (14.2, 6), (14.8, 4), (16.6, 4), (19.28, 4), (20.1, 6), (20.18, 6), (20.26, 6), (23.72, 6), (26.84, 5), (29.6, 5), (33.12, 5)):
        r.kick(t, amp, .22)
    for t in (6.52, 11.06, 20.1):
        r.flash(t, .12)
    for t in (3.8, 8.2, 12.6, 18.2, 21.2, 23.5, 24.6, 27.64, 30.2, 33.7):
        r.flash(t, .08, WHITE, .45)
    return r


STARTS = dict(l1=0, l2=3.8, l3=8.2, l4=12.6, l5=18.2, l6=21.2, l7=24.6, l8=30.2)

MUSIC = [(0, 2.2, "bounce"), (2.2, 3.2, "rise"), (3.2, 3.8, "crash"), (3.8, 6.4, "tense"), (6.4, 8.2, "fail"), (8.2, 11.0, "bounce"), (11.0, 12.6, "hero"), (12.6, 14.2, "inside"), (14.2, 16.4, "heart"), (16.4, 18.2, "riser"),
         (18.2, 20.0, "tense"), (20.0, 21.2, "crash"), (21.2, 23.6, "inside"), (23.6, 24.6, "crash"), (24.6, 27.6, "plod"), (27.6, 30.2, "march"), (30.2, 32.8, "climb"), (32.8, 33.7, "crash"), (33.7, 36.4, "drive")]

FXS = [(.14, "bell", 1.0, (1250,), .1), (.14, "knock", .7, (1.5,)), (.86, "bell", .5, (1250,), .3), (.86, "knock", .7, (1.2,), .3), (2.3, "slide", .3, (240, 900, .95), .3), (3.3, "pop", 1.3), (3.3, "bell", .5, (1500,), .3)]
FXS += [(3.8, "whoosh", .4, (.4, 2400, 400)), (5.3, "pop", .4), (6.52, "bang", 1.1), (6.54, "fire", 1.0, (.9,)), (7.1, "slide", .22, (500, 1500, .3)), (7.6, "knock", .5, (1.6,))]
FXS += [(8.4, "stamp", .8), (8.42, "bell", .3, (520,)), (9.1, "scrape", .5, (61,)), (9.62, "pop", .6), (10.04, "pop", .6), (10.5, "pop", .6), (11.04, "knock", 1.2, (.9,)), (11.06, "click", 1.4), (11.14, "chime", .5)]
FXS += [(12.66, "scrape", .5, (62,)), (13.3, "click", 1.2), (14.2, "tak", 1.6, (1.0,)), (14.2, "bell", .3, (1700,)), (14.82, "fire", 1.0, (1.2,)), (15.8, "slide", .2, (180, 520, .75)), (16.6, "stamp", .8), (17.0, "fire", .5, (1.0,))]
FXS += [(18.3, "fire", .5, (1.0,)), (18.7, "knock", .5, (1.4,)), (19.0, "knock", .5, (1.2,)), (19.28, "stamp", 1.0), (19.42, "whoosh", .7, (.5, 400, 4600)), (20.02, "bang", 1.2)] + [(20.1 + .08 * i, "shatter", .9, (), -.5 + .5 * i) for i in range(3)]
FXS += [(21.45, "slide", .16, (600, 240, .8)), (22.75, "scrape", .8, (63,)), (23.3, "click", .9), (23.72, "bell", 1.3, (1250,)), (23.72, "knock", 1.0, (1.1,)), (23.98, "bell", .5, (1250,)), (24.14, "bell", .3, (1250,))]
FXS += [(24.6, "whoosh", .3), (26.84, "tak", 1.6, (1.2,)), (26.86, "fire", .4, (.35,)), (27.64, "whoosh", .35), (29.6, "tak", 1.6, (.9,)), (29.62, "fire", .4, (.35,))]
FXS += [(31.15 + .085 * i, "click", .7) for i in range(16)] + [(31.15 + .085 * i, "bell", .14, (900 + 60 * i,)) for i in range(16)] + [(32.82, "whoosh", .5, (.3, 400, 3600)), (33.12, "stamp", 1.1), (33.12, "chime", .5),
        (33.7, "slide", .16, (1500, 700, .28)), (33.98, "knock", .6, (1.3,)), (34.25, "pop", .4), (36.1, "whoosh", .5, (.3, 400, 5200))]


def cover():
    g = G()
    g.im.paste(shot_balloon(3.1, .8, 3.1, False), (0, 0))
    plate(g, 9, "पीतल का गुब्बारा?!", W / 2, 104, 30)
    plate(g, 9, "हर गोली में होता है", 126, 366, 26, YELLOW, BLACK)
    g.text(W / 2, 402, "EP 11 - THE BRASS CASE", YELLOW, 1, "c", BLACK)
    return g.im


if __name__ == "__main__":
    main(build, "PX11", STARTS, MUSIC, FXS, cover)
