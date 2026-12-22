"""EP11 · The metallic cartridge (rimfire 1857, centrefire 1866, brass seals the breech). Writes ep11.json + ep11.svg."""
from epkit import Ep, rect, circ, ell, line, path, text, group, stroke

e = Ep(11, era='1866',
       hook={'kicker': 'फ़िल्मों में गिरते खाली खोखे…', 'title': 'पीतल का खोखा क्यों?'},
       cover={'kicker': 'हर गोली के पीछे', 'title': 'पीतल का खोखा क्यों?', 'pill': 'धातु का कारतूस · Brass Case'},
       compactKicker='1866 · EP 11', compact='पीतल का कारतूस',
       frameTag='X-RAY · METALLIC CARTRIDGE', frameTag2='1857–1866',
       cam0={'x': 470, 'y': 330, 's': 1.1}, coverT=0.42)


def ecase(cx, cy, ang, gid=None, k=1.0):
    """An empty brass case (no bullet), centred on (cx, cy), turned by ang degrees, scaled by k."""
    q = lambda v: round(v * k, 1)
    body = (path(f'M{cx - q(29)},{cy - q(12)} L{cx + q(34)},{cy - q(12)} L{cx + q(34)},{cy + q(12)} L{cx - q(29)},{cy + q(12)} Z', 'brass')
            + path(f'M{cx - q(35)},{cy - q(15)} L{cx - q(29)},{cy - q(15)} L{cx - q(29)},{cy + q(15)} L{cx - q(35)},{cy + q(15)} Z', 'brass')
            + ell(cx + q(34), cy, q(4), q(11), 'pd', style='stroke:#ffc65a'))
    return group(gid, group(None, body, transform=f'rotate({ang} {cx} {cy})'))


# ---------- Zone A: cases falling ----------
FALL = [(250, 468, -12), (370, 474, 18), (470, 462, -34), (560, 476, 8), (660, 466, 26), (760, 474, -6), (330, 380, 0)]
e.s(line(40, 500, 900, 500, 'dimline'),
    ecase(120, 474, 10, k=1.8), ecase(840, 476, -14, k=1.8))
for i, (x, y, a) in enumerate(FALL[:6]):
    e.s(ecase(x, y, a, f'fc{i + 1}', k=1.8))

# ---------- Zone B: paper cartridge (top left) and brass cartridge cutaway ----------
e.s(group('paperC', rect(1180, 0, 220, 56, 'paper', rx=8), rect(1186, 6, 124, 44, 'powder', rx=4),
          rect(1310, 4, 26, 48, 'p', rx=4, style='fill:rgba(92,214,255,.18)'), ell(1362, 28, 30, 21, 'lead')),
    path('M1396,325 L1680,325 L1680,435 L1396,435 Z', 'brass', id='caseOut'),
    path('M1380,318 L1396,318 L1396,442 L1380,442 Z', 'brass', id='rimB'),
    rect(1412, 340, 228, 80, 'powder', rx=6),
    rect(1380, 362, 20, 36, 'copper', rx=2),
    path('M1640,333 L1700,333 Q1772,338 1792,380 Q1772,422 1700,427 L1640,427 Z', 'lead'))

# ---------- Zone C: rimfire and centrefire case heads ----------
e.s(circ(2480, 330, 110, 'brass'),
    circ(2480, 330, 92, None, id='rimRing', style='fill:none;stroke:#ff9b2f;stroke-width:16;opacity:.85'),
    circ(2480, 330, 80, 'pd', style='stroke:#ffc65a'), circ(2480, 230, 8, 'pd', style='stroke:#fff1a8'),
    text(2480, 484, 'RIMFIRE · 1857'),
    circ(2860, 330, 110, 'brass'), circ(2860, 330, 92, 'pd', style='stroke:#ffc65a'),
    circ(2860, 330, 26, 'copper', id='cfPrimer'), circ(2860, 330, 7, 'pd', style='stroke:#fff1a8'),
    text(2860, 484, 'CENTREFIRE · 1866'))

# ---------- Zone D: the case seals the chamber ----------
arrows = ''.join(path(f'M{x},{y0} L{x},{y1} M{x - 8},{y1 + (9 if y1 < y0 else -9)} L{x},{y1} L{x + 8},{y1 + (9 if y1 < y0 else -9)}',
                      None, style=stroke(4, '#ffb31f'))
                 for x in (3620, 3740) for (y0, y1) in ((270, 244), (410, 436)))
