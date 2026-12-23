"""EP13 The six-barrel gun, in the pixel style. Usage: python pixel/ep13.py stills [t,t,...] | sound | video | cover | all"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cast import *  # noqa: E402,F403

OUT = ROOT / "out" / "px13"
Hindi.load(OUT / "text.json")
GAP = 60 / 450  # seconds between two shots at 450 degrees a second
COAT = AUSTRIAN


def front(t):
    """Seen from the front the barrels run anticlockwise. One fires each time it passes 8 o'clock (150 degrees)."""
    return 30 - 450 * t


def hot(turn):
    return [max(0, 1 - ((150 - turn - 60 * i + .01) % 360) / 230) for i in range(6)]


# ---------- a doctor's gun ----------
def shot_hook(t, u, T):
    g = G()
    rays(g, T, 135, 250, "#7a2036", "#912a40")
    g.cam(135, 240, 1 + .05 * u)
    with g.at(135, 208 + 1.5 * math.sin(T * 40), 1.3):
        doctor(g, T, (0, .5))
    handle(g, 226, 330, 450 * t, 24, True)
    six(g, 135, 326, 82, front(t), hot(front(t)))
    n = int(t / GAP)
    blast(g, 135 - 39.8, 326 + 23, t - n * GAP, 34, 90 + 40 * (n % 3 - 1), n)
    plate(g, t + .2, "डॉक्टर की बंदूक!", W / 2, 88, 34, sub="BUILT BY A DOCTOR", shake=False)
    return g.im


def belt(g, t, T, x=206, base=334, gap=2 * GAP, s=.62):
    """Pots arrive on a belt and burst at x, one every gap seconds."""
    g.solid(box(x - 26, base, 290, base + 9), STEEL, 1.6, 2.4, lw=1.6)
    for i in range(8):
        g.disc(x - 20 + (i * 16 - t * 62 / gap) % 112, base + 4.6, 2.6, STEEL[1])
    n = int(t / gap)
    for k in range(n + 1, n + 4):
        matka(g, x + 62 * (k - t / gap), base - 46 * s, s, "panic" if k == n + 1 else "worry", T, (-1, 0))
    for k in range(max(0, n - 3), n + 1):
        smash(g, x, base - 32, (t - k * gap) * .9, s * 1.05, 8 + k, 10)
        burst(g, x, base - 32, t - k * gap, 52, 11, WHITE, .16, k, 2.2)


def gunner(g, t, T, look=(1, 0)):
    """The doctor at his gun, muzzle at (164, 280)."""
    with g.at(38, 252 + 1.2 * math.sin(T * 30), .8):
        g.solid(box(-46, 60, 40, 140), COAT, 2, 4)
        doctor(g, T, look)
    with g.at(76 - 2 * math.exp(-(t % GAP) * 30), 280, .43):
        gatling(g, 450 * t, t / GAP)


def shot_shred(t, u, T):
    g = G()
    g.cam(135, 240)
    field(g, 312, (228, 262))
    belt(g, t, T)
    gunner(g, t, T)
    n = int(t / GAP)
    blast(g, 166, 280, t - n * GAP, 24, 0, n)
    plate(g, t - .66, "कम लोग मरें?!", W / 2, 96, 38, YELLOW, BLACK, sub="SO THAT FEWER PEOPLE DIE")
    return g.im


# ---------- the degree and the mind ----------
def clinic(g):
    g.sky(("#1f5a56", "#2a6d66", "#357f74"), 0, 330)
    g.sky(("#8f5a3a", "#6d3a22", "#54301c"), 330, H)
    for x in range(-10, 290, 28):
        g.line([(x, 226), (x, 330)], "#1c504c", 1.4)
    g.line([(-10, 226), (290, 226)], "#1c504c", 3)


