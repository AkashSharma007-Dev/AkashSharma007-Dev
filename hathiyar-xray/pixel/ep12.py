"""EP12 The 16-shot lever rifle, in the pixel style. Usage: python pixel/ep12.py stills [t,t,...] | sound | video | cover | all"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cast import *  # noqa: E402,F403

OUT = ROOT / "out" / "px12"
Hindi.load(OUT / "text.json")
DAYS = ("सोम", "मंगल", "बुध", "गुरु", "शुक्र", "शनि")
WEEK = [.14 + .17 * i for i in range(6)]


# ---------- load it on Sunday, shoot all week ----------
def shot_sunday(t, u, T):
    g = G()
    rays(g, T, 150, 262, "#7a2036", "#912a40")
    g.cam(148, 6, 1.62, -90)
    henry(g, cut=True, rounds=-1, load="live")
    n = 1
    for i in range(15):
        a = .12 * i - .1
        k = seg(t, a, a + .2)
        n += k >= 1
        if k > 0:
            slug(g, lerp(330, 3 + STEP * i, k * k), 12)
        burst(g, 3 + STEP * i, 12, t - a - .2, 18, 7, YELLOW, .12, i, 1)
    counter(g, t, str(n), "SHOTS", 132, 362)
    plate(g, T + .2, "इतवार को भरो", W / 2, 88, 36, sub="LOAD IT ON SUNDAY", shake=False)
    return g.im


def shelf_pots(g, t, T, times, live="worry"):
    for i, q in enumerate(times):
        x, y = 50 + 78 * (i % 3), 212 + 108 * (i // 3)
        if i % 3 == 0:
            g.solid(box(8, y, 248, y + 20), WOOD, 2, 3, lw=1.8)
        g.text(x, y + 1, DAYS[i], CREAM, 14, "c", WOOD[0])
        b = t - q
        if b < 0:
            matka(g, x, y - 46 * .6, .6, "panic" if b > -.2 else live, T, (0, .4))
    for i, q in enumerate(times):
        x, y = 50 + 78 * (i % 3), 212 + 108 * (i // 3)
        b = t - q
        if b >= 0:
            smash(g, x, y - 28, b * .9, .62, 8 + i, 16)
            burst(g, x, y - 28, b, 56, 12, WHITE, .18, i, 2.4)


def shot_week(t, u, T):
    g = G()
    g.cam(135, 240)
    field(g, 300, (228, 262))
    shelf_pots(g, t, T, WEEK)
    b = min([t - q for q in WEEK if t >= q] or [9])
    n = sum(t >= q for q in WEEK)
    aim = [(50 + 78 * (i % 3) - 135) / 135 for i in range(6)][min(n, 5)]
    pov_gun(g, 26 * math.exp(-b * 14), BLUED, (22 * aim, 0))
    plate(g, t + .1, "हफ़्ते भर चलाओ!", W / 2, 88, 33, YELLOW, BLACK, sub="SHOOT ALL WEEK", shake=False)
    return g.im


# ---------- a second tube ----------
def shot_secret(t, u, T):
    g = G()
    xray(g)
    g.cam(*fly(t, (0, 22, 12, .6), (.85, 22, 12, .64), (1.55, 74, 8, 1.9), (2.6, 34, 8, 3.1), (4.05, 206, 8, 3.1), (4.4, 118, 8, 1.12)), -30 * (1 - ease(seg(t, 0, .4))))
    scan = lerp(-90, 260, seg(t, 1.7, 2.2))
    if t < 2.2:
        henry(g)
    if t > 1.7:
        with g.clip(box(-300, -200, scan, 200)):
            if t < 2.25:
                xray(g)
            henry(g, cut=True)
        if t < 2.2:
            g.line([(scan, -60), (scan, 60)], CYAN, 1.6)
    if 1.0 < t < 1.7:
        for x in (40, 74, 108):
            arrows(g, x, 34, -90, t, 2, 6, 4)
    n = int(1 + 14.99 * seg(t, 2.72, 4.02))
    if 2.7 < t < 4.1:
        x = 3 + STEP * (n - 1)
        g.poly(box(x - 1, 5.6, x + 15, 18.4), None, YELLOW, 1.6)
    chip(g, t, "X-RAY", CYAN)
    label(g, t - .06, "राज़ छुपा है...", "THERE IS A SECRET", 13, 80, hold=.84)
    label(g, t - .94, "नली के नीचे...", "UNDER THE BARREL", 13, 80, hold=.96)
    label(g, t - 1.94, "एक और नली!", "A SECOND TUBE", 13, 80, g.p(clamp(g_x(g, 90)), 13) if t < 4.0 else None)
    if t > 2.7:
        counter(g, t, str(n), "IN LINE", 126, 340)
    return g.im


def g_x(g, sx):
    """World x under screen x (camera without turn), as a fraction of nothing: kept inside the tube."""
    return (sx - g.m[4]) / g.m[0]


# ---------- the spring ----------
PUSHES = (.5, 1.0, 1.5, 2.0)


def shot_spring(t, u, T):
    r = 12 - sum(ease(seg(t, q, q + .14)) for q in PUSHES)
    g = G()
    xray(g)
    f = 3 + STEP * r
    g.cam(lerp(f + 10, f + 2, u), 10, 3.2)
    henry(g, cut=True, rounds=r, load="live", lifted=True)
    arrows(g, f + 36, -6, 180, t, 3, 11, 5)
    for q in PUSHES:
        burst(g, f, 12, t - q - .14, 16, 8, YELLOW, .16, 3, 1)
    chip(g, 1, "X-RAY", CYAN)
    label(g, t - .04, "एक स्प्रिंग...", "ONE SPRING...", 13, 80, g.p(f + 14, 10), hold=.62)
    label(g, t - .68, "सबको धक्का!", "PUSHES THEM ALL", 13, 80, g.p(f + 2, 12))
    return g.im


def shot_queue(t, u, T):
    push = sum(ease(seg(t, q, q + .1)) - ease(seg(t, q + .1, q + .36)) for q in (.1, .5, .9, 1.3))
    g = G()
    g.cam(135, 240)
    g.sky(("#2b1c4a", "#5b2a5e", "#a8486a", "#e07850"), 0, 330)
    g.sky(("#6d3a22", "#54301c", "#3a2115"), 330, H)
    g.solid(box(-10, 130, 62, 340), WOOD, 4, 6, lw=2)  # ticket window
    g.solid(box(4, 176, 56, 240), ["#0a0c1c", "#12162c", "#1b2140", "#2a3260", "#3a4680", "#5c6cb0"], 2, 3, lw=1.8)
    for x in (18, 31, 44):
        g.line([(x, 178), (x, 238)], STEEL[4], 2)
    g.solid(box(0, 242, 66, 252), WOOD, 1.6, 2, lw=1.8)
    plate(g, 9, "टिकट", 44, 150, 20, YELLOW, BLACK)
    coil(g, 246 - 26 * push, 330, 296, 26, 6)
    g.solid(rbox(238 - 26 * push, 262, 248 - 26 * push, 332, 3), STEEL, 2, 3, lw=1.8)
    for i in (3, 2, 1, 0):
        x = (92, 131, 169, 206)[i] - push * (4, 10, 17, 24)[i]
        s = .74 - .05 * push * (1 - i * .2)
        with g.at(x, 332, 1, -5 * push, 1 - .14 * push):
            matka(g, 0, -46 * s, s, ("panic", "worry", "worry", "laugh")[i], T, (-1, 0) if i else (.8, 0))
    label(g, t - .04, "टिकट की लाइन जैसा", "LIKE A TICKET QUEUE", 13, 80)
    if t > .5:
        bubble(g, 134, 216, t - .5, "धक्का मत दो!", 15)
    return g.im


# ---------- lever down ----------
def lift(k, T):
    """Matka takes the lift. k 0..1 is how far up it is."""
    g = G("#1b2140", (84, 112))
    g.cam(42, 56)
    g.solid(box(8, 18, 76, 108), ["#05060d", "#232a4c", "#2e3760", "#3a4678", "#55639c", "#8392c4"], 2, 3, lw=1.8)
    y = lerp(84, 46, k)
    g.solid(box(18, y - 26, 66, y + 22), BRASS, 2, 3, lw=1.6)
    g.poly(box(22, y - 22, 62, y + 18), "#5b2a1c")
    g.line([(42, 18), (42, y - 26)], STEEL[4], 2)
    matka(g, 42, y + 2, .36, "laugh" if k > .5 else "smug", T)
    g.d.rectangle([22, 3, 62, 15], fill=rgb(BLACK))
    g.text(30, 5, "1" if k > .8 else "0", YELLOW, 1)
    if 0 < k < 1:
        g.text(46, 5, "UP", GREEN, 1)
    return g.im


def shot_down(t, u, T):
    drop, up = ease(seg(t, .12, .72)), ease(seg(t, 3.2, 3.75))
    g = G()
    xray(g)
    g.cam(*fly(t, (0, -30, 24, 2.3), (.8, -30, 20, 2.5), (2.1, -30, 18, 2.6), (2.7, -16, 10, 4.0), (4.3, -14, 6, 4.2)))
    henry(g, drop, drop, True, 14, up, drop, "spent" if t < .92 else None, True)
    b = t - .92
    if 0 <= b < 1.3:
        slug(g, -38 - 34 * b, -88 * b + 120 * b * b, 1.2, -560 * b, True)
        burst(g, -30, -8, b, 24, 9, YELLOW, .2, 4, 1.4)
    if 3.0 < t < 3.9:
        arrows(g, 6, 10, -90, t, 2, 6, 3)
    chip(g, 1, "X-RAY", CYAN)
    label(g, t - .04, "लीवर नीचे", "LEVER DOWN", 13, 80, hold=.84)
    label(g, t - .94, "खाली खोखा बाहर", "THE EMPTY CASE FLIES OUT", 13, 80, hold=1.2)
    label(g, t - 2.24, "नया कारतूस", "A NEW ONE IS WAITING", 13, 80, g.p(-9, 12), hold=.98)
    label(g, t - 3.28, "लिफ़्ट में ऊपर!", "UP IN THE LIFT", 13, 80)
    if t > 2.9:
        inset(g, lift(up, T), 90, 306, 84, 96, t - 2.9)
    return g.im


# ---------- lever up ----------
def shot_up(t, u, T):
    k = ease(seg(t, .15, 1.2))
    face = lerp(-38.6, 1.4, k)  # front of the bolt
    x = max(-16.4, face)
    fall = ease_in(seg(t, 2.58, 2.7))
    down = ease(seg(t, 1.2, 1.45))
    r = 14 - ease(seg(t, 1.45, 1.65))
    g = G()
    xray(g)
    g.cam(*fly(t, (0, -18, 10, 3.4), (1.5, -14, 8, 3.6), (1.95, -56, 4, 3.4), (2.75, -58, 4, 3.6)))
    henry(g, 1 - k, 1 - fall, True, r, 1 - down, (1.4 - face) / 40, "live" if k >= 1 else None, t > 1.65, ease(seg(t, 2.45, 2.6)))
    if k < 1:
        slug(g, x, 0, .98)
        arrows(g, x + 18, -13, 0, t, 2, 7, 3)
    if 1.8 < t < 2.5 and int(t * 9) % 2:
        g.poly(oval(-79, -10, 15), None, YELLOW, 2)
    burst(g, 2, 0, t - 1.2, 22, 10, YELLOW, .2, 4, 1.4)
    burst(g, -68, -4, t - 2.7, 26, 12, WHITE, .2, 4, 2)
    chip(g, 1, "X-RAY", CYAN)
    label(g, t - .04, "लीवर ऊपर", "LEVER UP", 13, 80, hold=.82)
    label(g, t - .9, "कारतूस अंदर", "CARTRIDGE IN", 13, 80, g.p(9, 0) if t < 1.5 else None, hold=.86)
    label(g, t - 1.8, "हथौड़ा तैयार", "HAMMER READY", 13, 80, g.p(-80, -10))
    return g.im


def shot_boom(t, u, T):
    hit = .1
    g = G()
    g.cam(135, 240, 1 + .05 * u)
    field(g, 330, (60, 286))
    post(g, 198, 340, 150, 12)
    b = t - hit
    kick = 16 * math.exp(-b * 11) if b > 0 else 0
    with g.at(-46 - kick, 262, .7, -3 * kick / 16):
        henry(g)
    if b < 0:
        matka(g, 198, 340 - 46 * 1.15, 1.15, "panic", T, (-1, 0))
    else:
        smash(g, 198, 286, b * .9, 1.2, 9)
    smoke(g, 124, 260, b, 10, 14, 40, 30, .9, 6, -30, 120)
    blast(g, 124, 262, b, 44, 0)
    burst(g, 198, 286, b, 120, 18, WHITE, .24, 5, 3)
    plate(g, b, "धाँय!", W / 2, 100, 54)
    return g.im


# ---------- one against sixteen ----------
def shot_old(t, u, T):
    g = G()
    g.sky(("#1b1440", "#3a1f5e", "#7b2f6b", "#c94f5f"), 0, H)
    beat = (T % .4) / .4
    down = 1 - abs(2 * beat - 1)
    g.cam(0, 14, 1.2)
    ramming(g, T, down, 4 * down, PRUSSIAN)
    g.solid(box(44, 112, 150, 260), WOOD, 2, 3, lw=1.8)
    matka(g, 79, 112 - 46 * .56, .56, "laugh", T, rot=4 * math.sin(T * 12))
    label(g, t - .04, "पुरानी राइफ़ल", "THE OLD RIFLE", 13, 60)
    g.d.rectangle([13, 372, 131, 392], fill=rgb(BLACK))
    g.d.rectangle([15, 374, 128, 389], fill=rgb("#3a1f4a"))
    g.d.rectangle([15, 374, 15 + int(113 * (.1 + .24 * u)), 389], fill=rgb(YELLOW))
    g.text(72, 379, "STILL LOADING", WHITE, 1, "c", BLACK)
    score(g, 218, 92, 1, "#8a3a68")
    return g.im


WALL = [.12 + .1 * i for i in range(16)]


def shot_wall(t, u, T):
    g = G()
    g.cam(135, 240)
    g.sky(("#123a3a", "#184a48", "#1f5a56"), 0, H)
    for r in range(4):
        g.solid(box(8, 184 + 66 * r, 248, 193 + 66 * r), WOOD, 1.6, 2.4, lw=1.6)
    spots = [(40 + 58 * (i % 4 if (i // 4) % 2 == 0 else 3 - i % 4), 184 + 66 * (i // 4) - 23) for i in range(16)]
    n = sum(t >= q for q in WALL)
    for i, q in enumerate(WALL):
        if t < q:
            matka(g, *spots[i], .5, "panic" if i < n + 3 else "worry", T)
    for i, q in enumerate(WALL):
        smash(g, *spots[i], (t - q) * .9, .55, 8 + i, 9)
        burst(g, *spots[i], t - q, 44, 10, WHITE, .14, i, 2.2)
    b = min([t - q for q in WALL if t >= q] or [9])
    if n:
        blast(g, *spots[n - 1], b, 22, 0, n)
    counter(g, t, str(n), "SHOTS", 128, 90)
    return g.im


# ---------- the enemy said it ----------
def shot_quote(t, u, T):
    g = G()
    g.cam(135, 240)
    field(g, 310, (40, 276))
    up = ease_out(seg(t, .15, .45)) - .75 * ease(seg(t, 1.0, 1.1)) + .75 * ease(seg(t, 1.6, 1.85))
    b = t - 1.02
    down = 130 * (1 - up)
    k = seg(t, 1.02, 1.9)
    with g.at(135, 322 + down, 1.45):
        soldier(g, T, 0, False, (.9 * math.sin(T * 5), -.4) if t < 2.9 else (0, -.1), ["#15161c", "#4a4e5c", "#666b7c", "#858a9c", "#a9aebf", "#d2d6e2"])
    with g.at(135 + 240 * k * (1 - k), 322 + (down if k in (0, 1) else down * k) - 330 * k * (1 - k), 1.45, 360 * ease(k)):
        kepi(g)
    for i in range(16):  # bullets over his head
        q = .5 + .22 * i
        d = (t - q) / .22
        if 0 < d < 1 and t < 2.9:
            x, y = lerp(-60, 330, d), 226 + 13 * math.sin(i * 2.1)
            g.line([(x - 70, y), (x, y)], WHITE, 2)
            g.disc(x, y, 3, LEAD[4], BLACK, 1)
    burst(g, 146, 238, b, 60, 12, YELLOW, .22, 3, 2.6)
    for r in range(4):  # stone wall
        for c in range(-1, 6):
            x = c * 56 + (28 if r % 2 else 0)
            g.solid(rbox(x, 342 + r * 40, x + 56, 382 + r * 40, 4), ["#1a1820", "#4c4858", "#625d70", "#7a7488", "#9a94a8", "#c4bfd0"], 2.4, 4, lw=1.8)
    chip(g, t, "USA, 1861-65", YELLOW)
    label(g, t - .02, "कहते हैं...", "THEY SAY", 13, 80, hold=.58)
    label(g, t - .62, "अमेरिकी गृहयुद्ध में", "IN THE AMERICAN CIVIL WAR", 13, 80, hold=1.36)
    label(g, t - 2.0, "दुश्मन बोला था", "THE ENEMY SAID", 13, 80, hold=1.08)
    if t > 3.1:
        plate(g, t - 3.1, "इतवार को भरते हैं...", W / 2, 98, 26, WHITE, BLACK)
    plate(g, t - 4.45, "हफ़्ते भर चलाते हैं!", W / 2, 150, 26, WHITE, BLACK)
    if t > 3.24:
        y = 118 if t < 4.45 else 170
        g.d.polygon([(128, y), (146, y), (136, y + 15)], fill=rgb(WHITE), outline=rgb(BLACK))
    return g.im


# ---------- what comes next ----------
def shot_tired(t, u, T):
    beat = (t % .5) / .5
    k = ease(seg(beat, .05, .4)) - ease(seg(beat, .5, .85))
    g = G()
    rays(g, T, 135, 262)
    g.cam(-26, 24, 1.7)
    henry(g, k, 1, bolt=k)
    with g.at(-14, 26, 1, -64 * k):  # the hand never rests
        g.solid(rbox(-92, 6, -58, 34, 9), SKIN, 2.4, 4, lw=1.8)
        for i in range(3):
            g.line([(-84 + i * 9, 8), (-85 + i * 9, 20)], SKIN[1], 1.4)
    for i in range(6):
        b = t - .22 - .5 * i
        if 0 <= b < .6:
            slug(g, -34 - 60 * b, -14 - 130 * b + 260 * b * b, 1.5, -700 * b, True)
    for i in range(4):
        v = (T * 1.5 + i * .25) % 1
        x, y = -92 + 22 * i, 66 + 40 * v
        g.poly([(x, y), (x + 3.4, y + 8), (x, y + 12), (x - 3.4, y + 8)], WATER[4], WATER[1], 1)
    label(g, t - .04, "हर गोली पर लीवर!", "A LEVER FOR EVERY SHOT", 13, 80)
    if t % .5 > .12:
        plate(g, t % .5 - .12, "चक-चक!", 196, 168, 26, YELLOW, BLACK, hold=.34)
    return g.im


def shot_doctor(t, u, T):
    g = G()
    spotlight(g)
    g.cam(135, 240)
    with g.at(135, 280 - 5 * math.sin(T * 5), 1.6 + .12 * u):
        doctor(g, T, (.9 * math.sin(T * 3), 0))
    label(g, t - .04, "फिर एक डॉक्टर...", "THEN A DOCTOR...", 13, 80)
    return g.im


def shot_rain(t, u, T):
    g = G()
    g.cam(135, 240)
    g.sky(("#10142a", "#1b2140", "#2a3260", "#4a568c"), 0, 340)
    g.sky(("#3b4a22", "#2c371a", "#1c2611"), 340, H)
    q = rnd(92, 200)
    for i in range(34):
        y = (q[i] * 560 + t * (620 + 240 * q[i + 50])) % 560 - 40
        x = q[i + 100] * 280 - 5
        if abs(x - 135) < 92 and y > 176:
            continue
        g.line([(x, y - 34), (x, y - 8)], "#8fa0cc", 1.4)
        with g.at(x, y, .2, 180):
            turned(g, [(-34, 3), (-26, 14), (-6, 22), (34, 22)], LEAD, lw=4)
    with g.at(135, 300 + 2 * math.sin(T * 40), 1.36):
        umbrella(g, int(3 + 13 * u))
    matka(g, 135, 312, 1.16, "panic", T, (0, -.9))
    plate(g, t - .02, "गोलियों की बारिश!", W / 2, 88, 30, sub="IT RAINS BULLETS")
    return g.im


def shot_end(t, u, T):
    return endcard(t, T, "EP 13 - THE GATLING GUN", "डॉक्टर?!")


def build():
    r = Reel(OUT, 38.2)
    for a, b, fn in ((0.0, 2.3, shot_sunday), (2.3, 3.8, shot_week), (3.8, 8.6, shot_secret), (8.6, 11.2, shot_spring), (11.2, 12.8, shot_queue), (12.8, 17.0, shot_down), (17.0, 19.75, shot_up), (19.75, 20.6, shot_boom),
                     (20.6, 23.1, shot_old), (23.1, 25.0, shot_wall), (25.0, 30.7, shot_quote), (30.7, 32.8, shot_tired), (32.8, 34.0, shot_doctor), (34.0, 35.4, shot_rain), (35.4, 38.2, whip(shot_end, 2.55, .25))):
        r.shot(a, b, fn)
    for q in WEEK:
        r.kick(2.3 + q, 6, .16)
    for q in WALL:
        r.kick(23.1 + q, 4, .1)
    for t, amp in ((13.72, 3), (18.2, 4), (19.7, 4), (19.85, 9), (26.02, 5)):
        r.kick(t, amp, .22)
    r.flash(19.85, .12)
    for t in (2.3, 3.8, 8.6, 11.2, 12.8, 17.0, 20.6, 23.1, 25.0, 30.7, 32.8, 34.0, 35.4):
        r.flash(t, .08, WHITE, .45)
    return r


STARTS = dict(l1=0, l2=3.8, l3=8.6, l4=12.8, l5=17.0, l6=20.6, l7=25.0, l8=30.8)

MUSIC = [(0, 2.2, "climb"), (2.2, 3.8, "drive"), (3.8, 5.6, "tense"), (5.6, 8.6, "groove"), (8.6, 12.8, "bounce"), (12.8, 17.0, "groove"), (17.0, 18.6, "build"), (18.6, 19.8, "riser"), (19.8, 20.6, "crash"),
         (20.6, 23.0, "plod"), (23.0, 25.0, "drive"), (25.0, 28.0, "march"), (28.0, 30.7, "hero"), (30.7, 32.8, "bounce"), (32.8, 34.0, "riser"), (34.0, 38.2, "drive")]

FXS = [(.1 + .12 * i, "click", .9) for i in range(15)] + [(.1 + .12 * i, "bell", .12, (700 + 50 * i,)) for i in range(15)] + [(2.14, "knock", .8, (1.0,))]
FXS += [(2.3 + q, "bang", 1.0) for q in WEEK] + [(2.34 + q, "shatter", .55, (), (-.4, 0, .4)[i % 3]) for i, q in enumerate(WEEK)]
FXS += [(3.84, "whoosh", .35), (5.5, "slide", .16, (400, 1700, .45)), (6.0, "whoosh", .2)] + [(6.52 + 1.3 / 15 * i, "click", .55) for i in range(15)]
FXS += [(8.6 + q, "click", 1.2) for q in PUSHES] + [(8.6 + q, "scrape", .5, (64 + i,)) for i, q in enumerate(PUSHES)] + [(11.3 + .4 * i, "thud", .9) for i in range(4)] + [(11.3 + .4 * i, "knock", .5, (1.6 + .1 * i,)) for i in range(4)] + [(11.7, "pop", .5)]
FXS += [(12.95, "scrape", .8, (68,)), (13.5, "click", 1.4), (13.72, "bell", .8, (1300,)), (14.5, "bell", .4, (1300,), -.3), (15.7, "whoosh", .2), (16.0, "slide", .2, (300, 640, .5)), (16.56, "bell", .5, (880,)), (16.56, "click", 1.0)]
FXS += [(17.2, "scrape", .8, (69,)), (18.2, "click", 1.5), (18.2, "knock", .8, (1.0,)), (18.8, "heart", .6), (19.24, "heart", .6), (19.7, "tak", 1.2, (1.1,)), (19.85, "bang", 1.8), (19.88, "shatter", 1.0, (), .3)]
FXS += [(20.8 + .4 * i, "knock", .4, (1.2,), -.2) for i in range(6)] + [(23.1 + q, "bang", .8) for q in WALL] + [(23.13 + q, "shatter", .34, (), (-.5, -.2, .2, .5)[i % 4]) for i, q in enumerate(WALL)]
FXS += [(25.5 + .22 * i, "whoosh", .3, (.2, 2600, 900), (-.5, .5)[i % 2]) for i in range(11)] + [(26.02, "tak", 1.0, (1.2,)), (26.1, "slide", .2, (500, 1500, .4)), (26.9, "knock", .4, (1.6,)), (28.1, "pop", .5), (29.45, "pop", .6), (29.47, "stamp", .5)]
FXS += [(30.75 + .5 * i, "scrape", .7, (70 + i,)) for i in range(4)] + [(30.92 + .5 * i, "click", 1.3) for i in range(4)] + [(31.1 + .5 * i, "click", 1.1) for i in range(4)] + [(32.84, "whoosh", .35), (33.0, "chime", .3)]
FXS += [(34.05 + .09 * i, "tak", .45, (1.4 + .1 * (i % 5),), (-.5, .2, .5, -.2)[i % 4]) for i in range(15)] + [(35.4, "slide", .16, (1500, 700, .28)), (35.68, "knock", .6, (1.3,)), (35.95, "pop", .4), (37.9, "whoosh", .5, (.3, 400, 5200))]


def cover():
    g = G()
    g.cam(135, 240)
    field(g, 300, (228, 262))
    shelf_pots(g, 0, .1, [9 if i > 1 else -.1 - .05 * i for i in range(6)], "worry")
    plate(g, 9, "इतवार को भरो", W / 2, 92, 36)
    plate(g, 9, "हफ़्ते भर चलाओ!", 126, 366, 28, YELLOW, BLACK)
    g.text(W / 2, 402, "EP 12 - THE 16-SHOT RIFLE", YELLOW, 1, "c", BLACK)
    return g.im


if __name__ == "__main__":
    main(build, "PX12", STARTS, MUSIC, FXS, cover)
