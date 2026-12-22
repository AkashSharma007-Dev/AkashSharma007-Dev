"""EP13 · Gatling gun (1862). Writes ep13.json + ep13.svg."""
import math
from epkit import Ep, rect, circ, line, path, text, group

e = Ep(13, era='1862',
       hook={'kicker': '1862 · एक डॉक्टर का आविष्कार', 'title': 'जान बचाने वाली गन?'},
       cover={'kicker': '1862 · एक डॉक्टर का आइडिया', 'title': 'जान बचाने वाली गन?', 'pill': 'घूमती नलियाँ · Gatling Gun'},
       compactKicker='1862 · EP 13', compact='गैटलिंग गन',
       frameTag='X-RAY · GATLING GUN', frameTag2='1862',
       cam0={'x': 1640, 'y': 330, 's': 1.0}, coverT=0.47)

# ---------- Zone A: front view, six barrels ----------
muzzles = ''
for k in range(6):
    a = math.radians(-90 + 60 * k)
    x, y = 470 + 100 * math.cos(a), 300 + 100 * math.sin(a)
    muzzles += circ(round(x, 1), round(y, 1), 30) + circ(round(x, 1), round(y, 1), 11, 'pd')
e.s(circ(470, 300, 150, 'pd'),
    path('M430,140 L510,140 L494,182 L446,182 Z', 'brass'),
    rect(240, 330, 18, 260, 'p', rx=8), rect(682, 330, 18, 260, 'p', rx=8), line(258, 460, 682, 460, 'pd'),
    text(470, 122, 'LOAD'), text(640, 306, 'FIRE', anchor='start'), text(470, 480, 'EJECT'), text(300, 306, 'COOL', anchor='end'),
    group('barrelsF', circ(470, 300, 100, 'pf'), muzzles, circ(470, 300, 34)))

# ---------- Zone B: side view ----------
spokes = ''.join(line(1500, 470, round(1500 + 104 * math.cos(math.radians(a)), 1), round(470 + 104 * math.sin(math.radians(a)), 1), 'pd')
                 for a in range(0, 360, 45))
e.s(text(1720, 615, 'GATLING GUN · 1862 · SIDE VIEW'),
    circ(1500, 470, 110, 'pd'), circ(1500, 470, 12), spokes, path('M1500,470 L1180,560', 'p'),
    group('barrelsS', rect(1400, 268, 680, 16, 'p'), rect(1400, 296, 680, 16, 'p'), rect(1400, 324, 680, 16, 'p')),
    rect(1700, 258, 14, 92, 'p'), rect(2040, 258, 14, 92, 'p'),
    rect(1250, 236, 150, 136, 'p', rx=8),
    rect(1290, 150, 70, 86, 'brass'), line(1300, 172, 1350, 172, 'pd', style='stroke:#ffc65a'),
    line(1300, 194, 1350, 194, 'pd', style='stroke:#ffc65a'), line(1300, 216, 1350, 216, 'pd', style='stroke:#ffc65a'),
    line(1200, 304, 1250, 304, 'p'),
    group('crank', circ(1200, 304, 40, 'pd'), line(1200, 304, 1200, 256, 'p', style='stroke-width:6'), circ(1200, 252, 10)))

# ---------- voice ----------
e.line('एक डॉक्टर ने मशीनगन बनाई... ताकि जंग में, कम लोग मरें!',
       'एक {डॉक्टर} ने मशीनगन बनाई… ताकि जंग में {कम लोग मरें}!',
       'A {doctor} built a machine gun… so that {fewer people would die} in war!')
e.line('नाम था रिचर्ड गैटलिंग... अठारह सौ बासठ में, अमेरिकी पेटेंट।',
       'नाम था {रिचर्ड गैटलिंग}… 1862 में अमेरिकी पेटेंट।',
       'His name: {Richard Gatling}… US patent, 1862.')
e.line('छह नलियाँ, एक गोल घेरे में... और पीछे, एक हैंडल।',
       '{छह नलियाँ} एक गोल घेरे में… और पीछे एक {हैंडल}।',
       '{Six barrels} in a ring… and a {crank handle} at the back.')
e.line('हैंडल घुमाओ, तो नलियाँ घूमती हैं... और ऊपर से, कारतूस गिरते जाते हैं।',
       'हैंडल घुमाओ तो {नलियाँ घूमती} हैं… और ऊपर से {कारतूस गिरते} जाते हैं।',
       'Turn the crank and {the barrels spin}… while {cartridges drop in} from the top.')
e.line('हर नली, एक चक्कर में, एक बार भरती है, चलती है, खोखा फेंकती है, और ठंडी होती है।',
       'हर नली एक चक्कर में: {भरो, चलाओ, खोखा फेंको}… और {ठंडी} हो जाओ।',
       'Each barrel, every turn: {load, fire, eject}… then {cool down}.')
e.line('पहले ही मॉडल से, मिनट में करीब दो सौ गोलियाँ!',
       'पहले ही मॉडल से मिनट में करीब {200 गोलियाँ}!',
       'Even the first model: about {200 rounds a minute}!')
