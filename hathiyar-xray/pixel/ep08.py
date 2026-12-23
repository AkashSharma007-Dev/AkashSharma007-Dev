"""EP08 The wooden revolver, in the pixel style. Usage: python pixel/ep08.py stills [t,t,...] | sound | video | cover | all"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cast import *  # noqa: E402,F403

OUT = ROOT / "out" / "px08"
Hindi.load(OUT / "text.json")


# ---------- the race: one shot against five ----------
RACE = (.2, 2.6, 3.0, 3.4, 3.8)


def loader(t, T, done):
    """Top half: the soldier who is still loading."""
    g = G(size=(W, 190))
    g.sky(("#241a4a", "#4a2560", "#8a3a68"), 0, 190)
    g.cam(0, 0)
    beat = (T % 0.4) / 0.4
    down = 1 - abs(2 * beat - 1)
    ramming(g, T, down, 4 * down if t < 4.0 else 0)
    p = min(.42, .05 + .1 * t)
    g.d.rectangle([146, 158, 254, 174], fill=rgb(BLACK))
    g.d.rectangle([148, 160, 251, 171], fill=rgb("#3a1f4a"))
    g.d.rectangle([148, 160, 148 + int(103 * p), 171], fill=rgb(YELLOW))
    g.text(200, 163, f"LOADING {int(p * 100)}%", WHITE, 1, "c", BLACK)
    return g


def shot_race(t, u, T):
    g = G()
    g.cam(135, 240)
    field(g, 268, (226, 250))
    n = shooter(g, {0, 1, 2, 3, 4}, T, RACE, t, y=322, bottom=452, s=.92, scale=.44)
    top = loader(t, T, n)
    g.im.paste(top.im, (0, 0))
    g.d.rectangle([0, 188, W, 193], fill=rgb(BLACK))
    g.d.rectangle([0, 190, W, 191], fill=rgb(CREAM))
    label(g, t - .1, "पुरानी बंदूक", "OLD GUN: STILL LOADING", 13, 54)
    label(g, t - .5, "रिवॉल्वर", "REVOLVER: 5 SHOTS", 13, 200)
    score(g, 232, 90, 0, "#8a3a68")
    score(g, 232, 226, n, "#1f9d55")
    plate(g, t - 4.15, "5 - 0", 126, 192, 6, YELLOW, BLACK)
    return g.im


# ---------- steel turns to wood ----------
def shot_wood(t, u, T):
    change = 1.1
    g = G()
    wood = t >= change
    rays(g, T, 135, 250, *(("#5d3018", "#70401f") if wood else ("#151e48", "#1f2c63")))
    g.cam(4, 40, 1.0 + .05 * u, -7 + 5 * math.sin(T * 2.2))
    b = t - change
    turn = 60 * T
    for i in range(3):
        with g.at(0, 160 + i * 9):
            g.poly(oval(0, 0, 90 - i * 12, 9 - i * 2), "#4b2614" if wood else "#0d1330")
    if wood:
        colt(g, WOOD, WOOD, WOOD, WOOD, cock=.4, turn=turn)
        for x0, y0, x1, y1 in ((20, -4, 60, -5), (70, 2, 110, 1), (-40, 4, -8, 3), (-42, 22, -14, 23), (30, 24, 24, 34)):
            g.line([(x0, y0), (x1, y1)], WOOD[1], 1.2)
        smash(g, 10, 20, b * .9 + .02, 1.1, 21, 30, WOOD, False)
        burst(g, 10, 20, b, 110, 18, WHITE, .3)
    else:
        colt(g, cock=.4, turn=turn)
        x = -120 + 330 * (t % 1.1)  # a gleam
        g.line([(x, -40), (x - 26, 60)], "#dfeaf6", 2)
    label(g, t - .1, "इसका पहला मॉडल", "THE VERY FIRST MODEL", 13, 74, None, hold=change - .1)
    plate(g, b, "लकड़ी का!", W / 2, 110, 40, YELLOW, BLACK, sub="MADE OF WOOD")
    return g.im


# ---------- 1830, Boston to Calcutta ----------
ROUTE = [(-71, 42), (-50, 32), (-30, 8), (-27, -18), (-4, -36), (24, -41), (54, -34), (78, -12), (88, 6), (88, 20)]


def shot_map(t, u, T):
    g = G()
    g.cam(135, 238, 1.0)
    worldmap(g)
    path = curve([spot(a, b) for a, b in ROUTE], 10)
    k = ease(seg(t, .15, 2.35)) * (len(path) - 1)
    for i in range(0, int(k)):
        if i % 3 != 2:
            g.line([path[i], path[i + 1]], "#a3161d", 2.4)
    x, y = path[int(k)]
    for (px, py), name, dx in ((path[0], "BOSTON", -4), (path[-1], "CALCUTTA", -30)):
        if name == "BOSTON" or t > 1.1:
            rings(g, px, py, t, 13, RED, 2, 1.6)
            g.disc(px, py, 3.4, RED, BLACK, 1.4)
            g.text(px + dx, py - 17, name, WHITE, 1, "l", BLACK)
    brig(g, x, y - 9, .82, T)
    chip(g, t, "1830", YELLOW)
    label(g, t - .1, "कलकत्ता जाता जहाज़", "SHIP TO CALCUTTA", 13, 80)
    return g.im


def shot_boy(t, u, T):
    g = deck(t, T)
    with g.at(140, 356, 1.72 + .08 * u):
        boy(g, T, (.5 * math.sin(T * 2.1), -.25), "smile", 1.5 * math.sin(T * 5))
    label(g, t - .3, "16 साल का लड़का", "16 YEARS OLD", 13, 80, None, hold=1.4)
    plate(g, t - 1.72, "सैमुअल कोल्ट", W / 2, 96, 29, "#27418f", sub="SAMUEL COLT")
    return g.im


# ---------- the wheel ----------
def shot_look(t, u, T):
    g = deck(t, T)
    a = T * 5
    with g.at(135, 300, 2.75 + .25 * u):
        boy(g, T, (.9 * math.cos(a), .9 * math.sin(a)), "wow" if t > 1.0 else "smile")
    chip(g, 1, "मशहूर किस्सा", YELLOW)
    label(g, t - .05, "कहते हैं...", "THE STORY GOES...", 13, 80)
    return g.im


LOCKS = (2.1, 2.9)


def shot_wheel(t, u, T):
    g = deck(t, T, 1.0)
    lock = [q for q in LOCKS if t >= q]
    if not lock:
        turn = -45 * 3 + 45 * 3 * ease(t / LOCKS[0]) ** .8
    else:
        turn = 45 * (len(lock) - 1)
        nxt = LOCKS[len(lock)] if len(lock) < len(LOCKS) else 99
        turn += 45 * ease((t - nxt + .34) / .34) + 3 * math.exp(-(t - lock[-1]) * 9) * math.sin((t - lock[-1]) * 50)
    g.solid(box(128, 250, 142, 470), WOOD, 3, 5, lw=2)
    wheel(g, 135, 262, 108, turn)
    nxt = min([abs(t - q) for q in LOCKS if t >= q - .34] or [9])
    down = 1.0 if lock and not any(q - .34 < t < q for q in LOCKS) else 0.0
    y = 138 + 13 * down
    g.solid([(126, y - 26), (144, y - 26), (144, y - 4), (135, y + 6), (126, y - 4)], BRASS, 2, 3, lw=1.8)  # the catch
    g.solid(box(114, y - 40, 156, y - 24), STEEL, 2, 3, lw=1.6)
    for q in LOCKS:
        burst(g, 135, 154, t - q, 46, 14, YELLOW, .26, 3, 2)
        plate(g, t - q, "खट!", 208, 196, 28, hold=.5, sub="LOCK")
    label(g, t - .05, "जहाज़ का पहिया", "THE SHIP'S WHEEL", 13, 56, None)
    return g.im


# ---------- the idea ----------
def shot_idea(t, u, T):
    g = deck(t, T)
    with g.at(135, 384, 1.7):
        boy(g, T, (0, -.9), "wow", 1.2 * math.sin(T * 9))
    k = ease_out(t / .2)
    for x, y, r in ((112, 290, 5), (100, 270, 9)):
        g.disc(x, y, r * k, WHITE, BLACK, 2)
    for x, y, r in ((78, 190, 44), (128, 168, 50), (180, 186, 46), (108, 220, 44), (156, 222, 44)):
        g.disc(x, y, r * k + 2.4, BLACK)
    for x, y, r in ((78, 190, 44), (128, 168, 50), (180, 186, 46), (108, 220, 44), (156, 222, 44)):
        g.disc(x, y, r * k, WHITE)
    if t < .62:
        wheel(g, 130, 194, 50 * k, T * 300)
    else:
        cylinder(g, 130, 194, 44, T * 300)
        burst(g, 130, 194, t - .62, 70, 14, YELLOW, .3, 5, 2)
        blink = int(T * 10) % 2
        g.line([(130, 118), (130, 104)], YELLOW if blink else WHITE, 3)
        for m in (-1, 1):
            g.line([(130 + m * 34, 126), (130 + m * 42, 114)], YELLOW if blink else WHITE, 3)
    return g.im


def shot_drum(t, u, T):
    swap = .5
    g = G()
    rays(g, T, 135, 250)
    g.cam(135, 240)
    turn = T * 60 + 520 * t - 195 * max(0, t - .6) ** 1.6
    if t < swap:
        wheel(g, 135, 250, 112 + 10 * ease_in(t / swap), turn)
    else:
        cylinder(g, 135, 250, 88 + 26 * math.exp(-(t - swap) * 9), turn)
        burst(g, 135, 250, t - swap, 150, 20, WHITE, .3, 6, 2.4)
        with g.at(135, 250):
            for off in (0, 120, 240):
                a = turn * .6 + off
                pts = [(108 * math.cos(math.radians(a + d)), 108 * math.sin(math.radians(a + d))) for d in range(0, 71, 7)]
                g.line(pts, BLACK, 7)
                g.line(pts, YELLOW, 4)
                e, r = math.radians(a + 78), 108
                tx, ty = -math.sin(e), math.cos(e)
                x, y = r * math.cos(e), r * math.sin(e)
                g.poly([(x + tx * 9, y + ty * 9), (x + ty * 9, y - tx * 9), (x - ty * 9, y + tx * 9)], YELLOW, BLACK, 1.4)
    label(g, t - swap - .15, "5 खाने, 5 गोलियाँ", "5 CHAMBERS, 5 BALLS", 13, 350)
    plate(g, t - 1.32, "घूमने वाला सिलेंडर", 132, 98, 24, YELLOW, BLACK, sub="REVOLVING CYLINDER")
    return g.im


# ---------- inside: what happens when you pull the hammer ----------
def thumb(g, cock):
    with g.at(-70, 34, 1, -46 * cock):
        with g.at(-21, -60, 1, 24):
            g.solid(rbox(-26, -9, 8, 6, 7), SKIN, 2, 3, lw=1.4)
            g.solid(rbox(-1, -7, 7, 0, 3), ["#7c3a26", "#e8a987", "#f0c0a0", "#fbd9c0", "#fff0e2", "#ffffff"], 1, 1.4, lw=1)


def front(turn, t, hot=False):
    """The same cylinder from the front, for the corner picture."""
    s = G("#0e2740", (84, 84))
    s.cam(0, 0, 1)
    cylinder(s, 0, 4, 32, turn)
    if hot:
        s.poly(oval(0, -13.6, 11), None, YELLOW, 2.4)
    s.poly([(-6, -40), (6, -40), (0, -31)], RED, BLACK, 1.2)
    return s.im


def shot_cock(t, u, T):
    turn_at, lock = 1.27, 3.63
    k = ease(seg(t, .2, 1.1))
    j = ease(seg(t, turn_at + .3, lock - .06))
    cock = .28 * k + .72 * j
    turn = -72 * (1 - j)
    b = t - lock
    if 0 <= b < .3:
        turn += 5 * math.exp(-b * 14) * math.sin(b * 70)
    g = G()
    xray(g)
    g.cam(-27, 26, 1.86 + .1 * ease(seg(t, lock, lock + .5)))
    colt(g, cut=True, cock=cock, turn=turn, bolt=b >= 0 or t < turn_at + .3, t=T)
    thumb(g, cock)
    if turn_at < t < lock:  # arrows: pawl up, cylinder round
        up = 4 * math.sin(T * 14)
        g.poly([(-60, 1 - up), (-68, 12 - up), (-52, 12 - up)], YELLOW, BLACK, 1.2)
        if t > turn_at + .4:
            for i in range(3):
                d = (T * 1.6 + i / 3) % 1
                yy = AXIS + 24 - 48 * d
                g.poly([(-24, yy - 4), (-31, yy + 4), (-17, yy + 4)], WHITE, BLACK, 1)
    if b >= 0:
        burst(g, -21, 40, b, 40, 14, YELLOW, .26, 4, 2)
        if t > lock + .35:
            blink = int(T * 7) % 2
            for i in range(9):
                g.line([(4 + i * 14, 0), (12 + i * 14, 0)], YELLOW if (i + blink) % 2 else WHITE, 2)
            g.poly(oval(-7, -1, 11 + 2 * math.sin(T * 12)), None, YELLOW, 2)
    chip(g, 1, "X-RAY", CYAN)
    label(g, t - .15, "हथौड़ा खींचो", "PULL THE HAMMER", 13, 80, g.p(-84, -20), hold=turn_at - .15)
    label(g, t - turn_at, "अंदर का पंजा", "A CLAW PUSHES UP", 13, 80, g.p(-62, 14), hold=.98)
    label(g, t - turn_at - 1.0, "सिलेंडर घूमता है", "THE CYLINDER TURNS", 13, 80, g.p(-30, -8), hold=lock - turn_at - 1.0)
    label(g, t - lock - .35, "अगली गोली सामने!", "NEXT BALL LINED UP", 13, 80, g.p(-7, -10))
    inset(g, front(turn, T, b > .35), 174, 62, 84, 84, t - turn_at)
    plate(g, b, "खट!", 126, 358, 40, sub="LOCKED", hold=1.6)
    return g.im


# ---------- the chain of fire ----------
def shot_chain(t, u, T):
    fall, cap, burn = 1.85, 1.99, 2.84
    g = G()
    xray(g)
    if t < .88:
        g.cam(-30, 56, 2.7)
    elif t < burn + .1:
        s = 2.7 + .5 * ease(seg(t, 1.2, fall))
        g.cam(lerp(-60, -44, ease(seg(t, .9, 2.2))), -2, s)
    else:
        g.cam(lerp(-44, 60, ease_in(seg(t, burn + .1, 3.6))), -2, lerp(3.2, 2.1, ease(seg(t, burn + .1, 3.6))))
    trig = ease(seg(t, .25, .75))
    cock = 1 - ease_in(seg(t, .92, fall))
    f = seg(t, burn, burn + .35)
    ball = -7 + 150 * ease_in(seg(t, burn + .12, 3.62))
    colt(g, cut=True, cock=cock, trig=trig, state=["fire" if t > cap else "full", "full", "full", "full", "full"], t=T, fire=f * .98 if t > burn else 0, ball=ball if t > cap else None)
    if t > burn + .2:  # gas chases the ball down the barrel
        x1 = ball - 6
        for col, h in ((FIRE[2], 6), (FIRE[3], 4.8), (FIRE[4], 3.4), (FIRE[6], 1.8)):
            g.poly([(-14, -h)] + [(lerp(-14, x1, i / 8), -h * (1 - .2 * math.sin(i * 2 + T * 40))) for i in range(9)] + [(lerp(-14, x1, i / 8), h * (1 - .2 * math.sin(i * 1.7 + T * 34))) for i in range(8, -1, -1)], col)
        lead_ball(g, ball, 0, 6.8, t * 300)
    if t < .88:  # the finger
        dx = 5 * trig
        g.solid(curve([(-92, 50), (-70, 50), (-52, 54), (-36 - dx, 56), (-27 - dx, 60), (-26 - dx, 67), (-34 - dx, 70), (-54, 69), (-72, 66), (-92, 68)], 5, True), SKIN, 2, 3.4, lw=1.5)
        for x in (-66, -48):
            g.line([(x, 54), (x + 3, 58)], SKIN[1], 1.2)
        g.solid(rbox(-34 - dx, 58, -28 - dx, 64, 2.4), ["#7c3a26", "#e8a987", "#f0c0a0", "#fbd9c0", "#fff0e2", "#ffffff"], .8, 1, lw=.8)
    b = t - cap
    if b >= 0 and t < burn + .3:
        blast(g, -53, -1, b % .22, 15, 180, 3 + int(b / .22))
        for i in range(4):  # the spark runs through the nipple
            d = (T * 4 + i / 4) % 1
            g.disc(lerp(-52, -40, d), -1 + math.sin(i * 3 + T * 30), 2.4 * (1 - d * .4), FIRE[6 if i % 2 else 4])
        sparks(g, -42, -1, b % .4, 10, 70, .4, 60 + int(b / .4), 0, aim=0, spread=60)
    chip(g, 1, "SLOW MOTION", CYAN)
    label(g, t - .1, "ट्रिगर दबाओ", "SQUEEZE THE TRIGGER", 13, 80, g.p(-36, 54), hold=.78)
    label(g, t - .95, "हथौड़ा गिरा", "THE HAMMER FALLS", 13, 80, None, hold=1.02)
    label(g, t - cap, "टोपी फूटी", "THE CAP POPS", 13, 80, g.p(-54, -4), hold=burn - cap)
    label(g, t - burn, "बारूद जला", "THE POWDER BURNS", 13, 80, None)
    plate(g, t - fall, "ठक!", 196, 330, 30, hold=.4)
    return g.im


# ---------- five pots, five shots ----------
SHOTS = (30.4, 31.8, 33.2, 35.2, 36.3)


def gallery(T, run=0.0, y=316, bottom=446, scale=.5):
    g = G()
    g.cam(135, 240)
    field(g, 262, (214, 236))
    xs = [35, 85, 135, 185, 235]
    if run:
        xs[4] += 26 * abs(math.sin(run * 3.2)) * (1 if run < .5 else .6)
        if T < SHOTS[4]:  # little legs, running on the spot
            for m in (-1, 1):
                a = math.sin(T * 44 + (m > 0) * math.pi)
                g.line([(xs[4] + m * 7, y - 6), (xs[4] + m * 7 + 7 * a, y + 7 - 3 * abs(a))], CLAY[0], 3)
    n = shooter(g, {0, 1, 2, 3, 4}, T, SHOTS, T, y=y, bottom=bottom, scale=scale, xs=xs)
    return g, n


def shot_bang(t, u, T):
    g, n = gallery(T)
    since = T - max(q for q in SHOTS + (0,) if q <= T)
    if n:
        chip(g, 1, f"{n} OF 5", YELLOW)
        plate(g, since, "धाँय!", W / 2, 112, 44, hold=.8)
    return g.im


def shot_step(t, u, T):
    """Between the shots: thumb, click, next chamber."""
    g = G()
    rays(g, T, 135, 236)
    k = ease(seg(t, .12, .36))
    n = 1 if T < 32 else 2
    st = ["empty" if (i in ((0,) if n == 1 else (0, 4))) else "full" for i in range(5)]
    cylinder(g, 135, 246, 92, 72 * (n - 1) + 72 * k, st)
    g.poly([(118, 128), (152, 128), (135, 148)], RED, BLACK, 2)
    b = t - .36
    burst(g, 135, 150, b, 60, 14, YELLOW, .26, 4, 2)
    if b > 0:
        g.poly(oval(135, 246 - 50.6, 27), None, YELLOW, 4)
    plate(g, b, "खट!", 135, 92, 34)
    return g.im


def shot_side(t, u, T):
    g = G()
    rays(g, T, 135, 236, "#3a1246", "#4d1a58")
    k = ease(seg(t, .08, .38))
    g.cam(4, 36, 1.0)
    colt(g, cock=k, turn=144 + 72 * k, state=["empty", "full", "full", "empty", "empty"])
    thumb(g, k)
    b = t - .38
    burst(g, -20, 13, b, 60, 14, YELLOW, .26, 4, 2)
    plate(g, b, "खट!", 135, 116, 34)
    return g.im


def shot_hand(t, u, T):
    g = G()
    rays(g, T, 135, 250, "#7a2036", "#912a40")
    k = ease_out(t / .22)
    with g.at(135, 262 + 300 * (1 - k), 1.06, -90 + 6 * math.sin(T * 5)):
        colt(g, turn=T * 90)
        for i in range(4):
            g.solid(rbox(-104 + 7 * i, 58 + 15 * i, -66 + 3 * i, 73 + 15 * i, 7), SKIN, 2, 3, lw=1.6)
        g.solid(rbox(-122, 30, -84, 46, 8), SKIN, 2, 3, lw=1.6)
        g.solid([(-104, 118), (-60, 122), (-66, 260), (-130, 260)], ["#0f1b30", "#1d3558", "#2f5486", "#4a79b5", "#7da8dc", "#c2dcf7"], 4, 6, lw=2)
    for i in range(5):
        b = t - .12 - i * .1
        if b > 0:
            z = 1 + .5 * math.exp(-b * 14)
            lead_ball(g, 35 + i * 50, 356, 14 * z, 0)
            burst(g, 35 + i * 50, 356, b, 26, 8, WHITE, .16, i)
    plate(g, t - .1, "5 गोली, 1 हाथ", W / 2, 96, 32, YELLOW, BLACK, sub="FIVE SHOTS, ONE HAND")
    return g.im


def shot_clear(t, u, T):
    g, n = gallery(T, max(.001, T - 35.42) if T > 35.42 else 0)
    chip(g, 1, f"{n} OF 5", YELLOW)
    if T < SHOTS[4] and T > 35.5:
        m, y0 = text_mask("मैं नहीं!", 16), 234
        g.d.rectangle([186, y0, 200 + m.width, y0 + 24], fill=rgb(BLACK))
        g.d.rectangle([188, y0 + 2, 198 + m.width, y0 + 22], fill=rgb(WHITE))
        g.d.polygon([(224, y0 + 22), (236, y0 + 22), (234, y0 + 32)], fill=rgb(WHITE))
        g.stamp_mask(m, 193, y0 + 3, BLACK)
    plate(g, T - SHOTS[4] - .05, "सब साफ़!", W / 2, 112, 44, sub="ALL FIVE, GONE")
    return g.im


# ---------- tomorrow ----------
def shot_paper(t, u, T):
    g = G()
    spotlight(g)
    g.cam(135, 240)
    with g.at(135, 252 + 4 * math.sin(T * 3), 1.72, 9 * math.sin(T * 1.7)):
        cartridge(g)
    q = rnd(44, 60)
    for i in range(18):
        x, y = 60 + 150 * q[i], (q[i + 20] * 330 + t * 12) % 330
        g.dot(x, y, "#a5745a", 1)
    chip(g, t, "भारत, 1857", YELLOW)
    label(g, t - .5, "एक कागज़ का कारतूस", "ONE PAPER CARTRIDGE", 13, 80)
    return g.im


def shot_quake(t, u, T):
    g = G()
    g.sky(("#14060a", "#3a0d14", "#7a1c1c", "#c9401f", "#f58a2b"))
    stone = ["#1a1210", "#4a3a34", "#75615a", "#9c8880", "#c6b6ac", "#efe6de"]
    sh = 2.6 * (1 - .4 * u)
    g.cam(135, 240)
    fort(g, 398, "#1a070b", "#ffb347", T)
    for i in range(7):
        k = (T * 1.3 + i / 7) % 1
        g.disc((i * 47 + 20) % 270, 330 - 120 * k, 9 + 12 * k, "#2a0d12" if i % 2 else "#3a1216")
    for i, ch in enumerate("1857"):
        x = 40 + i * 63
        dx, dy = sh * math.sin(T * 61 + i * 2), sh * math.cos(T * 53 + i)
        rot = 3.4 * math.sin(T * 47 + i * 1.7) * (1 - .4 * u)
        m = latin(ch, 9)
        a, b = int(x - m.width / 2 + dx), int(226 + dy + rot)
        for d in range(9, 0, -1):
            g.im.paste(rgb(stone[1]), (a + d, b + d), m)
        g.im.paste(rgb(stone[0]), (a - 1, b - 1), m)
        g.im.paste(rgb(stone[3]), (a, b), m)
        hi = ImageChops.subtract(m, ImageChops.offset(m, 2, 2))
        g.im.paste(rgb(stone[5]), (a, b), hi)
        k = seg(t, .3 + i * .15, 1.0 + i * .15)
        pts = [(x - 12 + i * 3, 226)]
        for j in range(6):
            pts.append((x - 12 + i * 3 + 9 * math.sin(j * 2.3 + i), 226 + j * 12))
        vis = pts[:1 + int(5 * k)]
        if len(vis) > 1:
            g.d.line([(p + dx, r + dy) for p, r in vis], fill=rgb(stone[0]), width=2)
    for i in range(16):
        q = rnd(80 + i, 4)
        b = (t * (1.1 + q[3]) + q[0]) % 1
        with g.at(q[1] * W, 292 + b * b * 200, .4 + .5 * q[2], 400 * b):
            g.solid([(-9, -5), (2, -9), (10, -2), (4, 8), (-6, 6)], stone, 1.6, 2.4)
    for i in range(8):
        puff(g, 14 + i * 36, 300 + 6 * math.sin(T * 9 + i), 13 + 4 * math.sin(i * 2 + T * 5), 1)
    plate(g, t - .5, "राज हिल गया!", W / 2, 118, 36, sub="IT SHOOK AN EMPIRE")
    return g.im


def shot_end(t, u, T):
    return endcard(t, T, "EP 09 - THE 1857 CARTRIDGE", "फिर मैं?")


def build():
    r = Reel(OUT, 42.6)
    for a, b, fn in ((0.0, 4.8, shot_race), (4.8, 7.2, shot_wood), (7.2, 9.8, shot_map), (9.8, 12.4, shot_boy), (12.4, 14.0, shot_look),
                     (14.0, 17.2, shot_wheel), (17.2, 18.4, shot_idea), (18.4, 21.0, shot_drum), (21.0, 26.8, shot_cock), (26.8, 30.4, shot_chain),
                     (30.4, 31.0, shot_bang), (31.0, 31.6, shot_step), (31.6, 32.4, shot_bang), (32.4, 33.0, shot_side), (33.0, 33.8, shot_bang),
                     (33.8, 34.8, shot_hand), (34.8, 37.0, shot_clear), (37.0, 38.8, shot_paper), (38.8, 40.6, shot_quake), (40.6, 42.6, whip(shot_end, 1.75, .25))):
        r.shot(a, b, fn)
    for t in RACE:
        r.kick(t, 5, .2)
    for t in SHOTS:
        r.kick(t, 7, .25)
        r.flash(t, .1)
    r.kick(5.9, 7)
    r.flash(5.9)
    for t in (16.1, 16.9, 24.63, 28.65):
        r.kick(t, 4, .2)
    for t in (39.3, 39.7, 40.1):
        r.kick(t, 5)
    for t in (4.8, 7.2, 14.0, 18.4, 21.0, 26.8, 37.0, 40.6):
        r.flash(t, .08, WHITE, .45)
    return r


STARTS = dict(l1=0, l2=4.8, l3=7.2, l4=12.4, l5=17.2, l6=21.0, l7=26.8, l8=31.0, l9=32.4, l10=33.8, l11=37.0)

MUSIC = [(0, 4.2, "drive"), (4.2, 4.8, "rise"), (4.8, 5.9, "tense"), (5.9, 7.2, "crash"), (7.2, 12.4, "sail"), (12.4, 14.0, "inside"), (14.0, 17.2, "bounce"),
         (17.2, 18.4, "rise"), (18.4, 21.0, "hero"), (21.0, 24.6, "tense"), (24.6, 26.8, "groove"), (26.8, 29.6, "heart"), (29.6, 30.4, "riser"),
         (30.4, 33.8, "drive"), (33.8, 37.0, "groove"), (37.0, 38.8, "sad"), (38.8, 40.6, "march"), (40.6, 42.6, "drive")]

FXS = [(q, "bang", .9, (), p) for q, p in zip(RACE, (-.4, -.2, 0, .2, .4))] + [(q + .05, "shatter", .4, (), p) for q, p in zip(RACE, (-.6, -.3, 0, .3, .6))]
FXS += [(q, "bang", 1.6 if q < 34 else 1.0) for q in SHOTS] + [(q + .06, "shatter", .7 if q < 34 else .45, (), p) for q, p in zip(SHOTS, (-.6, -.3, 0, .3, .6))]
FXS += [(.4 * i, "knock", .3, (1.2,), -.5) for i in range(1, 10)]
FXS += [(4.15, "chime", .5), (4.75, "whoosh", .3), (5.9, "knock", 1.3, (.8,)), (5.92, "scrape", .8), (6.1, "scrape", .5, (23,)), (7.15, "whoosh", .3), (7.2, "sea", .35, (5.2,)),
        (9.75, "whoosh", .25), (11.52, "chime", .35), (14.0, "whirr", .3, (2.0, 90, 60)), (16.1, "click", 1.3), (16.1, "knock", 1.1, (.8,)), (16.9, "click", 1.3), (16.9, "knock", 1.1, (.8,)),
        (17.25, "pop", .5), (17.82, "chime", .7), (18.4, "whirr", .4, (1.6, 500, 120)), (18.9, "crash", .4), (21.0, "whoosh", .25), (21.2, "click", .5), (22.0, "click", .6),
        (22.6, "whirr", .22, (1.9, 70, 160)), (24.63, "click", 1.7), (24.63, "knock", 1.2, (.75,)), (25.0, "chime", .3), (27.05, "click", .8), (27.75, "slide", .14, (900, 260, .85)),
        (28.65, "tak", 1.2, (.8,)), (28.8, "tear", .6, (.3,)), (28.8, "fire", .3, (.9,)), (29.64, "fire", .7, (.8,)), (31.12, "whirr", .25, (.3, 90, 200)), (31.36, "click", 1.5), (31.36, "knock", .9, (.75,)),
        (32.48, "whirr", .25, (.3, 90, 200)), (32.78, "click", 1.5), (32.78, "knock", .9, (.75,)), (33.75, "whoosh", .4)]
FXS += [(33.92 + .1 * i, "pop", .35, (.8 + .15 * i,)) for i in range(5)]
FXS += [(35.5, "typing", .35, (.75,)), (36.95, "whoosh", .3), (38.8, "thud", 1.4), (39.3, "thud", 1.2, (.8,)), (39.7, "thud", 1.2, (.7,)), (40.1, "thud", 1.2, (.8,)), (38.9, "fire", .35, (1.7,)),
        (40.58, "slide", .16, (1500, 700, .28)), (40.88, "knock", .6, (1.3,)), (41.15, "pop", .4), (42.3, "whoosh", .5, (.32, 400, 5200))]


def cover():
    g = G()
    rays(g, 1.2, 135, 250, "#5d3018", "#70401f")
    g.cam(4, 34, 1.0, -8)
    colt(g, WOOD, WOOD, WOOD, WOOD, cock=.6, turn=20)
    smash(g, 10, 20, .4, 1.1, 21, 24, WOOD, False)
    plate(g, 9, "लकड़ी की बंदूक?!", W / 2, 104, 32)
    plate(g, 9, "इसी ने दुनिया बदली", W / 2, 366, 25, YELLOW, BLACK)
    g.text(W / 2, 400, "EP 08 - THE WOODEN REVOLVER", YELLOW, 1, "c", BLACK)
    return g.im


if __name__ == "__main__":
    main(build, "PX08", STARTS, MUSIC, FXS, cover)
