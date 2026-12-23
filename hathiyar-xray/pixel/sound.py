"""Music and sound effects for the pixel reels. Everything is made here with numpy: no samples, nothing to license.

An episode calls make(out, total, starts, sections, hits, captions):
  starts    {"l1": 0.0, ...}            where each voice line begins
  sections  [(t0, t1, "style"), ...]    the music, one style per part of the story
  hits      [(t, "name", gain, args)]   effects placed by hand
  captions  Log.seen from the kit       ticks and pops are placed from it
It writes <out>/voice.wav and <out>/sfx.wav (effects plus music, already ducked under the voice) for tools/mix.sh.
"""
import json
import math
import wave
from functools import lru_cache
from pathlib import Path

import numpy as np

SR = 48000
STEP = 0.1  # a sixteenth note at 150 beats per minute


# ---------- raw material ----------
def n_(sec):
    return int(round(sec * SR))


def tt(sec):
    return np.arange(n_(sec)) / SR


def rng(seed):
    return np.random.default_rng(seed)


def hiss(sec, seed=0):
    return rng(seed).uniform(-1, 1, n_(sec))


def fall(sec, tau, attack=0.002):
    """Quick attack, exponential decay, clean end."""
    t = tt(sec)
    return np.exp(-t / tau) * np.clip(t / attack, 0, 1) * np.clip((sec - t) / 0.006, 0, 1)


def swell(sec, up, down):
    t = tt(sec)
    return np.clip(t / up, 0, 1) * np.clip((sec - t) / down, 0, 1)


def band(x, lo, hi):
    """Keep what lies between lo and hi (soft edges)."""
    f = np.fft.rfftfreq(len(x), 1 / SR)
    g = 1 / (1 + (lo / np.maximum(f, 1e-3)) ** 4) / (1 + (f / hi) ** 4)
    return np.fft.irfft(np.fft.rfft(x) * g, len(x))


def phase(f, sec):
    return np.cumsum(np.broadcast_to(np.asarray(f, float), (n_(sec),))) / SR


def sine(f, sec):
    return np.sin(2 * np.pi * phase(f, sec))


def tri(f, sec):
    return 2 * np.abs(2 * (phase(f, sec) % 1) - 1) - 1


def square(f, sec, duty=0.5):
    """Pulse wave with its corners rounded, so high notes do not whistle."""
    f = np.broadcast_to(np.asarray(f, float), (n_(sec),))
    ph, dt = (np.cumsum(f) / SR) % 1, f / SR

    def blep(p):
        a, b = p / dt, (p - 1) / dt
        return np.where(p < dt, a + a - a * a - 1, np.where(p > 1 - dt, b * b + b + b + 1, 0))

    return np.where(ph < duty, 1.0, -1.0) + blep(ph) - blep((ph - duty) % 1) - (2 * duty - 1)


def sweep(f0, f1, sec, bend=1.0):
    return f0 * (f1 / f0) ** (np.linspace(0, 1, n_(sec)) ** bend)


def room(x, sec=0.8, wet=0.25, hi=3000, seed=11):
    """A little echo of the place."""
    ir = band(hiss(sec, seed), 120, hi) * np.exp(-tt(sec) / (sec / 5))
    ir /= np.sqrt(np.sum(ir ** 2))
    m = len(x) + len(ir)
    y = np.fft.irfft(np.fft.rfft(x, m) * np.fft.rfft(ir, m), m)
    y[:len(x)] += x / wet
    return y * wet


def moving(sec, centre, width=0.45, seed=0):
    """Noise whose colour follows `centre` (Hz, one value per sample)."""
    x, out = hiss(sec, seed), np.zeros(n_(sec))
    for f in np.geomspace(120, 11000, 20):
        out += band(x, f * 0.82, f * 1.2) * np.exp(-(np.log(centre / f) / width) ** 2)
    return out


def norm(x, peak=1.0):
    return x * peak / max(1e-9, np.max(np.abs(x)))


# ---------- effects ----------
def bang(size=1.0):
    s = 1.0
    x = band(hiss(s, 1), 1500, 14000) * fall(s, 0.014) * 1.2 + band(hiss(s, 2), 160, 2600) * fall(s, 0.085) * 3
    x += sine(sweep(150, 36, s, 0.45), s) * fall(s, 0.2) * 1.5
    return norm(room(np.tanh(2.2 * x), 1.3, 0.3, 1500)) * size