e.line('गैटलिंग ने लिखा: एक आदमी, सौ का काम करेगा... तो बड़ी फ़ौजों की ज़रूरत ही नहीं रहेगी।',
       'गैटलिंग ने लिखा: {एक आदमी, सौ का काम}… तो बड़ी फ़ौजों की ज़रूरत नहीं रहेगी।',
       'Gatling wrote: {one man doing the work of a hundred}… no need for big armies.')
e.line('हुआ उल्टा... और यही घूमती नलियाँ, आज कई लड़ाकू विमानों की तोपों में हैं।',
       'हुआ {उल्टा}… और यही घूमती नलियाँ आज कई {लड़ाकू विमानों} की तोपों में हैं।',
       'The opposite happened… and spinning barrels still arm many {fighter-jet cannons}.')
e.line('पर हैंडल घुमाने को, हाथ चाहिए था... फिर एक गन, अपने ही झटके से चलने लगी! कल शाम साढ़े सात बजे।',
       'पर हैंडल घुमाने को हाथ चाहिए था… फिर एक गन {अपने ही झटके से} चलने लगी! कल शाम 7:30 बजे।',
       'But the crank still needed a hand… then a gun began running {on its own recoil}! Tomorrow, 7:30 PM.')

# ---------- timeline ----------
MZ = [(2080, 276), (2080, 304), (2080, 332)]
e.set('crank', 'rot', 0, pivot=[1200, 304]).set('barrelsF', 'rot', 0, pivot=[470, 300])
# hook: cranking and firing
e.anim('crank', 'rot', 0.1, 1080, 3.4, 'lin')
for k in range(8):
    x, y = MZ[k % 3]
    e.muzzle(round(0.2 + 0.22 * k, 2), x, y, size=0.55)
e.label('l1@0.45', 'l1.end', 1600, 268, 'डॉक्टर का आविष्कार', 'DR. RICHARD GATLING', color='ora')
# l2: patent
e.stamp('l2', 'l2.end', '4 नवंबर 1862', 'रिचर्ड गैटलिंग · अमेरिकी पेटेंट', 'REVOLVING BATTERY-GUN', bigSize=130)
# l3: six barrels, one crank
e.cam('l3', 470, 300, 1.15, 0.5).sfx('whoosh', 'l3')
e.draw('l3@0.02', ['barrelsF'], 0.6)
e.label('l3@0.2', 'l3@0.55', 470, 200, 'छह नलियाँ', 'SIX BARRELS')
e.cam('l3@0.55', 1260, 300, 1.3, 0.4).sfx('whoosh', 'l3@0.55')
e.label('l3@0.65', 'l3.end', 1200, 252, 'हैंडल', 'CRANK', color='ora')
# l4: crank turns, cartridges fall in
e.anim('crank', 'rot', 'l4', 1800, 3.0, 'lin')
for t0 in (0.35, 0.5, 0.65):
    e.travel(f'l4@{t0}', [[1325, 170], [1325, 290]], dur=0.3, r=9, ease='in')
e.label('l4@0.3', 'l4.end', 1325, 150, 'ऊपर से कारतूस', 'GRAVITY FEED')
# l5: the cycle, front view
e.cam('l5', 470, 300, 1.15, 0.5).sfx('whoosh', 'l5')
e.anim('barrelsF', 'rot', 'l5', 360, 3.4, 'lin')
e.label('l5@0.05', 'l5.end', 470, 200, 'भरो', 'LOAD', color='green')
e.label('l5@0.28', 'l5.end', 570, 300, 'चलाओ', 'FIRE', side='right', color='red')
e.flash('l5@0.28', 570, 300, 52, 0.3)
e.label('l5@0.5', 'l5.end', 470, 400, 'खोखा बाहर', 'EJECT', side='bottom')
e.label('l5@0.72', 'l5.end', 370, 300, 'ठंडी', 'COOL', side='left')
# l6: rate of fire
e.cam('l6', 1660, 320, 0.95, 0.5)
e.anim('crank', 'rot', 'l6', 2520, 1.6, 'lin')
for k in range(6):
    x, y = MZ[k % 3]
    e.muzzle(f'l6@{0.02 + 0.07 * k:.2f}', x, y, size=0.55)
e.stamp('l6@0.45', 'l6.end', '~200', 'गोलियाँ हर मिनट · पहले ही मॉडल से', 'GATLING · 1862', bigSize=170)
# l7 - l8: the hope and the irony
e.card('l7', 'l7.end', 'गैटलिंग का ख़त · 1877', [
    {'icon': 'n', 'n': '1', 'text': 'एक आदमी = सौ का काम', 'at': 'l7@0.15'},
    {'icon': 'n', 'n': '2', 'text': 'बड़ी फ़ौजों की ज़रूरत ख़त्म?', 'at': 'l7@0.55'}])
e.stamp('l8', 'l8.end', 'हुआ उल्टा', 'घूमती नलियाँ आज भी · लड़ाकू विमानों में', 'ROTARY CANNON · M61 VULCAN', bigSize=150)
# l9: still hand-cranked, teaser
e.cam('l9', 1260, 300, 1.3, 0.5)
e.anim('crank', 'rot', 'l9', 2880, 1.4, 'lin')
e.label('l9@0.05', 'l9@0.5', 1200, 252, 'अब भी हाथ से', 'STILL HAND-CRANKED', color='ora')
e.endcard('l9@0.5', 'अपने झटके से चलने वाली गन')
e.write()
