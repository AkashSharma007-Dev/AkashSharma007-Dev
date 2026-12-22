"""Helpers for writing one Hathiyar X-Ray episode (episode JSON + diagram SVG) from a Python script.

A gen_epNN.py script builds an Ep, adds diagram parts, voice lines and timeline actions, then calls write().
write() checks the episode before saving: animated ids exist in the SVG, time references name real lines,
the SVG is well-formed XML, voice text has no digits or Latin letters (the Hindi voice reads those badly),
and subtitle {highlights} are balanced.
"""
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent


def esc(s):
    return str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')


def _attrs(cls=None, id=None, style=None, extra=''):
    out = ''
    if id:
        out += f' id="{id}"'
    if cls:
        out += f' class="{cls}"'
    if style:
        out += f' style="{style}"'
    if extra:
        out += ' ' + extra
    return out


def rect(x, y, w, h, cls='p', rx=None, id=None, style=None, extra=''):
    r = f' rx="{rx}"' if rx is not None else ''
    return f'<rect{_attrs(cls, id, style, extra)} x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}"{r}/>'


def circ(cx, cy, r, cls='p', id=None, style=None, extra=''):
    return f'<circle{_attrs(cls, id, style, extra)} cx="{cx:g}" cy="{cy:g}" r="{r:g}"/>'


def ell(cx, cy, rx, ry, cls='p', id=None, style=None, extra=''):
    return f'<ellipse{_attrs(cls, id, style, extra)} cx="{cx:g}" cy="{cy:g}" rx="{rx:g}" ry="{ry:g}"/>'


def line(x1, y1, x2, y2, cls='pd', id=None, style=None, extra=''):
    return f'<line{_attrs(cls, id, style, extra)} x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}"/>'


def path(d, cls='p', id=None, style=None, extra=''):
    return f'<path{_attrs(cls, id, style, extra)} d="{d}"/>'


def text(x, y, s, cls='dimtxt', anchor='middle', style=None, extra=''):
    a = f' text-anchor="{anchor}"' if anchor else ''
    return f'<text{_attrs(cls, None, style, extra)} x="{x:g}" y="{y:g}"{a}>{esc(s)}</text>'


def group(id, *children, transform=None, op=None):
    t = f' transform="{transform}"' if transform else ''
    o = f' opacity="{op}"' if op is not None else ''
    i = f' id="{id}"' if id else ''
    return f'<g{i}{t}{o}>' + ''.join(children) + '</g>'


def stroke(w=5, color='#5cd6ff'):
    """Inline style for a figure stroke (no fill)."""
    return f'fill:none;stroke:{color};stroke-width:{w};stroke-linecap:round;stroke-linejoin:round'


def spring_h(x1, x2, y, h, n, cls='pd', id=None, style=None):
    """Zig-zag spring from x1 to x2 around y, n zigs, half-height h."""
    pts = [f'M{x1:g},{y:g}']
    step = (x2 - x1) / (2 * n)
    for i in range(1, 2 * n):
        pts.append(f'L{x1 + i * step:g},{y + (h if i % 2 else -h):g}')
    pts.append(f'L{x2:g},{y:g}')
    return path(' '.join(pts), cls, id, style)


def spring_v(x, y1, y2, w, n, cls='pd', id=None, style=None):
    pts = [f'M{x:g},{y1:g}']
    step = (y2 - y1) / (2 * n)
    for i in range(1, 2 * n):
        pts.append(f'L{x + (w if i % 2 else -w):g},{y1 + i * step:g}')
    pts.append(f'L{x:g},{y2:g}')
    return path(' '.join(pts), cls, id, style)


