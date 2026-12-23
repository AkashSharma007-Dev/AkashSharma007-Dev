"""Pixel-art drawing kit for the Hathiyar X-Ray reels.

Everything is drawn on a 270x480 canvas with hard edges, then enlarged 4x to 1080x1920.
An episode file (pixel/epNN.py) uses G to draw its shots and Reel to put them in order.
"""
import json
import math
import multiprocessing
import os
import random
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw

W, H, FPS, ZOOM = 270, 480, 30, 4
ROOT = Path(__file__).resolve().parent.parent


def rgb(c):
    return c if isinstance(c, tuple) else (int(c[1:3], 16), int(c[3:5], 16), int(c[5:7], 16))


# Colour ramps, darkest first. Index 0 is the outline colour of the material.
STEEL = ["#12142a", "#2a3355", "#465680", "#6e86ad", "#a5bdd6", "#e4f1f7"]
BLUED = ["#0a0c1c", "#171d38", "#27325a", "#3c4d80", "#6079ad", "#a4bfe0"]
BRASS = ["#2b1306", "#62330d", "#a35f14", "#dd9527", "#fbcb4b", "#fff2ae"]
COPPER = ["#2c0f0b", "#662618", "#a2452a", "#d97443", "#f7a56c", "#ffd9ae"]
LEAD = ["#14161f", "#31364a", "#525a70", "#7a8499", "#a9b3c2", "#dfe6ec"]
WOOD = ["#1f0d0a", "#4b2315", "#7c4120", "#ad652f", "#d78f4b", "#f3c078"]
CLAY = ["#2e0d0b", "#702818", "#ad4629", "#db6d3d", "#f59b5e", "#ffcd97"]
CUT = ["#2a0613", "#6f0f22", "#b01c2e", "#dd3b3a", "#ff7a5c", "#ffc09a"]   # painted faces of a cutaway
FIRE = ["#4a0a14", "#a3161d", "#e2401f", "#fb8b1e", "#ffd23f", "#fff7b8", "#ffffff"]
SMOKE = ["#23273b", "#454c66", "#727b94", "#a5adbf", "#d5dae4", "#ffffff"]
SKIN = ["#3a1512", "#7c3a26", "#b2633c", "#d98d58", "#f0b57e", "#ffd9ab"]
WATER = ["#0c2a55", "#155a9c", "#2a92d6", "#5fc6f2", "#b5ecff", "#ffffff"]
NIGHT = ["#070a1a", "#0d1330", "#151e48", "#1f2c63", "#2f4186", "#4a62b0"]
WHITE, BLACK, YELLOW, RED, GREEN, CYAN = "#ffffff", "#05060d", "#ffd23f", "#d3202b", "#1f9d55", "#9ff3ec"
CREAM = "#fff3c9"


# ---------- small maths helpers ----------
def clamp(v, a=0.0, b=1.0):
    return a if v < a else b if v > b else v


def lerp(a, b, u):
    return a + (b - a) * u


def ease(u):
    """Smooth start and stop."""
    u = clamp(u)
    return u * u * (3 - 2 * u)


def ease_out(u):
    return 1 - (1 - clamp(u)) ** 3


def ease_in(u):
    return clamp(u) ** 3


def seg(t, a, b):
    """0 before a, 1 after b, straight line between."""
    return clamp((t - a) / (b - a)) if b > a else float(t >= a)


def pulse(t, a, b, soft=0.12):
    """1 between a and b, with soft edges."""
    return min(seg(t, a, a + soft), 1 - seg(t, b - soft, b))


@lru_cache(None)
def rnd(seed, n):
    r = random.Random(seed)
    return tuple(r.random() for _ in range(n))


def noise(x, seed=0):
    """Smooth 1-D noise in -1..1, cheap and repeatable."""
    s = seed * 12.9898
    return (math.sin(x * 1.0 + s) + math.sin(x * 2.17 + s * 1.7) * 0.6 + math.sin(x * 4.31 + s * 2.3) * 0.35) / 1.95


def oval(x, y, rx, ry=None, n=30, a0=0, a1=360):
    ry = rx if ry is None else ry
    k = n if a1 - a0 < 360 else n - 1
    return [(x + rx * math.cos(math.radians(lerp(a0, a1, i / k if a1 - a0 < 360 else i / n))),
             y + ry * math.sin(math.radians(lerp(a0, a1, i / k if a1 - a0 < 360 else i / n)))) for i in range(k + 1)]


