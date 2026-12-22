"""EP12 · Henry lever-action repeating rifle (1860). Writes ep12.json + ep12.svg."""
from epkit import Ep, rect, circ, line, path, text, group, cart, spring_h, tt

e = Ep(12, era='1860',
       hook={'kicker': 'काउबॉय फ़िल्मों वाली राइफ़ल', 'title': 'लीवर क्यों खींचते थे?'},
       cover={'kicker': 'काउबॉय फ़िल्मों वाली राइफ़ल', 'title': 'लीवर का राज़?', 'pill': 'लीवर-एक्शन · Henry Rifle'},
       compactKicker='1860 · EP 12', compact='लीवर-एक्शन राइफ़ल',
       frameTag='X-RAY · HENRY LEVER-ACTION', frameTag2='1860',
       cam0={'x': 360, 'y': 340, 's': 1.6}, coverT=0.45)


def empty_case(x, y, gid):
    return group(gid, rect(x, y - 6, 30, 12, 'brass'), rect(x - 4, y - 8, 4, 16, 'brass'))


# ---------- Zone A: the whole rifle ----------
e.s(path('M40,300 L60,292 L250,318 Q292,324 302,334 L302,362 Q262,368 236,374 L54,424 Q34,362 40,300 Z', 'wood'),
    path('M300,300 L404,300 Q420,302 420,316 L420,372 L300,372 Z', 'brass'),
    rect(420, 302, 500, 16, 'p'), rect(420, 318, 480, 22, 'p', rx=4), rect(892, 316, 10, 26, 'p'),
    path('M900,302 L905,292 L910,302', 'pd'), rect(520, 294, 10, 8, 'p'),
    path('M372,372 Q368,388 377,398', 'pd'),
    group('hamA', path('M306,300 L298,282 Q300,270 310,274 L318,300 Z', 'p')),
    group('leverA', path('M406,374 L340,374 Q322,374 316,388 Q308,412 326,418 Q346,422 352,400 L404,390 Z', 'p'), circ(406, 380, 4, 'pd')),
    empty_case(345, 296, 'ejA'),
    group('txtA', text(380, 505, 'HENRY RIFLE · 1860 · .44 RIMFIRE')))

# ---------- Zone B: magazine tube cutaway ----------
mag = ''.join(cart(1200 + i * 54, 320, 38, 26, 16, primer=False) for i in range(15))
e.s(text(1630, 250, 'TUBE MAGAZINE · CUTAWAY'),
    rect(1180, 290, 900, 60, 'p', rx=10, id='tubeB'),
    group('magB', mag),
    group('follB', rect(2010, 296, 14, 48, 'p', rx=3)),
    spring_h(2024, 2076, 320, 16, 4, 'pd', id='sprB'),
    text(1270, 392, '← TO THE RECEIVER'))

# ---------- Zone C: receiver cutaway ----------
tube_rounds = ''.join(cart(2800 + i * 70, 340, 48, 26, 18, primer=False) for i in range(3))
e.s(text(2790, 200, 'RECEIVER · CUTAWAY'),
    path('M2380,230 L2760,230 Q2780,232 2780,252 L2780,430 L2380,430 Z', 'brass'),
    rect(2780, 270, 220, 40, 'p'), line(2630, 290, 3000, 290, 'pf'),
    rect(2780, 320, 220, 40, 'p', rx=6), tube_rounds,
    path('M2600,430 Q2594,452 2606,466', 'pd'),
    group('carC', rect(2560, 322, 200, 40, 'p', rx=4, style='fill:rgba(92,214,255,.16)')),
    group('rndC', cart(2600, 342, 68, 26, 30)),
    group('spentC', cart(2632, 290, 68, 26, 0)),
    group('boltC', rect(2470, 274, 160, 32, 'p', rx=4), line(2480, 290, 2626, 290, 'pd')),
    group('hamC', path('M2400,232 L2388,200 Q2394,186 2408,192 L2420,232 Z', 'p')),
    group('levC', path('M2740,432 L2560,432 Q2536,432 2528,450 Q2516,486 2546,494 Q2576,498 2584,466 L2736,452 Z', 'p'),
          circ(2740, 440, 5, 'pd')))

# ---------- voice ----------
e.line('काउबॉय फ़िल्मों में, हर गोली के बाद, ये लीवर क्यों खींचा जाता है?',
       'काउबॉय फ़िल्मों में हर गोली के बाद ये {लीवर} क्यों खींचा जाता है?',
       'In cowboy films, why do they yank {this lever} after every shot?')
