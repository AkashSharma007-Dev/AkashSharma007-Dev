"""EP07 Rifling, in the pixel style. Usage: python pixel/ep07.py stills [t,t,...] | sound | video | cover | all"""
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cast import *  # noqa: E402,F403

OUT = ROOT / "out" / "px07"
Hindi.load(OUT / "text.json")

# ---------- the modern bullet ----------


def shot_bullet(t, u, T, s=1.0):
    g = G()
    air(g, T)
    g.cam(0, -8 + 2 * math.sin(T * 17), s)
    for i in range(4):  # shock waves off the nose
        d = ((T * 1.7 + i / 4) % 1)
        y = -122 + d * 250
        c = NIGHT[5] if d < 0.55 else NIGHT[4]
        for m in (-1, 1):
            g.line([(m * (6 + d * 40), y - 6), (m * (26 + d * 118), y + 30 + d * 30)], c, 2)
    turn = T * 520
    spin_ring(g, 66, 92, 21, turn, False)
    bullet(g, turn)
    spin_ring(g, 66, 92, 21, turn, True)
    return g


def hook_plate(g, T):
    plate(g, T + 0.2, "पंखे से 800 गुना तेज़!", W / 2, 88, 25, shake=False)


def shot_a1(t, u, T):
    g = shot_bullet(t, u, T, s=1.28 - 0.1 * ease_out(t / 0.6))
    hook_plate(g, T)
    label(g, t - 0.05, "आज की राइफ़ल की गोली", "MODERN RIFLE BULLET", 13, 366, None)
    return g.im


def shot_a2(t, u, T):
    g = shot_bullet(t, u, T, s=1.12 + 0.05 * u)
    hook_plate(g, T)
    n = 380 + (300000 - 380) * ease(t / 0.9)
    counter(g, t, indian(round(n, -3) if n > 2000 else n), "RPM", 126, 372)
    return g.im


# ---------- the ceiling fan ----------
def lizard(g, x, y, t):
    with g.at(x, y, 1.0, 38):
        w = 5 * math.sin(t * 9)
        g.line(curve([(0, 12), (2, 24), (-3 + w * .4, 34), (w, 44)], 5), "#6b7a3a", 5)
        for sx, yy in ((-1, 0), (1, 0), (-1, 15), (1, 15)):
            g.line([(sx * 5, yy), (sx * 14, yy + (-7 if yy == 0 else 7))], "#8a9a4c", 3)
        g.solid(curve([(-7, 0), (-6, 14), (0, 20), (6, 14), (7, 0), (5, -6), (6, -16), (0, -24), (-6, -16), (-5, -6)], 4, True),
                ["#27300f", "#6b7a3a", "#8a9a4c", "#a9ba62", "#cfdc8c", "#eef3c4"], 1.4, 2)
        for m in (-1, 1):
            g.disc(m * 4.4, -15, 2.3, WHITE, "#27300f")
            g.dot(m * 4.4, -15.5, BLACK, 1)


def shot_fan(t, u, T):
    g = G("#d9cfae")
    g.sky(("#efe6c4", "#e6dab0", "#d8c795", "#c7b27c"), power=1.0)
    g.cam(0, 0, 1.0 + 0.06 * u)
    # ceiling beams and cornice
    for y in (-190, 190):
        g.poly(box(-150, y - 15, 150, y + 15), "#c9b27a")
        g.line([(-150, y - 15), (150, y - 15)], "#fdf6da", 2)
        g.line([(-150, y + 15), (150, y + 15)], "#8d7747", 2)
    for i, (a, b) in enumerate(((-140, -60), (40, 120), (-90, 130), (70, -110))):  # cracks and damp
        g.line(curve([(a, b), (a + 14, b + 9), (a + 22, b + 4), (a + 40, b + 16)], 5), "#c9b98c", 1)
    lizard(g, 106, -96, T)
    a = t * 760
    for dx, dy, dark in ((9, 12, True), (0, 0, False)):  # shadow first, then the fan
        with g.at(dx, dy):
            for k in range(3):
                for ghost, col in ((-26, "#cdbd8f"), (-13, "#c0ad7c")) if not dark else ():
                    with g.at(0, 0, 1, a + k * 120 + ghost):
                        g.poly([(18, -9), (112, -17), (118, 0), (112, 17), (18, 9)], col)
                with g.at(0, 0, 1, a + k * 120):
                    if dark:
                        g.poly([(18, -9), (112, -17), (119, 0), (112, 17), (18, 9)], "#bfae7e")
                    else:
                        g.solid([(26, -10), (110, -18), (118, -8), (118, 8), (110, 18), (26, 10)], ["#2a1710", "#6b3c22", "#8a5030", "#a9683e", "#cf9058", "#f0c088"], 2, 4)
                        g.poly([(104, -17), (110, -18), (118, -8), (118, 8), (110, 18), (104, 17)], BRASS[3], BRASS[0])
                        g.solid([(12, -6), (36, -5), (36, 5), (12, 6)], BRASS, 1, 2)
            if dark:
                g.disc(0, 0, 27, "#bfae7e")
    g.solid(oval(0, 0, 27), ["#2a1710", "#6b3c22", "#8a5030", "#a9683e", "#cf9058", "#f0c088"], 3, 5)
    g.solid(oval(0, 0, 16), BRASS, 2, 4)
    g.disc(-4, -5, 4, BRASS[5])
    hook_plate(g, T)
    label(g, t - 0.02, "आपका पंखा", "YOUR CEILING FAN", 13, 316, None)
    counter(g, t, "380", "RPM", 126, 372, "#5a2a1a")
    return g.im