def cart(x, y, case_len, dia, nose, id=None, rim=True, neck=None, powder=False, primer=True, flip=False):
    """A cartridge lying on its side: base at x, centre line y, pointing right (or left with flip).
    neck=(shoulder_len, neck_dia) draws a bottleneck rifle case."""
    s = -1 if flip else 1
    h = dia / 2
    X = lambda v: x + s * v
    parts = []
    if neck:
        sh, nd = neck
        body = case_len - sh
        parts.append(path(f'M{X(0):g},{y - h:g} L{X(body):g},{y - h:g} L{X(body + sh * 0.35):g},{y - nd / 2:g} '
                          f'L{X(case_len):g},{y - nd / 2:g} L{X(case_len):g},{y + nd / 2:g} L{X(body + sh * 0.35):g},{y + nd / 2:g} '
                          f'L{X(body):g},{y + h:g} L{X(0):g},{y + h:g} Z', 'brass'))
        bh = nd / 2
    else:
        parts.append(path(f'M{X(0):g},{y - h:g} L{X(case_len):g},{y - h:g} L{X(case_len):g},{y + h:g} L{X(0):g},{y + h:g} Z', 'brass'))
        bh = h * 0.92
    if rim:
        rw = max(3, dia * 0.12)
        parts.append(path(f'M{X(0):g},{y - h - rw * 0.6:g} L{X(rw):g},{y - h - rw * 0.6:g} L{X(rw):g},{y + h + rw * 0.6:g} L{X(0):g},{y + h + rw * 0.6:g} Z', 'brass'))
    if powder:
        parts.append(path(f'M{X(dia * 0.25):g},{y - h * 0.7:g} L{X(case_len * 0.82):g},{y - h * 0.7:g} L{X(case_len * 0.82):g},{y + h * 0.7:g} L{X(dia * 0.25):g},{y + h * 0.7:g} Z', 'powder'))
    if primer:
        pw = max(3, dia * 0.12)
        parts.append(path(f'M{X(-1):g},{y - dia * 0.18:g} L{X(pw):g},{y - dia * 0.18:g} L{X(pw):g},{y + dia * 0.18:g} L{X(-1):g},{y + dia * 0.18:g} Z', 'copper'))
    if nose:
        c0 = case_len - (nose * 0.25)
        parts.append(path(f'M{X(c0):g},{y - bh:g} L{X(case_len + nose * 0.35):g},{y - bh:g} '
                          f'Q{X(case_len + nose * 0.95):g},{y - bh * 0.75:g} {X(case_len + nose):g},{y:g} '
                          f'Q{X(case_len + nose * 0.95):g},{y + bh * 0.75:g} {X(case_len + nose * 0.35):g},{y + bh:g} '
                          f'L{X(c0):g},{y + bh:g} Z', 'lead'))
    return group(id, *parts)


def dim(x1, x2, y, label):
    """A dimension line with end ticks and a caption above."""
    return (line(x1, y, x2, y, 'dimline') + line(x1, y - 10, x1, y + 10, 'dimline') + line(x2, y - 10, x2, y + 10, 'dimline')
            + text((x1 + x2) / 2, y - 14, label))


def tt(t0, d):
    """A time t0 shifted by d seconds; t0 may be a number, a line reference or [reference, offset]."""
    if isinstance(t0, (int, float)):
        return round(t0 + d, 3)
    if isinstance(t0, list):
        return [t0[0], round(t0[1] + d, 3)]
    return [t0, round(d, 3)]


def act(t, **kw):
    d = {'t': t}
    for k, v in kw.items():
        if v is not None:
            d[k] = v
    return d


TIME_KEYS = ('at', 'until')
REF_RE = re.compile(r'^(\w+?)(?:\.(start|end|mid))?(?:@([\d.]+))?$')