def tak(p=1.0):
    s = 0.35
    x = sum(a * sine(1180 * p * r, s) * fall(s, d, 0.0006) for r, a, d in ((1, 1, .07), (2.32, .7, .05), (3.87, .5, .035), (5.1, .3, .02)))
    return norm(x + sine(sweep(240, 110, s, .4), s) * fall(s, .05) * 2.2 + band(hiss(s, 4), 2000, 9000) * fall(s, .006) * 1.5)


def whoosh(sec=0.35, f0=500, f1=3500, seed=5):
    return norm(moving(sec, sweep(f0, f1, sec), seed=seed) * np.sin(np.pi * np.linspace(0, 1, n_(sec)) ** 0.8) ** 1.6)


def pop(p=1.0):
    s = 0.09
    return norm(square(sweep(330 * p, 980 * p, s), s, .5) * fall(s, .035))


def stamp(size=1.0):
    s = 0.28
    return norm(sine(sweep(210, 58, s, .4), s) * fall(s, .075) * 1.6 + band(hiss(s, 6), 700, 6000) * fall(s, .018)) * size


def typing(sec=0.4, seed=7):
    x, r = np.zeros(n_(sec + 0.03)), rng(seed)
    for i in range(int(sec * 24)):
        a, c = n_(i / 24), square(1500 + 500 * r.random(), .012, .25) * fall(.012, .004)
        x[a:a + len(c)] += c * (0.6 + 0.4 * r.random())
    return norm(x)


def buzz():
    s = 0.24
    return norm(band((square(155, s, .5) + square(164, s, .5)) * swell(s, .004, .03), 90, 3200))


def whirr(sec=1.2, f0=60, f1=420):
    f = sweep(f0, f1, sec, 0.7)
    am = 0.6 + 0.4 * np.sin(2 * np.pi * np.cumsum(np.linspace(14, 46, n_(sec))) / SR)
    return norm((band(square(f, sec, .3), 80, 2600) * .5 + moving(sec, f * 7, seed=8) * 1.6) * am * swell(sec, .08, .12))


def fan(sec=1.2):
    am = np.clip(np.sin(2 * np.pi * 9.5 * tt(sec)), 0, 1) ** 1.5
    return norm((band(hiss(sec, 9), 110, 900) * am * 2 + sine(100, sec) * .08) * swell(sec, .05, .08))


def slide(f0=1500, f1=420, sec=0.35):
    t = tt(sec)
    f = sweep(f0, f1, sec) * (1 + 0.012 * np.sin(2 * np.pi * 7 * t))
    return norm((sine(f, sec) + .18 * sine(2 * f, sec)) * swell(sec, .015, .05))


def bell(f=620):
    s = 1.3
    return norm(sum(a * sine(f * r, s) * fall(s, d, .001) for r, a, d in (
        (.5, .5, .5), (1, 1, .42), (1.19, .5, .3), (1.5, .4, .28), (2, .6, .2), (2.74, .45, .12), (3.76, .3, .07), (5.4, .25, .04))))


def grind(sec=1.0, seed=10):
    t = tt(sec)
    am = 0.55 + 0.45 * np.sin(2 * np.pi * 31 * t + 1.5 * np.sin(2 * np.pi * 2.3 * t))
    ring = sum(sine(f * (1 + .004 * np.sin(2 * np.pi * v * t)), sec) for f, v in ((2230, 3.1), (3170, 2.2), (4410, 4.3)))
    return norm((band(hiss(sec, seed), 1800, 8000) * 1.3 + ring * .1) * am * swell(sec, .06, .1))


def fire(sec=1.0, seed=12):
    x = band(hiss(sec, seed), 50, 700) * 2.2
    c = rng(seed).random(n_(sec)) > 1 - 26 / SR
    x += band(np.where(c, 14.0, 0.0), 700, 5000)
    return norm(x * (0.75 + 0.25 * np.sin(2 * np.pi * 6.3 * tt(sec))) * swell(sec, .05, .12))


def thud(p=1.0):
    s = 0.3
    return norm(sine(sweep(150 * p, 48 * p, s, .5), s) * fall(s, .08) + band(hiss(s, 13), 80, 700) * fall(s, .03) * .9)


