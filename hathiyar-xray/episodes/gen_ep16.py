"""EP16 · .303 Lee-Enfield (1895): bolt action, 10-round magazine, the Mad Minute, India. Writes ep16.json + ep16.svg."""
import random
from epkit import Ep, rect, circ, line, path, text, group, cart

e = Ep(16, era='1895',
       hook={'kicker': 'पुलिस वाली थ्री-नॉट-थ्री', 'title': '1895 की राइफ़ल?'},
       cover={'kicker': 'पुलिस वाली थ्री-नॉट-थ्री', 'title': '1895 की राइफ़ल?', 'pill': '.303 Lee-Enfield · ली-एनफ़ील्ड'},
       compactKicker='1895 · EP 16', compact='.303 ली-एनफ़ील्ड',
       frameTag='X-RAY · .303 LEE-ENFIELD', frameTag2='1895',
       cam0={'x': 480, 'y': 350, 's': 1.05}, coverT=1.3)
rnd = random.Random(16)

# ---------- Zone A: the rifle ----------
e.s(path('M60,296 L240,322 L240,362 L70,398 Q50,350 60,296 Z', 'wood'),
    rect(240, 316, 150, 40, 'p', rx=4),
    path('M390,318 L850,318 Q866,320 866,330 L866,342 Q860,350 850,350 L390,354 Z', 'wood'),
    path('M866,318 L898,322 L898,344 L866,348 Z', 'p'), rect(898, 326, 22, 12, 'p'),
    path('M890,318 L894,306 L898,318', 'pd'), rect(420, 306, 26, 10, 'p'),
    rect(300, 354, 50, 46, 'p', rx=3), path('M356,356 Q352,382 372,386 L380,386', 'pd'),
    group('knobA', line(272, 336, 262, 352, 'p', style='stroke-width:6'), circ(260, 356, 9)),
    text(360, 470, '.303 LEE-ENFIELD · SMLE'))

# ---------- Zone B: bolt-action cutaway ----------
mag_rest = cart(1580, 410, 80, 26, 28) + cart(1570, 442, 80, 26, 28)
e.s(text(1720, 200, 'BOLT ACTION · CUTAWAY'),
    rect(1300, 250, 440, 110, 'p', rx=6, style='fill:rgba(92,214,255,.08)'),
    rect(1740, 270, 420, 70, 'p'), line(1740, 305, 2160, 305, 'pf'),
    rect(1560, 360, 110, 120, 'p', style='fill:rgba(92,214,255,.06)'), mag_rest,
    group('rndB', cart(1570, 378, 80, 26, 28)),
    group('caseB', cart(1640, 305, 100, 30, 0)),
    group('boltB', rect(1380, 290, 260, 30, 'pd'),
          group('handleB', line(1420, 305, 1456, 345, 'p', style='stroke-width:7'), circ(1460, 350, 12))))

# ---------- Zone C: magazine and charger ----------
lo = ''.join(cart(2572 + (i % 2) * 12, 444 + i * 19, 90, 18, 26, primer=False) for i in range(5))
hi = ''.join(cart(2572 + (i % 2) * 12, 349 + i * 19, 90, 18, 26, primer=False) for i in range(5))
chg = rect(2566, 130, 8, 100, 'p') + ''.join(cart(2572, 140 + i * 19, 90, 18, 26, primer=False) for i in range(5))
e.s(path('M2560,330 L2560,540 L2720,540 L2720,330', 'p', style='fill:rgba(92,214,255,.06)'),
    group('magLo', lo), group('magHi', hi), group('chgC', chg),
    text(2640, 590, 'MAGAZINE · 10 ROUNDS'))

# ---------- Zone D: the Mad Minute target ----------
e.s(circ(3400, 320, 150, 'p'), circ(3400, 320, 100, 'pd'), circ(3400, 320, 50, 'pd'), circ(3400, 320, 10, 'p'),
    text(3400, 512, '300 YARDS · ONE MINUTE'))
HITS = []
for i in range(15):
    a, r = rnd.random() * 6.283, 8 + rnd.random() * 70
    x, y = round(3400 + r * __import__('math').cos(a), 1), round(320 + r * __import__('math').sin(a), 1)
    HITS.append((f'h{i + 1}', x, y))
    e.s(group(f'h{i + 1}', circ(x, y, 9, None, style='fill:#ff5a4f;stroke:#ffd0c8;stroke-width:2')))

