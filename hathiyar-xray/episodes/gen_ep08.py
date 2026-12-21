"""Write ep08.svg (Colt revolver): side view, wooden model, ship's wheel, cylinder front, ship."""
import math
from pathlib import Path

o = []
A = o.append

# ---------- Zone A: revolver side view ----------
A('<g id="zoneA">')
A('<g id="dims"><line class="dimline" x1="282" y1="196" x2="884" y2="196"/>'
  '<line class="dimline" x1="282" y1="184" x2="282" y2="208"/><line class="dimline" x1="884" y1="184" x2="884" y2="208"/>'
  '<text class="dimtxt" x="583" y="182" text-anchor="middle">COLT REVOLVER · 1836</text></g>')
A('<g id="revM">')
# grip (wood)
A('<path class="wood" d="M332,334 L392,334 Q384,372 370,410 Q356,456 352,490 Q330,500 300,494 Q290,470 300,430 Q312,384 332,334 Z"/>')
A('<path class="pd" d="M322,360 Q306,420 306,480"/>')
# frame + recoil shield
A('<path class="p" d="M330,240 L402,240 L402,342 L330,342 Q322,300 330,240 Z"/>')
# barrel + sight + wedge
A('<rect id="barrel" class="p" x="520" y="262" width="362" height="34" rx="3"/>')
A('<line class="pd" x1="524" y1="279" x2="878" y2="279" style="opacity:.35"/>')
A('<path class="p" d="M860,262 L866,252 L872,262"/>')
A('<rect class="p" x="506" y="296" width="22" height="34" rx="3"/>')
# cylinder with scrolling chamber lines (rotation illusion)
A('<defs><clipPath id="ep08cyl"><rect x="402" y="246" width="118" height="86" rx="8"/></clipPath></defs>')
A('<rect id="cylinder" class="p" x="402" y="246" width="118" height="86" rx="8"/>')
A('<g clip-path="url(#ep08cyl)"><g id="cylStripes">')
for k in range(-14, 6):
    y = 262 + 27 * k
    A(f'<rect x="410" y="{y}" width="102" height="16" rx="8" fill="rgba(92,214,255,.10)" stroke="#5cd6ff" stroke-width="2" opacity=".8"/>')
A('</g></g>')
# percussion cap on the nipple of the chamber in line with the barrel
A('<rect id="cap" class="copper" x="391" y="272" width="10" height="14" rx="2"/>')
# trigger + guard
A('<path class="pd" d="M334,348 Q330,398 372,400 Q412,398 414,348"/>')
A('<g id="trigger"><path class="p" d="M366,342 Q362,362 372,380 L378,378 Q370,360 374,342 Z"/></g>')
# hammer (drawn fired: nose on the cap), pivot 352,300
A('<g id="hammer">'
  '<path class="p" d="M344,318 Q338,294 360,284 L386,272 Q396,271 396,279 Q396,288 386,288 L366,296 Q360,304 360,318 Z"/>'
  '<path class="p" d="M352,288 Q336,262 322,240 Q318,232 327,230 Q346,252 368,282"/>'
  '</g>')
A('<circle class="pd" cx="352" cy="300" r="6"/>')
A('</g>')
# wooden model overlay
W = ('M330,240 L402,240 L402,246 L520,246 L520,262 L882,262 L882,296 L528,296 L528,330 L402,330 L402,342 '
     'L392,342 Q384,372 370,410 Q356,456 352,490 Q330,500 300,494 Q290,470 300,430 Q312,384 330,342 Q322,300 330,240 Z')