class Ep:
    def __init__(self, num, **meta):
        self.num = num
        self.meta = meta
        self.lines = []
        self.A = []
        self.svg = []

    # ---- diagram ----
    def s(self, *parts):
        self.svg.extend(parts)

    # ---- voice lines ----
    def line(self, say, sub, sub_en):
        self.lines.append({'id': f'l{len(self.lines) + 1}', 'say': say, 'sub': sub, 'sub_en': sub_en})

    # ---- timeline ----
    def a(self, t, **kw):
        self.A.append(act(t, **kw))
        return self

    def set(self, id, prop, v, pivot=None):
        return self.a('set', id=id, prop=prop, v=v, pivot=pivot)

    def anim(self, id, prop, at, to, dur=None, ease=None, pivot=None):
        return self.a('anim', id=id, prop=prop, at=at, dur=dur, to=to, ease=ease, pivot=pivot)

    def cam(self, at, x, y, s, dur=None, ease=None):
        return self.a('cam', at=at, dur=dur, x=x, y=y, s=s, ease=ease)

    def sfx(self, id, at):
        return self.a('sfx', id=id, at=at)

    def label(self, at, until, x, y, label, small=None, side='top', color=None, **kw):
        return self.a('label', at=at, until=until, x=x, y=y, label=label, small=small, side=side, color=color, **kw)

    def focus(self, at, until, x, y, r, label=None, small=None, side='top', color=None, **kw):
        return self.a('focus', at=at, until=until, x=x, y=y, r=r, color=color, label=label, small=small, side=side, **kw)

    def stamp(self, at, until, txt, sub=None, mono=None, bigSize=None):
        return self.a('stamp', at=at, until=until, text=txt, bigSize=bigSize, sub=sub, mono=mono)

    def card(self, at, until, title, rows, top=None):
        return self.a('card', at=at, until=until, title=title, rows=rows, top=top)

    def endcard(self, at, title, when=None):
        return self.a('endcard', at=at, title=title, when=when)

    def muzzle(self, at, x, y, size=None, dir=None, shake=None, hold=None):
        return self.a('muzzle', at=at, x=x, y=y, size=size, dir=dir, shake=shake, hold=hold)

    def flash(self, at, x, y, r=None, dur=None):
        return self.a('flash', at=at, x=x, y=y, r=r, dur=dur)

    def sparks(self, at, x, y, n=None, spread=None, speed=None, life=None, g=None, w=None):
        return self.a('sparks', at=at, x=x, y=y, n=n, spread=spread, speed=speed, life=life, g=g, w=w)

    def travel(self, at, pts, dur=None, r=None, ease=None):
        return self.a('travel', at=at, dur=dur, path=pts, r=r, ease=ease)

    def draw(self, at, ids, dur=None):
        return self.a('draw', at=at, ids=ids, dur=dur)

    def hot(self, at, until, id):
        return self.a('hot', at=at, until=until, id=id)

    def qmark(self, at, until, x, y, size=None, ring=None, rx=None, ry=None, fi=None):
        return self.a('qmark', at=at, until=until, x=x, y=y, size=size, ring=ring, rx=rx, ry=ry, fi=fi)

    def spinring(self, at, until, x, y, r, color=None, w=None, dash=None, speed=None):
        return self.a('spinring', at=at, until=until, x=x, y=y, r=r, color=color, w=w, dash=dash, speed=speed)

    # ---- output ----
    def _refs(self, v):
        if v is None or isinstance(v, (int, float)):
            return []
        if isinstance(v, list):
            return self._refs(v[0])
        return [v]

    def check(self, svg):
        errs = []
        try:
            ET.fromstring('<svg xmlns="http://www.w3.org/2000/svg">' + svg + '</svg>')
        except ET.ParseError as e:
            errs.append(f'SVG is not well-formed: {e}')
        ids = set(re.findall(r'\bid="([^"]+)"', svg))
        line_ids = {l['id'] for l in self.lines}
        for i, a in enumerate(self.A):
            for k in ('id',):
                if a['t'] in ('set', 'anim', 'hot') and a.get(k) not in ids:
                    errs.append(f'action {i} ({a["t"]}): no element id="{a.get(k)}" in the SVG')
            if a['t'] == 'draw':
                for d in a['ids']:
                    if d not in ids:
                        errs.append(f'action {i} (draw): no element id="{d}"')
            refs = []
            for k in TIME_KEYS:
                refs += self._refs(a.get(k))
            for r in a.get('rows', []) or []:
                refs += self._refs(r.get('at'))
            for r in refs:
                m = REF_RE.match(str(r))
                if not m or (m.group(1) not in line_ids and m.group(1) != 'END'):
                    errs.append(f'action {i} ({a["t"]}): bad time reference {r!r}')
        for l in self.lines:
            if re.search(r'[0-9A-Za-z]', l['say']):
                errs.append(f'{l["id"]}: "say" has digits or Latin letters: {l["say"]}')
            for k in ('sub', 'sub_en'):
                if l[k].count('{') != l[k].count('}'):
                    errs.append(f'{l["id"]}: unbalanced braces in {k}')
        if not any(a['t'] == 'endcard' for a in self.A):
            errs.append('no endcard')
        return errs

    def write(self):
        name = f'ep{self.num:02d}'
        svg = f'<g id="{name}">\n' + '\n'.join(self.svg) + '\n</g>\n'
        errs = self.check(svg)
        if errs:
            raise SystemExit(f'{name}: ' + '\n  '.join(['episode check failed:'] + errs))
        ep = {'id': name, 'ep': self.num, 'total': 30}
        ep.update({k: v for k, v in self.meta.items() if k not in ('speed', 'tail')})
        ep['svg'] = name + '.svg'
        ep['speed'] = self.meta.get('speed', 1.15)
        ep['tail'] = self.meta.get('tail', 2.4)
        ep['lines'] = self.lines
        ep['actions'] = self.A
        ep['subLang'] = 'en'
        (HERE / (name + '.svg')).write_text(svg, encoding='utf-8')
        (HERE / (name + '.json')).write_text(json.dumps(ep, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
        print(f'{name}: {len(self.lines)} lines, {len(self.A)} actions, svg {len(svg.encode("utf-8"))} bytes')
