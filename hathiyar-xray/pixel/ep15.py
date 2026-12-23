"""EP15 Powder from cotton, in the pixel style. Usage: python pixel/ep15.py stills [t,t,...] | sound | video | cover | all"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cast import *  # noqa: E402,F403

OUT = ROOT / "out" / "px15"
Hindi.load(OUT / "text.json")
COAL = ["#05060a", "#15161c", "#23252e", "#343844", "#505666", "#7a8296"]
CHALK = ["#5a4a22", "#b89c5c", "#d8c084", "#f0dca8", "#fff2cc", "#ffffff"]
KHAKI = ["#17180c", "#5c5630", "#7c7442", "#a09656", "#c0b678", "#ded6a4"]


def ball(g, x, y, r, k):
    """A ball of fire, k 0..1 of its size."""
    if k <= 0:
        return
    q = rnd(int(r * k) % 7 + 3, 40)
    for col, z in ((FIRE[2], 1.0), (FIRE[3], .84), (FIRE[4], .66), (FIRE[6], .42)):
        pts = []
        for i in range(40):
            rr = r * k * z * (1 if i % 2 else .8) * (.86 + .22 * q[i])
            pts.append((x + rr * math.cos(i * math.pi / 20), y + rr * math.sin(i * math.pi / 20)))
        g.poly(pts, col)


# ---------- do not touch this cotton ----------
def bed(g, T, front=False):
    for x, y, s in ((214, 352, .92), (170, 362, 1.0), (92, 364, 1.0), (52, 356, .9)) if front else ((60, 326, 1.0), (206, 324, 1.0), (134, 338, 1.1)):
        cotton(g, x, y, s, T, husk=False)


def scene(g, T):
    rays(g, T, 135, 290, "#2a6d86", "#3a86a0")
    g.sky(("#7a4a2c", "#6d3a22", "#54301c", "#3a2115"), 372, H)


def match(g, x, y, T):
    """A hand with a burning match, flame at (x, y)."""
    g.line([(x, y), (x + 46, y - 40)], WOOD[0], 8)
    g.line([(x, y), (x + 46, y - 40)], WOOD[5], 5)
    flame(g, x, y + 6, 1.15, T, 3)
    g.solid(rbox(x + 34, y - 74, x + 100, y - 24, 12), SKIN, 3, 5, lw=2)
    for i in range(3):
        g.line([(x + 35, y - 62 + 12 * i), (x + 58, y - 62 + 12 * i)], SKIN[1], 1.6)


def shot_lounge(t, u, T):
    g = G()
    g.cam(135, 240, 1 + .05 * u)
    scene(g, T)
    bed(g, T)
    k = ease(seg(t, 0, 1.55))
    matka(g, 122, 288 + 1.5 * math.sin(T * 5), 1.02, "cool" if t < .8 else "panic", T, (.9, -.4), -10)
    bed(g, T, True)
    match(g, lerp(198, 184, k), lerp(214, 326, k), T)
    plate(g, t + .2, "इस रुई से दूर रहना!", W / 2, 88, 28, sub="STAY AWAY FROM THIS COTTON", shake=False)
    return g.im


def shot_flash(t, u, T):
    b = t - .06
    g = G()
    g.cam(135, 240)
    scene(g, T)
    if b < 0:
        bed(g, T)
        matka(g, 122, 288, 1.02, "panic", T, (.9, .2), -10)
        bed(g, T, True)
    drop = ease_in(seg(b, .12, .34))
    if b >= 0:
        y = lerp(288, 372 - 46 * 1.02, drop)
        matka(g, 128, y, 1.02, "panic" if b < 1.0 else "worry", T, (0, 0) if b < .7 else (.8 * math.sin(T * 6), 0))
        for px, py, r in ((-34, -14, 9), (30, -22, 7), (38, 6, 10), (-22, 26, 8), (8, -34, 7), (22, 30, 6)):  # soot
            g.disc(128 + px, y + py, r, CLAY[0])
            g.disc(128 + px + r * .8, y + py + r * .5, r * .5, CLAY[0])
        for i in range(7 if b < .5 else 0):
            flame(g, 30 + 34 * i, 372, .9 * (1 - ease(seg(b, .2, .5))), T + i * .2, i)
        ball(g, 135, 318, 240, ease_out(seg(b, 0, .07)) * (1 - ease(seg(b, .16, .42))))
    burst(g, 135, 318, b, 190, 24, WHITE, .3, 4, 4)
    label(g, t - .12, "ये रुई नहीं...", "THIS IS NOT COTTON...", 13, 80, hold=.6)
    plate(g, t - .77, "बारूद है!", W / 2, 104, 46, YELLOW, BLACK, sub="IT IS GUNPOWDER")
    return g.im


# ---------- the old powder ----------
def heap(g, x, y, w, ramp, T, mood=None, seed=3):
    """A pile of grains standing on y."""
    top = [(-.5 * w, 0), (-.42 * w, -.13 * w), (-.2 * w, -.42 * w), (0, -.56 * w), (.2 * w, -.42 * w), (.42 * w, -.13 * w), (.5 * w, 0)]
    with g.at(x, y):
        g.solid(curve(top, 5) + [(.5 * w, 0)], ramp, 3, 5, lw=2)
        q = rnd(seed, 160)
        for i in range(46):
            px, k = (q[i] - .5) * w * .9, q[i + 50]
            hgt = .54 * w * (1 - abs(px) / (.5 * w)) ** .8
            g.disc(px, -hgt * k * .94 - 2, 1.8 + 1.6 * q[i + 100], ramp[4 if i % 3 else 2], ramp[1], 1)
        if mood:
            with g.at(0, -.22 * w, w / 150):
                face(g, mood, T)


def shot_black(t, u, T):
    g = G()
    g.cam(135, 240, 1 + .05 * u)
    g.sky(("#54301c", "#7a4a2c", "#a86a3c", "#c98a50"), 0, 340)
    g.sky(("#6d3a22", "#54301c", "#3a2115"), 340, H)
    k = ease_out(seg(t, 0, .5))
    q = rnd(9, 80)
    for i in range(34):
        v = (t * 1.8 + q[i]) % 1
        if t < 1.1:
            g.disc(135 + (q[i + 34] - .5) * 46, -10 + 270 * v, 3, COAL[3], COAL[0], 1)
    heap(g, 135, 364, 60 + 140 * k, COAL, T, "smug")
    label(g, t - .02, "पुराना बारूद", "THE OLD POWDER", 13, 80, hold=.9)
    plate(g, t - .94, "काला!", W / 2, 110, 46, BLACK, WHITE, sub="BLACK POWDER")
    return g.im


VOLLEY = [.1 + .18 * i for i in range(5)]


def shot_vanish(t, u, T):
    g = G()
    g.cam(135, 240)
    field(g, 300, (208, 262))
    post(g, 135, 316, 60, 7)
    away = seg(t, .95, 1.9)
    if away == 0:
        matka(g, 135, 316 - 46 * .74, .74, "panic", T, (0, .3))
    elif away == 1:
        plate(g, 9, "बाय!", 135, 276, 18, WHITE, BLACK)
    fog(g, t * 1.8, ease(seg(t, 1.95, 2.6)))
    if 0 < away < 1:
        matka(g, 135 + 176 * away, 290 - 9 * abs(math.sin(away * 14)), .78, "smug", T, (-.9, 0), 7 * math.sin(away * 14))
    b = min([t - q for q in VOLLEY if t >= q] or [9])
    pov_gun(g, 24 * math.exp(-b * 13))
    n = sum(t >= q for q in VOLLEY)
    blast(g, 135, 300, b, 46, -90, n)
    score(g, 226, 92, n, RED)
    label(g, t - .06, "पाँच गोली...", "FIVE SHOTS...", 13, 80, hold=1.0)
    plate(g, t - 1.2, "दुश्मन ग़ायब!", 116 if t < 2.2 else 135, 180, 32, YELLOW, BLACK, sub="THE ENEMY IS GONE")
    return g.im


# ---------- what is left after the fire ----------
ASHES = (0, 2, 3, 5, 6, 9)


def burn(g, t, T, new, start):
    """Ten grains burn one after the other above a barrel. New powder turns to gas, old powder mostly to ash."""
    g.sky(("#141a34", "#1b2140", "#232a4c", "#2e3760"), 0, H)
    pushed = 0
    for i in range(10):
        x, y = 39 + 48 * (i % 5), 186 + 58 * (i // 5)
        b = t - start - (.115 if new else .085) * i
        ash = not new and i in ASHES
        if b < 0:
            g.solid(oval(x, y, 17, n=26), CHALK if new else COAL, 2.4, 4, lw=1.8)
            with g.at(x, y, .42):
                face(g, "cool" if new else "smug", T)
            continue
        if ash:
            g.solid(oval(x, y + 3, 15, 13, n=22), ["#23273b", "#5a5f70", "#7c8292", "#9da3b2", "#c0c5d0", "#e2e5ec"], 2, 3, lw=1.8)
            with g.at(x, y + 3, .38):
                face(g, "worry", T)
            for k in range(3):
                v = (T * .9 + k / 3 + i * .17) % 1
                puff(g, x + 7 * math.sin(v * 5 + i), y - 14 - 34 * v, 9 * (1 - v) + 1, 1)
        else:
            k = ease_in(seg(b, .16, .5))
            pushed += k
            gx, gy = lerp(x, 34, k), lerp(y, 360, k)
            if k < 1:
                g.disc(gx, gy, 15 - 5 * k, FIRE[4], FIRE[2], 2)
                g.disc(gx, gy, 9 - 3 * k, FIRE[6])
        if b < .39:
            flame(g, x, y + 14, .7 * (1 - ease(seg(b, .12, .4))), T + i, i)
        burst(g, x, y, b, 34, 10, YELLOW, .18, i, 2)
    g.poly(box(14, 336, 300, 384), "#05060d")
    k = pushed / 10
    bx = 62 + 74 * k if not new else 62 + 60 * k + 330 * ease_in(seg(t, start + 1.56, start + 1.95))
    g.poly(box(14, 338, bx, 382), blend(["#05060d"], [FIRE[4]], min(1, 1.7 * k))[0])
    for i in range(int(16 * k)):
        v = (T * 2.2 + i * .37) % 1
        g.disc(18 + (bx - 24) * v, 344 + (i * 13) % 34, 3.4, FIRE[6 if i % 2 else 5])
    g.solid(curve([(bx, 340), (bx + 26, 340), (bx + 58, 360), (bx + 26, 380), (bx, 380)], 3, True), LEAD, 3, 5, lw=2)
    for y in (330, 382):
        g.solid(box(14, y, 300, y + 9), CUT, 1.4, 2, lw=1.6)
        g.hatch(box(14, y, 300, y + 9), CUT[2], CUT[1], 7, 1)
    g.solid(box(4, 326, 18, 395), CUT, 1.6, 2.4, lw=1.8)
    if new:
        blast(g, 262, 360, t - start - 1.9, 70, 0)


def shot_ash(t, u, T):
    g = G()
    g.cam(135, 240)
    burn(g, t, T, False, .62)
    label(g, t - .1, "आधे से ज़्यादा...", "MORE THAN HALF...", 13, 80, hold=1.6)
    label(g, t - 1.8, "राख और धुआँ!", "BECOMES ASH AND SMOKE", 13, 80)
    return g.im


# ---------- France, 1884 ----------
def shot_france(t, u, T):
    g = G()
    g.cam(135, 240)
    for i, col in enumerate((("#2a3f8a", "#1c2a62"), ("#e6e2d6", "#b8b2a4"), ("#c02a38", "#841824"))):
        wave = 5 * math.sin(T * 3 + i)
        with g.clip(box(90 * i, -10, 90 * i + 90, H + 10)):
            g.sky(col, -20 + wave, H)
    year = str(int(1850 + 34 * ease_out(seg(t, .05, .75))))
    plate(g, t, year, W / 2, 226, 8, BLACK, YELLOW, shake=False)
    burst(g, 135, 226, t - .75, 150, 20, YELLOW, .26, 4, 3)
    plate(g, t - 1.44, "फ़्रांस", W / 2, 318, 34, WHITE, BLACK, sub="FRANCE")
    return g.im


def vieille(g, t, look=(0, 0)):
    """Paul Vieille: dark coat, dark hair, small round beard."""
    hair = ["#0e0806", "#22130d", "#3a2115", "#54301c", "#7a4a2c", "#a06a40"]
    soldier(g, t, 0, False, look, ["#05060d", "#1a2440", "#26345a", "#3a4c7c", "#5c70a4", "#8c9ecc"], False)
    g.solid(curve([(-28, -10), (-27, -32), (-8, -42), (14, -40), (28, -28), (28, -10), (18, -22), (-10, -26)], 4, True), hair, 2, 3, lw=1.6)
    g.solid(curve([(-12, 31), (12, 31), (8, 44), (0, 50), (-8, 44)], 4, True), hair, 1.4, 2.2, lw=1.6)
    for m in (-1, 1):
        g.solid([(0, 48), (m * 15, 40), (m * 15, 56)], RED_BOW, 1.4, 2, lw=1.4)


def shot_lab(t, u, T):
    g = G()
    g.cam(135, 240)
    g.sky(("#3a2f5a", "#4a3c70", "#5c4c84"), 0, 360)
    for i, (x, col) in enumerate(((160, "#5fc6f2"), (194, "#f58a4b"), (228, "#7dd87a"))):  # shelf with jars
        g.solid(rbox(x - 11, 146, x + 11, 176, 4), ["#1a2036", "#5f7fae", "#86a6cc", "#acc8e4", "#d2e6f6", "#ffffff"], 1.6, 2.4, lw=1.6)
        g.poly(box(x - 8, 160 - 3 * (i % 2), x + 8, 173), col)
        g.solid(box(x - 7, 140, x + 7, 147), WOOD, 1, 1.6, lw=1.4)
    g.solid(box(140, 176, 252, 184), WOOD, 1.6, 2.4, lw=1.8)
    with g.at(74, 290, 1.36):
        vieille(g, T, (.9, .3) if t > .8 else (0, 0))
    g.solid(box(-10, 352, 290, 520), WOOD, 4, 6, lw=2)
    inn, out = seg(t, .92, 1.3), t - 2.06
    shake = 3 * math.sin(T * 60) if 1.35 < t < 2.06 else 0
    x = 188 + shake
    if inn < 1:
        cotton(g, lerp(272, 188, inn), 268 - 120 * inn * (1 - inn) * 1.4 + 40 * inn, .84, T, "smug", husk=False)
    if out > 0:  # new powder rises out of the box
        q = rnd(14, 90)
        for i in range(26):
            b = out - .02 * (i % 9)
            if 0 < b < 1:
                g.solid(rbox(x + (q[i] - .5) * 190 * b - 4, 300 - (170 + 130 * q[i + 30]) * b + 330 * b * b - 3, x + (q[i] - .5) * 190 * b + 4, 300 - (170 + 130 * q[i + 30]) * b + 330 * b * b + 3, 1), CHALK, 1, 1.4, lw=1)
        heap(g, x, 306 - 16 * ease_out(out / .2), 92, CHALK, T, "cool", 5)
    g.solid(box(x - 46, 298, x + 46, 352), RED_BOW, 3, 4, lw=2)
    g.solid(box(x - 7, 298, x + 7, 352), CHALK, 1.4, 2, lw=1.4)
    if out < 0:
        g.solid(box(x - 50, 288, x + 50, 300), RED_BOW, 2, 3, lw=1.8)
        plate(g, 9, "?", x, 328, 4, WHITE, BLACK)
    else:
        with g.at(x + 50, 296, 1, 64):
            g.solid(box(0, -6, 92, 6), RED_BOW, 2, 3, lw=1.8)
        plate(g, 9, "B", x, 328, 4, WHITE, BLACK)
    burst(g, x, 290, out, 110, 18, YELLOW, .26, 5, 3)
    chip(g, 1, "FRANCE, 1884", YELLOW)
    label(g, t - .1, "पॉल वियेल", "PAUL VIEILLE", 13, 80, hold=.8)
    label(g, t - .94, "रुई से...", "FROM COTTON...", 13, 80, hold=1.1)
    plate(g, t - 2.06, "नया बारूद!", W / 2, 106, 40, sub="THE NEW POWDER: POUDRE B")
    return g.im


def shot_gas(t, u, T):
    g = G()
    g.cam(135, 240)
    burn(g, t, T, True, .72)
    label(g, t - .1, "लगभग पूरा...", "ALMOST ALL OF IT...", 13, 80, hold=1.7)
    label(g, t - 1.9, "गैस बन जाता है!", "TURNS INTO GAS", 13, 80)
    return g.im


def shot_compare(t, u, T):
    g = G()
    g.cam(135, 240)
    for side in (0, 1):
        x0 = 136 * side
        with g.clip(box(x0, -10, x0 + 134, 500)):
            if side:
                g.sky(("#5c9ad0", "#86bce4", "#b4dcf4", "#e4f2dc"), 0, 330)
                g.sky(("#7fae48", "#5f8c34", "#456a26"), 330, H)
            else:
                g.sky(("#3a2f5a", "#7a4a6a", "#c8705a", "#f0a868"), 0, 330)
                g.sky(("#6a5a32", "#50431f", "#3a3014"), 330, H)
            n = int(t / .4)
            b = t % .4
            with g.at(x0 + 30 - 6 * math.exp(-b * 12), 282, .3):
                henry(g)
            matka(g, x0 + 42, 330 - 46 * .74 + 14, .74, "cool" if side else "panic", T, (.6, 0))
            blast(g, x0 + 102, 282, b, 22, 0, n)
            if side:
                smoke(g, x0 + 104, 280, b, 3, 5, 14, 14, .36, n, -20, 60)
            else:
                q = rnd(61, 120)
                for i in range(30):
                    k = ease_out(seg(t, .02 * i, .02 * i + .4))
                    if k > 0:
                        puff(g, lerp(100, 140 * q[i], k), lerp(282, 200 + 180 * q[i + 30], k), (8 + 22 * k) * (.7 + .5 * q[i + 60]), int(2 * q[i + 90]))
                if t > .5:
                    for m in (-1, 1):
                        g.disc(42 + m * 10, 300, 7, WHITE, BLACK, 1.8)
                        g.disc(42 + m * 10 + 3 * math.sin(T * 7), 300, 3, BLACK)
    g.solid(box(133, -10, 138, 500), ["#05060a"] * 6, 0, 0, lw=1)
    plate(g, 9, "पुराना", 66, 376, 20, BLACK, WHITE, sub="OLD")
    plate(g, 9, "नया", 192, 376, 20, WHITE, BLACK, sub="NEW")
    plate(g, t - .1, "धुआँ? ना के बराबर!", W / 2, 96, 28, YELLOW, BLACK, sub="SMOKE? ALMOST NONE")
    return g.im


# ---------- three times the power ----------
def shot_power(t, u, T):
    g = G()
    rays(g, T, 135, 250, "#7a2036", "#912a40")
    g.cam(135, 240)
    b = t - 2.0
    for x, ramp, reach, sub in ((76, COAL, 1 / 3, "1x"), (192, CHALK, 1, "3x")):
        g.solid(box(x - 9, 168, x + 9, 350), WOOD, 2, 3, lw=2)
        for i in range(9):
            g.line([(x - 6, 336 - 20 * i), (x + 6, 336 - 20 * i)], WOOD[1], 1.6)
        swing = 14 * math.sin(b * 50) * math.exp(-b * 4) if x == 192 and b > .22 else 0
        with g.at(x, 168, 1, swing):  # bell
            g.solid(curve([(-20, 0), (-17, -20), (0, -30), (17, -20), (20, 0)], 5) + [(20, 0)], BRASS, 2, 3, lw=2)
            g.solid(oval(0, 1, 5), BRASS, 1, 1.4, lw=1.4)
        top = 198 if reach == 1 else 280
        k = ease_out(seg(b, 0, .24 if reach == 1 else .4))
        y = lerp(326, top, k) + (3 * math.sin(T * 9) if b > .5 else 0)
        matka(g, x, y, .46, ("worry" if b < 0 or reach < 1 else "panic"), T, (0, -.9) if b < .3 else (.5, 0) if x == 76 else (0, 0))
        if b < 0:
            heap(g, x, 372, 62, ramp, T, None, 4)
        else:
            flame(g, x, 372, 1.1 * (1 - ease(seg(b, .1, .5))) * (1 if reach == 1 else .7), T, 2)
        g.solid(box(x - 40, 372, x + 40, 382), STEEL, 2, 3, lw=1.8)
        if b > .3:
            g.text(x + (0 if x == 76 else 38), top - (52 if x == 76 else -10), sub, YELLOW, 3, "c", BLACK)
    burst(g, 192, 162, b - .22, 80, 16, YELLOW, .3, 4, 3)
    if .9 < t < 2.0:
        g.text(135, 346, "=", WHITE, 5, "c", BLACK)
    label(g, t - .04, "और ताक़त?", "AND THE POWER?", 13, 60, hold=.84)
    label(g, t - .92, "उतने ही वज़न में...", "FOR THE SAME WEIGHT...", 13, 60, hold=1.0)
    plate(g, b, "तीन गुना!", W / 2, 84, 40, YELLOW, BLACK, sub="THREE TIMES")
    return g.im


# ---------- where did it come from? ----------
def bush(g, x, y, s, T, eyes=False):
    green = ["#10240c", "#24481a", "#356626", "#4a8434", "#6aa64a", "#9acb72"]
    with g.at(x, y, s):
        for px, py, r in ((-26, -10, 17), (26, -10, 17), (-10, -22, 18), (12, -24, 17), (0, -8, 20)):
            g.solid(oval(px, py, r, n=20), green, 2.4, 4, lw=1.8)
        if eyes:
            g.line([(-4, -2), (-52, 2)], STEEL[0], 6)
            g.line([(-4, -2), (-52, 2)], STEEL[3], 3)
            if (T * .9) % 1 > .1:
                for m in (-1, 1):
                    g.disc(m * 9, -15, 7, WHITE, BLACK, 1.8)
                    g.disc(m * 9 - 2.6, -14, 3, BLACK)


HITS = (.32, 2.3)


def shot_where(t, u, T):
    g = G()
    g.cam(*fly(t, (0, 135, 240, 1), (1.5, 135, 240, 1), (1.85, 196, 262, 3.1), (2.1, 196, 262, 3.1), (2.3, 135, 240, 1), (4, 135, 240, 1)))
    field(g, 282, (56, 250))
    for x, s in ((26, .5), (92, .4), (154, .46), (244, .52)):
        bush(g, x, 292, s, T)
    bush(g, 196, 292, .62, T, True)
    g.solid(box(-10, 352, 290, 420), ["#1a1820", "#8a4a34", "#a85c40", "#c47452", "#e0946c", "#f8ba94"], 3, 4, lw=2)
    for r in range(3):
        for i in range(8):
            g.line([(i * 40 - 10 + 20 * (r % 2), 354 + 22 * r), (i * 40 - 10 + 20 * (r % 2), 374 + 22 * r)], "#8a4a34", 1.6)
        g.line([(-10, 374 + 22 * r), (290, 374 + 22 * r)], "#8a4a34", 1.6)
    for i, x in enumerate((34, 84, 134, 184, 234)):
        q = HITS[0] if i == 2 else HITS[1] if i == 1 else 99
        b = t - q
        if b < 0:
            look = (0, 0) if t < HITS[0] else ((-1, 1)[int(T * 3 + i) % 2], -.3)
            matka(g, x, 352 - 46 * .52, .52, "laugh" if t < HITS[0] else "panic", T, look)
        else:
            smash(g, x, 326, b * .9, .55, 7 + i, 14)
            burst(g, x, 326, b, 60, 12, WHITE, .2, i, 2.4)
    chip(g, t, "LEBEL RIFLE, 1886", YELLOW)
    if .55 < t < 1.6:
        bubble(g, 150, 296, t - .55, "कहाँ से आई?!", 15)
    label(g, t - .1, "गोली कहाँ से आई?", "WHERE DID THAT COME FROM?", 13, 80, hold=1.4)
    label(g, t - 1.66, "किसी को दिखा ही नहीं!", "NOBODY SAW A THING", 13, 80)
    return g.im


# ---------- what comes next ----------
def smle(g):
    """The short .303 rifle: muzzle to the right, bore on y = 0."""
    g.line([(-46, 16), (-44, 27), (-30, 31), (-16, 27), (-14, 16)], STEEL[0], 5)
    g.line([(-46, 16), (-44, 27), (-30, 31), (-16, 27), (-14, 16)], STEEL[3], 2.6)
    g.line([(-34, 14), (-37, 25)], STEEL[4], 3)
    g.solid([(-12, 10), (18, 10), (16, 38), (-14, 34)], STEEL, 2, 3, lw=1.8)
    g.solid(curve([(-196, 6), (-190, 48), (-178, 50), (-118, 31), (-84, 24), (-70, 34), (-56, 32), (-58, 14), (-40, 14), (60, 13), (166, 11), (168, -8), (30, -9), (-50, -7), (-82, -3), (-100, 5), (-150, 5)], 3, True), WOOD, 3, 5, lw=2)
    g.solid([(-200, 5), (-193, 5), (-187, 49), (-194, 50)], BRASS, 1.4, 2, lw=1.6)
    lying(g, -62, 10, -5, 8, STEEL, lw=1.8)
    g.solid(rbox(-76, -14, -58, 0, 4), STEEL, 1.6, 2.4, lw=1.6)
    g.line([(-56, -6), (-52, 12)], STEEL[0], 6)
    g.line([(-56, -6), (-52, 12)], STEEL[4], 3.6)
    g.solid(oval(-51, 14, 5.4), STEEL, 1.4, 2, lw=1.4)
    g.solid(box(22, -17, 46, -8), STEEL, 1.4, 2, lw=1.4)
    for x in (76, 128):
        g.solid(box(x, -11, x + 6, 14), STEEL, 1, 1.6, lw=1.4)
    lying(g, 166, 184, 0, 11, STEEL, lw=1.8)
    lying(g, 184, 194, -1, 5, STEEL, lw=1.6)
    g.solid([(168, -10), (172, -21), (178, -21), (182, -10)], STEEL, 1.2, 2, lw=1.4)


def shot_303(t, u, T):
    g = G()
    spotlight(g)
    g.cam(135, 240)
    man = ease_out(seg(t, 1.5, 1.8))
    if man:
        with g.at(135, lerp(560, 300, man), 1.45):
            soldier(g, T, 0, False, (.6 * math.sin(T * 3), 0), KHAKI, False)
            g.solid(curve([(-30, -14), (-30, -30), (-14, -44), (16, -44), (30, -30), (30, -14)], 4) + [(30, -14)], KHAKI, 2, 4, lw=1.8)
            g.solid(rbox(-31, -20, 31, -11, 2), RED_BOW, 1.4, 2, lw=1.6)
            g.solid([(-24, -11), (24, -11), (18, -4), (-18, -4)], COAL, 1.4, 2, lw=1.6)
            g.solid(oval(0, -28, 6), BRASS, 1.4, 2, lw=1.4)
    k = ease_out(seg(t, .02, .5))
    with g.at(lerp(-230, 134, k), 266 + 104 * man, .64, -8 - 4 * man):
        smle(g)
    if not man:
        burst(g, 134, 262, t - .5, 130, 18, YELLOW, .26, 3, 2.6)
    label(g, t - .14, "इसी ताक़त पर चली...", "RUNS ON THIS POWER...", 13, 80, hold=1.3)
    label(g, t - 1.56, "हमारी पुलिस वाली...", "THE ONE OUR POLICE CARRIED...", 13, 80, hold=1.1)
    plate(g, t - 2.78, "थ्री-नॉट-थ्री!", W / 2, 108, 38, YELLOW, BLACK, sub="THE .303")
    return g.im


def shot_end(t, u, T):
    return endcard(t, T, "EP 16 - THE .303", "पुलिस?!")


def build():
    r = Reel(OUT, 32.8)
    for a, b, fn in ((0.0, 1.6, shot_lounge), (1.6, 3.2, shot_flash), (3.2, 4.8, shot_black), (4.8, 7.6, shot_vanish), (7.6, 11.4, shot_ash), (11.4, 13.3, shot_france), (13.3, 16.2, shot_lab), (16.2, 19.3, shot_gas), (19.3, 20.8, shot_compare),
                     (20.8, 23.5, shot_power), (23.5, 26.5, shot_where), (26.5, 30.1, shot_303), (30.1, 32.8, whip(shot_end, 2.45, .25))):
        r.shot(a, b, fn)
    for q in VOLLEY:
        r.kick(4.8 + q, 7, .16)
    for t, amp in ((1.66, 11), (12.15, 4), (14.62, 3), (15.36, 6), (18.72, 7), (22.8, 7), (23.02, 5), (23.82, 5), (25.8, 5), (29.28, 5)):
        r.kick(t, amp, .24)
    r.flash(1.66, .2)
    r.flash(22.8, .1)
    for t in (3.2, 4.8, 7.6, 11.4, 13.3, 16.2, 19.3, 20.8, 23.5, 26.5, 30.1):
        r.flash(t, .08, WHITE, .45)
    return r


STARTS = dict(l1=0, l2=3.2, l3=7.6, l4=11.4, l5=16.2, l6=20.8, l7=23.6, l8=26.6)

MUSIC = [(0, 1.6, "riser"), (1.6, 3.2, "crash"), (3.2, 4.8, "plod"), (4.8, 7.6, "drive"), (7.6, 11.4, "bounce"), (11.4, 13.3, "march"), (13.3, 15.36, "build"), (15.36, 16.2, "hero"), (16.2, 19.3, "groove"), (19.3, 20.8, "bounce"),
         (20.8, 22.8, "climb"), (22.8, 23.5, "crash"), (23.5, 26.5, "tense"), (26.5, 30.1, "hero"), (30.1, 32.8, "drive")]

FXS = [(0, "fire", .5, (1.6,)), (.8, "slide", .2, (500, 1500, .4)), (1.66, "bang", 1.3, (1.3,)), (1.66, "whoosh", .8, (.6, 3200, 300)), (1.96, "knock", .8, (.8,)), (2.37, "stamp", 1.0)]
FXS += [(3.2, "scratch", .4, (1.0, 51)), (4.14, "stamp", .9)] + [(4.8 + q, "bang", 1.15) for q in VOLLEY] + [(5.8 + .14 * i, "pop", .4, (1.0 + .12 * (i % 2),), min(.6, .1 * i)) for i in range(6)] + [(6.0, "stamp", .8), (7.0, "pop", .5)]
FXS += [(8.22 + .085 * i, "tak", .7, (.9 + .05 * i,), -.4 + .2 * (i % 5)) for i in range(10)] + [(8.3, "fire", .5, (1.2,)), (9.4, "slide", .25, (700, 180, .7)), (9.9, "murmur", .25, (1.2,))]
FXS += [(11.45 + .06 * i, "click", .7) for i in range(11)] + [(12.15, "stamp", 1.1), (12.84, "stamp", .8), (13.34, "whoosh", .3), (14.24, "slide", .25, (500, 1100, .25)), (14.62, "knock", .9, (.9,))]
FXS += [(14.7 + .09 * i, "knock", .5, (1.3 + .1 * (i % 3),), (-.2, .2)[i % 2]) for i in range(7)] + [(15.36, "pop", 1.0), (15.38, "chime", .7), (15.36, "bang", .7, (.6,))]
FXS += [(16.92 + .115 * i, "tak", .7, (1.1 + .05 * i,), -.4 + .2 * (i % 5)) for i in range(10)] + [(17.4, "whoosh", .4, (1.0, 500, 1800)), (18.72, "bang", 1.3), (18.74, "whoosh", .8, (.6, 700, 4000), .3)]
FXS += [(19.3 + .4 * i, "bang", .7, (.8,)) for i in range(4)] + [(19.4, "stamp", .6), (21.7, "click", .8), (22.0, "bell", .3, (880,)), (22.8, "bang", 1.4), (22.8, "slide", .35, (300, 2400, .24)), (23.02, "bell", 1.4, (1568,), .3)]
FXS += [(23.8, "tak", .9, (1.4,)), (23.82, "shatter", 1.0), (24.05, "pop", .5), (24.2, "murmur", .35, (1.0,)), (25.05, "whoosh", .35), (25.78, "tak", .9, (1.4,)), (25.8, "shatter", .9, (), -.3)]
FXS += [(26.5, "whoosh", .6, (.5, 300, 1600)), (27.0, "click", 1.2), (28.05, "thud", .8), (29.28, "stamp", 1.1), (29.28, "bang", .8, (.8,))]
FXS += [(30.1, "slide", .16, (1500, 700, .28)), (30.38, "knock", .6, (1.3,)), (30.65, "pop", .4), (32.5, "whoosh", .5, (.3, 400, 5200))]


def cover():
    g = G()
    g.cam(135, 240)
    scene(g, .2)
    bed(g, .2)
    matka(g, 122, 268, 1.02, "panic", .1, (.9, -.4), -10)
    bed(g, .2, True)
    match(g, 196, 264, .1)
    plate(g, 9, "इस रुई से दूर रहना!", W / 2, 92, 28)
    plate(g, 9, "ये बारूद है!", 124, 366, 34, YELLOW, BLACK)
    g.text(W / 2, 404, "EP 15 - POWDER FROM COTTON", YELLOW, 1, "c", BLACK)
    return g.im


if __name__ == "__main__":
    main(build, "PX15", STARTS, MUSIC, FXS, cover)
