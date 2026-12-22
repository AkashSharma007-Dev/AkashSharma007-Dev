"""EP14 · Maxim gun (1884), recoil-operated automatic fire. Writes ep14.json + ep14.svg."""
import math
from epkit import Ep, rect, circ, line, path, text, group, cart, stroke

e = Ep(14, era='1884',
       hook={'kicker': '1884 · हिराम मैक्सिम', 'title': 'अपने झटके से चलती गन?'},
       cover={'kicker': 'दुनिया की पहली', 'title': 'ऑटोमैटिक मशीनगन', 'pill': 'मैक्सिम गन · 1884'},
       compactKicker='1884 · EP 14', compact='मैक्सिम गन',
       frameTag='X-RAY · MAXIM GUN', frameTag2='1884',
       cam0={'x': 480, 'y': 370, 's': 1.1}, coverT=0.2)

# ---------- Zone A: side view ----------
belt = ''
for k in range(9):
    u = k / 8
    x = 250 - 60 * u + 20 * math.sin(u * 3)
    y = 356 + 190 * u
    belt += rect(round(x - 16, 1), round(y - 5, 1), 32, 10, 'brass', rx=2)
smoke = ''.join(circ(x, y, r, None, style='fill:#9cb4ca;opacity:.35') for x, y, r in
                ((870, 290, 60), (930, 245, 80), (790, 225, 70), (700, 280, 90), (600, 235, 70), (500, 270, 80), (420, 230, 60)))
e.s(path('M110,262 L150,262 M110,338 L150,338 M120,262 L120,338', None, style=stroke(6)),
    rect(150, 250, 180, 100, 'p', rx=6),
    group('lockA', rect(180, 282, 120, 36, 'pd')),
    rect(330, 258, 470, 84, 'p', rx=18, style='fill:rgba(92,214,255,.12)'),
    path('M350,276 Q380,270 410,276 T470,276 T530,276 T590,276 T650,276 T710,276 T770,276', 'pd'),
    line(300, 300, 830, 300, 'pd'), rect(800, 288, 46, 24, 'p'),
    rect(300, 230, 40, 20, 'p'), group('beltA', belt),
    path('M330,350 L230,560 M330,350 L420,560', None, style=stroke(5)), rect(300, 340, 60, 22, 'p'),
    text(600, 470, 'MAXIM GUN · 1884 · WATER-COOLED'),
    group('smokeA', smoke))

# ---------- Zone B: the recoil mechanism, simplified ----------
e.s(text(1640, 470, 'RECOIL-OPERATED · SIMPLIFIED'),
    rect(1290, 200, 590, 240, 'pd'),
    group('recB', rect(1700, 300, 300, 30, 'p'), rect(1560, 290, 140, 50, 'p', rx=6)),
    group('spentB', cart(1702, 315, 60, 26, 0)),
    group('rndB', cart(1600, 252, 60, 26, 30)),
    group('togS', line(1560, 315, 1480, 315, 'p', style='stroke-width:6'), line(1480, 315, 1400, 315, 'p', style='stroke-width:6'),
          circ(1480, 315, 8)),
    group('togB', line(1530, 315, 1470, 268, 'p', style='stroke-width:6'), line(1470, 268, 1400, 315, 'p', style='stroke-width:6'),
          circ(1470, 268, 8)),
    circ(1400, 315, 11))

# ---------- Zone C: water jacket close-up ----------
bubbles = ''.join(circ(x, y, r, None, style='fill:none;stroke:#bff0ff;stroke-width:2;opacity:.8') for x, y, r in
                  ((2420, 392, 7), (2500, 380, 9), (2600, 396, 6), (2700, 384, 10), (2800, 392, 7), (2900, 380, 9),
                   (2460, 268, 8), (2560, 258, 6), (2650, 262, 9), (2760, 256, 7), (2850, 266, 8), (2960, 260, 6)))
steam = ''.join(circ(x, y, r, None, style='fill:#cfe6f5;opacity:.25') for x, y, r in ((2995, 180, 14), (3005, 150, 20), (2990, 112, 26)))
e.s(text(2700, 180, 'WATER JACKET · COOLING'),
    rect(2350, 220, 700, 200, 'p', rx=40, style='fill:rgba(92,214,255,.14)'),
    rect(2330, 300, 740, 40, 'p', id='barC'),
    rect(2980, 200, 30, 20, 'p'),
    group('bubC', bubbles), group('steamC', steam))