def shot_checkup(t, u, T):
    g = G()
    g.cam(135, 240, 1 + .04 * u)
    clinic(g)
    beat = (T % .5) / .5
    with g.at(82, 282, 1.3):
        doctor(g, T, (1, .3), scope=False)
    thump = math.exp(-beat * 6)
    g.solid(box(-20, 348, 300, 520), WOOD, 4, 6, lw=2)
    g.line([(-20, 372), (300, 372)], WOOD[1], 2)
    matka(g, 200, 350 - 46 * .98, .98 + .05 * thump, "worry", T, (-1, .1))
    tube = curve([(64, 296), (84, 352), (128, 344), (150, 330), (172, 314)], 6)
    for w, col in ((6, BLACK), (3.4, "#3f6fb0")):
        g.line(tube, col, w)
    g.line(curve([(98, 296), (100, 330), (92, 346)], 5), BLACK, 6)
    g.line(curve([(98, 296), (100, 330), (92, 346)], 5), "#3f6fb0", 3.4)
    g.solid(oval(176, 314, 9), STEEL, 1.6, 2.4, lw=1.6)
    burst(g, 176, 314, beat * .5, 26, 9, WHITE, .24, 5, 1.8)
    k = ease_out(seg(t, 1.17, 1.32))
    if k > 0:
        with g.at(196, 178, 1.7 - .7 * k, 6 - 10 * k):
            g.solid(box(-46, -34, 46, 34), BRASS, 2, 3, lw=2)
            g.poly(box(-40, -28, 40, 28), CREAM)
            for y in (6, 13, 20):
                g.line([(-30, y), (14, y)], "#b89a70", 1.6)
            g.disc(26, 14, 8, RED, "#7c1224", 1.6)
        g.text(194, 154, "M.D.", BLACK, 3, "c")
    chip(g, t, "USA, 1862", YELLOW)
    label(g, t - .04, "रिचर्ड गैटलिंग", "RICHARD GATLING", 13, 80, hold=1.06)
    label(g, t - 1.14, "डिग्री डॉक्टरी की", "A DEGREE IN MEDICINE", 13, 80)
    return g.im


def shot_mind(t, u, T):
    g = G()
    rays(g, T, 135, 230, "#1b2a66", "#243580")
    g.cam(135, 240)
    k = ease_out(seg(t, 0, .2))
    a = T * 150
    with g.at(135, 350, 1.75):
        with g.at(0, -20, k):
            gear(g, -30, -24, 21, a)
            gear(g, 31, -22, 19, -a - 8)
            gear(g, 1, -46, 22, -a * .95 + 20, ramp=STEEL)
            gear(g, -40, -58, 13, a * 1.6, ramp=COPPER)
            gear(g, 41, -56, 14, a * 1.5, ramp=COPPER)
        doctor(g, T, (.7 * math.cos(T * 9), .7 * math.sin(T * 9)))
    for i in range(3):
        burst(g, (62, 135, 208)[i], (196, 150, 196)[i], (t - .1 - .16 * i) % .8, 26, 9, YELLOW, .2, i, 1.8)
    label(g, t - .02, "दिमाग़ मशीनों में!", "A MIND FULL OF MACHINES", 13, 80)
    return g.im


# ---------- turn the handle ----------
def shot_handle(t, u, T):
    g = G()
    rays(g, T, 118, 262)
    g.cam(lerp(-66, -58, u), 6, 2.3)
    gatling(g, 360 * t, 6 * t)
    label(g, t - .02, "हैंडल घुमाओ", "TURN THE HANDLE", 13, 80)
    return g.im


def shot_juice(t, u, T):
    g = G()
    g.sky(("#f58a4b", "#f9a95e", "#fdc77a", "#ffe0a0"), 0, H)
    g.cam(-10, 46, .92)
    juicer(g, 330 * t, T)
    g.solid(box(-70, 156, 96, 165), WOOD, 1.6, 2.4, lw=1.8)
    fill = seg(t, .15, 1.7)
    g.line([(-27, 58), (-27 + math.sin(T * 30), 150 - 50 * fill)], CANE[0], 7)
    g.line([(-27, 58), (-27 + math.sin(T * 30), 150 - 50 * fill)], CANE[4], 4)
    with g.at(-27, 156, .95):
        juice_glass(g, fill, T)
    matka(g, 52, 156 - 46 * .74, .74, "laugh", T, (-1, 0), 4 * math.sin(T * 12))
    label(g, t - .02, "गन्ने के रस की मशीन जैसे", "LIKE A SUGARCANE PRESS", 13, 80)
    return g.im