# ---------- voice ----------
e.line('पुलिस वाली थ्री-नॉट-थ्री... ये डिज़ाइन, सवा सौ साल से भी पुराना है!',
       'पुलिस वाली {थ्री-नॉट-थ्री}… ये डिज़ाइन {सवा सौ साल} से भी पुराना है!',
       'The police {.303}… its design is {over 125 years} old!')
e.line('नाम में ही राज़ है: जेम्स ली का बोल्ट... और एनफ़ील्ड फ़ैक्ट्री की, नली की धारियाँ।',
       'नाम में ही राज़: {जेम्स ली} का बोल्ट… और {एनफ़ील्ड} फ़ैक्ट्री की धारियाँ।',
       "The name says it all: {James Lee's} bolt… and {Enfield} factory rifling.")
e.line('बोल्ट ऊपर, पीछे: खाली खोखा बाहर... आगे, नीचे: नई गोली अंदर।',
       'बोल्ट {ऊपर, पीछे}: खोखा बाहर… {आगे, नीचे}: नई गोली अंदर।',
       'Bolt {up and back}: case out… {forward and down}: new round in.')
e.line('मैगज़ीन में दस गोलियाँ... और पाँच-पाँच की पट्टी से, फटाफट भराई।',
       'मैगज़ीन में {10 गोलियाँ}… और {5-5 की पट्टी} से फटाफट भराई।',
       'A {10-round} magazine… reloaded fast with {5-round chargers}.')
e.line('अंग्रेज़ी फ़ौज का टेस्ट: एक मिनट में, पंद्रह गोलियाँ, तीन सौ गज़ दूर निशाने पर!',
       'अंग्रेज़ी फ़ौज का टेस्ट: {1 मिनट} में {15 गोलियाँ}, {300 गज़} दूर निशाने पर!',
       'The British Army test: {15 hits} in {one minute} at {300 yards}!')
e.line('पहले विश्वयुद्ध में, लाखों भारतीय सिपाही, यही राइफ़ल लेकर लड़े।',
       'पहले विश्वयुद्ध में {लाखों भारतीय सिपाही} यही राइफ़ल लेकर लड़े।',
       'In World War I, {lakhs of Indian soldiers} fought with this rifle.')
e.line('और ये बनती थी, भारत में ही... बंगाल के इशापुर में।',
       'और ये बनती थी {भारत में ही}… बंगाल के {इशापुर} में।',
       'And it was made {right here in India}… at {Ishapore}, Bengal.')
e.line('यूपी पुलिस ने, छब्बीस जनवरी, दो हज़ार बीस को, इसे विदा किया... पचहत्तर साल बाद।',
       '{UP पुलिस} ने {26 जनवरी 2020} को इसे विदा किया… {75 साल} बाद।',
       '{UP Police} retired it on {26 January 2020}… after {75 years}.')
e.line('और एक पिस्तौल, जिसका नाम था, बमतुल बुख़ारा! किसकी? कल शाम साढ़े सात बजे।',
       'और एक पिस्तौल, जिसका नाम था {बमतुल बुख़ारा}! किसकी? कल शाम 7:30 बजे।',
       'And a pistol with a name: {Bamtul Bukhara}! Whose? Tomorrow, 7:30 PM.')

# ---------- timeline ----------
e.set('magLo', 'op', 0).set('magHi', 'op', 0).set('chgC', 'op', 0)
e.set('handleB', 'rot', 0, pivot=[1420, 305]).set('caseB', 'rot', 0, pivot=[1690, 305])
for gid, x, y in HITS:
    e.set(gid, 'op', 0)