# ---------- the old musket misses ----------


def shot_musket(t, u, T):
    bang = 1.4
    g = G()
    g.cam(135, 240)
    field(g)
    post(g, 135, 222, 30, 3)
    matka(g, 135, 207, 0.24, "smug")
    g.text(150, 214, "200 गज़", CREAM, 12, shadow=BLACK)
    b = t - bang
    if b > 0:  # the ball wanders off
        k = clamp(b / 0.55)
        path = curve([(135, 292), (140, 262), (168, 226), (214, 172), (290, 96)], 10)
        n = int(k * (len(path) - 1))
        for i in range(max(0, n - 16), n, 2):
            g.dot(path[i][0], path[i][1], WHITE, 2)
        if k < 1:
            g.disc(path[n][0], path[n][1], 6 - 4 * k, LEAD[2], BLACK, 1)
    kick = 26 * math.exp(-b * 6) * (1 if b > 0 else 0)
    pov_gun(g, kick, sway=(2.2 * math.sin(t * 3.1), 1.6 * math.sin(t * 4.3)))
    if b > 0:
        smoke(g, 135, 288, b, 20, 26, 74, 46, 1.9, 4, tone=0)
        blast(g, 135, 292, b, 62)
    label(g, t - 0.1, "पुरानी बंदूक", "OLD SMOOTH MUSKET", 13, 80, (128, 336), hold=1.25)
    if b > 0.55:
        plate(g, b - 0.55, "चूक गया!", 92, 116, 27, sub="MISSED!")
        inset(g, pot_face("laugh", T), 176, 72, 82, 82, b - 0.65)
    return g.im


# ---------- inside the smooth barrel ----------
def shot_smooth(t, u, T):
    g = G()
    g.cam(0, 0, 1.0 + 0.05 * u)
    barrel(g, 62, -260, 260)
    for i in range(2):  # a gleam runs up the clean wall
        y = 260 - ((t * 420 + i * 300) % 600)
        g.poly([(18, y), (34, y - 14), (34, y - 74), (18, y - 60)], BLUED[5])
    lead_ball(g, 0, 128, 45, 20)
    a = 4 * math.sin(t * 12)
    for m in (-1, 1):  # the gap on both sides
        x0, x1 = m * 46, m * 61
        g.line([(x0, 128), (x1, 128)], YELLOW, 3)
        g.poly([(x1 + m * 1, 128), (x1 - m * 7, 121), (x1 - m * 7, 135)], YELLOW)
        g.poly(oval(m * 54, 128, 12 + abs(a) * .5, 26 + abs(a)), None, YELLOW, 1.6)
    chip(g, t, "नली के अंदर", CYAN)
    label(g, t - 0.1, "एकदम चिकनी", "SMOOTH BARREL", 13, 82, (190, 170))
    label(g, t - 0.65, "गोली ढीली", "BALL IS LOOSE", 13, 300, (83, 366))
    return g.im


HITS = (0.2, 0.6, 1.0, 1.4)


def shot_bounce(t, u, T):
    y = -t * 620
    k = (t - HITS[0]) / 0.4
    x = 17 * (2 * abs((k % 2) - 1) - 1) if k > -0.5 else 0
    g = G()
    g.cam(0, y - 26, 1.05)
    barrel(g, 62, y - 300, y + 260, scroll=-(y - 26))
    for i in range(10):  # scuffs on the back wall rush past
        q = rnd(77, 20)
        yy = y - 300 + ((q[i] * 620 - y) % 620)
        g.line([(-50 + q[i + 10] * 100, yy), (-50 + q[i + 10] * 100, yy + 22)], BLUED[1], 2)
    side = -1 if x > 0 else 1
    leak = [(side * 60, y + 60), (side * 60, y - 74 - 14 * math.sin(T * 40)), (side * 49, y - 40), (side * 44, y + 8), (side * 40, y + 60)]
    g.poly(leak, FIRE[3])
    g.poly([(a * 0.985, b + 14) for a, b in leak], FIRE[4])
    flames(g, 0, y + 34, 60, y + 270, T)
    lead_ball(g, x, y, 45, t * 380)
    for i, h in enumerate(HITS):
        s = 1 if i % 2 == 0 else -1
        burst(g, s * 60, y, t - h, 34, 12, WHITE, 0.2, i)
        sparks(g, s * 60, y, t - h, 14, 190, 0.3, 30 + i, 200, aim=180 if s > 0 else 0, spread=150)
    chip(g, 1, "SLOW MOTION", CYAN)
    label(g, t - 0.1, "दीवारों से टक्कर", "BALL HITS THE WALLS", 13, 80, None)
    for i, h in enumerate(HITS):
        plate(g, t - h, "टक!", 196 if i % 2 == 0 else 74, 186, 25, hold=0.3)
    return g.im