e.line('ये है हेनरी राइफ़ल... अठारह सौ साठ में, बेंजामिन हेनरी का पेटेंट।',
       'ये है {Henry राइफ़ल}… 1860 में {बेंजामिन हेनरी} का पेटेंट।',
       'Meet the {Henry rifle}… patented by {Benjamin Henry} in 1860.')
e.line('नली के नीचे एक लंबी ट्यूब... इसमें पंद्रह कारतूस, एक के पीछे एक।',
       'नली के नीचे एक लंबी {ट्यूब}… इसमें {15 कारतूस}, एक के पीछे एक।',
       'Under the barrel sits a long {tube}… holding {15 cartridges}, nose to tail.')
e.line('और एक स्प्रिंग, इन्हें लगातार, पीछे की तरफ़ धकेलती है।',
       'और एक {स्प्रिंग} इन्हें लगातार पीछे की तरफ़ धकेलती है।',
       'A {spring} keeps pushing them toward the back.')
e.line('लीवर नीचे: खाली खोखा बाहर, और अगला कारतूस ऊपर।',
       'लीवर नीचे: {खाली खोखा बाहर}, और अगला कारतूस {ऊपर}।',
       'Lever down: {out goes the empty case}, the next round {lifts up}.')
e.line('लीवर ऊपर: कारतूस नली में, हथौड़ा तैयार... फ़ायर!',
       'लीवर ऊपर: कारतूस नली में, {हथौड़ा तैयार}… {फ़ायर!}',
       'Lever up: round chambered, {hammer cocked}… {fire!}')
e.line('अमेरिकी गृहयुद्ध में दुश्मन कहते थे: इसे इतवार को भरो, और हफ़्ते भर चलाओ!',
       'अमेरिकी गृहयुद्ध में दुश्मन कहते थे: इसे {इतवार को भरो, हफ़्ते भर चलाओ}!',
       'In the US Civil War, enemies joked: {load it on Sunday, shoot it all week}!')
e.line('एक बार भरने पर, पुरानी राइफ़ल में एक गोली... हेनरी में, सोलह!',
       'एक बार भरने पर: पुरानी राइफ़ल {1 गोली}… Henry {16}!',
       'One loading: an old rifle, {1 shot}… the Henry, {16}!')
e.line('पर हर गोली पर, हाथ चलाना पड़ता था... फिर एक डॉक्टर ने, गोलियाँ बरसा दीं! कल शाम साढ़े सात बजे।',
       'पर हर गोली पर हाथ चलाना पड़ता था… फिर एक {डॉक्टर} ने {गोलियाँ बरसा दीं}! कल शाम 7:30 बजे।',
       'Still, every shot took a pull… then {a doctor} made bullets {pour out}! Tomorrow, 7:30 PM.')

# ---------- timeline ----------
e.set('ejA', 'op', 0).set('ejA', 'rot', 0, pivot=[360, 296]).set('leverA', 'rot', 0, pivot=[406, 380]).set('hamA', 'rot', 0, pivot=[310, 304])


def eject_a(t0):
    e.anim('ejA', 'tx', tt(t0, -0.02), 0, 0.01).anim('ejA', 'ty', tt(t0, -0.02), 0, 0.01).anim('ejA', 'rot', tt(t0, -0.02), 0, 0.01)
    e.anim('ejA', 'op', t0, 1, 0.01)
    e.anim('ejA', 'ty', tt(t0, 0.01), -170, 0.42, 'out').anim('ejA', 'tx', tt(t0, 0.01), -70, 0.42).anim('ejA', 'rot', tt(t0, 0.01), -220, 0.42)
    e.anim('ejA', 'op', tt(t0, 0.34), 0, 0.12)


def lever_a(t0):
    e.anim('leverA', 'rot', t0, -48, 0.2).sfx('click', t0).anim('hamA', 'rot', tt(t0, 0.03), -28, 0.16)
    eject_a(tt(t0, 0.13))
    e.anim('leverA', 'rot', tt(t0, 0.36), 0, 0.18).sfx('click', tt(t0, 0.38))


