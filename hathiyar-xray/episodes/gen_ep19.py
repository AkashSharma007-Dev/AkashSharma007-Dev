"""EP19 · Thompson submachine gun (M1921): trench broom, .45 ACP, the drum, Chicago Typewriter. Writes ep19.json + ep19.svg."""
import math
from epkit import Ep, rect, circ, line, path, text, group, cart, stroke

e = Ep(19, era='1921',
       hook={'kicker': 'BGMI वाली टॉमी गन', 'title': '100 साल पुरानी?'},
       cover={'kicker': 'BGMI वाली टॉमी गन', 'title': '100 साल पुरानी?', 'pill': 'Thompson · .45 ACP'},
       compactKicker='1921 · EP 19', compact='टॉमी गन',
       frameTag='X-RAY · THOMPSON SMG', frameTag2='1921',
       cam0={'x': 440, 'y': 350, 's': 1.12}, coverT=0.62)

# ---------- Zone A: the Thompson ----------
fins = ''.join(line(524 + 12 * i, 280, 524 + 12 * i, 320, 'pd') for i in range(14))
e.s(path('M60,262 L250,290 L250,326 L66,360 Q48,312 60,262 Z', 'wood'),
    rect(250, 276, 260, 56, 'p', rx=6, style='fill:rgba(92,214,255,.10)'),
    rect(510, 288, 250, 24, 'p'), fins,
    rect(760, 282, 54, 36, 'p', rx=4), line(774, 282, 774, 300, 'pd'), line(790, 282, 790, 300, 'pd'),
    path('M300,332 L340,332 L330,430 Q326,444 310,444 L296,444 Q284,440 288,424 Z', 'wood'),
    path('M340,332 Q344,366 372,368 L392,368 Q400,358 400,332', 'pd'),
    path('M560,312 L598,312 L594,412 Q590,426 576,426 L566,426 Q552,422 556,408 Z', 'wood'),
    group('drumA', circ(470, 392, 62, 'p', style='fill:rgba(92,214,255,.08)'), circ(470, 392, 42, 'pd'),
          line(470, 352, 470, 432, 'pd'), line(430, 392, 510, 392, 'pd'), circ(470, 392, 9, 'p')),
    circ(300, 268, 8, 'p'), line(300, 276, 300, 268, 'p'),
    text(440, 500, 'THOMPSON M1921 · .45 ACP'))

# ---------- Zone B: a trench ----------
wire = 'M1262,312 ' + ' '.join(f'L{1270 + 16 * i},{300 if i % 2 else 322}' for i in range(13))
e.s(path('M1220,330 L1500,330 L1500,470 L1800,470 L1800,330 L2160,330', 'p', style='fill:none'),
    rect(1500, 330, 300, 140, None, style='fill:rgba(92,214,255,.05)'),
    path(wire, None, style=stroke(3, '#8aa4b8') + ';fill:none'),
    text(1650, 520, 'WWI TRENCH · 1914–18'))

# ---------- Zone C: two cartridges ----------
e.s(cart(2560, 280, 46, 30, 24), text(2735, 288, '.45 ACP', anchor='start'),
    cart(2560, 400, 112, 20, 44), text(2735, 408, '.303', anchor='start'))

# ---------- Zone D: drum magazine cutaway ----------
dots = ''
for k in range(50):
    th = k / 49 * 2.3 * 2 * math.pi
    r = 52 + 92 * k / 49
    dots += circ(round(3400 + r * math.cos(th), 1), round(330 + r * math.sin(th), 1), 9, 'brass')
e.s(circ(3400, 330, 165, 'p', style='fill:rgba(92,214,255,.06)'), circ(3400, 330, 30, 'pd'),
    group('spiralD', dots), text(3400, 540, 'TYPE L DRUM · 50 ROUNDS'))