e.s(text(3760, 492, 'CHAMBER · FIRING'),
    rect(3516, 236, 330, 30, 'p'), rect(3516, 414, 330, 30, 'p'),
    rect(3846, 236, 280, 58, 'p'), rect(3846, 386, 280, 58, 'p'), line(3846, 340, 4126, 340, 'pf'),
    group('breech', rect(3460, 250, 56, 180, 'p', rx=4)),
    group('caseD',
          path('M3532,272 L3836,272 L3836,408 L3532,408 Z', 'brass'),
          path('M3520,268 L3532,268 L3532,412 L3520,412 Z', 'brass'),
          rect(3548, 288, 230, 104, 'powder', rx=6, id='gasD'),
          rect(3519, 326, 16, 28, 'copper', rx=2)),
    group('bulD', path('M3790,300 L3850,300 Q3910,306 3926,340 Q3910,374 3850,380 L3790,380 Z', 'lead')),
    group('arrowsD', arrows))

# ---------- voice ----------
e.line('फ़िल्मों में गिरते, ये पीतल के खोखे... आए कहाँ से?',
       'फ़िल्मों में गिरते ये {पीतल के खोखे}… आए कहाँ से?',
       'Those {brass cases} falling in movies… where did they come from?')
e.line('सुई वाली बंदूक का कारतूस, कागज़ का था... पीछे से गैस लीक होती थी।',
       'सुई वाली बंदूक का कारतूस {कागज़} का था… पीछे से {गैस लीक} होती थी।',
       'The needle gun used a {paper} cartridge… and {gas leaked} out the back.')
e.line('हल निकला: गोली, बारूद और टोपी, तीनों को, एक धातु के खोखे में बंद करो।',
       'हल: {गोली, बारूद और टोपी}… तीनों को एक {धातु के खोखे} में बंद करो।',
       'The fix: seal {bullet, powder and primer}… all in one {metal case}.')
e.line('पहले आया रिमफ़ायर, मसाला खोखे के किनारे में... अठारह सौ सत्तावन में।',
       'पहले आया {रिमफ़ायर}: मसाला खोखे के {किनारे} में… 1857 में।',
       'First came {rimfire}: the priming sat inside the {rim}… in 1857.')
e.line('फिर अठारह सौ छियासठ में, सेंटरफ़ायर: बीच में टोपी... एपिसोड छह वाली!',
       '1866 में {सेंटरफ़ायर}: बीच में टोपी… {EP 06 वाली}!',
       '1866 brought {centrefire}: a primer in the middle… {the cap from EP 06}!')
e.line('धमाके पर पीतल फूलकर, दीवारों से चिपक जाता है... और गैस का रास्ता बंद!',
       'धमाके पर पीतल {फूलकर} दीवारों से चिपक जाता है… {गैस का रास्ता बंद}!',
       'On firing, the brass {swells} against the walls… and {seals the gas in}!')
e.line('फिर थोड़ा सिकुड़कर, आसानी से बाहर... यही है, वो खाली खोखा।',
       'फिर थोड़ा {सिकुड़कर} आसानी से बाहर… यही है वो {खाली खोखा}।',
       'Then it {springs back} and slides out… that is the {empty case}.')
e.line('उसी दौर में, अंग्रेज़ों की एनफ़ील्ड, स्नाइडर बनी... पीतल के कारतूस वाली।',
       'उसी दौर में अंग्रेज़ों की {Enfield} बनी {Snider}… {पीतल के कारतूस} वाली।',
       'Around then, the British {Enfield} became the {Snider}… firing {brass cartridges}.')
e.line('पर हर गोली के बाद, फिर से भरना? हफ़्ते भर चलने वाली राइफ़ल, कल शाम साढ़े सात बजे।',
       'पर हर गोली के बाद फिर से भरना? {हफ़्ते भर चलने वाली राइफ़ल}, कल शाम 7:30 बजे।',
       'But reload after every single shot? {A rifle that fires all week}: tomorrow, 7:30 PM.')

# ---------- timeline ----------
for i, (x, y, a) in enumerate(FALL[:6]):
    gid, t0 = f'fc{i + 1}', round(0.0 + i * 0.13, 2)
    e.set(gid, 'ty', -(y - 60) - 40 * (i % 3)).set(gid, 'rot', 0, pivot=[x, y])
    e.anim(gid, 'ty', t0, 0, 0.5, 'in').anim(gid, 'rot', t0, 540 + 37 * i, 0.5, 'lin')
    e.anim(gid, 'ty', round(t0 + 0.5, 2), -30, 0.1, 'out').anim(gid, 'ty', round(t0 + 0.6, 2), 0, 0.1, 'in')
    e.sfx('hit', round(t0 + 0.5, 2))
