"""EP14 The gun that runs on its own kick, in the pixel style. Usage: python pixel/ep14.py stills [t,t,...] | sound | video | cover | all"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cast import *  # noqa: E402,F403

OUT = ROOT / "out" / "px14"
Hindi.load(OUT / "text.json")
TEA = ("#7a3d18", "#c87838")
KHAKI = ["#17180c", "#4c4a26", "#6a6736", "#8a8549", "#aaa566", "#ccc88e"]


def rec(t):
    """600 a minute is one shot every tenth of a second."""
    return math.exp(-(t % .1) * 34)


def tommy(g, t, look=(0, 0), push=0.0, sweat=False):
    """A soldier of the 1910s: khaki coat, flat steel helmet."""
    soldier(g, t, push, False, look, KHAKI, sweat)
    ramp = ["#14160c", "#3c421f", "#555c2e", "#727a42", "#929a5c", "#b6be84"]
    g.solid(curve([(-28, -15 + push), (-23, -34 + push), (0, -43 + push), (23, -34 + push), (28, -15 + push)], 5), ramp, 2, 4, lw=1.8)
    g.solid(oval(0, -17 + push, 42, 7), ramp, 1.6, 2.4, lw=1.8)


def pour(g, x, y0, y1, w=6):
    g.line([(x, y0), (x, y1)], TEA[0], w)
    g.line([(x, y0), (x, y1)], TEA[1], w * .6)


# ---------- would you drink its tea? ----------
def shot_hook(t, u, T):
    g = G()
    g.cam(135, 240, 1 + .04 * u)
    field(g, 318, (60, 292))
    n = int(t / .1)
    fill = min(1, .15 + t / 1.5)
    with g.at(92, 226, .72):
        maxim(g, rec(t), t * 10, T, hose=True)
        for i in range(n + 1):
            q = t - .1 * i
            if q < .7:
                slug(g, -40 - 90 * q, 22 + 20 * q + 330 * q * q, 1.1, -700 * q, True)
    blast(g, 236, 226, t % .1, 30, 0, n)
    pour(g, 200, 307, 352 - 26 * fill)
    kulhad(g, 200, 352, 1.12, "laugh" if t > .8 else "smug", T, (0, -.5), fill)
    matka(g, 74, 392 - 46 * .92, .92, "panic" if t < 1.55 else "worry", T, (.9, -.5))
    plate(g, t + .2, "मशीनगन की चाय", W / 2, 84, 32, sub="TEA FROM A MACHINE GUN", shake=False)
    plate(g, t - 1.6, "पियोगे?!", W / 2, 142, 34, YELLOW, BLACK)
    return g.im


def shot_sip(t, u, T):
    g = G()
    g.cam(135, 240, 1 + .06 * u)
    g.sky(("#3a2f5a", "#7a4a6a", "#c8705a", "#f0a868"), 0, 330)
    g.sky(("#54402a", "#3a2c1c", "#241a10"), 330, H)
    for i in range(6):  # sandbags
        for r in range(3):
            g.solid(rbox(-30 + 56 * i + 28 * (r % 2), 318 + 30 * r, 24 + 56 * i + 28 * (r % 2), 348 + 30 * r, 9), ["#2a2214", "#7a6844", "#988459", "#b7a272", "#d3c194", "#ece0bd"], 2.4, 4, lw=1.8)
    up = ease(seg(t, .15, .5))
    with g.at(135, 262, 1.7):
        tommy(g, T, (0, .7) if t < 1.2 else (0, -.2))
    kulhad(g, 143 - 3 * up, lerp(392, 330, up), .98, "laugh", T, (0, -.8), .9, -7 * up)
    g.solid(rbox(172, lerp(392, 330, up) - 14, 204, lerp(392, 330, up) + 22, 8), SKIN, 2.4, 4, lw=1.8)
    for i in range(3):
        y = lerp(392, 330, up) - 8 + 9 * i
        g.line([(172, y), (190, y)], SKIN[1], 1.4)
    label(g, t - .08, "कहते हैं, सैनिक पीते थे!", "THE STORY SAYS SOLDIERS DID", 13, 80)
    if t > .62:
        bubble(g, 206, 196, t - .62, "सुर्र्र...", 16)
    return g.im


# ---------- the kick ----------
def shot_kick(t, u, T):
    hit = .5
    b = t - hit
    g = G()
    g.cam(135, 240)
    rays(g, T, 160, 290, "#7a2036", "#912a40")
    g.sky(("#54301c", "#3a2115"), 344, H)
    back = 12 * math.exp(-b * 9) if b > 0 else 0
    with g.at(266 - back, 286, .62, 3 * back / 12):
        henry(g)
    if b < 0:
        matka(g, 88, 340 - 46 * 1.1, 1.1, "smug" if b < -.2 else "worry", T, (1, 0))
    else:
        out = 42 * ease_out(b / .1) + 10 * math.exp(-b * 5) * math.sin(b * 40)
        glove(g, 122 - out, 290, 1.12, 0, max(1, out - 4), 0, T, "laugh")
        if b < .8:
            matka(g, 88 - 380 * b, 290 - 190 * b + 300 * b * b, 1.1, "panic", T, rot=-900 * b)
    smoke(g, 268, 286, b, 9, 16, 30, 40, .9, 5, 180, 150)
    burst(g, 66, 290, b, 90, 16, YELLOW, .24, 4, 3)
    label(g, t - .02, "गोली चलाओ...", "FIRE A GUN...", 13, 80, hold=.96)
    plate(g, t - 1.02, "झटका!", W / 2, 104, 46, sub="IT KICKS BACK")
    return g.im


def shot_inventor(t, u, T):
    g = G()
    spotlight(g)
    g.cam(135, 240)
    x = 208 + 90 * (1 - ease_out(seg(t, 0, .25)))
    with g.at(88, 270, 1.5):
        hiram(g, T, (.9, .15), 1.5 * math.sin(T * 6))
    glove(g, x, 282, .92, 0, 70, 0, T, "worry", (-1, 0))
    chip(g, t, "1884", YELLOW)
    label(g, t - .02, "हीरम मैक्सिम", "HIRAM MAXIM", 13, 80)
    return g.im


def shot_servant(t, u, T):
    g = G()
    rays(g, T, 164, 250, "#173a5a", "#1f4a70")
    g.cam(135, 240)
    hop = 9 * abs(math.sin(T * math.pi / .4))
    y = 262 - hop
    glove(g, 168, y, 1.3, 90, 62 + hop, ease_out(seg(t, .1, .3)), T, "laugh")
    if t > .55:  # the tray
        with g.at(168, y - 56 - 60 * (1 - ease_out(seg(t, .55, .7)))):
            for i in range(3):
                slug(g, -22 + 22 * i, -3, 1.7, -90)
            g.solid(rbox(-46, -4, 46, 3, 3), STEEL, 1.2, 2, lw=1.6)
    with g.at(52, 330, .92):
        hiram(g, T, (.8, -.8), 2 * math.sin(T * 8))
    burst(g, 168, y + 60, t - .3, 50, 12, YELLOW, .2, 4, 2)
    plate(g, t - .14, "झटका बना नौकर!", W / 2, 96, 32, YELLOW, BLACK, sub="NOW THE KICK WORKS FOR HIM")
    return g.im


# ---------- inside ----------
def cycle(c):
    """One shot, c 0..1: bang, everything flies back, the lock swaps empty for full, the spring brings it home."""
    f = c % 1
    back = ease(seg(f, .05, .28)) - ease(seg(f, .54, .8))
    gap = ease(seg(f, .2, .5)) - ease(seg(f, .58, .94))
    held = []
    if .2 <= f < .4:
        held.append(("spent", 0))
    if .2 <= f < .94:
        held.append(("live", lerp(-22, 0, ease(seg(f, .42, .54)))))
    chamber = "live" if f < .05 or f >= .94 else "spent" if f < .2 else None
    return dict(back=back, gap=gap, chamber=chamber, held=held, belt=ease(seg(f, .6, .8)) - 1 if f >= .2 else 0)


def lock_x(k):
    return -15 * k["back"] - 17 - 34 * k["gap"]


def shot_back(t, u, T):
    c = float(np.interp(t, (0, .4, .42, 1.35, 2.4, 3.6), (0, .049, .06, .24, .4, .5)))
    k = cycle(c)
    g = G()
    xray(g)
    g.cam(*fly(t, (0, 10, 0, 1.05), (.36, 10, 0, 1.15), (.75, -34, -4, 1.9), (4, -40, -2, 2.0)))
    maxim_cut(g, t=T, **k)
    b = t - .42
    if 0 <= b < .4:
        g.poly(box(-8, -5, 214, 5), FIRE[4 if b < .2 else 2])
    burst(g, -6, 0, b, 60, 14, YELLOW, .26, 3, 2)
    if .7 < t < 2.2:
        arrows(g, 10, -47, 180, t, 3, 9, 5)
        arrows(g, 10, 46, 180, t, 3, 9, 5)
    q = t - 2.42
    if q > 0:
        slug(g, lock_x(k) + 1 - 10 * q, 150 * q * q + 10 * q, 1.36, 260 * q, True)
    burst(g, lock_x(k) + 10, 2, q, 26, 10, YELLOW, .2, 6, 1.6)
    chip(g, 1, "X-RAY", CYAN)
    label(g, t - .24, "झटका!", "THE KICK", 13, 80, hold=.9)
    label(g, t - 1.2, "नली पीछे", "THE BARREL FLIES BACK", 13, 80, g.p(-26 * k["back"], -11), hold=1.1)
    label(g, t - 2.38, "खाली खोखा बाहर!", "EMPTY CASE OUT", 13, 80)
    return g.im


def shot_return(t, u, T):
    c = float(np.interp(t, (0, .5, 1.0, 1.7, 2.5, 3.0), (.5, .54, .6, .7, .94, .999)))
    k = cycle(c)
    g = G()
    xray(g)
    g.cam(*fly(t, (0, -40, -2, 2.0), (.5, -46, -8, 2.2), (1.7, -40, -14, 2.2), (2.6, -16, -16, 2.4)))
    maxim_cut(g, t=T, **k)
    if .3 < t < 1.7:
        arrows(g, -30, 41, 0, t, 3, 8, 4)
    burst(g, lock_x(k) + 12, 0, t - 2.5, 40, 12, GREEN, .24, 6, 2)
    chip(g, 1, "X-RAY", CYAN)
    label(g, t - .1, "स्प्रिंग वापस खींचती है", "THE SPRING PULLS IT BACK", 13, 80, g.p(-50, 24), hold=1.66)
    label(g, t - 1.84, "नई गोली अंदर", "NEW CARTRIDGE IN", 13, 80, g.p(lock_x(k) + 10, 0))
    return g.im


def shot_boom(t, u, T):
    g = G()
    g.cam(135, 240, 1 + .05 * u)
    field(g, 330, (60, 296))
    post(g, 206, 344, 150, 12)
    b = t - .06
    with g.at(60, 288, .5):
        maxim(g, math.exp(-b * 9) if b > 0 else 0, 0, T)
    if b < 0:
        matka(g, 206, 344 - 46 * 1.1, 1.1, "panic", T, (-1, 0))
    else:
        smash(g, 206, 292, b * .9, 1.15, 9)
    blast(g, 162, 288, b, 40, 0)
    smoke(g, 162, 286, b, 9, 12, 34, 30, .9, 6, -30, 120)
    burst(g, 206, 292, b, 120, 18, WHITE, .24, 5, 3)
    plate(g, b, "धाँय!", W / 2, 104, 54)
    return g.im


def turns(t):
    """How many shots after t seconds of holding the trigger: slow motion speeds up to the real thing."""
    return 1.6 * t + 4.2 * t ** 3


def shot_hold(t, u, T):
    c = turns(t)
    g = G()
    xray(g)
    g.cam(lerp(-30, -20, u), -2, lerp(1.9, 1.5, u))
    k = cycle(c)
    maxim_cut(g, t=T, heat=.5 * u, **k)
    f = c % 1
    if f < .14:
        g.poly(box(-8, -5, 214, 5), FIRE[4])
        burst(g, -6, 0, f * .6, 44, 12, YELLOW, .12, int(c), 2)
    if f > .4:
        q = f - .4
        slug(g, lock_x(k) - 8 * q, 100 * q * q + 40 * q, 1.36, 300 * q, True)
    chip(g, 1, "X-RAY", CYAN)
    label(g, t - .1, "ट्रिगर दबाए रखो", "KEEP THE TRIGGER PRESSED", 13, 80)
    return g.im


def shot_lazy(t, u, T):
    g = G()
    g.cam(135, 240)
    g.sky(("#5c9ad0", "#86bce4", "#b4dcf4", "#e4f2dc"), 0, 330)
    g.sky(("#c9a45c", "#b48c48", "#96713a"), 330, H)
    n = int(t / .1)
    with g.at(98, 232, .6):
        maxim(g, rec(t), t * 10, T)
        g.line([(-116, 24), (-116, 74)], BLACK, 2.4)  # a brick keeps the trigger down
        g.solid(box(-134, 74, -98, 96), CLAY, 2, 3, lw=1.8)
    blast(g, 218, 232, t % .1, 28, 0, n)
    for i in range(n + 1):
        q = t - .1 * i
        if q < .7:
            slug(g, 76 - 50 * q, 246 + 20 * q + 260 * q * q, .8, -700 * q, True)
    g.line([(150, 396), (232, 330)], WOOD[0], 8)  # deck chair
    g.line([(150, 396), (232, 330)], WOOD[4], 5)
    g.line([(222, 396), (176, 352)], WOOD[0], 8)
    g.line([(222, 396), (176, 352)], WOOD[4], 5)
    matka(g, 178, 342 + math.sin(T * 5), .86, "cool", T, rot=-16)
    kulhad(g, 96, 372, .6, "smug", T, (1, 0))
    label(g, t - .06, "बाकी सब अपने आप!", "THE GUN DOES THE REST", 13, 80)
    return g.im


def shot_600(t, u, T):
    g = G()
    rays(g, T, 135, 300, "#1b2a66", "#243580")
    g.cam(135, 240)
    k = ease(seg(t, .12, .85))
    for x, top, name in ((78, 200, "GATLING"), (182, 600, "MAXIM")):
        n = int(min(top, 600 * k))
        h = n * .4
        g.solid(box(x - 31, 376 - h, x + 31, 378), BRASS, 3, 4, lw=2)
        for i in range(int(h / 12)):
            g.line([(x - 29, 366 - 12 * i), (x + 29, 366 - 12 * i)], BRASS[1], 1.4)
        g.text(x, 384, name, WHITE, 1, "c", BLACK)
        if x == 182:
            g.text(x, 376 - h - 26, str(n), YELLOW, 3, "c", BLACK)
        else:
            g.text(x, 340, str(n), WHITE, 2, "c", BLACK)
            matka(g, x, 376 - h - 46 * .62, .62, "worry" if k < .5 else "panic", T, (.9, -.3 - .6 * k))
    label(g, t - .02, "मिनट में छह सौ!", "600 SHOTS A MINUTE", 13, 60)
    return g.im


# ---------- hot, water, tea ----------
def corn(g, x, y, s, rot, burnt):
    ramp = blend(["#3a2a06", "#b8860e", "#e0ac1e", "#f8cf3e", "#ffe678", "#fff6c4"], ["#1a0e04", "#5a3a0e", "#8a5a16", "#b07a20", "#d09a3a", "#e8c070"], burnt)
    husk = ["#1c2a0c", "#4a6b1e", "#6a902c", "#8cb442", "#b0d266", "#d6ee9c"]
    with g.at(x, y, s, rot):
        g.solid(curve([(-64, 0), (-40, -15), (20, -17), (50, -8), (58, 0), (50, 8), (20, 17), (-40, 15)], 5, True), ramp, 2, 4, lw=1.8)
        for i in range(9):
            for r in (-9, -3, 3, 9):
                g.disc(-38 + 10 * i + 3 * (r % 2), r, 3.6, ramp[4 if (i + r) % 3 else 3], ramp[1], 1)
        g.solid(curve([(-34, -18), (-70, -20), (-102, 2), (-70, 20), (-34, 18), (-52, 0)], 4, True), husk, 2, 3, lw=1.8)


def shot_hot(t, u, T):
    g = G()
    g.cam(135, 240)
    g.sky(("#170c1e", "#2a1024", "#4a1820", "#6a2418"), 0, H)
    k = ease(seg(t, .05, .9))
    for i in range(5):  # heat rising
        x = 30 + 52 * i
        g.line([(x + 5 * math.sin(j * .7 + T * 9 + i), 268 - 11 * j) for j in range(6)], blend(["#2a1024"], ["#d0542c"], k * (1 - .5 * (i % 2)))[0], 2.4)
    lying(g, -20, 290, 306, 30, blend(BLUED, GLOW, k), lw=2.4)
    lying(g, 40, 60, 306, 33, blend(STEEL, GLOW, k * .8), lw=2)
    corn(g, 168, 266 - 2 * abs(math.sin(T * 14)) * k, .92, -4, k)
    q = rnd(23, 80)
    for i in range(12):  # popcorn
        b = t - .62 - .1 * i
        if 0 < b < .9:
            x, y = 130 + 76 * q[i] + (q[i + 20] - .5) * 130 * b, 252 - (210 + 80 * q[i + 40]) * b + 330 * b * b
            for px, py in ((-4, 0), (4, 1), (0, -5), (1, 4)):
                g.disc(x + px, y + py, 5, "#fff6da" if px < 3 else "#f8e0a0", "#8a6a2a", 1.2)
    wave = 26 * math.sin(T * 16)
    matka(g, 58, 276 - 46 * .84, .84, "laugh", T, (1, .3))
    with g.at(104, 216, 1, wave + 10):  # hand fan
        g.line([(0, 0), (0, 30)], WOOD[3], 4)
        g.solid(curve([(0, 4), (-24, -8), (-24, -36), (0, -48), (24, -36), (24, -8)], 4, True), ["#3a2a06", "#b8860e", "#e0ac1e", "#f8cf3e", "#ffe678", "#fff6c4"], 2, 3, lw=1.8)
        for m in (-14, 0, 14):
            g.line([(0, 2), (m, -42)], "#b8860e", 1.6)
    label(g, t - .1, "अंगारे जैसी गरम!", "RED HOT", 13, 80)
    return g.im


def shot_water(t, u, T):
    fill, heat = ease(seg(t, .25, 1.5)), 1 - .92 * ease(seg(t, .5, 1.9))
    g = G()
    xray(g)
    g.cam(*fly(t, (0, 66, 0, 1.7), (2.4, 78, 0, 1.36)))
    maxim_cut(g, chamber="live", water=fill, heat=heat, t=T, boil=.8 * (1 - seg(t, 1.4, 2.0)))
    q = rnd(31, 60)
    for i in range(16):  # it hisses
        v = (t * 1.3 + q[i]) % 1
        if .3 < t < 2.0:
            puff(g, 10 + 150 * q[i + 20], -30 - 46 * v, 9 * (1 - v) * (2.0 - t) / 1.7 + 1)
    if t < 1.5:
        g.line([(86, -120), (86, -44)], WATER[1], 11)
        g.line([(86, -120), (86, -44)], WATER[3], 7)
        g.line([(84, -120), (84, -44)], WATER[5], 2)
    chip(g, 1, "X-RAY", CYAN)
    label(g, t - .1, "चारों तरफ़ पानी!", "WATER ALL AROUND IT", 13, 80, g.p(40, 20))
    return g.im


def shot_boil(t, u, T):
    g = G()
    g.cam(88 + 2 * math.sin(T * 70), 2 * math.sin(T * 83), 2.1)
    rays(g, T, 135, 210, "#7a2036", "#912a40")
    maxim(g, 0, 0, T, tripod=False)
    for i in range(16):  # whistles like a pressure cooker
        v = (t * 2.6 + i / 16) % 1
        puff(g, 83 + 34 * v * math.sin(i * 2.4), -36 - 84 * v, 3 + 15 * v, i % 2)
    plate(g, t - .06, "पानी उबला!", W / 2, 330, 36, sub="THE WATER BOILS")
    return g.im


def shot_stall(t, u, T):
    g = G()
    g.cam(135, 240)
    g.sky(("#3a2f5a", "#7a4a6a", "#c8705a", "#f0a868"), 0, 380)
    for x in (10, 254):
        g.solid(box(x, 180, x + 9, 372), WOOD, 1.6, 2.4, lw=1.8)
    g.solid(box(24, 316, 142, 374), WOOD, 3, 4, lw=2)
    g.solid(box(-10, 372, 290, 520), ["#2a0613", "#7c1224", "#a81a2b", "#cf2a34", "#f0564c", "#ff9c86"], 4, 6, lw=2)
    g.solid(box(-10, 368, 290, 380), WOOD, 2, 3, lw=1.8)
    with g.at(90, 238, .6):
        maxim(g, 0, 0, T, hose=True)
    n = int(t / .8)
    f = t % .8
    pos = n + ease(seg(f, .5, .8))
    for i in range(-1, 6):
        x = 180 + 56 * (i - pos)
        if not -40 < x < 310:
            continue
        full = 1 if i < n else seg(f, .06, .46) if i == n else 0
        kulhad(g, x, 368 - 36 * .72, .72, "laugh" if full > .6 else "worry", T, (0, 0) if full > .6 else (0, -.9), full)
    if .04 < f < .48:
        pour(g, 180, 306, 336 - 10 * seg(f, .06, .46), 5)
    for i in range(10):  # awning
        g.solid([(28 * i - 6, 172), (28 * i + 22, 172), (28 * i + 24, 194), (28 * i + 9, 201), (28 * i - 6, 194)], ["#2a0613", "#7c1224", "#a81a2b", "#cf2a34", "#f0564c", "#ff9c86"] if i % 2 else ["#2a2a34", "#c8b898", "#e4d8b8", "#fbf0d4", "#ffffff", "#ffffff"], 1.6, 3, lw=1.6)
    plate(g, 9, "मैक्सिम टी स्टॉल", 135, 150, 25, YELLOW, BLACK)
    label(g, t - .1, "कहते हैं...", "SO THE STORY GOES", 13, 80, hold=1.0)
    label(g, t - 1.16, "उसी पानी की चाय!", "TEA FROM THAT WATER", 13, 80)
    return g.im


# ---------- blind ----------
def shot_smoke(t, u, T):
    g = G()
    g.cam(135, 240)
    field(g, 300, (208, 262))
    n = int(t / .1)
    with g.at(135, 246, 1.35):
        tommy(g, T, (.8 * math.sin(T * 7), 0))
    for m in (-1, 1):
        g.line([(135, 330), (135 + m * 74, 430)], STEEL[0], 14)
        g.line([(135, 330), (135 + m * 74, 430)], STEEL[2], 9)
    g.solid(oval(135, 318, 40, n=40), BRASS, 4, 6, lw=2.4)
    g.solid(oval(135, 318, 13), BLUED, 2, 3, lw=1.8)
    g.poly(oval(135, 318, 6), "#05060d", BLUED[0], 1.4)
    fog(g, t)
    if t < 1.7:
        blast(g, 135, 318, t % .1, 42, (t * 700) % 360, n)
    if t > 1.75:  # only his eyes are left
        shut = (t * 1.1) % .6 < .09
        for m in (-1, 1):
            x = 135 + m * 16
            if shut:
                g.line([(x - 10, 241), (x + 10, 241)], BLACK, 3)
            else:
                g.disc(x, 241, 10.5, WHITE, BLACK, 2)
                g.disc(x + 5 * math.sin(T * 6), 241, 4.4, BLACK)
    label(g, t - .1, "धुआँ ही धुआँ!", "SMOKE EVERYWHERE", 13, 80, hold=1.2)
    plate(g, t - 1.4, "कुछ दिखा?!", W / 2, 104, 40, YELLOW, BLACK, sub="CAN YOU SEE ANYTHING?")
    return g.im


def shot_cotton(t, u, T):
    g = G()
    g.cam(135, 240)
    rays(g, T, 135, 240, "#2a6d86", "#3a86a0")
    k = ease_out(seg(t, .05, .6))
    cotton(g, 135 + 7 * math.sin(T * 4) * (1 - k), lerp(-60, 250, k), 1.9, T, "cool" if t > .75 else "smug")
    fog(g, 3, .001 + ease(seg(t, .1, .8)))
    burst(g, 135, 240, t - .6, 130, 20, WHITE, .26, 4, 2.6)
    plate(g, t - .72, "रुई?!", W / 2, 104, 50, sub="COTTON?!")
    return g.im


def shot_end(t, u, T):
    return endcard(t, T, "EP 15 - SMOKELESS POWDER", "रुई से?!")


def build():
    r = Reel(OUT, 35.6)
    for a, b, fn in ((0.0, 2.05, shot_hook), (2.05, 4.0, shot_sip), (4.0, 5.75, shot_kick), (5.75, 6.95, shot_inventor), (6.95, 9.0, shot_servant), (9.0, 12.6, shot_back), (12.6, 15.6, shot_return), (15.6, 16.5, shot_boom), (16.5, 17.85, shot_hold),
                     (17.85, 19.0, shot_lazy), (19.0, 20.3, shot_600), (20.3, 22.2, shot_hot), (22.2, 24.5, shot_water), (24.5, 25.35, shot_boil), (25.35, 28.6, shot_stall), (28.6, 31.45, shot_smoke), (31.45, 33.0, shot_cotton), (33.0, 35.6, whip(shot_end, 2.35, .25))):
        r.shot(a, b, fn)
    for i in range(20):
        r.kick(.1 * i, 2.4, .08)
    for i in range(17):
        r.kick(28.6 + .1 * i, 2.6, .08)
    for q in SHOTS:
        r.kick(16.5 + q, 3, .08)
    for t, amp in ((4.5, 9), (9.42, 6), (11.42, 3), (15.1, 4), (15.66, 9), (32.05, 5)):
        r.kick(t, amp, .22)
    for t in (4.5, 15.66):
        r.flash(t, .12)
    for t in (2.05, 4.0, 5.75, 6.95, 9.0, 12.6, 16.5, 17.85, 19.0, 20.3, 22.2, 24.5, 25.35, 28.6, 31.45, 33.0):
        r.flash(t, .08, WHITE, .45)
    return r


SHOTS = [i / 200 for i in range(1, 270) if int(turns(i / 200)) > int(turns((i - 1) / 200))]

STARTS = dict(l1=0, l2=4.0, l3=9.2, l4=12.8, l5=16.6, l6=20.4, l7=24.6, l8=28.8)

MUSIC = [(0, 2.05, "drive"), (2.05, 4.0, "bounce"), (4.0, 5.75, "groove"), (5.75, 6.95, "tense"), (6.95, 9.0, "march"), (9.0, 12.6, "inside"), (12.6, 14.6, "build"), (14.6, 15.66, "riser"), (15.66, 16.5, "crash"), (16.5, 17.85, "climb"),
         (17.85, 19.0, "sail"), (19.0, 20.3, "drive"), (20.3, 22.2, "tense"), (22.2, 24.5, "groove"), (24.5, 25.35, "riser"), (25.35, 28.6, "bounce"), (28.6, 31.45, "plod"), (31.45, 33.0, "stars"), (33.0, 35.6, "drive")]

FXS = [(.1 * i, "bang", .5, (.7,), (-.2, .2)[i % 2]) for i in range(20)] + [(.05, "splash", .4), (1.6, "stamp", .7), (2.1, "whoosh", .3), (2.68, "scratch", .5, (.7, 41)), (2.68, "pop", .4)]
FXS += [(4.5, "bang", 1.5), (4.52, "thud", 1.2), (4.55, "slide", .25, (900, 300, .5), -.4), (5.02, "stamp", .9), (5.78, "whoosh", .35), (5.85, "scrape", .4, (81,)), (7.05, "pop", .7), (7.25, "chime", .3), (7.5, "bell", .5, (1200,))]
FXS += [(6.95 + .4 * i, "thud", .5) for i in range(5)] + [(9.42, "bang", 1.3), (9.6, "slide", .2, (900, 260, .7)), (10.35, "knock", .8, (.9,)), (10.4, "scrape", .7, (82,)), (11.42, "bell", .8, (1300,)), (11.42, "click", 1.2)]
FXS += [(13.1, "slide", .2, (260, 900, 1.2)), (13.2, "scrape", .6, (83,)), (14.2, "scrape", .6, (84,)), (15.1, "click", 1.5), (15.1, "knock", .8, (1.0,)), (15.66, "bang", 1.7), (15.69, "shatter", .9, (), .3)]
FXS += [(16.5 + q, "bang", .6, (.8,)) for q in SHOTS] + [(16.56 + q, "click", .6) for q in SHOTS] + [(17.85 + .1 * i, "bang", .42, (.7,), .3) for i in range(11)]
FXS += [(19.1 + .06 * i, "click", .6) for i in range(12)] + [(19.1 + .06 * i, "bell", .1, (500 + 60 * i,)) for i in range(12)] + [(19.85, "stamp", .9), (20.3, "fire", .5, (1.9,))] + [(20.92 + .1 * i, "pop", .45, (1.3 + .1 * (i % 4),), (-.3, .2, .4)[i % 3]) for i in range(12)]
FXS += [(22.45, "splash", .7), (22.7, "fire", .5, (1.3,)), (24.5, "slide", .3, (1200, 2600, .8)), (24.5, "fire", .5, (.85,)), (24.56, "stamp", .6)] + [(25.4 + .8 * i, "splash", .3) for i in range(4)] + [(25.8 + .8 * i, "bell", .4, (900 + 120 * i,)) for i in range(4)]
FXS += [(28.6 + .1 * i, "bang", .5, (.8,), (-.2, .2)[i % 2]) for i in range(17)] + [(30.4, "click", .5), (30.95, "click", .5), (31.5, "whoosh", .5, (.6, 2000, 500)), (32.05, "chime", .5), (32.17, "stamp", .7)]
FXS += [(33.0, "slide", .16, (1500, 700, .28)), (33.28, "knock", .6, (1.3,)), (33.55, "pop", .4), (35.3, "whoosh", .5, (.3, 400, 5200))]


def cover():
    g = G()
    g.cam(135, 240)
    field(g, 318, (60, 292))
    with g.at(92, 206, .72):
        maxim(g, .4, 0, .1, hose=True)
    blast(g, 236, 206, .04, 32, 0, 2)
    pour(g, 200, 287, 300)
    kulhad(g, 200, 330, 1.12, "laugh", .1, (0, -.5), 1)
    matka(g, 74, 340 - 46 * .92, .92, "panic", .1, (.9, -.2))
    plate(g, 9, "मशीनगन की चाय", W / 2, 92, 34)
    plate(g, 9, "पियोगे?!", 92, 368, 34, YELLOW, BLACK)
    g.text(W / 2, 402, "EP 14 - THE MAXIM GUN", YELLOW, 1, "c", BLACK)
    return g.im


if __name__ == "__main__":
    main(build, "PX14", STARTS, MUSIC, FXS, cover)
