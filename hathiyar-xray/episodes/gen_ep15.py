"""EP15 · Smokeless powder: Poudre B (1884) and the Lebel rifle (1886). Writes ep15.json + ep15.svg."""
import random
from epkit import Ep, rect, circ, line, path, text, group, stroke

e = Ep(15, era='1884',
       hook={'kicker': 'पुरानी जंगों में इतना धुआँ क्यों?', 'title': 'धुआँ कहाँ गया?'},
       cover={'kicker': '1884 · फ़्रांस का कमाल', 'title': 'धुआँ कहाँ गया?', 'pill': 'बिना धुएँ का बारूद · Smokeless'},
       compactKicker='1884 · EP 15', compact='बिना धुएँ का बारूद',
       frameTag='X-RAY · SMOKELESS POWDER', frameTag2='1884–1886',
       cam0={'x': 470, 'y': 330, 's': 1.1}, coverT=1.9)
rnd = random.Random(15)
F = stroke(7)


def soldier(x, gy=470):
    """A standing rifleman aiming to the right; the muzzle is at (x + 110, gy - 128)."""
    return (circ(x, gy - 152, 16, None, style=F + ';fill:none')
            + path(f'M{x},{gy - 136} L{x - 4},{gy - 70} M{x - 4},{gy - 70} L{x - 26},{gy} M{x - 4},{gy - 70} L{x + 16},{gy}', None, style=F)
            + path(f'M{x - 2},{gy - 124} L{x + 30},{gy - 122} L{x + 58},{gy - 126}', None, style=stroke(6))
            + line(x - 22, gy - 118, x + 110, gy - 128, None, style=stroke(6, '#ffc65a')))


def cloud(cx, cy, k, op=0.38):
    parts = [(0, 0, 70), (-60, 14, 52), (58, 12, 56), (-28, -34, 48), (30, -30, 50)]
    return ''.join(circ(cx + dx * k, cy + dy * k, r * k, None, style=f'fill:#9cb4ca;opacity:{op}') for dx, dy, r in parts)


SOLD = [130, 270, 410, 550]
MUZ = [(x + 110, 342) for x in SOLD]

# ---------- Zone A: line of riflemen ----------
e.s(line(30, 470, 910, 470, 'dimline'),
    *[soldier(x) for x in SOLD],
    group('smokeA', cloud(330, 330, 1.5), cloud(560, 300, 1.7), cloud(760, 330, 1.4), cloud(470, 220, 1.3), cloud(220, 260, 1.1)))

# ---------- Zone B: two burn chambers ----------
grains = ''.join(circ(round(1312 + rnd.random() * 236, 1), round(372 + rnd.random() * 60, 1), 7, None,
                      style='fill:#11151a;stroke:#d5dde5;stroke-width:2.2') for _ in range(70))
flakes = ''.join(rect(round(1772 + rnd.random() * 230, 1), round(374 + rnd.random() * 56, 1), 16, 8, None,
                      style='fill:#cdb977;opacity:.9') for _ in range(60))
up = ''.join(path(f'M{x},360 L{x},300 M{x - 10},312 L{x},298 L{x + 10},312', None, style=stroke(5, '#5cd6ff')) for x in (1820, 1890, 1960))
e.s(rect(1300, 220, 260, 220, 'p', rx=10, style='fill:rgba(92,214,255,.06)'),
    text(1430, 478, 'BLACK POWDER'),
    group('grainsB', grains),
    rect(1304, 317, 252, 119, None, id='residB', style='fill:#8d97a3;opacity:.95'),
    group('puffB', cloud(1430, 200, 0.9, 0.55)),
    rect(1760, 220, 260, 220, 'p', rx=10, style='fill:rgba(92,214,255,.06)'),
    text(1890, 478, 'SMOKELESS'),
    group('flakesB', flakes),
    group('gasB', up))

# ---------- Zone C: cotton into acid ----------
cotton = ''.join(circ(2600 + dx, 150 + dy, r, None, style='fill:#f2f5f8;opacity:.95') for dx, dy, r in
                 ((0, 0, 34), (-30, 10, 26), (30, 8, 28), (-12, -22, 24), (16, -20, 24)))