def shot_six(t, u, T):
    g = G()
    rays(g, T, 135, 258, "#1b2a66", "#243580")
    g.cam(135, 240)
    go = max(0, t - .94)
    turn = 30 - 420 * go * min(1, go / .3)
    six(g, 135, 262, 96, turn)
    for i in range(6):
        a = math.radians(turn + 60 * i)
        q = .08 + .13 * i
        x, y = 135 + .56 * 96 * math.cos(a), 262 + .56 * 96 * math.sin(a)
        if t > q:
            g.text(x, y - 10, str(i + 1), YELLOW, 3, "c", BLACK)
        burst(g, x, y, t - q, 34, 10, YELLOW, .18, i, 2)
    label(g, t - .02, "छह नलियाँ", "SIX BARRELS", 13, 80, hold=.9)
    label(g, t - .94, "साथ घूमती हैं!", "ALL TURN TOGETHER", 13, 80)
    return g.im


# ---------- load, fire, throw out ----------
MID, RING = (118, 268), 56
SLOW = 3.15


def clock_at(deg, r=RING):
    """A place on the wheel, 0 = 12 o'clock."""
    a = math.radians(deg - 90)
    return MID[0] + r * math.cos(a), MID[1] + r * math.sin(a)


def shot_stations(t, u, T):
    g = G()
    xray(g)
    g.cam(135, 240)
    fast = t > SLOW
    phi = 450 * (t - SLOW) if fast else 60 * (ease(seg(t, 1.3, 1.5)) + ease(seg(t, 1.86, 2.04)) + ease(seg(t, 2.3, 2.5)))
    feed = phi / 60 % 1 if fast else ease_in(seg(t, .55, 1.08))
    g.poly(box(102, 118, 134, 190), "#0a0c1c")
    with g.clip(box(102, 118, 134, 260)):
        for i in range(1, 4):
            case_head(g, 118, 160 - 29 * (i - feed), 13.4, True)
    for m in (-1, 1):
        g.solid(box(118 + m * 18 - 3, 116, 118 + m * 18 + 3, 184), STEEL, 1.2, 1.8, lw=1.6)
    g.solid(oval(*MID, 94, n=48), BRASS, 4, 6, lw=2.4)
    g.solid(oval(*MID, 84, n=44), ["#05060d", "#141a34", "#1b2140", "#232a4c", "#2e3760", "#3a4678"], 3, 5, lw=1.8)
    g.solid(oval(*MID, 13), BRASS, 2, 3, lw=1.8)
    n = int((t - SLOW) / GAP) if fast else 0
    for k in range(6):
        th = phi - 60 * k
        x, y = clock_at(th)
        g.solid(oval(x, y, 22, n=30), STEEL, 2.4, 4, lw=1.8)
        g.poly(oval(x, y, 15.6, n=26), "#05060d", STEEL[0], 1.6)
        m = th % 360
        if fast:
            state = "live" if m < 119 else "spent" if m < 180 else None
        else:
            state = None if k or t < 1.08 or t > 2.6 else "live" if t < 2.04 else "spent"
        if state:
            case_head(g, x, y, 14.4, True, state == "spent")
        if not fast and k == 0 and t > .2:
            g.poly(oval(x, y, 25, n=30), None, YELLOW, 2.2)
    if not fast and t < 1.08:
        case_head(g, 118, lerp(160, clock_at(0)[1], feed), 14.2, True)
    fx, fy = clock_at(120)
    b = (t - SLOW) - n * GAP if fast else t - 2.04
    blast(g, fx, fy, b, 32, 30, n)
    burst(g, fx, fy, b, 60, 12, WHITE, .2, n, 2.4)
    burst(g, *clock_at(0), t - 1.08, 34, 10, YELLOW, .18, 3, 2)
    burst(g, *clock_at(60), t - 1.5, 34, 10, GREEN, .18, 4, 2)
    outs = [t - SLOW - GAP * i for i in range(14)] if fast else [t - 2.6]
    for i, q in enumerate(outs):
        if 0 <= q < .9:
            x, y = clock_at(180)
            slug(g, x - (90 + 30 * (i % 3)) * q, y - 20 * q + 300 * q * q, 1.7, 90 - 500 * q, True)
    chip(g, 1, "FROM BEHIND", CYAN)
    label(g, t - .02, "ऊपर से कारतूस", "A CARTRIDGE DROPS IN", 13, 80, hold=1.4)
    plate(g, t - 1.52, "भरा", 208, 192, 17, GREEN, BLACK, sub="LOADED", hold=1.6, shake=False)
    plate(g, t - 2.04, "चला", 218, 318, 17, sub="FIRED", hold=1.08, shake=False)
    plate(g, t - 2.56, "खोखा बाहर", 118, 377, 17, YELLOW, BLACK, sub="EMPTY CASE OUT", hold=.58, shake=False)
    label(g, t - 3.2, "हर नली, बारी-बारी से", "EVERY BARREL TAKES A TURN", 13, 80)
    return g.im