A('<g id="revW">')
A(f'<path d="{W}" fill="rgba(196,140,80,.22)" stroke="#e0a868" stroke-width="4" stroke-linejoin="round"/>')
for (x1, y1, x2, y2) in ((540, 272, 860, 270), (560, 286, 840, 288), (412, 268, 508, 266), (412, 300, 508, 304), (316, 380, 312, 470), (338, 360, 330, 480)):
    A(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#e0a868" stroke-width="2" opacity=".55" stroke-linecap="round"/>')
A('</g>')
A('</g>')

# ---------- Zone B: ship's wheel, centre (1600,320) ----------
A('<g id="zoneB">')
A('<g id="wheel">')
A('<circle class="wood" cx="1600" cy="320" r="150" style="stroke-width:10;fill:none;stroke:#e0a868"/>')
A('<circle cx="1600" cy="320" r="128" fill="none" stroke="#e0a868" stroke-width="3" opacity=".6"/>')
for i in range(8):
    a = math.pi * i / 4
    x1, y1 = 1600 + 34 * math.cos(a), 320 + 34 * math.sin(a)
    x2, y2 = 1600 + 208 * math.cos(a), 320 + 208 * math.sin(a)
    x3, y3 = 1600 + 222 * math.cos(a), 320 + 222 * math.sin(a)
    A(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#e0a868" stroke-width="9" stroke-linecap="round"/>')
    A(f'<circle cx="{x3:.1f}" cy="{y3:.1f}" r="13" fill="rgba(196,140,80,.3)" stroke="#e0a868" stroke-width="3"/>')
A('<circle cx="1600" cy="320" r="34" fill="rgba(196,140,80,.3)" stroke="#e0a868" stroke-width="4"/>')
A('</g>')
A('<path id="pawl" class="p" d="M1600,72 L1586,96 L1614,96 Z" style="stroke:#ffb31f;fill:rgba(255,179,31,.2)"/>')
A('<text class="tag" x="1600" y="590" text-anchor="middle">SHIP&#8217;S WHEEL</text>')
A('</g>')

# ---------- Zone C: cylinder seen from the front, centre (2600,320) ----------
A('<g id="zoneC">')
A('<circle cx="2600" cy="154" r="46" fill="none" stroke="#ffb31f" stroke-width="3" stroke-dasharray="9 7"/>')
A('<text class="tag" x="2600" y="92" text-anchor="middle" style="fill:#ffb31f">BARREL</text>')
A('<g id="cylF">')
A('<circle class="p" cx="2600" cy="320" r="170" style="stroke-width:4"/>')
A('<circle class="pd" cx="2600" cy="320" r="18"/>')
for k in range(6):
    a = -math.pi / 2 + k * math.pi / 3
    x, y = 2600 + 104 * math.cos(a), 320 + 104 * math.sin(a)
    A(f'<circle class="p" cx="{x:.1f}" cy="{y:.1f}" r="42"/>')
    A(f'<g id="cb{k + 1}"><circle class="lead" cx="{x:.1f}" cy="{y:.1f}" r="30"/><circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="#e9f6ff" opacity=".5"/></g>')
A('</g>')
A('</g>')

# ---------- Zone D: the ship (brig), centre (3600,320) ----------
A('<g id="zoneD">')
A('<g id="ship">')
A('<path class="wood" d="M3420,352 L3780,352 Q3770,404 3720,414 L3480,414 Q3436,404 3420,352 Z" style="fill:rgba(196,140,80,.2);stroke:#e0a868"/>')
A('<line x1="3540" y1="352" x2="3540" y2="132" stroke="#e0a868" stroke-width="5"/>')
A('<line x1="3660" y1="352" x2="3660" y2="150" stroke="#e0a868" stroke-width="5"/>')
for (mx, top) in ((3540, 142), (3660, 160)):
    A(f'<path class="paper" d="M{mx - 62},{top + 10} Q{mx},{top - 4} {mx + 62},{top + 10} L{mx + 56},{top + 88} Q{mx},{top + 78} {mx - 56},{top + 88} Z"/>')
    A(f'<path class="paper" d="M{mx - 70},{top + 100} Q{mx},{top + 86} {mx + 70},{top + 100} L{mx + 62},{top + 178} Q{mx},{top + 168} {mx - 62},{top + 178} Z"/>')
A('<path class="paper" d="M3780,352 L3840,300 L3790,300 Z"/>')
A('</g>')
for k in range(3):
    y = 430 + 22 * k
    A(f'<path class="pd" d="M3330,{y} q30,-14 60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0" style="opacity:{.8 - .2 * k}"/>')
A('<text class="dimtxt" x="3600" y="540" text-anchor="middle">BOSTON → CALCUTTA · 1830</text>')
A('</g>')

Path(__file__).with_name('ep08.svg').write_text('<g id="colt">\n' + '\n'.join(o) + '\n</g>\n', encoding='utf-8')
print('ep08.svg written')
