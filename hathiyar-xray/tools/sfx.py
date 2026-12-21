"""Build a sound-effects track for one episode from its resolved events.

Usage: python3 -I sfx.py <out_dir>   (reads events.json + timings.json, writes sfx.wav)
All sounds are synthesised here, so there is nothing to license.
"""
import json
import math
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

SR = 48000
rng = np.random.default_rng(7)


def t_axis(d):
    return np.arange(int(d * SR)) / SR


def band(x, lo=None, hi=None, order=2):
    """Smooth band-limit in the frequency domain (Butterworth-like magnitude)."""
    n = len(x)
    if n == 0:
        return x
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(n, 1 / SR)
    g = np.ones_like(f)
    if lo:
        g *= 1 / np.sqrt(1 + (lo / np.maximum(f, 1e-3)) ** (2 * order))
    if hi:
        g *= 1 / np.sqrt(1 + (f / hi) ** (2 * order))
    return np.fft.irfft(X * g, n)


def reverb(x, dur=0.9, mix=0.25, decay=0.35):
    ir_t = t_axis(dur)
    ir = rng.standard_normal(len(ir_t)) * np.exp(-ir_t / decay)
    ir = band(ir, 200, 6000)
    ir /= np.sqrt(np.sum(ir ** 2)) + 1e-9
    n = len(x) + len(ir)
    wet = np.fft.irfft(np.fft.rfft(x, n) * np.fft.rfft(ir, n), n)[: len(x) + len(ir) - 1]
    out = np.zeros(len(wet))
    out[: len(x)] += x * (1 - mix)
    out += wet * mix
    return out


def norm(x, peak=0.9):
    m = np.max(np.abs(x)) + 1e-9
    return x / m * peak


def bang(size=1.0):
    t = t_axis(1.4)
    crack = band(rng.standard_normal(len(t)), 300, 9000) * np.exp(-t / 0.035)
    f = 40 + 90 * np.exp(-t / 0.09)
    thump = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.2)
    tail = band(rng.standard_normal(len(t)), 80, 1400) * np.exp(-t / 0.45) * 0.35
    x = 0.8 * norm(crack) + 1.0 * norm(thump) + norm(tail) * 0.45
    return norm(reverb(x, 1.2, 0.3, 0.4)) * min(1.0, 0.85 * size)


def strike(strength=1.0):
    t = t_axis(0.5)
    click = band(rng.standard_normal(len(t)), 2500, 12000) * np.exp(-t / 0.004)
    ring = (np.sin(2 * np.pi * 3400 * t) * np.exp(-t / 0.035) * 0.35 + np.sin(2 * np.pi * 5150 * t) * np.exp(-t / 0.022) * 0.25)
    crackle = np.zeros(len(t))
    k = int(40 * strength)
    for _ in range(k):
        i = int(min(len(t) - 200, abs(rng.normal(0, 0.12)) * SR))
        crackle[i: i + 60] += rng.standard_normal(60) * np.exp(-np.arange(60) / 12) * rng.uniform(0.2, 1)
    crackle = band(crackle, 2500, 10000)
    x = norm(click) + ring + norm(crackle) * 0.5
    return norm(reverb(x, 0.5, 0.18, 0.15)) * (0.55 + 0.25 * strength)


def fwoosh(d=0.5, lo=300, hi=3500, gain=0.55):
    t = t_axis(d)
    env = np.minimum(t / 0.03, 1) * np.exp(-np.maximum(t - 0.03, 0) / (d / 3))
    return norm(band(rng.standard_normal(len(t)), lo, hi) * env) * gain


def whoosh(d=0.45, gain=0.35):
    t = t_axis(d)
    env = np.sin(np.pi * t / d) ** 2
    a = band(rng.standard_normal(len(t)), 500, 1500)
    b = band(rng.standard_normal(len(t)), 1500, 5000)
    u = t / d
    return norm((a * (1 - u) + b * u) * env) * gain


def boom(gain=0.6):
    t = t_axis(1.2)
    x = np.sin(2 * np.pi * 52 * t) * np.exp(-t / 0.38) + band(rng.standard_normal(len(t)), 60, 600) * np.exp(-t / 0.08) * 0.4
    return norm(reverb(x, 1.0, 0.3, 0.4)) * gain


def blip(gain=0.16):
    t = t_axis(0.12)
    x = (np.sin(2 * np.pi * 1480 * t) + 0.5 * np.sin(2 * np.pi * 2220 * t)) * np.exp(-t / 0.025)
    return norm(x) * gain