# ---------- one works, five rest ----------
def shot_cool(t, u, T):
    g = G()
    rays(g, T, 135, 262, "#173a5a", "#1f4a70")
    g.cam(135, 240)
    n = int(t / .4)
    turn = 30 - 60 * (n + ease(seg(t - n * .4, .24, .4)))
    heat = hot(turn)
    six(g, 135, 262, 106, turn, heat)
    for i in range(6):
        a = math.radians(turn + 60 * i)
        x, y = 135 + .56 * 106 * math.cos(a), 262 + .56 * 106 * math.sin(a)
        g.solid(oval(x, y, 23, n=28), ["#2a0a10", "#a81a1a", "#e0381c", "#ff6a24", "#ffa24a", "#ffe08a"] if heat[i] > .7 else ["#2a0a10", "#8a3a34", "#b8584a", "#dc8264", "#f4ac86", "#ffd8b8"] if heat[i] > .45 else ["#1a2036", "#5f7fae", "#86a6cc", "#acc8e4", "#d2e6f6", "#ffffff"], 2, 3, lw=1.8)
        with g.at(x, y + 1, .6):
            face(g, "panic" if heat[i] > .7 else "worry" if heat[i] > .45 else "cool", T)
        if .2 < heat[i] < .75:
            for k in range(2):
                v = (T * 1.4 + k * .5 + i * .2) % 1
                puff(g, x - 6 + 12 * k, y - 22 - 18 * v, 6 * (1 - v) + 1)
    b = t - n * .4
    blast(g, 135 - 51.4, 262 + 29.7, b, 34, 120, n)
    burst(g, 135 - 51.4, 262 + 29.7, b, 58, 12, WHITE, .2, n, 2.4)
    label(g, t - .1, "एक चलती है", "ONE FIRES", 13, 80, (76, 262), hold=.86)
    label(g, t - 1.02, "बाकी ठंडी होती हैं", "THE REST COOL DOWN", 13, 80, (184, 214))
    return g.im


RATE = [.08 + .135 * i for i in range(15)]


def pov_gatling(g, turn, kick, lean):
    """The gun from the gunner's seat, six barrels running away from us."""
    with g.at(135, 480 + kick):
        g.solid(oval(lean, -190, 24, 17), BRASS, 1.6, 2.4, lw=1.8)
        for a in sorted((math.radians(turn + 60 * i) for i in range(6)), key=lambda a: -math.sin(a)):
            c, s = math.cos(a), math.sin(a)
            x0, y0, x1, y1 = 42 * c, -48 + 26 * s, lean + 14 * c, -194 + 9 * s
            g.solid([(x0 - 13, y0), (x1 - 4.6, y1), (x1 + 4.6, y1), (x0 + 13, y0)], BLUED, 1.6, 2.6, lw=1.6)
            g.poly(oval(x1, y1, 4.6, 3), "#05060d", BLUED[0], 1.2)
        g.solid(oval(lean * .42, -104, 45, 24), BRASS, 2, 3, lw=2)
        for a in (math.radians(turn + 60 * i) for i in range(6)):
            if math.sin(a) < .3:
                c, s = math.cos(a), math.sin(a)
                g.solid([(42 * c - 13, -48 + 26 * s), (lean * .42 + 29 * c - 9.6, -104 + 16 * s), (lean * .42 + 29 * c + 9.6, -104 + 16 * s), (42 * c + 13, -48 + 26 * s)], BLUED, 1.6, 2.6, lw=1.6)
        g.solid(rbox(-64, -58, 64, 30, 18), BRASS, 3, 5, lw=2.2)
        handle(g, 82, -30, turn, 24, True)