def box(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def rbox(x0, y0, x1, y1, r):
    r = min(r, (x1 - x0) / 2, (y1 - y0) / 2)
    out = []
    for cx, cy, a in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        out += [(cx + r * math.cos(math.radians(a + d)), cy + r * math.sin(math.radians(a + d))) for d in (0, 30, 60, 90)]
    return out


def curve(pts, n=8, closed=False):
    """Smooth line through the given points (Catmull-Rom)."""
    p = list(pts)
    q = [p[-1]] + p + p[:2] if closed else [p[0]] + p + [p[-1]]
    out = []
    for i in range(1, len(q) - 2):
        a, b, c, d = q[i - 1], q[i], q[i + 1], q[i + 2]
        for j in range(n):
            u = j / n
            out.append(tuple(0.5 * (2 * b[k] + (c[k] - a[k]) * u + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * u * u
                                    + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * u ** 3) for k in (0, 1)))
    if not closed:
        out.append(p[-1])
    return out


# ---------- dithered fills ----------
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16.0


@lru_cache(256)
def dither(w, h, colors, axis="y", power=1.0):
    """Picture of w x h that steps through the colours with a dithered edge between them."""
    yy, xx = np.mgrid[0:h, 0:w]
    if axis == "y":
        v = yy / max(1, h - 1)
    elif axis == "x":
        v = xx / max(1, w - 1)
    else:  # radial, 0 in the middle
        v = np.clip(np.hypot((xx - w / 2) / (w / 2), (yy - h / 2) / (h / 2)), 0, 1)
    v = v ** power * (len(colors) - 1)
    b = BAYER[yy % 4, xx % 4]
    idx = np.clip(np.floor(v + b * 0.98), 0, len(colors) - 1).astype(int)
    pal = np.array([rgb(c) for c in colors], dtype=np.uint8)
    return Image.fromarray(pal[idx], "RGB")


# ---------- text ----------
_F = {
    "A": "01110 10001 10001 11111 10001 10001 10001", "B": "11110 10001 10001 11110 10001 10001 11110",
    "C": "01110 10001 10000 10000 10000 10001 01110", "D": "11110 10001 10001 10001 10001 10001 11110",
    "E": "11111 10000 10000 11110 10000 10000 11111", "F": "11111 10000 10000 11110 10000 10000 10000",
    "G": "01110 10001 10000 10111 10001 10001 01110", "H": "10001 10001 10001 11111 10001 10001 10001",
    "I": "111 010 010 010 010 010 111", "J": "00111 00010 00010 00010 00010 10010 01100",
    "K": "10001 10010 10100 11000 10100 10010 10001", "L": "10000 10000 10000 10000 10000 10000 11111",
    "M": "10001 11011 10101 10101 10001 10001 10001", "N": "10001 11001 11001 10101 10011 10011 10001",
    "O": "01110 10001 10001 10001 10001 10001 01110", "P": "11110 10001 10001 11110 10000 10000 10000",
    "Q": "01110 10001 10001 10001 10101 10010 01101", "R": "11110 10001 10001 11110 10100 10010 10001",
    "S": "01111 10000 10000 01110 00001 00001 11110", "T": "11111 00100 00100 00100 00100 00100 00100",
    "U": "10001 10001 10001 10001 10001 10001 01110", "V": "10001 10001 10001 10001 10001 01010 00100",
    "W": "10001 10001 10001 10101 10101 11011 10001", "X": "10001 10001 01010 00100 01010 10001 10001",
    "Y": "10001 10001 01010 00100 00100 00100 00100", "Z": "11111 00001 00010 00100 01000 10000 11111",
    "0": "01110 10001 10011 10101 11001 10001 01110", "1": "00100 01100 00100 00100 00100 00100 01110",
    "2": "01110 10001 00001 00110 01000 10000 11111", "3": "11110 00001 00001 01110 00001 00001 11110",
    "4": "00010 00110 01010 10010 11111 00010 00010", "5": "11111 10000 11110 00001 00001 10001 01110",
    "6": "01110 10000 10000 11110 10001 10001 01110", "7": "11111 00001 00010 00100 01000 01000 01000",
    "8": "01110 10001 10001 01110 10001 10001 01110", "9": "01110 10001 10001 01111 00001 00001 01110",
    " ": "000 000 000 000 000 000 000", ".": "0 0 0 0 0 0 1", ",": "00 00 00 00 01 01 10", "!": "1 1 1 1 1 0 1",
    "?": "01110 10001 00001 00110 00100 00000 00100", ":": "0 1 0 0 0 1 0", "-": "000 000 000 111 000 000 000",
    "+": "00000 00100 00100 11111 00100 00100 00000", "/": "00001 00010 00010 00100 01000 01000 10000",
    "'": "1 1 0 0 0 0 0", "%": "11001 11010 00010 00100 01000 01011 10011", "=": "0000 0000 1111 0000 1111 0000 0000",
    ">": "1000 0100 0010 0001 0010 0100 1000", "(": "01 10 10 10 10 10 01", ")": "10 01 01 01 01 01 10",
    "*": "00000 10001 01010 00100 01010 10001 00000", "~": "00000 00000 01001 10110 00000 00000 00000",
}


@lru_cache(None)
def latin(text, scale=1):
    """Mask of capital letters and digits in the 5x7 pixel font."""
    g = [[[int(c) for c in row] for row in _F[ch].split()] for ch in text.upper()]
    w = sum(len(x[0]) + 1 for x in g) - 1 if g else 1
    m = Image.new("L", (max(1, w), 7), 0)
    x = 0
    for q in g:
        for j, row in enumerate(q):
            for i, on in enumerate(row):
                if on:
                    m.putpixel((x + i, j), 255)
        x += len(q[0]) + 1
    return m.resize((m.width * scale, 7 * scale), Image.NEAREST) if scale > 1 else m


class Log:
    """When each caption or plate appears: (time, kind, letters). The sound file uses it for ticks and pops."""
    now, seen, tight = 0.0, set(), {}

    @classmethod
    def add(cls, t, kind, n=0):
        cls.seen.add((round(cls.now - t, 2), kind, n))

    @classmethod
    def box(cls, text, x0, y0, x1, y1):
        """Keep the words clear of the screen edges and of the Instagram buttons."""
        if x0 < 6 or x1 > (244 if y1 > 270 else 264) or y0 < 48 or y1 > 402:
            cls.tight.setdefault(text, (round(cls.now, 1), int(x0), int(y0), int(x1), int(y1)))


class Hindi:
    """Hindi text masks. The browser shapes the letters once (pixel/text.js) and the result is kept in a file."""
    cache, missing, path = {}, {}, None

    @classmethod
    def load(cls, path):
        cls.path = Path(path)
        if cls.path.is_file():
            cls.cache = json.loads(cls.path.read_text(encoding="utf-8"))

    @classmethod
    def mask(cls, text, size, weight=700, font="Mukta"):
        key = f"{weight} {size}px {font}|{text}"
        got = cls.cache.get(key)
        if got is None:
            cls.missing[key] = {"text": text, "font": f"{weight} {size}px {font}", "cut": 0.42 if size < 22 else 0.5}
            return Image.new("L", (max(1, int(len(text) * size * 0.45)), size), 0), size
        return _mask(key, got["w"], got["h"], "".join(got["rows"])), got["base"]

    @classmethod
    def make_missing(cls):
        """Draw every text that was asked for and not found. Returns how many were made."""
        if not cls.missing:
            return 0
        n, src = len(cls.missing), cls.path.with_suffix(".in.json")
        src.write_text(json.dumps(cls.missing, ensure_ascii=False), encoding="utf-8")
        new = cls.path.with_suffix(".new.json")
        env = dict(os.environ, PLAYWRIGHT_BROWSERS_PATH=os.environ.get("PLAYWRIGHT_BROWSERS_PATH", "0"))
        subprocess.run(["node", str(ROOT / "pixel" / "text.js"), str(src), str(new)], check=True, cwd=ROOT, env=env,
                       stdout=subprocess.DEVNULL)
        cls.cache.update(json.loads(new.read_text(encoding="utf-8")))
        cls.path.write_text(json.dumps(cls.cache, ensure_ascii=False), encoding="utf-8")
        src.unlink()
        new.unlink()
        cls.missing.clear()
        return n


@lru_cache(None)
def _mask(key, w, h, bits):
    m = Image.new("L", (w, h))
    m.putdata([255 if b == "1" else 0 for b in bits])
    return m


def text_mask(text, size=None, weight=700, font="Mukta"):
    """Pixel-font mask for capitals (size = 1, 2, 3...), browser-shaped mask for anything in Devanagari."""
    if any("\u0900" <= c <= "\u097f" for c in text):
        return Hindi.mask(text, size or 15, weight, font)[0]
    return latin(text, size or 1)


# ---------- canvas ----------
class G:
    """A 270x480 picture with a camera. Shapes are given in world units; the camera moves, zooms and turns them."""

    def __init__(self, bg="#000000", size=(W, H)):
        self.size = size
        self.im = Image.new("RGB", size, rgb(bg))
        self.d = ImageDraw.Draw(self.im)
        self.m = (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)

    # camera -------------------------------------------------
    def cam(self, x, y, s=1.0, rot=0.0):
        """Put world point (x, y) in the middle of the screen at zoom s."""
        c, n = math.cos(math.radians(rot)) * s, math.sin(math.radians(rot)) * s
        self.m = (c, -n, n, c, self.size[0] / 2 - c * x + n * y, self.size[1] / 2 - n * x - c * y)

    @contextmanager
    def at(self, x, y, s=1.0, rot=0.0, sx=1.0):
        """Draw a part with its own origin, size and angle. sx squeezes it sideways (-1 mirrors it)."""
        old = self.m
        a, b, c, d, e, f = old
        k, n = math.cos(math.radians(rot)) * s, math.sin(math.radians(rot)) * s
        self.m = ((a * k + b * n) * sx, -a * n + b * k, (c * k + d * n) * sx, -c * n + d * k, a * x + b * y + e, c * x + d * y + f)
        yield
        self.m = old

    def p(self, x, y):
        a, b, c, d, e, f = self.m
        return a * x + b * y + e, c * x + d * y + f

    def ps(self, pts):
        a, b, c, d, e, f = self.m
        return [(a * x + b * y + e, c * x + d * y + f) for x, y in pts]

    @property
    def s(self):
        a, b, c, d, _, _ = self.m
        return math.sqrt(abs(a * d - b * c))

    def w(self, w):
        return max(1, int(round(w * self.s)))

    # shapes -------------------------------------------------
    def poly(self, pts, fill=None, line=None, lw=1):
        q = self.ps(pts)
        if fill:
            self.d.polygon(q, fill=rgb(fill))
        if line:
            self.d.line(q + [q[0], q[1]], fill=rgb(line), width=self.w(lw), joint="curve")

    def line(self, pts, col, w=1, raw=False):
        q = self.ps(pts)
        k = w if raw else self.w(w)
        self.d.line(q, fill=rgb(col), width=k, joint="curve")
        if k > 3:
            for x, y in (q[0], q[-1]):
                self.d.ellipse([x - k / 2 + 0.5, y - k / 2 + 0.5, x + k / 2 - 0.5, y + k / 2 - 0.5], fill=rgb(col))

    def disc(self, x, y, r, fill=None, line=None, lw=1, ry=None):
        self.poly(oval(x, y, r, ry), fill, line, lw)

    def dot(self, x, y, col, k=1):
        px, py = self.p(x, y)
        self.d.rectangle([int(px), int(py), int(px) + k - 1, int(py) + k - 1], fill=rgb(col))

    def _region(self, q, pad=0):
        xs, ys = [a for a, _ in q], [b for _, b in q]
        x0, y0 = max(0, int(min(xs)) - pad), max(0, int(min(ys)) - pad)
        x1, y1 = min(self.size[0], int(max(xs)) + 2 + pad), min(self.size[1], int(max(ys)) + 2 + pad)
        if x1 <= x0 or y1 <= y0:
            return None
        m = Image.new("L", (x1 - x0, y1 - y0), 0)
        ImageDraw.Draw(m).polygon([(a - x0, b - y0) for a, b in q], fill=255)
        return m, x0, y0

    def solid(self, pts, ramp, hi=2.0, lo=3.0, line=True, base=3, lw=1.0, light=(-1, -1)):
        """A shaded solid: light edge on the top left, dark edge on the bottom right, dark outline."""
        q = self.ps(pts)
        got = self._region(q)
        if got:
            m, x0, y0 = got
            self.im.paste(rgb(ramp[base]), (x0, y0), m)
            k = self.s
            for off, col in ((lo, ramp[base - 1]), (-hi, ramp[min(5, base + 1)])):
                dx, dy = int(round(light[0] * off * k)), int(round(light[1] * off * k))
                if dx or dy:
                    sh = Image.new("L", m.size, 0)
                    sh.paste(m, (dx, dy))
                    self.im.paste(rgb(col), (x0, y0), ImageChops.subtract(m, sh))
        if line:
            self.d.line(q + [q[0], q[1]], fill=rgb(ramp[0]), width=self.w(lw), joint="curve")

    def tex(self, pts, pic, ox=0, oy=0):
        """Fill a shape with a picture fixed to the screen at (ox, oy)."""
        got = self._region(self.ps(pts))
        if got:
            m, x0, y0 = got
            tile = Image.new("RGB", m.size)
            tile.paste(pic, (int(ox) - x0, int(oy) - y0))
            self.im.paste(tile, (x0, y0), m)

    def hatch(self, pts, base, line, gap=7, slant=1, shift=0.0, lw=1):
        """The striped look of a cut face in an engineering drawing."""
        q = self.ps(pts)
        got = self._region(q)
        if not got:
            return
        m, x0, y0 = got
        t = Image.new("RGB", m.size, rgb(base))
        d = ImageDraw.Draw(t)
        g = max(3, gap * self.s)
        off = (shift * self.s - y0 - slant * x0) % g
        for i in range(-int(m.height / g) - 3, int((m.width + m.height) / g) + 3):
            c = i * g + off
            d.line([(-2, c + 2 * slant), (m.width + 2, c - (m.width + 2) * slant)] if slant > 0 else
                   [(-2, c - m.width - 2), (m.width + 2, c + 2)], fill=rgb(line), width=self.w(lw))
        self.im.paste(t, (x0, y0), m)

    def sky(self, colors, y0=0, y1=None, power=1.0):
        """Dithered background, screen-fixed."""
        y1 = self.size[1] if y1 is None else y1
        y0, y1 = int(y0), int(y1)
        if y1 > y0:
            self.im.paste(dither(self.size[0], y1 - y0, tuple(colors), "y", power), (0, y0))

    @contextmanager
    def clip(self, pts, invert=False):
        """Whatever is drawn inside the block shows only within the shape."""
        keep = self.im.copy()
        yield
        m = Image.new("L", self.size, 255 if invert else 0)
        ImageDraw.Draw(m).polygon(self.ps(pts), fill=0 if invert else 255)
        keep.paste(self.im, (0, 0), m)
        self.im.paste(keep)

    def tint(self, col, a):
        """Blend the whole picture towards a colour (flash, fade, night)."""
        if a > 0.01:
            self.im.paste(Image.blend(self.im, Image.new("RGB", self.size, rgb(col)), clamp(a)))

    # text on the picture ------------------------------------
    def stamp_mask(self, m, x, y, col, shadow=None):
        x, y = int(round(x)), int(round(y))
        if shadow:
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, 1), (1, -1), (-1, -1), (1, 2), (0, 2)):
                self.im.paste(rgb(shadow), (x + dx, y + dy), m)
        self.im.paste(rgb(col), (x, y), m)

    def text(self, x, y, s, col=WHITE, size=None, align="l", shadow=None, weight=700, font="Mukta"):
        m = text_mask(s, size, weight, font)
        x -= m.width / 2 if align == "c" else m.width if align == "r" else 0
        self.stamp_mask(m, x, y, col, shadow)
        return m.width