def heart():
    x = np.zeros(n_(0.5))
    for t, a in ((0, 1), (0.17, .7)):
        b = sine(sweep(84, 44, .22, .5), .22) * fall(.22, .06, .006) * a
        x[n_(t):n_(t) + len(b)] += b
    return norm(x)


def shatter():
    """A clay pot breaks: thunk, crack, then pieces landing."""
    s, r = 1.0, rng(14)
    x = band(hiss(s, 15), 900, 9000) * fall(s, .035) * 1.6 + sine(sweep(320, 150, s, .4), s) * fall(s, .05) * 1.2
    for i in range(46):
        t = 0.004 + r.exponential(0.13)
        if t < 0.85:
            f, d = r.uniform(1100, 5200), r.uniform(.008, .035)
            c = (sine(f, .12) + .6 * sine(f * 1.61, .12)) * fall(.12, d, .0005) * r.uniform(.15, .7) * math.exp(-t * 2)
            x[n_(t):n_(t) + len(c)] += c[:len(x) - n_(t)]
    return norm(np.tanh(1.5 * x))


def splash(sec=0.8):
    r = rng(16)
    x = moving(sec, sweep(2600, 700, sec), .8, 17) * fall(sec, .16, .02) * 2
    for i in range(16):
        t, f = r.uniform(.03, sec - .1), r.uniform(380, 900)
        b = sine(sweep(f, f * 2.1, .05), .05) * swell(.05, .006, .03) * r.uniform(.1, .4)
        x[n_(t):n_(t) + len(b)] += b
    return norm(x)


def scratch(sec=1.0, seed=18):
    r, e = rng(seed), np.zeros(n_(sec))
    t = 0.0
    while t < sec - .12:
        d = r.uniform(.05, .11)
        e[n_(t):n_(t) + n_(d)] = np.sin(np.pi * np.linspace(0, 1, n_(d))) * r.uniform(.5, 1)
        t += d + r.uniform(.0, .035)
    return norm(band(hiss(sec, seed), 2600, 9000) * e)


def sea(sec=2.0):
    return norm(band(hiss(sec, 19), 120, 1100) * (0.55 + 0.45 * np.sin(2 * np.pi * .55 * tt(sec) - 1)) * swell(sec, .25, .3))


def scrape(seed=20):
    s = 0.26
    return norm(band(hiss(s, seed), 700, 3600) * swell(s, .07, .09) * (0.7 + 0.3 * np.sin(2 * np.pi * 85 * tt(s))))


def knock(p=1.0):
    s = 0.2
    return norm(sum(a * sine(f * p, s) * fall(s, d, .0008) for f, a, d in ((310, 1, .05), (640, .6, .03), (1010, .4, .02)))
                + band(hiss(s, 21), 900, 5000) * fall(s, .004))


def riser(sec=1.0):
    f = sweep(140, 1300, sec, 1.4)
    return norm((moving(sec, f * 5, seed=22) * 1.5 + square(f, sec, .25) * .16) * np.linspace(0, 1, n_(sec)) ** 1.7 * swell(sec, .02, .012))


def crash():
    s = 1.6
    return norm(band(hiss(s, 23), 3200, 15000) * fall(s, .38) + band(hiss(s, 24), 400, 3000) * fall(s, .1) * .5)


def chime():
    x = np.zeros(n_(.7))
    for i, f in enumerate((1174.7, 1480, 1760, 2349.3)):
        b = (sine(f, .45) + .2 * sine(3 * f, .45)) * fall(.45, .11)
        x[n_(i * .06):n_(i * .06) + len(b)] += b[:len(x) - n_(i * .06)]
    return norm(x)


def click():
    s = 0.09
    return norm(sum(a * sine(f, s) * fall(s, d, .0004) for f, a, d in ((1900, 1, .008), (3300, .7, .006), (820, .8, .012)))
                + band(hiss(s, 25), 2500, 9000) * fall(s, .003))


def tear(sec=0.35):
    return norm(band(hiss(sec, 26), 1500, 9000) * swell(sec, .03, .1) * (rng(27).random(n_(sec)) > .5))