def shot_crooked(t, u, T):
    g = G()
    g.sky(("#7b2f6b", "#c94f5f", "#f58a4b", "#ffc96b"))
    for i in range(5):
        g.d.ellipse([(i * 71 + 20 - t * 9) % 330 - 50, 90 + i * 58, (i * 71 + 20 - t * 9) % 330 + 14, 100 + i * 58], fill=rgb("#f7a868"))
    g.cam(135, 240)
    post(g, 135, 176, 14, 5)
    matka(g, 135, 146, 0.62, "laugh" if t > 0.35 else "smug", T, (0.6, 0.3))
    for i in range(12):  # where it should have gone
        if i % 2 == 0:
            g.line([(135, 330 - i * 13), (135, 322 - i * 13)], WHITE, 2)
    with g.at(135, 470, 0.5):
        barrel(g, 62, -270, 60, 46)
        g.poly(box(-108, -276, -62, -268), CUT[4], CUT[0], 2)
        g.poly(box(62, -276, 108, -268), CUT[4], CUT[0], 2)
    k = ease_out(t / 0.7)
    x, y = 135 + 190 * k * k + 12 * k, 330 - 285 * k
    pts = [(135 + 190 * (j / 20 * k) ** 2 + 12 * j / 20 * k, 330 - 285 * j / 20 * k) for j in range(21)]
    g.line(pts, RED, 4)
    lead_ball(g, x, y, 17, t * 700)
    smoke(g, 135, 326, t, 12, 17, 46, 30, 1.1, 12)
    blast(g, 135, 328, t, 40)
    label(g, t - 0.15, "टेढ़ी निकली", "IT LEAVES CROOKED", 13, 246, (138 + 12, 306))
    return g.im


# ---------- 200 yards: better to fire at the moon ----------
def shot_far(t, u, T):
    g = G()
    g.cam(135, 240)
    field(g, 300, (60, 268))
    lean = sum(9 * math.sin(math.pi * seg(t, h - 0.1, h + 0.26)) * (1 if i % 2 else -1) for i, h in enumerate((0.4, 0.8, 1.2)))
    post(g, 135, 330, 160, 12)
    matka(g, 135 + lean * .6, 262, 1.22, "cool", T, rot=lean)
    for i, h in enumerate((0.4, 0.8, 1.2)):
        b = t - h
        if 0 <= b < 0.2:
            m = 1 if i % 2 else -1
            x = 135 + m * (66 + 20 * b)
            y = 470 - b / 0.2 * 460
            g.line([(x, y + 90), (x, y)], WHITE, 3)
            g.line([(x + 6, y + 70), (x + 6, y + 14)], CREAM, 1)
            lead_ball(g, x, y, 9, 0)
        if b >= 0.1:  # one cross for every miss
            cx = 97 + i * 38
            plate_box(g, cx, 398, 30, 30, "#1d2b53")
            for m in (-1, 1):
                g.line([(cx - 8, 398 - 8 * m), (cx + 8, 398 + 8 * m)], "#ff4a3d", 5)
    chip(g, 1, "200 गज़ दूर", YELLOW)
    label(g, t - 0.05, "तीन गोली, तीनों चूकीं", "3 SHOTS, 3 MISSES", 13, 80)
    return g.im


def shot_book(t, u, T):
    g = G()
    g.sky(("#3a1c12", "#4b2315", "#5d2d1a"))
    for i in range(9):
        g.line([(-5, i * 58 + 8), (280, i * 58 + 14)], "#2d140d", 2, raw=True)
    g.cam(135, 240, 1 + 0.08 * u, -4)
    g.solid(box(28, 128, 246, 400), ["#3a2412", "#b08a52", "#d8b87a", "#efdba6", "#fbeecb", "#ffffff"], 3, 6, lw=2)
    g.line([(137, 130), (137, 398)], "#c2a066", 3)
    n = seg(t, 0.0, 0.95)
    rows = [(42, 126), (42, 122), (42, 127), (42, 118), (42, 125), (42, 92)]
    tot = n * len(rows)
    px, py = 42, 160
    for i, (a, b) in enumerate(rows):  # handwriting
        k = clamp(tot - i)
        if k > 0:
            y = 160 + i * 23
            pts = [(a + (b - a) * j / 46, y + 3.2 * math.sin(j * 1.9 + i) + 2.4 * math.sin(j * 0.77)) for j in range(int(46 * k) + 1)]
            if len(pts) > 1:
                g.line(pts, "#2b2140", 1.6)
            px, py = pts[-1]
    g.disc(192, 214, 30, "#fff4c4", "#5a4a2a", 2)  # his moon
    for a, b, r in ((182, 204, 6), (203, 222, 8), (188, 230, 4)):
        g.disc(a, b, r, "#e4d08e")
    k = ease(seg(t, 0.45, 0.95))
    for i in range(int(9 * k)):
        g.line([(160 + i * 1.8, 330 - i * 9), (161 + i * 1.8, 325 - i * 9)], RED, 2.4)
    g.disc(159, 336, 5, "#2b2140")
    with g.at(px, py, 1, 27 + 3 * math.sin(t * 40)):  # a goose quill
        g.solid(curve([(-3, -34), (-17, -52), (-21, -86), (-15, -122), (4, -156), (15, -128), (17, -94), (11, -58), (3, -34)], 5, True),
                ["#2c3350", "#9db0cf", "#ccd8ea", "#f3f6fc", "#ffffff", "#ffffff"], 3, 5, lw=1.6)
        for i in range(6):  # slits between the barbs
            y = -56 - i * 15
            g.line([(-1, y), (-17 + i, y - 11)], "#9db0cf", 1.2)
            g.line([(1, y - 6), (14 - i, y - 16)], "#9db0cf", 1.2)
        for m, y in ((-1, -70), (1, -96)):
            g.poly([(m * 22, y - 3), (m * 9, y + 5), (m * 22, y + 7)], "#efdba6")
        g.line([(0, -20), (1, -80), (4, -146)], "#c79a5a", 2)
        g.poly([(0, 0), (-3.4, -14), (-2.4, -36), (2.4, -36), (3.4, -14)], "#e9cf9a", "#4a2f16", 1.2)
        g.poly([(0, 0), (-2.6, -11), (2.6, -11)], "#2b2140")
    chip(g, t, "1814", YELLOW)
    label(g, t - 0.1, "कर्नल हैंगर की किताब", "COL. HANGER WROTE", 13, 80)
    return g.im


