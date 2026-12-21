"""Write ep09.svg (1857, Enfield paper cartridge): cartridge, rifle, loading view."""
from pathlib import Path

o = []
A = o.append

# ---------- Zone A: paper cartridge, centre (470,320) ----------
A('<g id="zoneA">')
A('<text class="dimtxt" x="470" y="200" text-anchor="middle">PAPER CARTRIDGE · .577 ENFIELD</text>')
A('<rect id="grease" x="196" y="262" width="190" height="116" rx="14" fill="rgba(255,226,140,.16)" stroke="#ffe08a" stroke-width="3" stroke-dasharray="10 7"/>')
A('<rect class="paper" x="204" y="272" width="500" height="96" rx="10"/>')
A('<rect id="powder" class="powder" x="384" y="282" width="314" height="76" rx="6"/>')
for x in range(400, 690, 26):
    A(f'<circle cx="{x}" cy="{300 + (x * 7) % 40}" r="3" fill="#ffd28a" opacity=".7"/>')
# Minié-type bullet, nose towards the closed end, hollow base towards the powder
A('<path id="bullet" class="lead" d="M376,288 L296,288 Q246,292 222,320 Q246,348 296,352 L376,352 Z"/>')
A('<path class="pd" d="M376,300 Q356,320 376,340" style="stroke:#e9f6ff;opacity:.9"/>')
A('<line class="pd" x1="300" y1="300" x2="300" y2="340" style="stroke:#e9f6ff;opacity:.6"/>')
A('<line class="pd" x1="330" y1="300" x2="330" y2="340" style="stroke:#e9f6ff;opacity:.6"/>')
# twisted paper tail (the end that is bitten off)
A('<g id="tail"><path class="paper" d="M704,282 Q728,296 760,302 L760,338 Q728,344 704,358 Z"/>'
  '<path d="M716,292 L748,306 M716,348 L748,334 M712,320 L756,320" stroke="#f4e8cf" stroke-width="2" opacity=".6" fill="none"/></g>')
# teeth
A('<g id="jawU"><path d="M670,212 L800,212 L800,226 L790,252 L778,226 L766,252 L754,226 L742,252 L730,226 L718,252 L706,226 L694,252 L682,226 L670,226 Z" fill="rgba(244,232,207,.18)" stroke="#f4e8cf" stroke-width="3" stroke-linejoin="round"/></g>')
A('<g id="jawL"><path d="M670,428 L800,428 L800,414 L790,388 L778,414 L766,388 L754,414 L742,388 L730,414 L718,388 L706,414 L694,388 L682,414 L670,414 Z" fill="rgba(244,232,207,.18)" stroke="#f4e8cf" stroke-width="3" stroke-linejoin="round"/></g>')
A('</g>')

# ---------- Zone B: Enfield rifle-musket side view, offset +1100 ----------
A('<g id="zoneB" transform="translate(1100,0)">')
A('<line class="dimline" x1="24" y1="210" x2="862" y2="210"/><line class="dimline" x1="24" y1="198" x2="24" y2="222"/><line class="dimline" x1="862" y1="198" x2="862" y2="222"/>')
A('<text class="dimtxt" x="443" y="196" text-anchor="middle">PATTERN 1853 ENFIELD · .577 · RIFLED</text>')
A('<path class="wood" d="M24,300 L70,292 L250,300 Q292,304 306,320 Q330,338 360,314 L384,306 L800,306 L800,320 L432,330 Q384,336 348,352 L244,374 Q124,420 36,452 Q20,380 24,300 Z"/>')
A('<line class="pd" x1="446" y1="314" x2="796" y2="314"/>')
A('<rect class="p" x="384" y="282" width="472" height="24" rx="3"/>')
for x in (520, 650, 780):
    A(f'<rect class="p" x="{x}" y="279" width="12" height="30" rx="2"/>')
A('<path class="p" d="M470,282 L476,270 L500,270 L504,282"/>')
A('<path class="pd" d="M834,282 L839,271 L845,282"/>')
A('<path class="p" d="M318,312 Q318,298 336,296 L452,296 Q470,298 468,312 Q466,330 446,334 L340,336 Q320,334 318,322 Z"/>')
A('<rect class="p" x="398" y="272" width="26" height="12" rx="2"/>')
A('<path class="copper" d="M404,262 L418,262 L418,253 Q411,247 404,253 Z"/>')
A('<path class="p" d="M364,326 Q350,296 366,272 Q380,250 400,240 L422,238 Q429,244 422,250 L402,251 Q388,258 382,280 Q376,304 382,322 Z" transform="rotate(-40 372 318)"/>')
A('<path class="pd" d="M298,354 Q298,394 336,396 Q378,394 382,350"/>')
A('<path class="p" d="M334,350 Q329,366 337,380 L343,378 Q338,364 342,350 Z"/>')
A('</g>')

# ---------- Zone C: loading down the muzzle, barrel vertical at x 2600 ----------
A('<g id="zoneC">')
A('<rect class="p" x="2564" y="200" width="16" height="470" rx="3"/>')
A('<rect class="p" x="2620" y="200" width="16" height="470" rx="3"/>')
A('<text class="dimtxt" x="2680" y="214">MUZZLE</text>')
A('<rect id="powderV" class="powder" x="2582" y="600" width="36" height="66" rx="4"/>')
A('<g id="cartV"><rect class="paper" x="2582" y="40" width="36" height="120" rx="6" transform="rotate(14 2600 160)"/></g>')
A('<g id="bulletV"><path class="lead" d="M2582,200 L2582,170 Q2586,150 2600,140 Q2614,150 2618,170 L2618,200 Z"/></g>')
A('<g id="rodV"><rect class="p" x="2594" y="-420" width="12" height="556" rx="4"/><rect class="p" x="2588" y="126" width="24" height="12" rx="4"/></g>')
A('</g>')

Path(__file__).with_name('ep09.svg').write_text('<g id="enfield">\n' + '\n'.join(o) + '\n</g>\n', encoding='utf-8')
print('ep09.svg written')