# ---------- voice ----------
e.line('बंदूक का झटका... एक आदमी ने, इसी झटके को इंजन बना दिया!',
       'बंदूक का {झटका}… एक आदमी ने इसी झटके को {इंजन} बना दिया!',
       'Every gun {kicks back}… one man turned that kick into {an engine}!')
e.line('अठारह सौ चौरासी, हिराम मैक्सिम... दुनिया की पहली, पूरी तरह ऑटोमैटिक मशीनगन।',
       '1884, {हिराम मैक्सिम}… दुनिया की पहली पूरी तरह {ऑटोमैटिक} मशीनगन।',
       "1884, {Hiram Maxim}… the world's first {fully automatic} machine gun.")
e.line('गोली चलते ही, झटका, बैरल और बोल्ट को, पीछे धकेलता है।',
       'गोली चलते ही {झटका} बैरल और बोल्ट को {पीछे} धकेलता है।',
       "Each shot's {recoil} drives the barrel and bolt {backward}.")
e.line('पीछे जाते हुए, खाली खोखा निकलता है... और आगे आते हुए, अगली गोली अंदर।',
       'पीछे जाते हुए {खाली खोखा निकलता} है… आगे आते हुए {अगली गोली अंदर}।',
       'Going back, it {pulls out the empty case}… coming forward, it {loads the next round}.')
e.line('ट्रिगर दबाए रखो, और ये चक्र, अपने आप चलता रहता है।',
       'ट्रिगर दबाए रखो… और ये चक्र {अपने आप} चलता रहता है।',
       'Hold the trigger… and the cycle runs {all by itself}.')
e.line('मिनट में करीब छह सौ गोलियाँ... कपड़े की बेल्ट से खिलाई जातीं।',
       'मिनट में करीब {600 गोलियाँ}… कपड़े की {बेल्ट} से खिलाई जातीं।',
       'About {600 rounds a minute}… fed from a {cloth belt}.')
e.line('इतनी तेज़ी में नली गरम... इसलिए चारों तरफ़, पानी की जैकेट।',
       'इतनी तेज़ी में {नली गरम}… इसलिए चारों तरफ़ {पानी की जैकेट}।',
       'That much fire {heats the barrel}… so it wore a {water jacket}.')
e.line('कहते हैं, वियना में एक अमेरिकी ने कहा था: अमीर बनना है, तो यूरोप के लिए हथियार बनाओ।',
       'कहते हैं, {वियना} में एक अमेरिकी ने कहा: अमीर बनना है तो यूरोप के लिए {हथियार} बनाओ।',
       'Legend says an American in {Vienna} told him: want to get rich? Build Europe {weapons}.')
e.line('पर इस आग में एक दिक्कत थी: बारूद का घना धुआँ... उसका इलाज, कल शाम साढ़े सात बजे।',
       'पर इस आग में एक दिक्कत थी: {घना धुआँ}… उसका इलाज, कल शाम 7:30 बजे।',
       'But all that fire had one problem: {thick smoke}… the fix: tomorrow, 7:30 PM.')

# ---------- timeline ----------
e.set('togB', 'op', 0).set('smokeA', 'op', 0).set('smokeA', 'sc', 0.6, pivot=[700, 260])
e.set('bubC', 'op', 0).set('steamC', 'op', 0)
# hook: three shots, the kick travels back
for t0 in (0.15, 0.5, 0.85):
    e.muzzle(t0, 846, 300, size=0.9)
    e.travel(t0, [[800, 300], [190, 300]], dur=0.28, r=10, ease='out')
    e.anim('lockA', 'tx', t0, -24, 0.05).anim('lockA', 'tx', round(t0 + 0.08, 2), 0, 0.12)
