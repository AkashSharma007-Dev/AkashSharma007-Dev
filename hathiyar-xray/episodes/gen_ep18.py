"""EP18 · The 'silencer': Hiram Percy Maxim's 1909 patent, how a suppressor muffles, and the movie myth. Writes ep18.json + ep18.svg."""
from epkit import Ep, rect, circ, ell, line, path, text, group, stroke

e = Ep(18, era='1909',
       hook={'kicker': 'बाइक वाला साइलेंसर', 'title': 'बंदूक में भी?'},
       cover={'kicker': 'बाइक वाला साइलेंसर', 'title': 'बंदूक में भी?', 'pill': 'साइलेंसर का सच · 1909'},
       compactKicker='1909 · EP 18', compact='साइलेंसर का सच',
       frameTag='X-RAY · SILENCER / SUPPRESSOR', frameTag2='1909',
       cam0={'x': 520, 'y': 350, 's': 1.05}, coverT=3.6)


def puff(cx, cy, k=1.0, op=0.4):
    return ''.join(circ(round(cx + dx * k, 1), round(cy + dy * k, 1), round(r * k, 1), None, style=f'fill:#9cb4ca;opacity:{op}')
                   for dx, dy, r in ((0, 0, 26), (-22, 8, 18), (22, 6, 20), (0, -16, 18)))


# ---------- Zone A: a motorcycle silencer ----------
e.s(path('M70,240 Q90,380 220,384 L300,384', None, style=stroke(16) + ';fill:none'),
    path('M300,356 L760,348 Q804,352 816,380 Q804,408 760,412 L300,404 Z', 'p', id='mufA', style='fill:rgba(92,214,255,.10)'),
    ell(816, 380, 8, 22, 'pd'),
    group('puffA', puff(872, 378, 1.5, 0.6), puff(960, 364, 1.9, 0.42)),
    text(470, 470, 'MOTORCYCLE SILENCER · MUFFLER'))

# ---------- Zone B: pistol with suppressor, cutaway ----------
baffles = ''.join(path(f'M{x},254 Q{x + 30},268 {x + 34},280 M{x},306 Q{x + 30},292 {x + 34},280', None,
                       style=stroke(4, '#ffc65a') + ';fill:none') for x in range(1600, 1940, 56))
e.s(rect(1200, 250, 360, 60, 'p', rx=6, style='fill:rgba(92,214,255,.10)'),
    path('M1230,310 L1330,310 L1318,430 Q1314,446 1296,446 L1250,446 Q1232,444 1236,426 Z', 'p', style='fill:rgba(92,214,255,.06)'),
    path('M1330,310 Q1334,348 1364,350 L1384,350 Q1394,340 1394,310', 'pd'),
    rect(1560, 248, 400, 64, 'p', rx=14, style='fill:rgba(92,214,255,.07)'),
    group('bafB', baffles), line(1560, 280, 1960, 280, 'pf'))

# ---------- Zone C: a balloon ----------
e.s(group('ballC', circ(2600, 290, 110, None, style='fill:#ff5a4f;opacity:.55;stroke:#ffb0a8;stroke-width:3'),
          path('M2592,400 L2600,412 L2608,400 Z', None, style='fill:#ff5a4f'),
          path('M2600,412 Q2590,450 2604,490', None, style=stroke(3, '#ffb0a8') + ';fill:none')))

# ---------- Zone D: supersonic bullet and its shock cone ----------
e.s(line(3000, 380, 3900, 380, 'dimline'),
    group('bulD', path('M3030,300 Q3096,276 3140,300 Q3096,324 3030,300 Z', 'lead'),
          path('M3140,300 L2900,170 M3140,300 L2900,430', None, style=stroke(5, '#ffb31f') + ';fill:none;stroke-dasharray:14 9')))

# ---------- voice ----------
e.line('बाइक का साइलेंसर तो पता है... बंदूक वाला, क्या आवाज़ गायब कर देता है?',
       'बाइक का {साइलेंसर} तो पता है… बंदूक वाला क्या {आवाज़ गायब} कर देता है?',
       'You know a bike {silencer}… but does a gun one really {erase the sound}?')
e.line('उन्नीस सौ नौ, पेटेंट: हिराम पर्सी मैक्सिम... मैक्सिम गन वाले के बेटे!',
       '1909 का पेटेंट: {हिराम पर्सी मैक्सिम}… {मैक्सिम गन} वाले के बेटे!',
       '1909 patent: {Hiram Percy Maxim}… son of the {Maxim gun} inventor!')
e.line('धमाका असल में, गैस का अचानक फटना है... जैसे गुब्बारा फूटे।',
       'धमाका असल में {गैस का अचानक फटना} है… जैसे {गुब्बारा} फूटे।',
       'A gunshot is really {gas bursting out}… like a {balloon popping}.')
e.line('साइलेंसर के अंदर कई कमरे... गैस घूमकर, धीमी और ठंडी होती है, और आवाज़ कम।',
       'अंदर {कई कमरे}… गैस घूमकर {धीमी और ठंडी} होती है… और {आवाज़ कम}।',
       'Inside are {many chambers}… the gas swirls, {slows and cools}… and {the noise drops}.')
e.line('पर फ़िल्मों वाली पिट-पिट? झूठ! आवाज़ कम होती है, ख़त्म नहीं।',
       'पर फ़िल्मों वाली {पिट-पिट}? {झूठ}! आवाज़ कम होती है, ख़त्म नहीं।',
       'But the movie {"pfft"}? A {myth}! Quieter, not silent.')