nflakes = ''.join(rect(2530 + 24 * (i % 6), 392 + 14 * (i // 6), 16, 8, None, style='fill:#cdb977') for i in range(18))
e.s(path('M2480,250 L2480,440 Q2480,460 2500,460 L2700,460 Q2720,460 2720,440 L2720,250', 'p', style='fill:none'),
    rect(2484, 300, 232, 156, None, style='fill:#43e08a;opacity:.22'),
    line(2484, 300, 2716, 300, None, style=stroke(3, '#43e08a')),
    group('cottonC', cotton),
    group('nfC', nflakes))

# ---------- voice ----------
e.line('पुरानी जंगों में इतना धुआँ... आज कहाँ गया?',
       'पुरानी जंगों में {इतना धुआँ}… आज {कहाँ गया}?',
       'Old battles were {choked with smoke}… {where did it go}?')
e.line('काला बारूद जलकर, आधे से ज़्यादा, ठोस राख और धुआँ बन जाता है।',
       'काला बारूद जलकर {आधे से ज़्यादा} ठोस {राख और धुआँ} बन जाता है।',
       'Burning black powder turns {over half} of itself into {soot and smoke}.')
e.line('कुछ गोलियों के बाद, सामने कुछ नहीं दिखता... और दुश्मन को, तुम्हारी जगह पता!',
       'कुछ गोलियों के बाद {सामने कुछ नहीं दिखता}… और दुश्मन को {तुम्हारी जगह} पता!',
       "A few shots in, {you can't see a thing}… and the enemy {knows where you are}!")
e.line('अठारह सौ चौरासी में, फ़्रांस के पॉल वियेल ने, बनाया नया बारूद: पूद्र बी।',
       '1884 में फ़्रांस के {पॉल वियेल} ने बनाया नया बारूद: {Poudre B}।',
       "In 1884, France's {Paul Vieille} made a new powder: {Poudre B}.")
e.line('ये बना, रुई से! रुई को तेज़ाब में डुबोकर, बनी नाइट्रोसेल्यूलोज़।',
       'ये बना {रुई} से! रुई को {तेज़ाब} में डुबोकर बनी {नाइट्रोसेल्यूलोज़}।',
       'It came from {cotton}! Cotton soaked in {acid} becomes {nitrocellulose}.')
e.line('ये जलकर, लगभग पूरा, गैस बन जाता है... न राख, न घना धुआँ।',
       'ये जलकर लगभग {पूरा गैस} बन जाता है… न राख, न {घना धुआँ}।',
       'It burns almost {entirely into gas}… no soot, no {thick smoke}.')
e.line('और ताक़त? उतने ही वज़न में, करीब तीन गुना!',
       'और ताक़त? उतने ही वज़न में {करीब तीन गुना}!',
       'And the power? {About three times} for the same weight!')
e.line('अठारह सौ छियासठ: फ़्रांस की लेबेल, बिना धुएँ वाली, पहली फ़ौजी राइफ़ल!',
       "1886: फ़्रांस की {Lebel}, बिना धुएँ वाली {पहली फ़ौजी राइफ़ल}!",
       "1886: France's {Lebel} became the {first smokeless military rifle}!")
e.line('धुआँ गया, और आई एक मशहूर राइफ़ल... पुलिस वाली थ्री-नॉट-थ्री! कल शाम साढ़े सात बजे।',
       'धुआँ गया, और आई एक मशहूर राइफ़ल… {पुलिस वाली .303}! कल शाम 7:30 बजे।',
       'The smoke cleared, and in came a legend… {the police .303}! Tomorrow, 7:30 PM.')

# ---------- timeline ----------
e.set('smokeA', 'op', 0).set('smokeA', 'sc', 0.55, pivot=[500, 300])
e.set('residB', 'op', 0).set('puffB', 'op', 0).set('gasB', 'op', 0).set('nfC', 'op', 0)
# hook: volley, smoke builds, question
for i, (x, y) in enumerate(MUZ):
    e.muzzle(round(0.12 + 0.16 * i, 2), x, y, size=0.7)
e.anim('smokeA', 'op', 0.3, 1, 1.1).anim('smokeA', 'sc', 0.3, 1.15, 1.8, 'out')
e.qmark(1.5, 'l1.end', 470, 210, size=110)
# l2: black powder burns
e.cam('l2', 1430, 320, 1.35, 0.5).sfx('whoosh', 'l2')
e.label('l2@0.1', 'l2@0.5', 1430, 220, 'काला बारूद', 'BLACK POWDER')
e.flash('l2@0.3', 1430, 390, 110, 0.5)
e.anim('grainsB', 'op', 'l2@0.32', 0, 0.3).anim('residB', 'op', 'l2@0.34', 1, 0.4)
e.anim('puffB', 'op', 'l2@0.34', 1, 0.4).anim('puffB', 'ty', 'l2@0.34', -50, 1.2, 'out')
e.label('l2@0.55', 'l2.end', 1430, 376, 'आधे से ज़्यादा ठोस', '~56% SOLIDS', side='left', color='red', dx=-120)
# l3: blind, and the enemy sees you
e.cam('l3', 470, 320, 1.1, 0.5)
for i, (x, y) in enumerate(MUZ):
    e.muzzle(['l3', round(0.06 + 0.07 * i, 2)], x, y, size=0.6)
e.anim('smokeA', 'sc', 'l3@0.1', 1.3, 1.2, 'out')
e.label('l3@0.12', 'l3@0.5', 300, 250, 'कुछ नहीं दिखता', 'ZERO VISIBILITY')
e.focus('l3@0.55', 'l3.end', 520, 290, 150, 'दुश्मन को जगह पता!', 'POSITION GIVEN AWAY', color='red')
# l4: Poudre B
e.stamp('l4', 'l4.end', 'Poudre B', 'पहला कामयाब धुआँ-रहित बारूद · पॉल वियेल', 'FRANCE · 1884', bigSize=150)
# l5: cotton + acid
e.cam('l5', 2600, 300, 1.35, 0.5).sfx('whoosh', 'l5')
e.label('l5@0.08', 'l5@0.4', 2600, 120, 'रुई', 'COTTON', side='top')
e.anim('cottonC', 'ty', 'l5@0.3', 220, 0.45, 'in').sfx('hit', 'l5@0.4')
e.label('l5@0.4', 'l5.end', 2720, 380, 'तेज़ाब', 'NITRIC + SULPHURIC ACID', side='right', color='green')
e.anim('cottonC', 'op', 'l5@0.6', 0, 0.3).anim('nfC', 'op', 'l5@0.62', 1, 0.3)
e.label('l5@0.7', 'l5.end', 2600, 420, 'नाइट्रोसेल्यूलोज़', 'NITROCELLULOSE', side='bottom', color='ora')
# l6: smokeless burns to gas
e.cam('l6', 1890, 320, 1.35, 0.5).sfx('whoosh', 'l6')
e.flash('l6@0.15', 1890, 400, 110, 0.5)
e.anim('flakesB', 'op', 'l6@0.17', 0, 0.3)
e.anim('gasB', 'op', 'l6@0.2', 1, 0.2).anim('gasB', 'ty', 'l6@0.2', -90, 0.9, 'out').anim('gasB', 'op', 'l6@0.6', 0.35, 0.3)
e.label('l6@0.3', 'l6.end', 1890, 220, 'लगभग सब गैस', 'ALMOST ALL GAS', color='green')
# l7: power
e.card('l7', 'l7.end', 'उतने ही वज़न में ताक़त', [
    {'icon': 'x', 'text': 'काला बारूद', 'tag': '1×', 'at': 'l7@0.2'},
    {'icon': 'ok', 'text': 'Poudre B', 'tag': '≈3×', 'at': 'l7@0.55', 'win': True}])
# l8: the Lebel
e.stamp('l8', 'l8.end', 'लेबेल · 1886', 'बिना धुएँ वाली पहली फ़ौजी राइफ़ल', 'FRANCE · FUSIL MLE 1886', bigSize=130)
# l9: same line of riflemen, clear air
e.cam('l9', 470, 320, 1.1, 0.5)
e.anim('smokeA', 'op', 'l9', 0, 0.45)
for i, (x, y) in enumerate(MUZ):
    e.muzzle(['l9', round(0.08 + 0.08 * i, 2)], x, y, size=0.5)
e.label('l9@0.2', 'l9@0.5', 470, 250, 'साफ़ नज़ारा', 'CLEAR VIEW', color='green')
e.endcard('l9@0.5', 'पुलिस वाली थ्री-नॉट-थ्री')
e.write()