def rain(d, gain=0.16):
    t = t_axis(d)
    x = band(rng.standard_normal(len(t)), 900, 7000)
    drops = np.zeros(len(t))
    for _ in range(int(d * 60)):
        i = int(rng.uniform(0, max(1, len(t) - 400)))
        drops[i: i + 300] += np.sin(2 * np.pi * rng.uniform(2000, 4500) * np.arange(300) / SR) * np.exp(-np.arange(300) / 50) * rng.uniform(0.2, 1)
    env = np.minimum(1, np.minimum(t / 0.3, (d - t) / 0.3))
    return (norm(x) * 0.6 + norm(drops) * 0.5) * env * gain


def click(gain=0.45):
    """Short metal click: cocking a hammer, a ratchet tooth."""
    t = t_axis(0.18)
    x = band(rng.standard_normal(len(t)), 1800, 9000) * np.exp(-t / 0.006)
    x2 = np.sin(2 * np.pi * 2600 * t) * np.exp(-t / 0.02) * 0.3
    t2 = np.roll(x, int(0.045 * SR)) * 0.6
    t2[: int(0.045 * SR)] = 0
    return norm(x + x2 + t2) * gain


def tear(gain=0.5):
    """Paper being torn by teeth: crackly noise with a ragged envelope."""
    t = t_axis(0.35)
    x = band(rng.standard_normal(len(t)), 1200, 8000)
    mod = np.abs(band(rng.standard_normal(len(t)), 20, 160))
    mod = mod / (np.max(mod) + 1e-9)
    env = np.minimum(t / 0.02, 1) * np.exp(-t / 0.18)
    return norm(x * mod * env) * gain


def hit(gain=0.5):
    """Bullet hitting a board: short low thump plus a crack."""
    t = t_axis(0.3)
    f = 90 + 60 * np.exp(-t / 0.03)
    thump = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.07)
    crack = band(rng.standard_normal(len(t)), 300, 4000) * np.exp(-t / 0.012)
    return norm(norm(thump) + 0.7 * norm(crack)) * gain


def finite(v, lo, hi, dflt):
    """Clamp a number from events.json into [lo, hi]; anything else becomes dflt."""
    try:
        x = float(v)
    except (TypeError, ValueError):
        return dflt
    return min(hi, max(lo, x)) if math.isfinite(x) else dflt


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    out = Path(sys.argv[1])
    ev = json.loads((out / "events.json").read_text(encoding="utf-8"))
    dur = json.loads((out / "timings.json").read_text(encoding="utf-8"))["duration"]
    if not (isinstance(dur, (int, float)) and math.isfinite(dur) and 0 < dur <= 180):
        sys.exit("timings.json: duration must be between 0 and 180 s")
    if not isinstance(ev, list) or len(ev) > 2000:
        sys.exit("events.json must be a list of at most 2000 events")
    track = np.zeros(int((dur + 2) * SR))

    def put(x, at):
        i = int(max(0, at) * SR)
        j = min(len(track), i + len(x))
        if j > i:
            track[i:j] += x[: j - i]

    for e in ev:
        if not isinstance(e, dict):
            continue
        k, a = e.get("t"), finite(e.get("a"), -1, dur + 1, None)
        if a is None:
            continue
        if k == "muzzle":
            put(bang(finite(e.get("size"), 0.2, 2.0, 1.0)), a)
        elif k == "sparks":
            n = finite(e.get("n"), 1, 200, 24)
            put(strike(1.0 if n >= 20 else 0.3), a - 0.01)
        elif k == "flash":
            put(fwoosh(0.5), a)
        elif k in ("card", "endcard"):
            put(whoosh(0.45, 0.32), a - 0.1)
        elif k == "stamp":
            put(whoosh(0.4, 0.3), a - 0.12)
            put(boom(0.55), a + 0.05)
        elif k == "focus":
            put(blip(), a)
        elif k == "rain":
            put(rain(min(30.0, max(0.5, finite(e.get("b"), a, dur + 1, a + 3) - a + 0.3))), a)
        elif k == "travel":
            put(fwoosh(0.35, 800, 5000, 0.3), a)
        elif k == "draw":
            put(whoosh(0.6, 0.18), a)
        elif k == "sfx":
            name = e.get("id")
            if name == "click":
                put(click(), a)
            elif name == "hit":
                put(hit(), a)
            elif name == "tear":
                put(tear(), a)
            elif name == "whoosh":
                put(whoosh(0.45, 0.3), a - 0.1)
    track = track[: int(dur * SR)]
    peak = np.max(np.abs(track)) + 1e-9
    if peak > 0.98:
        track = track / peak * 0.98
    sf.write(out / "sfx.wav", track.astype(np.float32), SR)
    print("sfx ok", round(len(track) / SR, 2), "s, peak", round(float(np.max(np.abs(track))), 3))


main()