def shot_moon(t, u, T):
    hit = 1.6
    k = ease(seg(t, 0.1, hit))
    y = lerp(80, -768, k)
    cy = lerp(40, -800, ease(seg(t, 0.05, 1.45)))
    g = G()
    n = seg(-cy, 0, 420)
    cols = [("#1b1440", NIGHT[0]), ("#3a1f5e", NIGHT[1]), ("#7b2f6b", NIGHT[2]), ("#c94f5f", NIGHT[3]), ("#f58a4b", NIGHT[3])]
    g.sky(tuple("#%02x%02x%02x" % tuple(int(lerp(p, q, round(n * 6) / 6)) for p, q in zip(rgb(a), rgb(b))) for a, b in cols))
    g.cam(0, cy)
    q = rnd(5, 240)
    for i in range(80):  # stars
        sx, sy = q[i * 3] * 270 - 135, -330 - q[i * 3 + 1] * 800
        if (i * 7 + int(T * 6)) % 9:
            g.dot(sx, sy, WHITE if i % 3 else CYAN, 2 if i % 7 == 0 else 1)
    for i in range(7):  # clouds
        cx, yy = q[i + 200] * 240 - 120, -60 - i * 62
        for j in range(5):
            puff(g, cx + j * 17 - 34, yy + (j % 2) * 5, 13 + (j == 2) * 6, 0)
    if cy > -300:
        post(g, -52, 236, 200, 10)
        matka(g, -52, 180, 0.95, "laugh", T)
    moon(g, 8, -850, 74, T, t > hit)
    if t < hit:
        for i in range(12):
            g.dot(-8 + 20 * k + math.sin(i) * 2, y + 14 + i * 11, WHITE if i < 6 else SMOKE[3], 3 if i < 4 else 2)
        lead_ball(g, 0 + 14 * k, y, 10, t * 600)
    else:
        b = t - hit
        lead_ball(g, 14 + 90 * b, -768 - 30 * b + 420 * b * b, 10, t * 600)
        burst(g, 14, -776, b, 40, 14, YELLOW, 0.3)
        with g.at(14, -776):
            g.solid(oval(0, 0, 11, 8), ["#5c1010", "#a3161d", "#d3202b", "#ff6b5c", "#ffb3a6", WHITE], 1, 2)
    label(g, t - 0.1, "इससे अच्छा...", "YOU MAY AS WELL...", 13, 80, hold=1.0)
    plate(g, t - 1.05, "चाँद पर चला लो!", W / 2, 96, 27, "#27418f", sub="FIRE AT THE MOON")
    plate(g, t - hit, "टन्न!", 196, 300, 28, hold=0.55)
    return g.im


# ---------- cutting the grooves ----------


def shot_cut(t, u, T):
    g = G()
    cy = lerp(196, -168, ease(seg(t, 0.15, 3.3)))
    g.cam(0, 0, 1.06)
    barrel(g, 62, -260, cy, inside=STEEL)
    barrel(g, 62, cy, 260, inside=STEEL, grooves=dict(GROOVE, y0=cy, y1=260))
    ang = 0.62 * cy
    turned(g, [(cy + 34, 13), (270, 13)], STEEL)  # the rod
    turned(g, [(cy - 34, 50), (cy - 28, 56), (cy + 28, 56), (cy + 34, 50)], BRASS, lw=2)
    for k in range(5):  # rings on the cutter head turn with it
        a = math.radians(ang + k * 72)
        if math.cos(a) > 0:
            x = 55 * math.sin(a)
            g.poly([(x - 7 * math.cos(a), cy - 24), (x + 7 * math.cos(a), cy - 24), (x + 7 * math.cos(a), cy + 24), (x - 7 * math.cos(a), cy + 24)], BRASS[1], BRASS[0])
    for m in (-1, 1):  # the cutting teeth
        g.solid([(m * 54, cy - 13), (m * 66, cy - 5), (m * 66, cy + 5), (m * 54, cy + 13)], STEEL, 1.4, 2)
        for j in range(3):
            b = (t * 2.5 + j / 3) % 1
            sparks(g, m * 62, cy, b * 0.4, 9, 150, 0.4, 50 + j + (m > 0) * 7 + int(t * 2.5 + j / 3), 420, aim=90 + m * 40, spread=120)
    q = rnd(61, 40)
    for i in range(12):  # curls of metal
        b = (t * 1.1 + q[i]) % 1
        x, y = (q[i + 12] - .5) * 104, cy + 40 + b * 300
        r = 5 + 4 * q[i + 24]
        g.line([(x + r * (1 - j / 16) * math.cos(j * .8 + t * 9), y + r * (1 - j / 16) * math.sin(j * .8 + t * 9)) for j in range(13)], STEEL[5], 1.8)
    chip(g, t, "करीब 1500 से", YELLOW)
    label(g, t - 1.25, "घुमावदार लकीरें", "SPIRAL GROOVES", 13, 80, g.p(-30, max(cy + 60, 40)))
    return g.im


def shot_tunnel(t, u, T):
    g = G()
    tunnel(g, T * 70, R=330 * (1 + 0.25 * u))
    g.cam(135, 240)
    matka(g, 135, 241, 0.26, "worry", T)
    plate(g, t - 0.05, "राइफ़लिंग!", W / 2, 116, 36, sub="RIFLING")
    return g.im