# hook: lever, case flies, pull back, fire, lever again
lever_a(0.15)
e.cam(0.85, 520, 330, 0.98, 0.35)
e.anim('hamA', 'rot', 1.22, 0, 0.06).muzzle(1.25, 920, 310, size=0.85)
lever_a(1.75)
e.label('l1@0.55', 'l1.end', 330, 418, 'ये लीवर?', 'THE LEVER', side='bottom', color='ora')
# the lever label sits over the rifle caption: hide the caption while the label is up
e.anim('txtA', 'op', 'l1@0.4', 0, 0.15).anim('txtA', 'op', 'l1.end', 1, 0.3)
# l2
e.cam('l2', 480, 330, 0.95, 0.5)
e.label('l2@0.15', 'l2.end', 360, 300, 'हेनरी राइफ़ल', 'HENRY · 1860')
# l3: the tube
e.cam('l3', 1630, 320, 1.0, 0.5).sfx('whoosh', 'l3')
e.draw('l3@0.05', ['tubeB'], 0.5)
e.label('l3@0.12', 'l3@0.55', 1630, 290, 'ट्यूब मैगज़ीन', 'TUBE MAGAZINE')
e.label('l3@0.55', 'l3.end', 1600, 350, '15 कारतूस', '15 ROUNDS', side='bottom', color='ora')
# l4: the spring
e.hot('l4@0.1', 'l4.end', 'sprB')
e.label('l4@0.12', 'l4.end', 2050, 320, 'स्प्रिंग', 'SPRING PUSHES BACK')
e.travel('l4@0.3', [[2060, 320], [1210, 320]], dur=0.8, r=9, ease='io')
for gid in ('magB', 'follB'):
    e.anim(gid, 'tx', 'l4@0.4', -14, 0.18).anim(gid, 'tx', 'l4@0.62', 0, 0.2)
# l5: lever down - eject, lift
e.cam('l5', 2640, 335, 1.25, 0.5).sfx('whoosh', 'l5')
e.set('levC', 'rot', 0, pivot=[2740, 440]).set('hamC', 'rot', 0, pivot=[2410, 240]).set('spentC', 'rot', 0, pivot=[2666, 290])
e.anim('levC', 'rot', 'l5@0.05', -34, 0.3).sfx('click', 'l5@0.05')
e.anim('boltC', 'tx', 'l5@0.08', -110, 0.3).anim('spentC', 'tx', 'l5@0.08', -110, 0.3)
e.anim('hamC', 'rot', 'l5@0.12', -35, 0.25)
e.anim('spentC', 'ty', 'l5@0.4', -230, 0.4, 'out').anim('spentC', 'rot', 'l5@0.4', -150, 0.4).anim('spentC', 'op', 'l5@0.62', 0, 0.15)
e.label('l5@0.38', 'l5@0.78', 2520, 240, 'खोखा बाहर', 'EMPTY CASE OUT', color='red')
e.anim('carC', 'ty', 'l5@0.5', -52, 0.3).anim('rndC', 'ty', 'l5@0.5', -52, 0.3)
e.label('l5@0.62', 'l5.end', 2650, 300, 'अगला कारतूस ऊपर', 'NEXT ROUND UP', side='bottom', color='green')
# l6: lever up - chamber, cock, fire
e.anim('levC', 'rot', 'l6@0.05', 0, 0.3).sfx('click', 'l6@0.05')
e.anim('boltC', 'tx', 'l6@0.08', 0, 0.3).anim('rndC', 'tx', 'l6@0.08', 32, 0.3)
e.anim('carC', 'ty', 'l6@0.42', 0, 0.2)
e.label('l6@0.3', 'l6@0.68', 2404, 196, 'हथौड़ा तैयार', 'HAMMER COCKED', color='ora')
e.anim('hamC', 'rot', 'l6@0.72', 0, 0.06)
e.flash('l6@0.73', 2690, 290, 50, 0.3)
e.muzzle('l6@0.75', 3000, 290, size=1.0)
# l7 - l8
e.stamp('l7', 'l7.end', 'इतवार को भरो…', '…और हफ़्ते भर चलाओ! · दुश्मन का मज़ाक़', 'US CIVIL WAR · 1861–65', bigSize=120)
e.card('l8', 'l8.end', 'एक बार भरने पर', [
    {'icon': 'x', 'text': 'पुरानी राइफ़ल', 'tag': '1 SHOT', 'at': 'l8@0.15'},
    {'icon': 'ok', 'text': 'हेनरी राइफ़ल', 'tag': '16 SHOTS', 'at': 'l8@0.55', 'win': True}])
# l9: one pull per shot, teaser
e.cam('l9', 480, 330, 0.95, 0.5)
lever_a(['l9', 0.15])
e.label('l9@0.05', 'l9@0.45', 330, 418, 'हर गोली = एक बार लीवर', 'ONE PULL PER SHOT', side='bottom')
e.endcard('l9@0.45', 'घूमती नलियों वाली गन')
e.write()