e.qmark(0.75, 'l1.end', 470, 240, size=110)
# l2: paper leaks
e.cam('l2', 1290, 30, 1.6, 0.5).sfx('whoosh', 'l2')
e.label('l2@0.12', 'l2@0.6', 1290, 56, 'कागज़ का कारतूस', 'PAPER CARTRIDGE', side='bottom')
for t0 in (0.55, 0.72):
    e.sparks(f'l2@{t0}', 1180, 28, n=16, spread=[150, 215], speed=[60, 150], life=0.7, g=-120, w=4)
e.flash('l2@0.55', 1180, 28, 40, 0.35)
e.label('l2@0.6', 'l2.end', 1180, 28, 'गैस लीक', 'GAS LEAK', color='red')
# l3: everything in one brass case
e.cam('l3', 1590, 380, 1.35, 0.5).sfx('whoosh', 'l3')
e.draw('l3@0.05', ['caseOut', 'rimB'], 0.8)
e.label('l3@0.12', 'l3.end', 1740, 380, 'गोली', 'BULLET', dx=30)
e.label('l3@0.3', 'l3.end', 1520, 380, 'बारूद', 'POWDER', color='ora', dx=-30)
e.label('l3@0.48', 'l3.end', 1390, 380, 'टोपी', 'PRIMER', side='left')
e.label('l3@0.66', 'l3.end', 1560, 435, 'धातु का खोखा', 'METAL CASE', side='bottom', color='green')
# l4: rimfire
e.cam('l4', 2480, 330, 1.25, 0.5).sfx('whoosh', 'l4')
e.hot('l4@0.1', 'l4.end', 'rimRing')
e.focus('l4@0.2', 'l4.end', 2480, 230, 18, 'रिमफ़ायर', 'SMITH & WESSON · 1857')
e.flash('l4@0.24', 2480, 230, 44, 0.35).sfx('click', 'l4@0.24')
e.label('l4@0.5', 'l4.end', 2480, 430, 'किनारे में मसाला', 'PRIMING IN THE RIM', side='bottom', color='ora')
# l5: centrefire
e.cam('l5', 2860, 330, 1.25, 0.5).sfx('whoosh', 'l5')
e.focus('l5@0.1', 'l5@0.6', 2860, 330, 34, 'सेंटरफ़ायर', 'CENTREFIRE · 1866')
e.hot('l5@0.2', 'l5.end', 'cfPrimer')
e.flash('l5@0.3', 2860, 330, 54, 0.35).sfx('click', 'l5@0.3')
e.label('l5@0.6', 'l5.end', 2860, 356, 'EP 06 वाली टोपी', 'THE PERCUSSION CAP', side='bottom', color='ora')
# l6: fire, the brass swells and seals
e.cam('l6', 3770, 340, 1.12, 0.5).sfx('whoosh', 'l6')
e.set('caseD', 'sc', 1, pivot=[3680, 340]).set('arrowsD', 'op', 0)
e.flash('l6@0.08', 3660, 340, 130, 0.5)
e.anim('caseD', 'sc', 'l6@0.1', 1.045, 0.12)
e.anim('arrowsD', 'op', 'l6@0.14', 1, 0.15)
e.anim('bulD', 'tx', 'l6@0.1', 420, 0.3, 'in')
e.muzzle('l6@0.3', 4126, 340, size=0.8)
e.label('l6@0.2', 'l6@0.6', 3680, 272, 'पीतल फूला', 'BRASS EXPANDS', color='ora')
e.label('l6@0.62', 'l6.end', 3516, 340, 'गैस बंद', 'GAS SEALED', side='left', color='green')
# l7: springs back, extracted, ejected
e.anim('caseD', 'sc', 'l7@0.04', 1, 0.25).anim('arrowsD', 'op', 'l7@0.04', 0, 0.2)
e.label('l7@0.06', 'l7@0.42', 3680, 272, 'थोड़ा सिकुड़ा', 'SPRINGS BACK')
e.anim('breech', 'tx', 'l7@0.25', -170, 0.3).cam('l7@0.3', 3640, 380, 1.12, 0.5)
e.anim('caseD', 'tx', 'l7@0.34', -300, 0.4, 'in').anim('caseD', 'ty', 'l7@0.5', 150, 0.3, 'in')
e.anim('caseD', 'rot', 'l7@0.46', -32, 0.34)
e.sfx('hit', 'l7@0.82')
e.label('l7@0.62', 'l7.end', 3380, 492, 'खाली खोखा', 'EMPTY CASE', color='red')
# l8: the Snider
e.stamp('l8', 'l8.end', 'स्नाइडर-एनफ़ील्ड', 'एनफ़ील्ड का नया रूप · पीतल के कारतूस वाली', 'BRITISH ARMY · 1866', bigSize=104)
# l9: back to the cases, teaser
e.cam('l9', 470, 330, 1.1, 0.5)
e.endcard('l9@0.42', 'हफ़्ते भर चलने वाली राइफ़ल')
e.write()