# ---------- the bullet grips and spins ----------
def shot_grip(t, u, T, spin=False):
    v = lerp(150, 520, ease(seg(t, 0, 1.6))) if not spin else 620
    d = 150 * t + 185 * max(0, t) ** 2 * 0.6 if not spin else 700 + 620 * t
    y = -d
    g = G()
    g.cam(0, y - 14, 1.0)
    barrel(g, 60, y - 280, y + 280, inside=STEEL, scroll=-(y - 14), grooves=dict(GROOVE, y0=y - 280, y1=y + 280, turn=0))
    flames(g, 0, y + 132, 58, y + 270, T, lick=20)
    turn = 0.62 * y + 40
    if spin:
        spin_ring(g, y + 60, 96, 20, -turn * 1.0, False)
    with g.at(0, y, 1.22):
        turned(g, BULLET, COPPER)
        spiral(g, BULLET, 2, 80, turn, 6, 25, 0.62 * 1.22, COPPER[1], COPPER[5])
        g.poly([(-38, 112), (38, 112), (34, 116), (-34, 116)], COPPER[1], COPPER[0])
    if spin:
        spin_ring(g, y + 60, 96, 20, -turn * 1.0, True)
    for m in (-1, 1):  # bright bite marks where the lands dig in
        for j in range(3):
            b = (t * 5 + j / 3) % 1
            sparks(g, m * 59, y + 20 + j * 26, b * 0.24, 5, 130, 0.24, 90 + j + (m > 0) * 5 + int(t * 5), 200, aim=90 - m * 30, spread=70)
    if not spin:
        chip(g, 1, "0.000%d SEC" % min(9, 1 + int(t * 4.5)), YELLOW)
        label(g, t - 0.35, "लकीरों ने जकड़ा", "GROOVES GRIP IT", 13, 80, (77, 262))
    else:
        chip(g, 1, "0.001 SEC", YELLOW)
        label(g, t - 0.05, "घूमने लगी!", "NOW IT SPINS", 13, 80)
        counter(g, t, indian(max(20000, round(300000 * ease(t / 1.0), -4))), "RPM", 126, 372)
    return g.im


def shot_spin(t, u, T):
    return shot_grip(t, u, T, True)


# ---------- the spinning top ----------


def shot_lattu(t, u, T):
    pics = []
    for spin in (False, True):
        g = G()
        g.sky(("#e9b872", "#dd9b57", "#c97b45"), 0, 330)
        for i in range(6):
            for j in range(8):
                x = i * 52 + (26 if j % 2 else 0) - 20
                g.d.rectangle([x, j * 42 - 4, x + 48, j * 42 + 34], outline=rgb("#c5824a"))
        g.sky(("#a4482c", "#8a3a26", "#6d2c1f"), 330, H)
        g.cam(135, 240)
        for i in range(5):
            g.line([(0, 330 + i * i * 9 + i * 8), (270, 330 + i * i * 9 + i * 8)], "#5c2419", 1)
        g.poly(oval(135, 384, 62, 18), None, "#f3d9b0", 2.4)
        if spin:
            w = 5 * math.sin(T * 5)
            g.poly(oval(137, 386, 40, 9), "#4f1f16")
            for k in range(3):
                a = T * 900 + k * 120
                g.poly(oval(135, 316, 58 + k * 3, 13 + k, a0=a, a1=a + 60), None, None)
                g.line([(135 + (58 + k * 3) * math.cos(math.radians(a + d)), 318 + (13 + k) * math.sin(math.radians(a + d))) for d in range(0, 60, 8)], WHITE, 2)
            lattu(g, 135 + w * .4, 384, 1.06, w, T * 900)
        else:
            f = clamp((t - 0.35) / 0.55)
            r = 5 * math.sin(t * 20) * (1 - f) + 100 * f * f if f < 1 else 100 - 5 * abs(math.sin((t - 0.9) * 14)) * max(0, 1 - (t - 0.9) * 2)
            g.poly(oval(137, 386, 40 + 16 * f, 9), "#4f1f16")
            lattu(g, 135 - 60 * f, 384 - 38 * f * f, 1.06, r)
            burst(g, 140, 386, t - 0.9, 44, 11, CREAM, 0.25)
        pics.append(g.im)
    g = G()
    halves(g, *pics)
    tag(g, t - 0.05, 67, "बिना घूमे", "NO SPIN", RED, 92)
    tag(g, t - 0.2, 203, "घूमता हुआ", "SPINNING", GREEN, 92)
    plate(g, t - 0.9, "गिरा!", 67, 250, 24, "#1d2b53")
    plate(g, t - 1.1, "खड़ा!", 203, 250, 24, "#1d2b53")
    return g.im


def shot_lanes(t, u, T):
    pics = []
    for spin in (False, True):
        g = G()
        air(g, T, 3 if spin else 0)
        g.cam(135, 240)
        if spin:
            g.line([(135, 0), (135, 480)], GREEN, 2)
            spin_ring(g, 292, 48, 11, T * 620, False, w=3)
            with g.at(135, 262, 0.62):
                bullet(g, T * 620)
            spin_ring(g, 292, 48, 11, T * 620, True, w=3)
        else:
            x = 135 + 34 * math.sin(t * 4.2) * min(1, t * 2)
            pts = [(135 + 34 * math.sin((t - j * .045) * 4.2) * min(1, max(0, t - j * .045) * 2), 262 + j * 15) for j in range(16)]
            g.line(pts, "#ff4a3d", 2.4)
            with g.at(x, 262, 0.62, 520 * t):
                bullet(g, 0)
        pics.append(g.im)
    g = G()
    halves(g, *pics)
    tag(g, t - 0.05, 67, "भटक गई", "LOSES ITS WAY", RED, 92)
    tag(g, t - 0.2, 203, "एकदम सीधी", "FLIES STRAIGHT", GREEN, 92)
    return g.im