# ---------- Zone E: a 1920s skyline ----------
sky = ''
for i, (w, h) in enumerate(((90, 200), (70, 290), (110, 240), (80, 340), (120, 220), (90, 300), (70, 180))):
    x0 = 4200 + sum(ww for ww, _ in ((90, 200), (70, 290), (110, 240), (80, 340), (120, 220), (90, 300), (70, 180))[:i]) + 10 * i
    sky += rect(x0, 500 - h, w, h, 'p', style='fill:rgba(92,214,255,.07)')
    sky += ''.join(rect(x0 + 12 + 22 * c, 500 - h + 18 + 30 * r_, 10, 14, None, style='fill:#ffc65a;opacity:.45')
                   for c in range((w - 14) // 22) for r_ in range((h - 30) // 30) if (c + r_ + i) % 3)
e.s(sky, line(4180, 500, 4920, 500, 'dimline'), text(4550, 540, 'CHICAGO · 1920s'))

# ---------- voice ----------
e.line('बीजीएमआई में टॉमी गन चलाई है? असली टॉमी गन, सौ साल से भी पुरानी है!',
       '{BGMI} में {टॉमी गन} चलाई है? असली गन {100 साल} से भी पुरानी है!',
       'Used the {Tommy Gun} in {BGMI}? The real one is {over 100 years} old!')
e.line('अमेरिकी फ़ौजी अफ़सर, जॉन थॉम्पसन का सपना: खाइयों के लिए, हाथ वाली मशीनगन।',
       'अमेरिकी फ़ौजी अफ़सर {जॉन थॉम्पसन} का सपना: खाइयों के लिए {हाथ वाली मशीनगन}।',
       "US Army officer {John Thompson's} dream: a {hand-held machine gun} for the trenches.")
e.line('नाम रखा, खाई की झाड़ू... यानी, खाइयाँ साफ़ करने वाली।',
       'नाम रखा {खाई की झाड़ू}… यानी खाइयाँ साफ़ करने वाली।',
       'He called it the {trench broom}… made to sweep trenches.')
e.line('पर गन तैयार होने से पहले ही, जंग ख़त्म!',
       'पर गन तैयार होने से पहले ही {जंग ख़त्म}!',
       'But the war {ended} before the gun was ready!')
e.line('गोली पिस्तौल वाली, पैंतालीस बोर... इसीलिए नाम, सबमशीन गन।',
       'गोली {पिस्तौल वाली}, {.45 ACP}… इसीलिए नाम {सबमशीन गन}।',
       'It fired {pistol rounds}, {.45 ACP}… hence the name {submachine gun}.')
e.line('पचास गोलियों का गोल ड्रम... और मिनट में, छह सौ से ज़्यादा!',
       '{50 गोलियों} का गोल ड्रम… और मिनट में {600 से ज़्यादा}!',
       'A round {50-shot drum}… and {600+ rounds a minute}!')
e.line('फ़ौजों ने पहले, इसे भाव नहीं दिया... पर शिकागो के गैंगस्टरों को, ये बहुत भाई।',
       'फ़ौजों ने पहले {भाव नहीं दिया}… पर {शिकागो के गैंगस्टरों} को ये बहुत भाई।',
       'Armies {ignored it} at first… but {Chicago gangsters} loved it.')
e.line('तेज़ खट-खट की आवाज़ से, नाम पड़ा: शिकागो टाइपराइटर!',
       'तेज़ {खट-खट} की आवाज़ से नाम पड़ा: {शिकागो टाइपराइटर}!',
       'Its rapid {clatter} earned a nickname: the {Chicago Typewriter}!')
e.line('पर असली क्रांति, अभी बाकी थी... एके-सैंतालीस की दादी! कल शाम साढ़े सात बजे।',
       'पर असली क्रांति अभी बाकी थी… {AK-47 की दादी}! कल शाम 7:30 बजे।',
       "But the real revolution was still to come… the {AK-47's grandmother}! Tomorrow, 7:30 PM.")

# ---------- timeline ----------
e.set('drumA', 'rot', 0, pivot=[470, 392]).set('spiralD', 'rot', 0, pivot=[3400, 330])
# hook: a burst
for k in range(7):
    e.muzzle(round(0.1 + 0.11 * k, 2), 814, 300, size=0.6)
e.anim('drumA', 'rot', 0.1, 140, 0.8, 'lin')
e.label('l1@0.12', 'l1@0.5', 470, 454, 'BGMI वाली?', 'THE GAME GUN', side='bottom', color='ora')
e.label('l1@0.55', 'l1.end', 380, 276, '100+ साल', 'REAL ONE · 1921', color='green')
# l2: the officer's idea
e.label('l2@0.1', 'l2@0.55', 380, 276, 'जॉन टी. थॉम्पसन', 'US ARMY OFFICER')
e.label('l2@0.55', 'l2.end', 314, 444, 'हाथ वाली मशीनगन', 'ONE-MAN MACHINE GUN', side='bottom', color='ora')
# l3: the trench broom
e.cam('l3', 1680, 380, 1.15, 0.45).sfx('whoosh', 'l3')
for k in range(3):
    e.travel(['l3', round(0.08 + 0.06 * k, 2)], [[1300, 300], [1500, 360], [1650, 440], [1800, 360], [2050, 300]], dur=0.7, r=9, ease='io')
e.stamp('l3@0.38', 'l3.end', 'खाई की झाड़ू', 'खाइयाँ साफ़ करने वाली', 'TRENCH BROOM', bigSize=130)
# l4: too late
e.card('l4', 'l4.end', 'जंग बनाम गन', [
    {'icon': 'x', 'text': 'पहला विश्वयुद्ध ख़त्म', 'tag': '11 NOV 1918', 'at': 'l4@0.15'},
    {'icon': 'ok', 'text': 'थॉम्पसन बाज़ार में', 'tag': 'M1921', 'at': 'l4@0.55', 'win': True}])
# l5: pistol rounds
e.cam('l5', 2625, 340, 1.8, 0.45).sfx('whoosh', 'l5')
e.label('l5@0.08', 'l5.end', 2595, 280, 'पिस्तौल वाली', 'PISTOL ROUND', color='ora')
e.label('l5@0.35', 'l5.end', 2640, 400, 'राइफ़ल वाली', 'RIFLE ROUND', side='bottom')
e.label('l5@0.62', 'l5.end', 2560, 340, 'सबमशीन गन', 'SUB-MACHINE GUN', side='left', color='green')
# l6: the drum and the rate of fire
e.cam('l6', 3400, 330, 1.15, 0.45).sfx('whoosh', 'l6')
e.anim('spiralD', 'rot', 'l6', 240, 2.2, 'io')
e.spinring('l6', 'l6@0.5', 3400, 330, 182, color='#ffb31f', dash='14 10', speed=160)
e.label('l6@0.1', 'l6@0.5', 3400, 165, '50 गोलियाँ', '50-ROUND DRUM', color='ora')
e.stamp('l6@0.5', 'l6.end', '600+', 'गोलियाँ हर मिनट', 'THOMPSON · RATE OF FIRE', bigSize=170)
# l7: Chicago
e.cam('l7', 4550, 340, 1.05, 0.45).sfx('whoosh', 'l7')
e.label('l7@0.15', 'l7@0.55', 4550, 400, 'फ़ौजें: पहले बेरुख़ी', 'SLOW MILITARY SALES')
e.label('l7@0.55', 'l7.end', 4550, 300, 'शिकागो · 1920 का दशक', 'PROHIBITION-ERA GANGS', color='red')
# l8: the typewriter
e.cam('l8', 440, 350, 1.12, 0.4)
for k in range(8):
    e.sfx('click', ['l8', round(0.05 + 0.03 * k, 3)])
e.anim('drumA', 'rot', 'l8', 300, 0.6, 'lin')
e.stamp('l8@0.4', 'l8.end', 'शिकागो टाइपराइटर', 'तेज़ खट-खट वाली आवाज़', 'CHICAGO TYPEWRITER', bigSize=100)
# l9: teaser
e.endcard('l9@0.42', 'AK-47 की दादी')
e.write()