# hook
e.muzzle(0.2, 920, 332, size=0.9)
e.cam(0.55, 340, 345, 1.7, 0.4)
e.anim('knobA', 'ty', 0.7, -22, 0.15).anim('knobA', 'tx', 0.86, -40, 0.18).sfx('click', 0.7)
e.anim('knobA', 'tx', 1.2, 0, 0.18).anim('knobA', 'ty', 1.4, 0, 0.15).sfx('click', 1.4)
e.label('l1@0.2', 'l1@0.58', 430, 318, 'पुलिस वाली .303', 'THE POLICE RIFLE', color='ora')
e.label('l1@0.58', 'l1.end', 325, 400, '1895 से', 'DESIGN SINCE 1895', side='bottom', color='green')
# l2
e.cam('l2', 480, 350, 1.05, 0.45)
e.label('l2@0.1', 'l2.end', 262, 352, 'ली · बोल्ट', 'JAMES PARIS LEE', side='bottom')
e.label('l2@0.5', 'l2.end', 700, 318, 'एनफ़ील्ड · धारियाँ', 'RSAF ENFIELD · RIFLING', color='ora')
# l3: the bolt cycle
e.cam('l3', 1680, 320, 1.15, 0.45).sfx('whoosh', 'l3')
e.anim('handleB', 'rot', 'l3@0.05', -95, 0.18).sfx('click', 'l3@0.05')
e.anim('boltB', 'tx', 'l3@0.16', -160, 0.25).anim('caseB', 'tx', 'l3@0.16', -160, 0.25)
e.anim('caseB', 'ty', 'l3@0.4', -240, 0.35, 'out').anim('caseB', 'rot', 'l3@0.4', -110, 0.35).anim('caseB', 'op', 'l3@0.6', 0, 0.12)
e.label('l3@0.36', 'l3@0.7', 1540, 250, 'खोखा बाहर', 'EMPTY CASE OUT', color='red')
e.anim('rndB', 'ty', 'l3@0.5', -73, 0.12)
e.anim('boltB', 'tx', 'l3@0.62', 0, 0.2).anim('rndB', 'tx', 'l3@0.62', 70, 0.2)
e.anim('handleB', 'rot', 'l3@0.84', 0, 0.12).sfx('click', 'l3@0.86')
e.label('l3@0.72', 'l3.end', 1720, 340, 'नई गोली अंदर', 'NEW ROUND CHAMBERED', side='bottom', color='green')
# l4: magazine and chargers
e.cam('l4', 2640, 350, 1.2, 0.45).sfx('whoosh', 'l4')
e.anim('chgC', 'op', 'l4@0.05', 1, 0.15)
e.label('l4@0.08', 'l4@0.5', 2720, 435, '10 गोलियाँ', '10-ROUND MAGAZINE', side='right')
e.anim('chgC', 'ty', 'l4@0.35', 200, 0.22, 'in').sfx('click', 'l4@0.5').anim('magLo', 'op', 'l4@0.5', 1, 0.05).anim('chgC', 'op', 'l4@0.5', 0, 0.05)
e.anim('chgC', 'ty', 'l4@0.56', 0, 0.01).anim('chgC', 'op', 'l4@0.58', 1, 0.1)
e.anim('chgC', 'ty', 'l4@0.7', 105, 0.2, 'in').sfx('click', 'l4@0.84').anim('magHi', 'op', 'l4@0.84', 1, 0.05).anim('chgC', 'op', 'l4@0.84', 0, 0.05)
e.label('l4@0.55', 'l4.end', 2560, 180, '5 की पट्टी', '5-ROUND CHARGER', side='left', color='ora')
# l5: the Mad Minute
e.cam('l5', 3400, 330, 1.25, 0.45).sfx('whoosh', 'l5')
for k, (gid, x, y) in enumerate(HITS):
    t0 = ['l5', round(0.08 + 0.034 * k, 3)]
    e.anim(gid, 'op', t0, 1, 0.04).sfx('hit', t0)
e.stamp('l5@0.64', 'l5.end', 'मैड मिनट', '1 मिनट · 15 गोलियाँ · 300 गज़', 'MAD MINUTE · BRITISH ARMY', bigSize=140)
# l6 - l7
e.card('l6', 'l7.end', 'पहला विश्वयुद्ध और भारत', [
    {'icon': 'n', 'n': '1', 'text': 'लाखों भारतीय सिपाही', 'tag': '1914–18', 'at': 'l6@0.25'},
    {'icon': 'n', 'n': '2', 'text': 'इशापुर (बंगाल) में बनी', 'tag': 'ISHAPORE', 'at': 'l7@0.15'}])
# l8
e.stamp('l8', 'l8.end', '26 जनवरी 2020', 'यूपी पुलिस की आख़िरी परेड · 75 साल बाद', 'UP POLICE · .303 RETIRED', bigSize=120)
# l9
e.cam('l9', 480, 350, 1.05, 0.45)
e.endcard('l9@0.35', 'बमतुल बुख़ारा')
e.write()