# ---------- will Matka live? ----------
def shot_fear(t, u, T):
    g = G()
    g.cam(135, 240, 1.0 + 0.16 * ease(u))
    field(g, 330, (214, 300))
    post(g, 135, 372, 120, 12)
    m = "cool" if t < 0.35 else "worry"
    matka(g, 135 + (1.2 * math.sin(T * 40) if t > 0.5 else 0), 296, 1.32, m, T, (-0.9, 0.1))
    if t >= 0.35:  # the sunglasses drop
        b = t - 0.35
        with g.at(135, 296 + 520 * b * b, 1.32, 60 * b):
            for q in (-1, 1):
                g.poly([(q * 4, -5), (q * 30, -7), (q * 28, 7), (q * 18, 11), (q * 7, 8)], BLACK, None)
            g.line([(-30, -6), (30, -6)], BLACK, 3)
    chip(g, 1, "अब राइफ़ल से", YELLOW)
    plate(g, t - 0.55, "मटका बचेगा?", W / 2, 124, 33, YELLOW, BLACK)
    return g.im


def shot_slow(t, u, T, hit=1.2):
    g = G()
    bx = lerp(-250, -100, ease_out(clamp(t / hit) * 0.9) / ease_out(0.9))
    cam = lerp(-190, -18, ease(seg(t, 0.15, hit)))
    g.sky(("#2a1b52", "#7b2f6b", "#c94f5f", "#f58a4b"))
    for i in range(24):  # the world creeps past
        q = rnd(17, 72)
        y, ln = q[i * 3] * H, 20 + 50 * q[i * 3 + 1]
        x = (q[i * 3 + 2] * 360 - t * 130) % 360 - 60
        g.d.line([(x, y), (x + ln, y)], fill=rgb("#a8486a" if y < 300 else "#ffb36b"))
    g.cam(cam, 0, 1.0 + 0.1 * seg(t, hit * .7, hit))
    if t < hit + 0.0:
        post(g, 40, 62, 260, 11)
        matka(g, 40 + 1.3 * math.sin(T * 70), 0, 1.12, "panic", T, (-0.8, 0))
    turn = T * 420
    for j in range(5):
        d = ((t * 1.1 + j / 5) % 1)
        for m in (-1, 1):
            g.line([(bx + 74 - d * 40, m * (5 + d * 26)), (bx + 60 - d * 150, m * (22 + d * 84))], "#ffd98a" if d < .5 else "#f58a4b", 2)
    with g.at(bx, 0, 0.62, 90):
        spin_ring(g, 62, 84, 22, turn, False)
        bullet(g, turn)
        spin_ring(g, 62, 84, 22, turn, True)
    chip(g, 1, "SLOW MOTION", CYAN)
    return g.im


def shot_smash(t, u, T):
    g = G()
    g.sky(("#2a1b52", "#7b2f6b", "#c94f5f", "#f58a4b"))
    g.cam(-18, 0, 1.12 - 0.12 * ease_out(t / 0.5))
    for i in range(20):
        a = i * math.pi / 10 + 0.1
        g.poly([(40, 0), (40 + 420 * math.cos(a), 420 * math.sin(a)), (40 + 420 * math.cos(a + .13), 420 * math.sin(a + .13))], "#ffb36b" if i % 2 else "#e8685a")
    post(g, 40, 62, 260, 11)
    k = t * 0.55
    with g.at(40 + 900 * t, 0, 0.62, 90):
        bullet(g, T * 420)
    smash(g, 40, 0, k + 0.05, 1.15)
    burst(g, 40, 0, t, 120, 18, WHITE, 0.3, w=3)
    plate(g, t - 0.04, "धड़ाम!", W / 2, 118, 46, sub="SMASH!")
    return g.im


# ---------- the name ----------
def shot_name(t, u, T):
    g = G()
    tunnel(g, T * 60, R=330 + 60 * u)
    label(g, t - 0.1, "ये लकीरें", "THESE GROOVES = RIFLING", 13, 80, (62, 226), hold=1.65)
    plate(g, t - 1.8, "राइफ़ल", W / 2, 230, 58, YELLOW, BLACK, sub="RIFLING > RIFLE")
    return g.im


# ---------- the catch, and tomorrow's story ----------


