"""Write ep07.svg (rifling): muzzle view, barrel cutaway, target, spinning top."""
import math
from pathlib import Path

o = []
A = o.append

# ---------- Zone A: muzzle view, centre (470,320) ----------
cx, cy = 470, 320
A('<g id="zoneA">')
A(f'<circle class="p" cx="{cx}" cy="{cy}" r="214" style="stroke-width:4"/>')
A(f'<circle class="pd" cx="{cx}" cy="{cy}" r="196"/>')
# bore edge with 6 grooves (lands at r 120, grooves cut to r 138)
pts = []
n = 6
for i in range(n):
    a0 = 2 * math.pi * i / n
    for (da, r) in ((-0.30, 120), (-0.22, 138), (0.22, 138), (0.30, 120)):
        a = a0 + da
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + ' Z'
A(f'<path id="boreA" class="p" d="{d}" style="stroke:#ffb31f;fill:rgba(255,179,31,.06);stroke-width:4"/>')
# spiral lines (the twist seen down the bore), rotate as a group
A('<g id="spiral">')
for i in range(n):
    a0 = 2 * math.pi * i / n
    seg = []
    for k in range(0, 21):
        u = k / 20
        r = 129 - 95 * u
        a = a0 + 1.25 * u
        seg.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in seg)
    A(f'<path class="pd" d="{d}" style="stroke:#ffb31f;opacity:.8;stroke-width:2.5"/>')
A(f'<circle class="pd" cx="{cx}" cy="{cy}" r="30" style="stroke:#ffb31f;opacity:.6"/>')
A('</g>')
A(f'<text class="tag" x="{cx}" y="{cy + 262}" text-anchor="middle">MUZZLE VIEW · 6 GROOVES</text>')
A('</g>')

# ---------- Zone B: barrel cutaway, x 1130..1970, bore y 288..352 ----------
A('<g id="zoneB">')
A('<text class="dimtxt" x="1550" y="226" text-anchor="middle">BARREL · CUTAWAY</text>')
A('<rect class="p" x="1110" y="262" width="22" height="116" rx="3"/>')
A('<rect class="p" x="1130" y="262" width="840" height="26" rx="2"/>')
A('<rect class="p" x="1130" y="352" width="840" height="26" rx="2"/>')
A('<line class="pf" x1="1134" y1="320" x2="1966" y2="320"/>')
A('<g id="grooves">')
for x in range(1150, 1930, 46):
    A(f'<line class="pd" x1="{x}" y1="289" x2="{x + 40}" y2="351" style="stroke:#ffb31f;opacity:.85;stroke-width:3"/>')
A('</g>')
A('<circle id="ball" class="lead" cx="1180" cy="320" r="26"/>')
# conical bullet with engraved stripes that scroll (spin illusion)
A('<defs><clipPath id="ep07bclip"><path d="M1150,292 L1206,292 Q1232,298 1242,320 Q1232,342 1206,348 L1150,348 Z"/></clipPath></defs>')
A('<g id="bullet">')
A('<path class="lead" d="M1150,292 L1206,292 Q1232,298 1242,320 Q1232,342 1206,348 L1150,348 Z"/>')
A('<g clip-path="url(#ep07bclip)"><g id="bstripes">')
for y in range(150, 760, 18):
    A(f'<line x1="1140" y1="{y}" x2="1250" y2="{y - 60}" stroke="#e9f6ff" stroke-width="3" opacity=".55"/>')
A('</g></g>')
A('</g>')
# ramrod (for the slow-loading beat)
A('<g id="ramrod"><rect class="p" x="2004" y="312" width="520" height="16" rx="4"/><rect class="p" x="2000" y="308" width="14" height="24" rx="3"/></g>')
A('</g>')

# ---------- Zone C: target, centre (2500,320) ----------
A('<g id="zoneC">')
for r in (190, 140, 90, 40):
    A(f'<circle class="pd" cx="2500" cy="320" r="{r}"/>')
A('<circle cx="2500" cy="320" r="10" fill="#5cd6ff" opacity=".7"/>')
A('<line class="pd" x1="2280" y1="320" x2="2720" y2="320" style="opacity:.3"/>')
A('<line class="pd" x1="2500" y1="100" x2="2500" y2="540" style="opacity:.3"/>')
scatter = [(2386, 196), (2652, 238), (2446, 462), (2716, 430), (2318, 330), (2598, 112), (2780, 300)]
for i, (x, y) in enumerate(scatter, 1):
    A(f'<g id="hs{i}"><circle cx="{x}" cy="{y}" r="11" fill="#ff4d4d"/><circle cx="{x}" cy="{y}" r="17" fill="none" stroke="#ff4d4d" stroke-width="2" opacity=".6"/></g>')
tight = [(2492, 308), (2514, 330), (2484, 338), (2510, 300), (2524, 318), (2496, 324)]
for i, (x, y) in enumerate(tight, 1):
    A(f'<g id="hr{i}"><circle cx="{x}" cy="{y}" r="10" fill="#43e08a"/></g>')
A('</g>')

# ---------- Zone D: spinning top (लट्टू), centre (3400,320) ----------
body = 'M3326,250 Q3400,196 3474,250 Q3486,300 3432,372 L3404,424 L3396,424 L3368,372 Q3314,300 3326,250 Z'
A('<g id="zoneD">')
A('<line class="pd" x1="3220" y1="440" x2="3580" y2="440" style="opacity:.6"/>')
A(f'<defs><clipPath id="ep07tclip"><path d="{body}"/></clipPath></defs>')
A(f'<path class="wood" d="{body}" style="fill:rgba(255,179,31,.08)"/>')
A('<g clip-path="url(#ep07tclip)"><g id="tstripes">')
for x in range(2600, 3520, 34):
    col = '#ffb31f' if (x // 34) % 2 else '#5cd6ff'
    A(f'<path d="M{x},190 Q{x + 26},300 {x},430" fill="none" stroke="{col}" stroke-width="9" opacity=".55"/>')
A('</g></g>')
A(f'<path d="{body}" fill="none" stroke="#5cd6ff" stroke-width="3"/>')
A('<rect class="p" x="3390" y="206" width="20" height="16" rx="4"/>')
A('<line x1="3400" y1="424" x2="3400" y2="440" stroke="#e9f6ff" stroke-width="5" stroke-linecap="round"/>')
A('<path class="pd" d="M3300,236 Q3400,170 3500,236" style="stroke:#ffb31f;opacity:.9;stroke-width:3"/>')
A('<path class="pd" d="M3492,226 L3502,238 L3486,242" style="stroke:#ffb31f;opacity:.9;stroke-width:3"/>')
A('<text class="tag" x="3400" y="500" text-anchor="middle">SPINNING TOP</text>')
A('</g>')

Path(__file__).with_name('ep07.svg').write_text('<g id="rifling">\n' + '\n'.join(o) + '\n</g>\n', encoding='utf-8')
print('ep07.svg written')