def murmur(sec=1.5):
    """A far-off crowd."""
    x = np.zeros(n_(sec))
    for i in range(14):
        r = rng(30 + i)
        f = r.uniform(110, 240) * (1 + .05 * np.sin(2 * np.pi * r.uniform(2, 5) * tt(sec) + i))
        am = np.clip(np.sin(2 * np.pi * r.uniform(2.5, 5) * tt(sec) + 6 * r.random()), 0, 1)
        x += band(square(f, sec, .3), 280, 1500) * am
    return norm(x * swell(sec, .15, .2))


FX = {f.__name__: f for f in (bang, tak, whoosh, pop, stamp, typing, buzz, whirr, fan, slide, bell, grind, fire, thud, heart, shatter, splash,
                              scratch, sea, scrape, knock, riser, crash, chime, click, tear, murmur)}


# ---------- instruments ----------
PC = {"C": 0, "C#": 1, "D": 2, "Eb": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "Ab": 8, "A": 9, "Bb": 10, "B": 11}
CHORD = {"D": (2, 6, 9), "Eb": (3, 7, 10), "Gm": (7, 10, 14), "Cm": (0, 3, 7)}


def hz(m):
    return 440 * 2 ** ((m - 69) / 12)


def midi(name):
    return 12 * (int(name[-1]) + 1) + PC[name[:-1]]


@lru_cache(None)
def lead(m, sec, duty=0.25):
    t = tt(sec)
    f = hz(m) * 2 ** (0.17 / 12 * np.sin(2 * np.pi * 5.6 * t) * np.clip((t - .16) / .12, 0, 1))
    f = f * 2 ** (-0.6 / 12 * np.exp(-t / .012))  # tiny scoop into the note
    return square(f, sec, duty) * (0.55 + 0.45 * np.exp(-t / .09)) * swell(sec, .004, .025)


@lru_cache(None)
def low(m, sec):
    return (tri(hz(m), sec) * .95 + band(square(hz(m), sec, .5), 60, 900) * .3) * (0.6 + 0.4 * np.exp(-tt(sec) / .08)) * swell(sec, .004, .02)


@lru_cache(None)
def pluck(m, sec=0.9):
    """A string: sitar-like twang over the chip sounds."""
    n = int(SR / hz(m))
    y = [band(hiss(n / SR + .001, 40 + m)[:n], 200, 7000)]
    for i in range(int(sec * SR / n)):
        p = y[-1]
        y.append(0.4985 * (p + np.roll(p, 1)) * (1 - 0.0016 * 440 / hz(m)))
    y = np.concatenate(y)
    x = np.arange(n_(sec)) * (hz(m) * n / SR)  # exact pitch
    return norm(np.interp(x, np.arange(len(y)), y) * swell(sec, .001, .1))


@lru_cache(None)
def drum(k):
    if k == "kick":
        s = .26
        return norm(sine(sweep(165, 46, s, .35), s) * fall(s, .09) + band(hiss(s, 50), 1500, 6000) * fall(s, .003) * .4)
    if k == "snare":
        s = .2
        return norm(band(hiss(s, 51), 1100, 9000) * fall(s, .055) + sine(sweep(250, 180, s), s) * fall(s, .04) * .7)
    if k == "hat":
        return norm(band(hiss(.06, 52), 7500, 16000) * fall(.06, .014))
    if k == "na":
        s = .3
        return norm(sum(a * sine(293.7 * r, s) * fall(s, d, .0008) for r, a, d in ((1, .25, .06), (2, 1, .09), (3, .5, .06), (4, .2, .03)))
                    + band(hiss(s, 53), 1800, 7000) * fall(s, .003) * .8)
    if k == "tin":
        s = .35
        return norm(sum(a * sine(293.7 * r, s) * fall(s, d, .0015) for r, a, d in ((1, 1, .12), (2, .35, .08))) + band(hiss(s, 54), 1500, 6000) * fall(s, .002) * .4)
    if k == "ge":
        s = .34
        f = np.interp(tt(s), [0, .05, .12, s], [76, 124, 104, 92])
        return norm(sine(f, s) * fall(s, .13, .004) + .3 * sine(2 * f, s) * fall(s, .05))
    s = .06  # "te", "ke": dry taps
    return norm(band(hiss(s, 55), 350 if k == "ke" else 900, 1400 if k == "ke" else 3800) * fall(s, .012))