# ---------- round things seen from the side ----------
ROUND = ((0, .07, 1), (.07, .2, 2), (.2, .34, 3), (.34, .44, 5), (.44, .6, 4), (.6, .78, 3), (.78, .92, 2), (.92, 1, 1))


def turned(g, prof, ramp, bands=ROUND, line=True, lw=1.4):
    """A lathe-turned part standing upright. prof = [(y, radius), ...] from top to bottom, axis at x = 0."""
    for a, b, k in bands:
        g.poly([(lerp(-r, r, a), y) for y, r in prof] + [(lerp(-r, r, b), y) for y, r in reversed(prof)], ramp[k])
    if line:
        g.poly([(-r, y) for y, r in prof] + [(r, y) for y, r in reversed(prof)], None, ramp[0], lw)


def radius_at(prof, y):
    for (y0, r0), (y1, r1) in zip(prof, prof[1:]):
        if y0 <= y <= y1:
            return lerp(r0, r1, (y - y0) / max(1e-6, y1 - y0))
    return prof[0][1] if y < prof[0][0] else prof[-1][1]


def spiral(g, prof, y0, y1, turn, n, width, twist, col, edge=None, far=False, step=5):
    """Grooves that wind round a turned part. turn and width in degrees, twist in degrees per unit of height.
    far=False draws the side facing us; far=True the back wall, as seen inside a cut-open tube."""
    k = max(2, int((y1 - y0) / step))
    for i in range(n):
        a0 = turn + i * 360 / n
        strip = []
        for j in range(k + 1):
            y = lerp(y0, y1, j / k)
            a = a0 + twist * y
            c0, c1 = math.cos(math.radians(a)), math.cos(math.radians(a + width))
            if (c0 > 0.02 and c1 > 0.02) if not far else (c0 < -0.02 and c1 < -0.02):
                r = radius_at(prof, y)
                strip.append((r * math.sin(math.radians(a)), r * math.sin(math.radians(a + width)), y))
            else:
                if len(strip) > 1:
                    _strip(g, strip, col, edge)
                strip = []
        if len(strip) > 1:
            _strip(g, strip, col, edge)