e.label(0.3, 'l1@0.62', 240, 300, 'झटका', 'RECOIL', side='left', color='red')
e.label('l1@0.62', 'l1.end', 240, 300, '= इंजन', 'RECOIL → ENGINE', side='left', color='green')
# l2
e.stamp('l2', 'l2.end', 'पहली ऑटोमैटिक', 'मैक्सिम गन · हिराम मैक्सिम, 1884', 'FIRST FULLY AUTOMATIC · 1884', bigSize=120)
# l3: recoil
e.cam('l3', 1640, 320, 1.25, 0.5).sfx('whoosh', 'l3')
e.muzzle('l3@0.25', 2000, 315, size=0.9)
e.anim('recB', 'tx', 'l3@0.26', -30, 0.08).anim('spentB', 'tx', 'l3@0.26', -30, 0.08)
e.anim('togS', 'op', 'l3@0.27', 0, 0.03).anim('togB', 'op', 'l3@0.27', 1, 0.03)
e.travel('l3@0.26', [[1950, 315], [1420, 315]], dur=0.25, r=9, ease='out')
e.label('l3@0.35', 'l3.end', 1630, 290, 'पीछे!', 'BARREL + BOLT RECOIL', color='red')
# l4: eject, return, feed
e.anim('spentB', 'ty', 'l4@0.08', 170, 0.35, 'in').anim('spentB', 'op', 'l4@0.35', 0, 0.1)
e.label('l4@0.1', 'l4@0.5', 1700, 330, 'खोखा बाहर', 'EMPTY CASE OUT', side='bottom', color='red')
e.anim('recB', 'tx', 'l4@0.5', 0, 0.15)
e.anim('togS', 'op', 'l4@0.5', 1, 0.03).anim('togB', 'op', 'l4@0.5', 0, 0.03)
e.anim('rndB', 'ty', 'l4@0.5', 63, 0.12).anim('rndB', 'tx', 'l4@0.6', 102, 0.12)
e.label('l4@0.64', 'l4.end', 1760, 290, 'अगली गोली अंदर', 'NEXT ROUND IN', color='green')
# l5: the cycle runs by itself
for k in range(6):
    t0 = ['l5', round(0.1 + 0.16 * k, 2)]
    e.muzzle(t0, 2000, 315, size=0.65)
    e.anim('recB', 'tx', t0, -30, 0.04).anim('recB', 'tx', ['l5', round(0.15 + 0.16 * k, 2)], 0, 0.05)
e.spinring('l5', 'l5.end', 1600, 320, 250, color='#43e08a', dash='16 12', speed=200)
e.label('l5@0.25', 'l5.end', 1480, 315, 'अपने आप', 'AUTOMATIC', color='green')
# l6: rate of fire
e.cam('l6', 480, 370, 1.05, 0.5)
e.label('l6@0.05', 'l6@0.45', 215, 470, 'कपड़े की बेल्ट', 'CLOTH BELT', side='left', color='ora')
for k in range(5):
    e.muzzle(['l6', round(0.15 + 0.15 * k, 2)], 846, 300, size=0.7)
e.stamp('l6@0.45', 'l6.end', '~600', 'गोलियाँ हर मिनट', 'RATE OF FIRE', bigSize=170)
# l7: water jacket
e.cam('l7', 2700, 320, 1.0, 0.5).sfx('whoosh', 'l7')
e.hot('l7@0.05', 'l7.end', 'barC')
e.anim('bubC', 'op', 'l7@0.1', 1, 0.3).anim('bubC', 'ty', 'l7@0.1', -40, 2.5, 'lin')
e.anim('steamC', 'op', 'l7@0.3', 1, 0.3).anim('steamC', 'ty', 'l7@0.3', -40, 1.5, 'lin')
e.label('l7@0.05', 'l7@0.45', 2600, 340, 'गरम नली', 'HOT BARREL', side='bottom', color='red')
e.label('l7@0.45', 'l7.end', 2700, 220, 'पानी की जैकेट', 'WATER JACKET')
# l8: the legend
e.card('l8', 'l8.end', 'वियना में एक सलाह', [
    {'icon': 'n', 'n': '1', 'text': 'अमीर बनना है? हथियार बनाओ', 'tag': 'LEGEND', 'at': 'l8@0.15'},
    {'icon': 'ok', 'text': '1884 · मैक्सिम गन तैयार', 'tag': '1884', 'at': 'l8@0.6', 'win': True}])
# l9: smoke, teaser
e.cam('l9', 560, 290, 1.0, 0.5)
e.muzzle('l9@0.02', 846, 300, size=1.0)
e.anim('smokeA', 'op', 'l9@0.05', 1, 0.8).anim('smokeA', 'sc', 'l9@0.05', 1.25, 1.2)
e.label('l9@0.2', 'l9@0.5', 700, 260, 'घना धुआँ', 'THICK SMOKE', color='red')
e.endcard('l9@0.5', 'बिना धुएँ का बारूद')
e.write()