KEHERWA = (("na", "ge"), ("ge",), ("na",), ("tin",), ("na",), ("ke",), ("tin", "ge"), ("na",))  # Dha Ge Na Tin Na Ke Dhin Na


class Song:
    def __init__(self, total):
        self.x = np.zeros((n_(total) + SR * 2, 2))

    def put(self, y, t, g=1.0, pan=0.0):
        a = n_(t)
        if a < 0:
            y, a = y[-a:], 0
        y = y[:max(0, len(self.x) - a)]
        self.x[a:a + len(y), 0] += y * g * math.cos((pan + 1) * math.pi / 4) * 1.414
        self.x[a:a + len(y), 1] += y * g * math.sin((pan + 1) * math.pi / 4) * 1.414

    def notes(self, text, t0, t1, g, unit=2, voice=lead, pan=0.0, echo=0.32, shift=0, loop=True, **kw):
        """'D5 . Eb5 -' : a note, a rest, a note, held. One word lasts `unit` steps."""
        w = [q for q in text.split() if q != "|"]
        total = int(round((t1 - t0) / STEP / unit))
        i = 0
        while i < total:
            q = w[i % len(w)] if loop or i < len(w) else "."
            ln = 1
            while i + ln < total and w[(i + ln) % len(w)] == "-":
                ln += 1
            if q not in ".-":
                y = voice(midi(q) + shift, round(ln * unit * STEP * (0.9 if voice is lead else 1.0) if voice is not pluck else .9, 3), **kw)
                self.put(y, t0 + i * unit * STEP, g, pan)
                if echo:
                    self.put(y, t0 + i * unit * STEP + 3 * STEP, g * echo, -pan or .5)
            i += ln

    def beat(self, t0, t1, tabla=1.0, kick=4, snare=0, hat=4, g=1.0):
        for i in range(int(round((t1 - t0) / STEP))):
            t = t0 + i * STEP
            if tabla and i % 2 == 0:
                for k in KEHERWA[(i // 2) % 8]:
                    self.put(drum(k), t, .34 * tabla * g * (1.15 if i % 16 == 0 else 1), .25 if k != "ge" else -.15)
            if kick and i % kick == 0:
                self.put(drum("kick"), t, .62 * g)
            if snare and i % (2 * snare) == snare:
                self.put(drum("snare"), t, .3 * g, .1)
            if hat and i % hat == hat // 2:
                self.put(drum("hat"), t, .14 * g, -.35)

    def bass(self, t0, t1, roots, g=.42, half=8):
        """Octave bounce in eighths; roots change every `half` steps."""
        for i in range(0, int(round((t1 - t0) / STEP)), 2):
            r = 36 + CHORD[roots[(i // half) % len(roots)]][0]
            self.put(low(r + (12 if (i // 2) % 2 else 0), .17), t0 + i * STEP, g)

    def arp(self, t0, t1, roots, g=.07, half=8, octave=60, rise=0.0):
        n = int(round((t1 - t0) / STEP))
        for i in range(n):
            c = CHORD[roots[(i // half) % len(roots)]]
            k = (0, 1, 2, 1)[i % 4]
            self.put(lead(octave + c[k], .08, .125), t0 + i * STEP, g * (1 + rise * i / n), .5 if i % 2 else -.5)


A = "D5 . Eb5 D5 F#5 . G5 F#5 | Eb5 . F#5 Eb5 D5 . A4 ."
B = "A5 . Bb5 A5 G5 F#5 G5 . | F#5 . G5 F#5 Eb5 D5 Eb5 . | D5 Eb5 F#5 G5 A5 . Bb5 A5 | G5 F#5 Eb5 F#5 D5 - - ."
C = "F#5 F#5 . G5 F#5 Eb5 D5 . | Eb5 Eb5 . F#5 Eb5 D5 C5 ."


def part(s, t0, t1, style):
    """Write one part of the music."""
    d = t1 - t0
    steps = int(round(d / STEP))
    if style in ("drive", "groove", "bounce"):
        roots = {"drive": ["D", "D", "Eb", "D"], "groove": ["D", "D", "D", "Eb", "D", "Gm", "Eb", "D"], "bounce": ["D", "D", "Eb", "Cm"]}[style]
        s.beat(t0, t1, snare=4 if style == "groove" else 0)
        s.bass(t0, t1, roots)
        s.arp(t0, t1, roots, .06)
        tune = {"drive": A, "groove": B, "bounce": C}[style]
        s.notes(tune, t0, t1, .15, pan=-.12)
        s.notes(tune, t0, t1, .16, voice=pluck, pan=.3, echo=0, shift=-12)
    elif style == "tense":
        for i in range(0, steps, 2):
            s.put(low(38 if i % 8 != 6 else 39, .1), t0 + i * STEP, .4)
            s.put(drum("te"), t0 + i * STEP, .22, .3 if i % 4 else -.3)
        for i in range(0, steps, 8):
            s.put(drum("ge"), t0 + i * STEP, .5)
    elif style == "fail":
        for i, (m, ln) in enumerate(((67, 1), (66, 1), (63, 1), (62, 3))):
            sec = min(ln * .2 + .02, max(.1, d - i * .2))
            t = tt(sec)
            f = hz(m - 12) * 2 ** (-(.9 if ln > 1 else .35) / 12 * t / sec + (.5 / 12 * np.sin(2 * np.pi * 6.5 * t) if ln > 1 else 0))
            if i * .2 < d:
                s.put(band(square(f, sec, .5), 150, 1500) * swell(sec, .015, .05), t0 + i * .2, .3)
    elif style == "inside":  # slow motion: a drone and single plucked notes
        t = tt(d + .3)
        s.put((tri(hz(38), d + .3) + .6 * tri(hz(45), d + .3) + .35 * tri(hz(50) * 1.003, d + .3)) * swell(d + .3, .08, .3) * (.8 + .2 * np.sin(2 * np.pi * 1.25 * t)), t0, .2)
        s.notes("D5 . . Eb5 . . A4 . | F#4 . . G4 . . D4 .", t0, t1, .24, voice=pluck, pan=.35, echo=.5)
        for i in range(0, steps, 8):
            s.put(drum("ge"), t0 + i * STEP, .4)
    elif style == "climb":  # one semitone higher with every hit (0.4 s apart)
        for i in range(0, steps, 4):
            m = 38 + i // 4
            s.put(low(m, .36), t0 + i * STEP, .45)
            s.put(lead(m + 24, .16, .5), t0 + i * STEP, .1)
            s.put(lead(m + 25, .16, .5), t0 + (i + 2) * STEP, .08)
            s.put(drum("kick"), t0 + i * STEP, .5)
            s.put(drum("te"), t0 + (i + 2) * STEP, .3, .3)
    elif style == "plod":  # oom-pah for tired soldiers and proud pots
        for i in range(0, steps, 4):
            r = 38 if (i // 8) % 2 == 0 else 39
            s.put(low(r, .22), t0 + i * STEP, .48)
            if i + 2 < steps:
                for k in (12, 16, 19):
                    s.put(lead(r + k, .08, .5), t0 + (i + 2) * STEP, .075, .3)
            s.put(drum("ge"), t0 + i * STEP, .4)
            s.put(drum("na"), t0 + (i + 2) * STEP, .26, .3)
        s.notes("F#4 . G4 F#4 Eb4 . D4 . | Eb4 . F#4 Eb4 D4 . A3 .", t0, t1, .14, duty=.5)
    elif style == "rise":  # harp run up to a hit
        ladder = [50, 54, 57, 62, 63, 66, 69, 74, 75, 78, 81, 86, 87, 90, 93, 98]
        for i in range(steps):
            m = ladder[min(len(ladder) - 1, i * len(ladder) // max(1, steps))]
            s.put(pluck(m, .5), t0 + i * STEP, .2, math.sin(i) * .5)
            s.put(lead(m, .07, .125), t0 + i * STEP, .05)
        s.put(low(38, d), t0, .25)
    elif style == "stars":
        for i in range(steps):
            m = (86, 93, 90, 98, 87, 93)[i % 6]
            s.put(sine(hz(m), .25) * fall(.25, .06), t0 + i * STEP, .09 * math.exp(-i * .12), math.sin(i * 2) * .7)
    elif style == "build":
        s.beat(t0, t1, tabla=.9, kick=4, hat=2)
        s.bass(t0, t1, ["D", "D", "Eb", "Eb", "Gm", "Eb"])
        s.arp(t0, t1, ["D", "D", "Eb", "Eb", "Gm", "Eb"], .055, rise=1.3)
        s.notes("D4 - Eb4 - F#4 - G4 - | A4 - Bb4 - D5 - Eb5 -", t0, t1, .1, duty=.5)
        for i in range(max(0, steps - 8), steps):
            s.put(drum("snare"), t0 + i * STEP, .08 + .03 * (i - steps + 8))
    elif style == "heart":
        t = tt(d)
        s.put((tri(hz(38), d) + .5 * tri(hz(39), d)) * swell(d, .05, .1) * (.75 + .25 * np.sin(2 * np.pi * 5 * t)), t0, .2)
        for i in range(0, steps, 6):
            s.put(heart(), t0 + i * STEP, .75)
        s.notes("Eb5 . D5 . Eb5 . D5 .", t0, t1, .06, echo=.5)
    elif style == "riser":
        s.put(riser(d - .12), t0, .42)
        s.put(low(26, d - .12), t0, .3)
    elif style == "crash":
        s.put(crash(), t0, .4)
        for m in (26, 38, 45, 50):
            s.put(low(m, max(.2, d)), t0, .2)
    elif style == "hero":  # half time, long proud notes
        for i in range(0, steps, 8):
            s.put(drum("kick"), t0 + i * STEP, .6)
            if i + 4 < steps:
                s.put(drum("snare"), t0 + (i + 4) * STEP, .34)
        s.beat(t0, t1, tabla=.8, kick=0, hat=2)
        roots = ["D", "Eb", "Gm", "D"]
        s.bass(t0, t1, roots, .4)
        s.arp(t0, t1, roots, .05)
        s.notes("D5 - - - A5 - - - | Bb5 - A5 - F#5 - Eb5 - | D5 - - - F#5 - A5 -", t0, t1, .14, duty=.5, pan=-.1)
        s.notes("F#4 - - - D5 - - - | G5 - F#5 - D5 - Bb4 - | A4 - - - D5 - F#5 -", t0, t1, .08, duty=.25, pan=.25)
    elif style == "sail":  # gentle, with string and tabla
        s.beat(t0, t1, tabla=.7, kick=8, hat=0)
        s.bass(t0, t1, ["D", "Gm", "Eb", "D"], .3)
        s.notes("A4 - D5 - F#5 - Eb5 D5 | Eb5 - D5 - Bb4 - A4 -", t0, t1, .3, voice=pluck, echo=.35)
        s.notes("A4 - D5 - F#5 - Eb5 D5 | Eb5 - D5 - Bb4 - A4 -", t0, t1, .07, duty=.5)
    elif style == "march":  # drums and a low tune, for armies
        for i in range(steps):
            if i % 8 in (0, 3, 4, 6, 7):
                s.put(drum("snare"), t0 + i * STEP, .26 if i % 8 in (0, 4) else .12)
            if i % 4 == 0:
                s.put(drum("kick"), t0 + i * STEP, .6)
        s.bass(t0, t1, ["D", "D", "Cm", "Eb"], .4)
        s.notes("D4 . D4 Eb4 F#4 - Eb4 D4 | G4 - F#4 Eb4 D4 - A3 .", t0, t1, .15, duty=.5)
    elif style == "sad":
        s.put((tri(hz(38), d + .3) + .7 * tri(hz(45), d + .3)) * swell(d + .3, .2, .4), t0, .17)
        s.notes("A4 - - Bb4 A4 - G4 - | F#4 - - G4 Eb4 - D4 -", t0, t1, .3, voice=pluck, echo=.5, pan=.2)
        s.notes("A4 - - Bb4 A4 - G4 - | F#4 - - G4 Eb4 - D4 -", t0, t1, .06, duty=.5)
    elif style != "quiet":
        raise ValueError(f"no music style called {style}")


# ---------- putting it together ----------
def read_wav(path):
    with wave.open(str(path)) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float) / 32768
        if w.getnchannels() == 2:
            x = x.reshape(-1, 2).mean(axis=1)
        return x, w.getframerate()


def write_wav(path, x):
    x = np.repeat(x[:, None], 2, axis=1) if x.ndim == 1 else x
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())


def follow(x, up=0.03, down=0.28):
    """How loud the voice is right now, 0..1, a little ahead of time."""
    k = SR // 200
    e = np.sqrt(np.add.reduceat(x ** 2, np.arange(0, len(x), k)) / k)
    e = np.clip(e / (0.35 * np.percentile(e[e > 1e-4], 90)), 0, 1)
    out, v = np.zeros_like(e), 0.0
    for i, q in enumerate(e):
        v += (q - v) * (1 - math.exp(-1 / (200 * (up if q > v else down))))
        out[i] = v
    out = np.concatenate([out[10:], np.full(10, out[-1])])
    return np.interp(np.arange(len(x)), np.arange(len(out)) * k, out)


def make(out, total, starts, sections, hits, captions=(), music=0.34, effects=0.62, duck=0.36):
    out = Path(out)
    raw, rate = read_wav(out / "tts" / "voice.wav")
    lines = json.loads((out / "tts" / "timings.json").read_text(encoding="utf-8"))["lines"]
    assert set(lines) == set(starts), "every voice line needs a start"
    voice = np.zeros(n_(total))
    ends = []
    for k, v in lines.items():
        a, b = int(max(0, v["start"] - .03) * rate), int((v["end"] + .05) * rate)
        y = raw[a:b]
        y = np.interp(np.arange(int(len(y) * SR / rate)) * rate / SR, np.arange(len(y)), y)
        p = n_(starts[k]) - n_(v["start"] - a / rate)
        y = y[max(0, -p):]
        p = max(0, p)
        assert p + len(y) <= len(voice) + n_(.06), f"voice line {k} runs past the end"
        y = y[:len(voice) - p]
        voice[p:p + len(y)] += y
        ends.append((starts[k], starts[k] + v["end"] - v["start"], k))
    ends.sort()
    for (a0, a1, a), (b0, b1, b) in zip(ends, ends[1:]):
        assert b0 >= a1 - .02, f"voice lines {a} and {b} overlap: {a1:.2f} > {b0:.2f}"
    voice = norm(voice, .8)
    env = follow(voice)

    song = Song(total)
    for t0, t1, style in sections:
        part(song, t0, t1, style)
    fx = Song(total)
    for h in hits:
        t, name, g = h[:3]
        fx.put(FX[name](*(h[3] if len(h) > 3 else ())), t, g, h[4] if len(h) > 4 else 0.0)
    taken = [h[0] for h in hits]
    for t, kind, size in sorted(captions):
        if kind == "label":
            fx.put(typing(min(.46, .2 + size * .012), int(t * 10)), t, .1, -.2)
        elif kind == "plate" and not any(abs(t - q) < .05 for q in taken):
            fx.put(stamp(), t, .3 + .008 * size)
        elif kind in ("inset", "chip") and t > .05:
            fx.put(pop(1.0 if kind == "inset" else 1.5), t, .22 if kind == "inset" else .09)
    n = n_(total)
    wrap = lambda x: x[:n] + np.pad(x[n:], ((0, max(0, 2 * n - len(x))), (0, 0)))[:n]  # tails ring on into the start: the reel loops
    m = np.tanh(1.1 * wrap(song.x) * music * 1.6)
    e = wrap(fx.x) * effects
    mix = m * (1 - (1 - duck) * env)[:, None] + e * (1 - .45 * env)[:, None]
    mix = np.tanh(mix * .95) * .9
    write_wav(out / "voice.wav", voice)
    (out / "starts.json").write_text(json.dumps(starts))
    write_wav(out / "sfx.wav", mix)
    return dict(voice=voice, env=env, music=m, effects=e, mix=mix)


if __name__ == "__main__":  # self-check: every effect and every style makes a clean, audible sound
    for name, f in FX.items():
        y = f()
        assert np.isfinite(y).all() and .3 < np.max(np.abs(y)) <= 1.001, name
        assert abs(y[-1]) < .05, f"{name} ends with a click"
    for style in "drive groove bounce tense fail inside climb plod rise stars build heart riser crash hero sail march sad quiet".split():
        s = Song(3.2)
        part(s, 0, 3.2, style)
        assert np.isfinite(s.x).all() and (style == "quiet" or np.max(np.abs(s.x)) > .05), style
    f = np.abs(np.fft.rfft(pluck(74, .9)))
    assert abs(np.argmax(f) / .9 / hz(74) % 1) < .03 or abs(np.argmax(f) / .9 / hz(74) % 1) > .97, "string out of tune"
    print("sound ok")