def shot_rate(t, u, T):
    g = G()
    g.cam(135, 240)
    g.sky(("#05060d", "#0a0c1c", "#141a34", "#1b2140"), 0, H)
    q = rnd(7, 120)
    for i in range(50):
        g.dot(q[i] * 270, (q[i + 50] * 480 + T * 20) % 480, "#5c6cb0" if i % 3 else WHITE, 1)
    step = (-7, 0, 7, 0)[int(T / .2) % 4]
    spots = [(43 + 46 * (i % 5 if (i // 5) % 2 == 0 else 4 - i % 5) + step, 172 + 48 * (i // 5) + 5 * int(t / .8)) for i in range(15)]
    n = sum(t >= q for q in RATE)
    for i, q in enumerate(RATE):
        if t < q:
            matka(g, *spots[i], .42, "panic" if i < n + 3 else "worry", T, rot=5 * (1 if step else -1))
    for i, q in enumerate(RATE):
        smash(g, *spots[i], (t - q) * .9, .46, 8 + i, 9)
        burst(g, *spots[i], t - q, 40, 10, WHITE, .14, i, 2.2)
    b = min([t - q for q in RATE if t >= q] or [9])
    aim = (spots[min(n, 14)][0] - 135) * .34
    pov_gatling(g, 450 * t, 8 * math.exp(-b * 16), aim)
    blast(g, 135 + aim, 286, b, 24, -90, n)
    counter(g, t, str(int(200 * n / 15)), "A MINUTE", 128, 100)
    return g.im


# ---------- what he hoped, what happened ----------
def shot_letter(t, u, T):
    g = G()
    g.sky(("#7a4a2c", "#6d3a22", "#54301c", "#3a2115"), 0, H)
    g.cam(135, 240, 1 + .06 * u)
    with g.at(135, 262, 1, -4):
        g.poly(box(-84, -122, 92, 136), "#2a160c")
        g.solid(box(-90, -130, 86, 128), ["#5a4426", "#d8c08c", "#f0dcae", "#fbeccb", "#fff6e0", "#ffffff"], 2, 3, lw=2)
        done = 7.2 * u
        x = y = 0
        for r in range(8):
            k = clamp(done - r)
            if k <= 0:
                break
            end = (130, 140, 118, 136, 126, 142, 120, 60)[r] * k
            y = -96 + 27 * r
            pts = [(-70 + i, y + 3.6 * math.sin(i * .62 + r) * math.cos(i * .17 + r * 2)) for i in range(0, int(end) + 1, 2)]
            if len(pts) > 1:
                g.line(pts, "#2a2a66", 2.2)
                x, y = pts[-1]
        with g.at(x, y, 1, 6 * math.sin(T * 26)):  # quill
            g.line([(0, 0), (34, -62)], "#3a2115", 3)
            g.solid(curve([(12, -20), (24, -68), (58, -112), (62, -84), (44, -48), (22, -26)], 5, True), COAT, 2, 4, lw=1.8)
            g.line([(14, -26), (54, -98)], COAT[1], 1.6)
    label(g, t - .04, "गैटलिंग ने लिखा", "GATLING WROTE A LETTER", 13, 60)
    return g.im


def shot_hundred(t, u, T):
    g = G()
    g.cam(135, 240)
    g.sky(("#3a1f5e", "#7b2f6b", "#c94f5f", "#f58a4b"), 0, H)
    for i in range(100):
        k = seg(t, .5 + .006 * i, .62 + .006 * i)
        if k > 0:
            marcher(g, 32 + 22 * (i % 10), 132 + 22 * (i // 10), .29 * ease_out(k), T + i * .37, "#1b1440")
    marcher(g, 50, 398, .56, 0, WHITE)
    plate(g, t - .06, "1", 96, 368, 5, YELLOW, BLACK, shake=False)
    plate(g, t - .9, "= 100", 184, 368, 4, YELLOW, BLACK)
    label(g, t - .02, "एक आदमी, सौ का काम", "ONE MAN DOES THE WORK OF 100", 13, 60)
    return g.im


def hut(g, x, y):
    g.solid(box(x - 34, y - 44, x + 34, y), CLAY, 3, 4, lw=2)
    g.solid([(x - 48, y - 40), (x, y - 84), (x + 48, y - 40)], WOOD, 3, 5, lw=2)
    g.solid(box(x - 24, y - 32, x - 6, y), WOOD, 2, 2, lw=1.6)
    g.poly(box(x + 8, y - 32, x + 24, y - 16), YELLOW, WOOD[0], 1.8)
    g.line([(x + 16, y - 32), (x + 16, y - 16)], WOOD[0], 1.4)


def shot_home(t, u, T):
    g = G()
    g.cam(135, 240)
    field(g, 330, (196, 300))
    for i in range(9):
        x = 100 + 32 * i - 42 * t
        if x > 66:
            marcher(g, x, 364, .62, T + i * .4, "#241338")
    hut(g, 56, 366)
    label(g, t - .04, "फ़ौज छोटी होगी", "SMALLER ARMIES", 13, 80, hold=1.0)
    label(g, t - 1.1, "लोग कम मरेंगे", "FEWER DEATHS", 13, 80)
    return g.im


def shot_opposite(t, u, T):
    g = G()
    g.cam(135, 240)
    g.sky(("#1b1440", "#4a1f4e", "#8a2f4a", "#c04a3e", "#d8683e"), 0, 398)
    g.sky(("#1c2611", "#141c0c", "#0c1208"), 398, H)
    for r in range(4):
        for i in range(-1, 13):
            with g.at(i * 26 + 60 * t + 13 * (r % 2), 338 + 20 * r, .5 + .06 * r, 0, -1):
                marcher(g, 0, 0, 1, T + i * .4 + r, ("#7a2f4e", "#56244a", "#351a3e", "#140c26")[r])
    plate(g, t - .02, "हुआ उल्टा...", W / 2, 200, 38, BLACK, WHITE, sub="THE OPPOSITE HAPPENED", shake=False)
    return g.im


def shot_jet(t, u, T):
    g = G()
    g.sky(("#2a5a9a", "#3f7ab8", "#5c9ad0", "#86bce4", "#b4dcf4"), 0, H)
    q = rnd(17, 60)
    for i in range(12):
        z = .4 + .9 * q[i]
        x = 330 - (q[i + 12] * 420 + T * 420 * z) % 420
        for k in range(3):
            g.d.ellipse([x + 26 * z * k, q[i + 24] * 440 - 9 * z * (k == 1), x + 26 * z * k + 40 * z, q[i + 24] * 440 + 17 * z], fill=rgb("#d8effb"))
    g.cam(*fly(t, (0, 96, 2, 4.4), (.75, 94, 2, 4.0), (1.6, 0, 6, .86), (4, 4, 2, .92)), -5 * ease(seg(t, .75, 1.6)))
    with g.at(0, 3 * math.sin(T * 4)):
        jet(g, 1500 * t, T)
        if t > .8:
            with g.at(38, -21, .16):
                face(g, "cool", T)
    b = t - 2.1
    if b > 0:
        for i in range(8):
            d = b - .1 * i
            if 0 < d < .3:
                g.line([(136 + 420 * d, 4), (166 + 420 * d, 4)], YELLOW, 3)
        burst(g, 134, 4, b % .1, 24, 8, YELLOW, .1, int(b * 10), 2)
    label(g, t - .1, "यही घूमती नलियाँ", "THE SAME TURNING BARRELS", 13, 80, hold=1.5)
    label(g, t - 1.66, "आज के लड़ाकू विमान", "TODAY'S FIGHTER JETS", 13, 80)
    return g.im


# ---------- what comes next ----------
def shot_alone(t, u, T):
    g = G()
    spotlight(g)
    g.cam(135, 240)
    b = t - 1.2
    rec = math.exp(-(b % .1) * 34) if b > 0 else 0
    with g.at(100, 262, .58):
        maxim(g, rec, max(0, b) * 10, T)
    if b > 0:
        blast(g, 216, 262, b % .1, 24, 0, int(b * 10))
        for i in range(int(b * 10) + 1):
            q = b - .1 * i
            if q < .6:
                slug(g, 84 - 70 * q, 270 + 20 * q + 330 * q * q, .8, -700 * q, True)
    k = seg(t, .98, 1.24)
    if k < 1:
        with g.at(118, 330 - 330 * k * k, 1, -18 * k):
            g.solid(curve([(-96, 14), (-92, -58), (-60, -88), (0, -80), (70, -92), (98, -70), (104, 14), (72, 6), (40, 16), (4, 6), (-34, 16), (-66, 6)], 4, True), COAT, 3, 6, lw=2.2)
            g.text(118, 252 - 330 * k * k, "?", RED, 6, "c")
    matka(g, 70, 380, .5, "panic" if b > 0 else "worry", T, (.4, -.9))
    matka(g, 180, 380, .5, "panic" if b > 0 else "worry", T, (-.4, -.9))
    label(g, t - .04, "फिर एक गन आई...", "THEN CAME A NEW GUN...", 13, 80, hold=1.1)
    label(g, t - 1.2, "जो ख़ुद चलती है!", "IT RUNS BY ITSELF", 13, 80)
    return g.im


def shot_tea(t, u, T):
    g = G()
    rays(g, T, 150, 300, "#7a4a1c", "#8f5a26")
    g.cam(118, 60, 1.3)
    maxim(g, math.exp(-(t % .1) * 34), t * 10, T, hose=True)
    fill = seg(t, .1, 1.0)
    g.line([(150, 112), (150, 138 - 6 * fill)], "#7a3d18", 7)
    g.line([(150, 112), (150, 138 - 6 * fill)], "#c87838", 4.4)
    kulhad(g, 150, 162, .92, "laugh", T, (0, -.6), .3 + .7 * fill)
    plate(g, t - .06, "चाय भी?!", W / 2, 96, 44, YELLOW, BLACK, sub="TEA TOO? SO THE STORY GOES")
    return g.im


def shot_end(t, u, T):
    return endcard(t, T, "EP 14 - THE MAXIM GUN", "चाय?!")


def build():
    r = Reel(OUT, 38.4)
    for a, b, fn in ((0.0, 1.2, shot_hook), (1.2, 3.8, shot_shred), (3.8, 6.1, shot_checkup), (6.1, 7.6, shot_mind), (7.6, 8.55, shot_handle), (8.55, 10.45, shot_juice), (10.45, 12.6, shot_six), (12.6, 17.5, shot_stations),
                     (17.5, 19.9, shot_cool), (19.9, 22.2, shot_rate), (22.2, 23.35, shot_letter), (23.35, 25.4, shot_hundred), (25.4, 27.8, shot_home), (27.8, 28.7, shot_opposite), (28.7, 32.0, shot_jet), (32.0, 34.4, shot_alone), (34.4, 35.9, shot_tea), (35.9, 38.4, whip(shot_end, 2.25, .25))):
        r.shot(a, b, fn)
    for i in range(28):
        r.kick(i * GAP, 3, .1)
    for q in RATE:
        r.kick(19.9 + q, 4, .1)
    for i in range(6):
        r.kick(17.5 + .4 * i, 5, .16)
    for t, amp in ((13.68, 3), (14.1, 3), (14.64, 8), (4.97, 5)):
        r.kick(t, amp, .2)
    for t in (1.2, 3.8, 6.1, 7.6, 8.55, 10.45, 12.6, 17.5, 19.9, 22.2, 23.35, 25.4, 28.7, 32.0, 34.4, 35.9):
        r.flash(t, .08, WHITE, .45)
    return r


STARTS = dict(l1=0, l2=3.8, l3=7.6, l4=12.6, l5=17.6, l6=22.2, l7=27.8, l8=32.0)

MUSIC = [(0, 3.8, "drive"), (3.8, 7.6, "bounce"), (7.6, 12.6, "groove"), (12.6, 15.7, "inside"), (15.7, 17.5, "drive"), (17.5, 19.9, "bounce"), (19.9, 22.2, "drive"), (22.2, 25.4, "quiet"), (25.4, 27.8, "stars"), (27.8, 28.7, "sad"),
         (28.7, 32.0, "hero"), (32.0, 33.2, "tense"), (33.2, 34.4, "drive"), (34.4, 38.4, "bounce")]

FXS = [(i * GAP, "bang", .62, (.7,), (-.2, .2)[i % 2]) for i in range(28)] + [(1.24 + 2 * GAP * i, "shatter", .4, (), .4) for i in range(10)] + [(0, "whirr", .22, (3.7, 260, 420))]
FXS += [(4.0 + .5 * i, "heart", .8) for i in range(4)] + [(4.97, "stamp", 1.0), (6.12, "pop", .6), (6.2, "whirr", .25, (1.3, 180, 420))] + [(6.2 + .16 * i, "click", .7) for i in range(8)]
FXS += [(7.62, "grind", .5, (.9, 21)), (8.6, "grind", .3, (1.7, 22)), (8.9, "splash", .4)] + [(10.53 + .13 * i, "bell", .35, (700 + 70 * i,)) for i in range(6)] + [(11.4, "whirr", .3, (1.1, 200, 460))]
FXS += [(13.15, "slide", .16, (900, 400, .45)), (13.68, "click", 1.3), (13.68, "knock", .7, (1.2,)), (14.1, "scrape", .6, (71,)), (14.12, "click", 1.2), (14.64, "bang", 1.2), (15.2, "bell", .7, (1300,), -.2)]
FXS += [(12.6 + SLOW + GAP * i, "bang", .55, (.7,), (-.2, .2)[i % 2]) for i in range(13)] + [(12.7 + SLOW + 2 * GAP * i, "bell", .16, (1300 + 60 * (i % 3),), -.4) for i in range(6)]
FXS += [(17.5 + .4 * i, "bang", .9, (.9,), -.2) for i in range(6)] + [(17.8 + .4 * i, "click", .8) for i in range(5)]
FXS += [(19.9 + q, "bang", .7, (.7,)) for q in RATE] + [(19.93 + q, "shatter", .32, (), (-.5, -.25, 0, .25, .5)[i % 5]) for i, q in enumerate(RATE)] + [(19.9, "whirr", .2, (2.2, 260, 420))]
FXS += [(22.25, "scratch", .6, (1.0, 31)), (23.42, "pop", .6), (23.9, "murmur", .4, (1.4,)), (24.26, "stamp", .9), (27.82, "thud", 1.0), (27.85, "murmur", .4, (.8,))]
FXS += [(28.7, "whirr", .4, (.9, 300, 700)), (29.4, "whoosh", .5, (1.0, 300, 2600)), (30.0, "sea", .12)] + [(30.8 + .1 * i, "tak", .5, (1.3,), .3) for i in range(8)]
FXS += [(32.04, "heart", .7), (32.54, "heart", .7), (32.98, "whoosh", .45)] + [(33.2 + .1 * i, "bang", .5, (.7,), .2) for i in range(26)] + [(34.5, "splash", .4), (34.7, "chime", .35)]
FXS += [(35.9, "slide", .16, (1500, 700, .28)), (36.18, "knock", .6, (1.3,)), (36.45, "pop", .4), (38.1, "whoosh", .5, (.3, 400, 5200))]


def cover():
    g = G()
    rays(g, .3, 135, 250, "#7a2036", "#912a40")
    g.cam(135, 240)
    with g.at(135, 204, 1.3):
        doctor(g, .1, (0, .5))
    six(g, 135, 306, 74, front(0), hot(front(0)))
    blast(g, 135 - 36, 306 + 21, .04, 32, 120, 2)
    plate(g, 9, "डॉक्टर की बंदूक!", W / 2, 92, 34)
    plate(g, 9, "कम लोग मरें?!", 126, 366, 30, YELLOW, BLACK)
    g.text(W / 2, 402, "EP 13 - THE GATLING GUN", YELLOW, 1, "c", BLACK)
    return g.im


if __name__ == "__main__":
    main(build, "PX13", STARTS, MUSIC, FXS, cover)