def shot_reload(t, u, T):
    beat = (t % 0.4) / 0.4
    n = int(t / 0.4)
    drop = -60 + 26 * (n + ease_out(beat * 4)) if t >= 0 else -60
    lift = 34 * math.sin(math.pi * clamp((beat - 0.3) / 0.7))
    g = G()
    g.cam(0, 0)
    barrel(g, 50, -150, 260, inside=STEEL, grooves=dict(GROOVE, y0=-150, y1=260))
    g.sky(("#c94f5f", "#f58a4b"), 0, 90)
    for m in (-1, 1):
        g.poly([(m * 50, -156), (m * 104, -156), (m * 104, -146), (m * 50, -146)], CUT[4], CUT[0], 2)
        g.poly([(m * 104, -156), (m * 160, -156), (m * 160, 260), (m * 104, 260)], "#f58a4b")
    lead_ball(g, 0, drop, 49, 0)
    top = drop - 48 - lift
    turned(g, [(top - 10, 24), (top, 26)], BRASS)
    turned(g, [(-260, 9), (top - 10, 9)], WOOD)
    if beat < 0.3:
        burst(g, -49, drop, beat * 0.4, 26, 8, WHITE, 0.2, n)
        burst(g, 49, drop, beat * 0.4, 26, 8, WHITE, 0.2, n + 5)
    hand = top - 86
    g.solid(rbox(-26, hand, 26, hand + 15, 7), SKIN, 2, 3)
    g.solid(rbox(-27, hand + 13, 27, hand + 28, 7), SKIN, 2, 3)
    s = G("#7b2f6b", (92, 92))
    s.sky(("#5a2a66", "#a8486a"), 0, 92)
    s.cam(0, 2, 0.72)
    soldier(s, T, 5 * math.sin(math.pi * beat))
    inset(g, s.im, 166, 66, 90, 90, t - 0.1)
    chip(g, t, "पर एक दिक्कत", "#ff7a5c")
    label(g, t - 0.15, "कसी हुई गोली", "TIGHT BALL, SLOW LOAD", 13, 80, None, size=15)
    if t > 1.4:
        plate(g, t - 1.4, "फिर से भरो!", 126, 362, 28, sub="AFTER EVERY SHOT")
    elif n < 4:
        plate(g, (t % 0.4), "ठक!", 60, 300, 24, "#1d2b53", hold=0.26)
    return g.im


def shot_carve(t, u, T):
    g = deck(t, T)
    with g.at(222, 208, 1, T * 14):  # the ship's wheel
        for k in range(8):
            with g.at(0, 0, 1, k * 45):
                g.solid(rbox(-3, -58, 3, -8, 2), WOOD, 1, 1.6)
        g.poly(oval(0, 0, 41), None, WOOD[0], 10)
        g.poly(oval(0, 0, 41), None, WOOD[3], 7)
        g.poly(oval(0, 0, 42.4), None, WOOD[4], 2)
        g.solid(oval(0, 0, 10), BRASS, 1.6, 2.6)
    # the wooden revolver
    with g.at(118, 366, 1.12, -9):
        g.solid(rbox(24, -31, 118, -14, 4), WOOD, 2.4, 3.6)
        g.solid([(-34, -36), (26, -36), (26, 14), (-34, 14)], WOOD, 2, 3)
        g.solid(rbox(-26, -30, 24, 8, 5), ["#1f0d0a", "#6a3318", "#a35c2a", "#cf8543", "#f0b066", "#ffdca0"], 3, 5)
        for y in (-19, -7):
            g.line([(-20, y), (18, y)], WOOD[1], 2)
        g.solid(curve([(-34, -30), (-48, -34), (-62, -8), (-72, 40), (-52, 48), (-40, 24), (-30, 12)], 5, True), WOOD, 3, 5)
        g.line(curve([(-22, 14), (-18, 32), (0, 34), (6, 14)], 5), WOOD[0], 3)
        g.line(curve([(-34, -36), (-42, -50), (-54, -52)], 4), WOOD[0], 5)
        g.line(curve([(-34, -36), (-42, -50), (-54, -52)], 4), WOOD[3], 3)
    # hand and knife
    k = 0.5 - 0.5 * math.cos(t * 2 * math.pi / 0.6)
    kx, ky = lerp(224, 148, k), lerp(300, 330, k)
    with g.at(kx, ky, 1, -32):
        g.solid([(-46, 3), (4, -7), (4, 7), (-34, 8)], STEEL, 2, 3)
        g.solid(rbox(2, -7, 44, 8, 4), ["#160c0a", "#33201a", "#55372a", "#7a5140", "#a5745a", "#d3a482"], 2, 3)
        for i in range(4):
            g.solid(rbox(10 + i * 9, -11, 20 + i * 9, 13, 5), SKIN, 1.6, 2.6)
        g.solid([(44, -10), (96, -30), (104, 10), (50, 16)], ["#0f1b30", "#1d3558", "#2f5486", "#4a79b5", "#7da8dc", "#c2dcf7"], 3, 5)
    q = rnd(33, 40)
    for i in range(10):  # shavings
        b = (t / 0.6 + q[i]) % 1
        x, y = 150 - 60 * b * (0.4 + q[i + 10]), 330 - 60 * b + 170 * b * b
        r = 4 + 4 * q[i + 20]
        g.line([(x + r * (1 - j / 14) * math.cos(j * .9 + b * 9), y + r * (1 - j / 14) * math.sin(j * .9 + b * 9)) for j in range(11)], WOOD[5], 2)
    chip(g, t, "अगला एपिसोड", YELLOW)
    label(g, t - 0.75, "16 साल का लड़का", "A 16-YEAR-OLD BOY", 13, 80)
    return g.im


def shot_end(t, u, T):
    return endcard(t, T, "EP 08 - THE WOODEN REVOLVER", "कल मेरी बारी?")