def _strip(g, strip, col, edge):
    g.poly([(a, y) for a, _, y in strip] + [(b, y) for _, b, y in reversed(strip)], col)
    if edge:
        g.line([(b, y) for _, b, y in strip], edge, 1, raw=True)


# ---------- captions, chips and plates (screen space) ----------
def chip(g, t, text, color=CYAN, x=13, y=54):
    """Small time or place tag at the top left."""
    if t < 0:
        return
    Log.add(t, "chip")
    m = text_mask(text, 13 if any("\u0900" <= c <= "\u097f" for c in text) else 1)
    w, h = m.width + 13, m.height + (4 if m.height > 9 else 8)
    k = ease_out(t / 0.15)
    Log.box(text, x, y, x + w, y + h)
    x = int(lerp(-w, x, k))
    g.d.rectangle([x - 1, y - 1, x + w, y + h], fill=rgb(BLACK))
    g.d.rectangle([x, y, x + w - 1, y + h - 1], fill=rgb("#16202f"))
    g.d.rectangle([x, y, x + 2, y + h - 1], fill=rgb(color))
    g.stamp_mask(m, x + 7, y + (h - m.height) // 2, color)


def label(g, t, hi, en, x=13, y=80, to=None, color=YELLOW, hold=99, size=15, side="l"):
    """Two-line caption that types itself, with a line to the part it names. `to` is a screen point."""
    if t < 0 or t > hold:
        return
    Log.add(t, "label", len(en))
    a, b = text_mask(hi, size), text_mask(en, 1)
    wa = max(1, int(a.width * clamp(t / 0.28)))
    wb = max(0, int(b.width * clamp((t - 0.18) / 0.3)))
    w = max(a.width, b.width)
    if side == "r":
        x = W - 13 - w
    Log.box(hi, x - 3, y - 1, x + w + 2, y + a.height + 10)
    if to and t > 0.12:
        k = ease_out((t - 0.12) / 0.2)
        x0, y0 = x + min(w * 0.6, 60), y + a.height + 13
        if to[1] < y:
            y0 = y - 2
        x1, y1 = lerp(x0, to[0], k), lerp(y0, to[1], k)
        g.d.line([(x0, y0), (x1, y1)], fill=rgb(BLACK), width=3)
        g.d.line([(x0, y0), (x1, y1)], fill=rgb(WHITE), width=1)
        g.d.rectangle([x1 - 2, y1 - 2, x1 + 2, y1 + 2], fill=rgb(BLACK))
        g.d.rectangle([x1 - 1, y1 - 1, x1 + 1, y1 + 1], fill=rgb(WHITE))
    g.d.rectangle([x - 3, y - 1, x + wa + 2, y + a.height], fill=rgb(BLACK))
    g.im.paste(rgb(WHITE), (int(x), int(y)), a.crop((0, 0, wa, a.height)))
    if wb:
        yb = y + a.height + 2
        g.d.rectangle([x - 3, yb - 1, x + wb + 2, yb + 8], fill=rgb(BLACK))
        g.im.paste(rgb(color), (int(x), int(yb)), b.crop((0, 0, wb, 7)))


def plate(g, t, text, cx=W / 2, cy=120, size=30, bg=RED, fg=CREAM, sub=None, hold=99, shake=True, weight=800, font="Baloo2"):
    """Big impact word on a coloured plate. It pops in, shakes and settles."""
    if t < 0 or t > hold:
        return
    Log.add(t, "plate", size)
    m = text_mask(text, size, weight, font)
    s = text_mask(sub, 1) if sub else None
    pw = max(m.width, s.width if s else 0) + 18
    ph = m.height + 10 + (s.height + 5 if s else 0)
    im = Image.new("RGB", (pw + 6, ph + 6), rgb(BLACK))
    d = ImageDraw.Draw(im)
    d.rectangle([3, 3, pw + 2, ph + 2], fill=rgb(bg))
    d.line([(3, 3), (pw + 2, 3)], fill=tuple(min(255, c + 45) for c in rgb(bg)))
    d.line([(3, ph + 2), (pw + 2, ph + 2)], fill=tuple(int(c * 0.6) for c in rgb(bg)))
    im.paste(rgb(fg), ((im.width - m.width) // 2, 8), m)
    if s:
        im.paste(rgb(BLACK if bg in (YELLOW, WHITE) else YELLOW), ((im.width - s.width) // 2, 11 + m.height), s)
    Log.box(text, cx - im.width / 2, cy - im.height / 2, cx + im.width / 2, cy + im.height / 2)
    z = 1.35 if t < 0.034 else 1.15 if t < 0.067 else 0.94 if t < 0.1 else 1.0
    if z != 1.0:
        im = im.resize((int(im.width * z), int(im.height * z)), Image.NEAREST)
    if shake and t < 0.3:
        cx += (1 if int(t * 30) % 2 else -1) * (3 if t < 0.15 else 1)
    g.im.paste(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


def inset(g, pic, x, y, w, h, t=9, border=WHITE):
    """Small picture in a frame, for what is happening somewhere else at the same time."""
    if t < 0:
        return
    Log.add(t, "inset")
    k = ease_out(t / 0.12)
    ww, hh = max(2, int(w * k)), max(2, int(h * k))
    p = pic.resize((ww, hh), Image.NEAREST) if pic.size != (ww, hh) else pic
    x0, y0 = int(x + (w - ww) / 2), int(y + (h - hh) / 2)
    g.d.rectangle([x0 - 2, y0 - 2, x0 + ww + 1, y0 + hh + 1], fill=rgb(BLACK))
    g.d.rectangle([x0 - 1, y0 - 1, x0 + ww, y0 + hh], fill=rgb(border))
    g.im.paste(p, (x0, y0))


def indian(n):
    """300000 -> 3,00,000"""
    s = str(int(n))
    if len(s) <= 3:
        return s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:])
        head = head[:-2]
    return ",".join(([head] if head else []) + parts + [tail])


# ---------- effects ----------
def burst(g, x, y, t, r=22, n=10, col=WHITE, life=0.28, seed=1, w=1.6):
    """Short lines flying out of a hit."""
    if 0 <= t < life:
        u = t / life
        for i in range(n):
            a = (i + rnd(seed, n)[i] * 0.7) * 2 * math.pi / n
            r0, r1 = r * (0.35 + 0.65 * u), r * (0.55 + 0.65 * min(1, u * 1.6)) * (1.0 if u < 0.6 else 1.05)
            if r1 > r0:
                g.line([(x + r0 * math.cos(a), y + r0 * math.sin(a)), (x + r1 * math.cos(a), y + r1 * math.sin(a))], col, w)


def rings(g, x, y, t, r=26, col="#ff4a3d", n=3, speed=1.3):
    """Rings that spread out from a point, again and again."""
    if t >= 0:
        for i in range(n):
            u = (t * speed + i / n) % 1
            g.poly(oval(x, y, max(1, r * u)), None, col, 1.6 * (1 - u) + 0.4)


def sparks(g, x, y, t, n=16, speed=120, life=0.45, seed=3, grav=260, cols=(6, 5, 4, 3), spread=360, aim=0):
    """Hot bits thrown from a point."""
    if 0 <= t < life:
        r = rnd(seed, n * 3)
        for i in range(n):
            a = math.radians(aim + (r[i * 3] - 0.5) * spread)
            v = speed * (0.35 + 0.65 * r[i * 3 + 1])
            ll = life * (0.5 + 0.5 * r[i * 3 + 2])
            if t < ll:
                px, py = x + v * math.cos(a) * t, y + v * math.sin(a) * t + grav * t * t / 2
                qx, qy = x + v * math.cos(a) * max(0, t - 0.03), y + v * math.sin(a) * max(0, t - 0.03) + grav * max(0, t - 0.03) ** 2 / 2
                g.line([(qx, qy), (px, py)], FIRE[cols[min(3, int(4 * t / ll))]], 1.4)


def puff(g, x, y, r, tone=0, outline=False):
    """One cartoon smoke ball."""
    if r > 0.8:
        c = SMOKE
        g.disc(x, y, r, c[max(0, 2 - tone)], c[0] if outline else None)
        g.disc(x - r * 0.12, y - r * 0.14, r * 0.82, c[3 - tone])
        g.disc(x - r * 0.28, y - r * 0.32, r * 0.46, c[4 - tone])


def smoke(g, x, y, t, n=12, r=16, spread=40, rise=26, life=1.3, seed=5, aim=-90, cone=360, tone=0):
    """A cloud that swells, drifts and shrinks away."""
    if 0 <= t < life:
        q = rnd(seed, n * 4)
        for i in range(n):
            ll = life * (0.6 + 0.4 * q[i * 4])
            if t < ll:
                u = t / ll
                a = math.radians(aim + (q[i * 4 + 1] - 0.5) * cone)
                dist = spread * ease_out(u * 1.5) * (0.25 + 0.75 * q[i * 4 + 2])
                rr = r * (0.5 + 0.7 * q[i * 4 + 3]) * (ease_out(u * 4) if u < 0.4 else 1 - ease((u - 0.4) / 0.6))
                puff(g, x + dist * math.cos(a), y + dist * math.sin(a) - rise * u, rr, tone)


def blast(g, x, y, t, r=34, aim=-90, seed=2):
    """Muzzle flash: a spiky star in four fire colours."""
    if 0 <= t < 0.13:
        k = 1.0 if t < 0.05 else 0.75 if t < 0.09 else 0.4
        q = rnd(seed, 26)
        for col, z in ((FIRE[2], 1.0), (FIRE[3], 0.8), (FIRE[4], 0.6), (FIRE[6], 0.36)):
            pts = []
            for i in range(26):
                a = math.radians(aim) + i * math.pi / 13
                front = 1 + 0.9 * max(0, math.cos(a - math.radians(aim))) ** 3
                rr = r * k * z * front * (1.0 if i % 2 == 0 else 0.45) * (0.8 + 0.4 * q[i])
                pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
            g.poly(pts, col)


def flames(g, cx, top, hw, bottom, t, seed=0, lick=16):
    """Fire filling a tube from `bottom` up to about `top`."""
    n = 14
    for col, dy, k, a in ((FIRE[1], 0, 1.0, 1.0), (FIRE[2], 7, 0.97, 1.0), (FIRE[3], 17, 0.86, 1.1), (FIRE[4], 30, 0.68, 1.2), (FIRE[6], 48, 0.42, 1.3)):
        pts = [(cx - hw * k, bottom)]
        for i in range(n + 1):
            x = -1 + 2 * i / n
            tongue = (0.5 + 0.5 * math.sin(i * 2.1 + t * 21 + dy)) * lick * a + noise(i * 0.9 + t * 13, seed + dy) * lick * 0.6
            pts.append((cx + hw * k * x, min(bottom, top + dy + lick * 0.8 - tongue + abs(x) ** 3 * 10)))
        pts.append((cx + hw * k, bottom))
        g.poly(pts, col)


def streaks(g, t, col, n=26, speed=900, seed=9, length=60, up=True, lanes=None, w=1):
    """Speed lines rushing past, screen space."""
    q = rnd(seed, n * 3)
    for i in range(n):
        x = q[i * 3] * W if lanes is None else lanes[0] + q[i * 3] * (lanes[1] - lanes[0])
        ln = length * (0.4 + 0.9 * q[i * 3 + 1])
        y = (q[i * 3 + 2] * (H + ln) + t * speed * (0.6 + 0.6 * q[i * 3 + 1])) % (H + ln) - ln
        if not up:
            y = H - y - ln
        g.d.line([(x, y), (x, y + ln)], fill=rgb(col), width=w)


def zoom(im, cx, cy, s):
    """Blow the finished picture up around a point, so the pixels get chunky (used to dive into a detail)."""
    if s < 1.12:  # smaller steps only make the dither pattern flicker
        return im
    w, h = im.width / s, im.height / s
    x0, y0 = clamp(cx - w / 2, 0, im.width - w), clamp(cy - h / 2, 0, im.height - h)
    return im.resize(im.size, Image.NEAREST, box=(x0, y0, x0 + w, y0 + h))


def shift(im, dx, dy, bg=BLACK):
    """Slide the finished picture (screen shake, whip pan)."""
    dx, dy = int(round(dx)), int(round(dy))
    if not (dx or dy):
        return im
    out = Image.new("RGB", im.size, rgb(bg))
    # repeat the edge rows, so a shake never shows a gap
    out.paste(im, (0, 0))
    out.paste(im, (dx, dy))
    return out


# ---------- the reel ----------
class Reel:
    """Shots in order. Each shot is (start, end, draw) and draw(t, u, T) returns a finished 270x480 picture."""

    def __init__(self, out, duration):
        self.out, self.duration, self.shots, self.kicks, self.flashes = Path(out), duration, [], [], []

    def shot(self, a, b, fn):
        self.shots.append((a, b, fn))

    def kick(self, t, amp=5, life=0.3):
        """Shake the screen at time t."""
        self.kicks.append((t, amp, life))

    def flash(self, t, life=0.12, col=WHITE, a=0.85):
        self.flashes.append((t, life, col, a))

    def frame(self, T):
        Log.now = T
        for a, b, fn in reversed(self.shots):
            if a <= T < b:
                im = fn(T - a, (T - a) / (b - a), T)
                break
        else:
            im = Image.new("RGB", (W, H))
        dx = dy = 0
        for t, amp, life in self.kicks:
            if 0 <= T - t < life:
                k = amp * (1 - (T - t) / life)
                i = int((T - t) * FPS)
                dx += k * (1, -1, 0.6, -0.8, 1, -0.4)[i % 6]
                dy += k * (-0.7, 0.9, -1, 0.4, 0.8, -0.6)[i % 6]
        im = shift(im, dx, dy)
        for t, life, col, a in self.flashes:
            if 0 <= T - t < life:
                im = Image.blend(im, Image.new("RGB", (W, H), rgb(col)), a * (1 - (T - t) / life))
        return im

    # output -------------------------------------------------
    def prepare(self):
        """Walk through the reel once to find every Hindi text, then have the browser draw them."""
        for i in range(int(self.duration * 10)):
            self.frame(i / 10)
        return Hindi.make_missing()

    def stills(self, times, path, cols=6, scale=1):
        ims = [self.frame(min(t, self.duration - 0.001)) for t in times]
        rows = math.ceil(len(ims) / cols)
        w, h = W * scale, H * scale
        sheet = Image.new("RGB", (cols * (w + 4), rows * (h + 4)), (255, 0, 255))
        for i, im in enumerate(ims):
            sheet.paste(im.resize((w, h), Image.NEAREST), ((i % cols) * (w + 4), (i // cols) * (h + 4)))
        sheet.save(path)

    def video(self, path, build):
        """Draw all frames (three at a time) and pack them into a silent MP4."""
        n = int(math.ceil(self.duration * FPS))
        cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
               "-r", str(FPS), "-i", "-", "-vf", f"scale={W * ZOOM}:{H * ZOOM}:flags=neighbor:out_color_matrix=bt709:out_range=tv,format=yuv420p",
               "-c:v", "libx264", "-preset", "faster", "-tune", "animation", "-crf", "16", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
               str(path)]
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        with multiprocessing.Pool(3, _open, (build,)) as pool:
            for pic in pool.imap(_draw, range(n), 8):
                p.stdin.write(pic)
        p.stdin.close()
        if p.wait():
            sys.exit("ffmpeg failed")
        return n


_reel = None


def _open(build):  # each worker builds its own copy of the reel
    global _reel
    _reel = build()


def _draw(i):
    return _reel.frame(i / FPS).tobytes()


def main(build, name, starts, music, hits, cover=None, **mix):
    """Command line of an episode: stills [t,t,...] [columns] [scale] | sound | video | cover | all."""
    what, r = sys.argv[1] if len(sys.argv) > 1 else "stills", build()
    if cover:  # so its texts are drawn too
        cover()
    Log.seen.clear()
    print("new texts:", r.prepare())
    for text, where in Log.tight.items():
        print("outside the safe area:", text, where)
    if what == "stills":
        times = [float(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else [i * 0.7 for i in range(int(r.duration / 0.7) + 1)]
        r.stills(times, r.out / "sheet.png", int(sys.argv[3]) if len(sys.argv) > 3 else 6, int(sys.argv[4]) if len(sys.argv) > 4 else 1)
    if what in ("cover", "all") and cover:
        cover().resize((W * ZOOM, H * ZOOM), Image.NEAREST).save(r.out / "cover.jpg", quality=93, subsampling=0)
    jobs = []
    if what in ("sound", "all"):
        import sound
        jobs.append(ThreadPoolExecutor(1).submit(sound.make, r.out, r.duration, starts, music, hits, set(Log.seen), **mix))
    if what in ("video", "all"):
        print("frames", r.video(r.out / "video_noaudio.mp4", build))
    for j in jobs:
        j.result()
    if what in ("mix", "sound", "all") and (r.out / "video_noaudio.mp4").is_file():
        subprocess.run(["sh", "tools/mix.sh", r.out.relative_to(ROOT).as_posix(), f"out/{name}.mp4"], check=True, cwd=ROOT)


if __name__ == "__main__":  # self-check
    assert indian(380) == "380" and indian(300000) == "3,00,000" and indian(12345678) == "1,23,45,678"
    assert latin("A").size == (5, 7) and latin("AB", 2).size == (22, 14)
    g = G("#000000")
    g.cam(0, 0, 2)
    assert g.p(0, 0) == (135, 240) and g.p(10, 0) == (155, 240)
    with g.at(10, 0, 3, 90):
        assert tuple(round(v, 6) for v in g.p(1, 0)) == (155, 246)
    g.solid(box(-20, -20, 20, 20), BRASS)
    assert g.im.getpixel((135, 240)) == rgb(BRASS[3])
    before = g.im.copy()
    with g.clip(box(-5, -5, 5, 5)):
        g.poly(box(-50, -50, 50, 50), WHITE)
    assert g.im.getpixel((135, 240)) == (255, 255, 255) and g.im.getpixel((100, 240)) == before.getpixel((100, 240))
    print("kit ok")