e.line('और आवाज़ से तेज़ गोली, रास्ते भर, अपना धमाका करती है।',
       'और {आवाज़ से तेज़} गोली रास्ते भर {अपना धमाका} करती है।',
       'And a bullet {faster than sound} makes {its own crack} all the way.')
e.line('इसलिए जानकार इसे कहते हैं, सप्रेसर... आवाज़ दबाने वाला, मिटाने वाला नहीं।',
       'इसलिए जानकार कहते हैं {सप्रेसर}… आवाज़ {दबाने} वाला, मिटाने वाला नहीं।',
       'So experts call it a {suppressor}… it {muffles}, it does not erase.')
e.line('अब बारी उस गन की, जिसे कहा गया, खाई की झाड़ू... टॉमी गन! कल शाम साढ़े सात बजे।',
       'अब बारी उस गन की, जिसे कहा गया {खाई की झाड़ू}… {टॉमी गन}! कल शाम 7:30 बजे।',
       'Next: the gun called the {trench broom}… the {Tommy Gun}! Tomorrow, 7:30 PM.')

# ---------- timeline ----------
e.set('puffA', 'op', 0)
# hook: the bike silencer puffs, then the gun one
for t0 in (0.1, 0.75):
    e.anim('puffA', 'op', t0, 1, 0.1).anim('puffA', 'tx', t0, 0, 0.01).anim('puffA', 'tx', round(t0 + 0.02, 2), 70, 0.5, 'out')
    e.anim('puffA', 'op', round(t0 + 0.35, 2), 0, 0.2)
e.label(0.2, 'l1@0.5', 560, 352, 'बाइक साइलेंसर', 'MOTORCYCLE MUFFLER', color='ora')
e.cam('l1@0.5', 1600, 300, 1.15, 0.45).sfx('whoosh', 'l1@0.5')
e.qmark('l1@0.62', 'l1.end', 1760, 200, size=90)
# l2: the patent
e.stamp('l2', 'l2.end', '1909', 'हिराम पर्सी मैक्सिम · मैक्सिम गन वाले के बेटे', 'US PATENT 916,885', bigSize=170)
# l3: the balloon
e.cam('l3', 2600, 310, 1.25, 0.45).sfx('whoosh', 'l3')
e.set('ballC', 'sc', 1, pivot=[2600, 290])
e.anim('ballC', 'sc', 'l3@0.2', 1.1, 0.4)
e.label('l3@0.08', 'l3.end', 2600, 180, 'गैस का अचानक फटना', 'SUDDEN GAS BURST', color='red')
e.anim('ballC', 'sc', 'l3@0.66', 1.3, 0.05).anim('ballC', 'op', 'l3@0.68', 0, 0.04)
e.flash('l3@0.67', 2600, 290, 140, 0.4).sparks('l3@0.67', 2600, 290, n=18, speed=[160, 320], life=0.6).sfx('hit', 'l3@0.67')
# l4: inside the suppressor
e.cam('l4', 1730, 290, 1.5, 0.45).sfx('whoosh', 'l4')
e.draw('l4@0.02', ['bafB'], 0.6)
e.label('l4@0.1', 'l4@0.55', 1760, 248, 'कई कमरे', 'BAFFLES')
e.flash('l4@0.25', 1560, 280, 50, 0.3)
zig = [[1562, 280], [1598, 264], [1630, 296], [1654, 264], [1686, 296], [1710, 264], [1742, 296], [1766, 264],
       [1798, 296], [1822, 264], [1854, 296], [1878, 264], [1910, 296], [1958, 280]]
for k, d in enumerate((1.7, 1.9, 2.1)):
    e.travel(['l4', round(0.27 + 0.08 * k, 2)], zig, dur=d, r=8 - k, ease='out')
e.label('l4@0.6', 'l4.end', 1760, 312, 'धीमी, ठंडी गैस', 'SLOWER · COOLER GAS', side='bottom', color='green')
# l5: still loud
e.cam('l5', 1620, 300, 1.05, 0.4)
e.muzzle('l5@0.06', 1960, 280, size=0.55)
e.stamp('l5@0.32', 'l5.end', 'कम, ख़त्म नहीं!', 'फ़िल्मों वाली पिट-पिट = झूठ', 'QUIETER · NOT SILENT', bigSize=120)
# l6: the sonic crack
e.cam('l6', 3420, 300, 1.05, 0.45).sfx('whoosh', 'l6')
e.anim('bulD', 'tx', 'l6@0.12', 760, 1.3, 'lin')
e.sfx('hit', 'l6@0.5')
e.label('l6@0.45', 'l6.end', 3420, 380, 'धड़ाक!', 'SONIC CRACK', side='bottom', color='ora')
# l7: the name
e.card('l7', 'l7.end', 'नाम का सच', [
    {'icon': 'x', 'text': 'साइलेंसर · आवाज़ ग़ायब', 'tag': 'MYTH', 'at': 'l7@0.2'},
    {'icon': 'ok', 'text': 'सप्रेसर · आवाज़ कम', 'tag': 'FACT', 'at': 'l7@0.5', 'win': True}])
# l8: teaser
e.cam('l8', 520, 350, 1.05, 0.45)
e.endcard('l8@0.42', 'खाई की झाड़ू · टॉमी गन')
e.write()