def build():
    r = Reel(OUT, 41.2)
    musket = dive(shot_musket, 2.55, 0.25, 135, 322, 9)
    for a, b, fn in ((0.0, 0.6, shot_a1), (0.6, 1.8, shot_fan), (1.8, 3.6, shot_a2), (3.6, 6.4, musket), (6.4, 7.8, shot_smooth),
                     (7.8, 9.6, shot_bounce), (9.6, 10.8, shot_crooked), (10.8, 12.4, shot_far), (12.4, 13.6, shot_book), (13.6, 16.0, shot_moon),
                     (16.0, 19.4, shot_cut), (19.4, 20.4, shot_tunnel), (20.4, 22.4, shot_grip), (22.4, 24.0, shot_spin), (24.0, 26.0, shot_lattu),
                     (26.0, 28.0, shot_lanes), (28.0, 29.6, shot_fear), (29.6, 30.8, shot_slow), (30.8, 31.8, shot_smash), (31.8, 34.4, shot_name),
                     (34.4, 36.6, shot_reload), (36.6, 39.2, shot_carve), (39.2, 41.2, whip(shot_end, 1.75, 0.25))):
        r.shot(a, b, fn)
    for t, amp in ((5.0, 9), (8.0, 4), (8.4, 4), (8.8, 4), (9.2, 4), (9.6, 5), (15.2, 6), (19.45, 4), (30.8, 11), (33.6, 5)):
        r.kick(t, amp)
    for t in (5.0, 9.6, 30.8):
        r.flash(t)
    for t in (1.8, 6.4, 16.0, 20.4, 24.0, 28.0, 34.4):  # a soft blink on the big cuts
        r.flash(t, 0.08, WHITE, 0.45)
    return r


STARTS = dict(l1=0, l2=3.6, l3=6.4, l4=10.8, l5=16.2, l6=20.4, l7=24.0, l8=28.0, l9=31.8, l10=34.4)

MUSIC = [(0, 3.6, "drive"), (3.6, 5.0, "tense"), (5.5, 6.4, "fail"), (6.4, 8.0, "inside"), (8.0, 9.6, "climb"), (9.8, 10.8, "fail"),
         (10.8, 13.6, "plod"), (13.6, 15.2, "rise"), (15.2, 16.0, "stars"), (16.0, 19.4, "build"), (19.4, 20.4, "crash"), (20.4, 24.0, "groove"),
         (24.0, 28.0, "bounce"), (28.0, 29.6, "heart"), (29.6, 30.8, "riser"), (30.8, 31.8, "crash"), (31.8, 34.4, "hero"), (34.4, 36.6, "plod"),
         (36.6, 39.2, "sail"), (39.2, 41.2, "drive")]

HITS_FX = [(0.0, "whirr", .3, (.7, 90, 300)), (0.55, "whoosh", .3), (0.6, "fan", .5, (1.2,)), (1.75, "whoosh", .3), (1.8, "whirr", .35, (1.7, 90, 640)),
           (3.5, "whoosh", .3), (5.0, "bang", 2.0), (5.55, "buzz", .4), (6.1, "whoosh", .45, (.35, 300, 4000)), (7.8, "fire", .35, (1.85,)),
           (9.6, "bang", 1.5), (9.75, "slide", .18, (650, 1500, .5)),
           (12.4, "scratch", .32, (.95,)), (13.7, "slide", .14, (300, 1700, 1.45)), (15.2, "bell", 1.2), (15.35, "slide", .12, (1300, 260, .55)),
           (16.15, "grind", .18, (3.2,)), (16.0, "whoosh", .25), (20.4, "fire", .3, (2.0,)), (20.6, "grind", .12, (1.6, 3)), (22.4, "whirr", .4, (1.6, 80, 900)),
           (24.0, "whoosh", .25), (24.9, "thud", 1.2), (26.0, "whoosh", .3, (.6, 300, 1500)), (26.9, "whoosh", .25, (.6, 1500, 300)),
           (28.35, "slide", .28, (1300, 450, .42)), (29.6, "whirr", .3, (1.15, 320, 110)), (30.8, "shatter", 2.0), (30.8, "thud", 1.6), (30.84, "splash", 1.0),
           (31.75, "whoosh", .25), (33.6, "chime", .3), (33.6, "stamp", .8), (36.5, "whoosh", .25), (36.6, "sea", .3, (2.6,)),
           (39.18, "slide", .16, (1500, 700, .28)), (39.48, "knock", .6, (1.3,)), (39.75, "pop", .4), (40.9, "whoosh", .5, (.32, 400, 5200))]
HITS_FX += [(7.8 + h, "tak", 1.2, (p,), q) for h, p, q in zip(HITS, (1, .9, 1.1, .85), (.5, -.5, .5, -.5))]
HITS_FX += [(10.8 + h, "whoosh", .5, (.22, 900, 5000), q) for h, q in zip((.36, .76, 1.16), (-.6, .6, -.6))]
HITS_FX += [(10.8 + h, "buzz", .26) for h in (.5, .9, 1.3)]
HITS_FX += [(34.4 + .4 * i, "knock", 1.0, (.9 + .05 * i,)) for i in range(6)]
HITS_FX += [(36.6 + .6 * i, "scrape", .4, (20 + i,), .3) for i in range(4)]


def cover():
    g = G()
    air(g, 1.3)
    g.cam(0, -10, 1.16)
    spin_ring(g, 66, 92, 21, 200, False)
    bullet(g, 20)
    spin_ring(g, 66, 92, 21, 200, True)
    plate(g, 9, "पंखे से 800 गुना तेज़!", W / 2, 96, 25)
    counter(g, 9, "3,00,000", "RPM", W / 2, 372)
    g.text(W / 2, 400, "EP 07 - RIFLING", YELLOW, 1, "c", BLACK)
    return g.im


if __name__ == "__main__":
    main(build, "PX07", STARTS, MUSIC, HITS_FX, cover)
