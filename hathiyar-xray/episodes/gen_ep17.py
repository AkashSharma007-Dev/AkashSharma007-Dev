"""EP17 · 'Bamtul Bukhara': the Colt Model 1903 at the Allahabad Museum, blowback semi-automatic. Writes ep17.json + ep17.svg.

Facts kept deliberately narrow: the museum identifies the pistol as a Colt 1903 .32; the script does not tie it to the 1931 encounter.
"""
from epkit import Ep, rect, line, path, text, group, cart, spring_h

e = Ep(17, era='1903',
       hook={'kicker': 'चंद्रशेखर आज़ाद की पिस्तौल', 'title': '‘बमतुल बुख़ारा’?'},
       cover={'kicker': 'चंद्रशेखर आज़ाद की पिस्तौल', 'title': 'बमतुल बुख़ारा', 'pill': 'Colt 1903 · सेमी-ऑटोमैटिक'},
       compactKicker='1903 · EP 17', compact='बमतुल बुख़ारा',
       frameTag='X-RAY · COLT MODEL 1903', frameTag2='.32 ACP',
       cam0={'x': 480, 'y': 390, 's': 1.12}, coverT=1.6)

# ---------- the pistol (facing right) ----------
serr = ''.join(line(212 + 9 * i, 242, 212 + 9 * i, 294, 'pd') for i in range(6))
rest = ''.join(cart(276, 374 + 24 * i, 52, 18, 18, primer=False) for i in range(7))
e.s(rect(130, 170, 700, 440, None, id='museum', style='fill:none;stroke:#8fd3ff;stroke-width:3;stroke-dasharray:14 10'),
    path('M210,304 L740,304 L740,338 L536,338 Q530,392 486,396 L436,396 Q412,394 410,372 L410,338 L398,338 '
         'L376,560 L234,560 Q214,558 216,534 L226,338 Z', 'p', id='frameP', style='fill:rgba(92,214,255,.06)'),
    path('M246,350 L384,350 L366,540 L246,540 Q232,540 234,526 Z', 'wood', style='opacity:.55'),
    path('M452,338 Q448,366 462,378', 'p', style='stroke-width:6;fill:none'),
    rect(268, 330, 92, 214, 'pd', style='fill:rgba(92,214,255,.05)'),
    group('magRest', rest),
    group('rndA', cart(276, 350, 52, 18, 18, primer=False)),
    rect(430, 252, 330, 34, 'pd'), line(430, 269, 762, 269, 'pf'),
    spring_h(450, 730, 321, 14, 14, 'pd', id='sprA'),
    group('caseA', cart(430, 269, 52, 18, 0)),
    group('slideA', path('M196,232 L748,232 Q762,234 762,248 L762,304 L196,304 Z', 'p', id='slideP',
                         style='fill:rgba(92,214,255,.10)'), serr, rect(520, 232, 90, 14, 'pd')),
    text(480, 650, 'COLT MODEL 1903 POCKET HAMMERLESS · .32 ACP'))

# ---------- voice ----------
e.line('कहा जाता है, चंद्रशेखर आज़ाद, अपनी पिस्तौल को, बमतुल बुख़ारा कहते थे!',
       'कहा जाता है, {चंद्रशेखर आज़ाद} अपनी पिस्तौल को {बमतुल बुख़ारा} कहते थे!',
       'Legend says {Chandrashekhar Azad} called his pistol {"Bamtul Bukhara"}!')
e.line('ये पिस्तौल आज, प्रयागराज के, इलाहाबाद संग्रहालय में रखी है।',
       'ये पिस्तौल आज {प्रयागराज} के {इलाहाबाद संग्रहालय} में रखी है।',
       'Today it rests in the {Allahabad Museum}, {Prayagraj}.')
e.line('संग्रहालय बताता है: अमेरिकी कोल्ट, उन्नीस सौ तीन मॉडल, बत्तीस बोर।',
       'संग्रहालय के मुताबिक़: अमेरिकी {Colt}, मॉडल {1903}, {.32 बोर}।',
       'The museum lists it as an American {Colt Model 1903}, {.32 calibre}.')
e.line('इसे डिज़ाइन किया, जॉन ब्राउनिंग ने... हैंडल में, आठ गोलियाँ।',
       'डिज़ाइन: {जॉन ब्राउनिंग}… हैंडल में {8 गोलियाँ}।',
       'Designed by {John Browning}… with {8 rounds} in the grip.')
e.line('गोली चलते ही, धमाके का धक्का, स्लाइड को पीछे फेंकता है... खोखा बाहर!',
       'गोली चलते ही {धमाके का धक्का} स्लाइड को पीछे फेंकता है… {खोखा बाहर}!',
       "The shot's {blast} throws the slide back… {out flies the case}!")
e.line('स्प्रिंग स्लाइड को वापस लाती है... और नई गोली, अपने आप अंदर।',
       '{स्प्रिंग} स्लाइड को वापस लाती है… और {नई गोली अपने आप} अंदर।',
       'A {spring} returns the slide… and {loads the next round itself}.')
e.line('हर बार ट्रिगर दबाओ, एक गोली... इसे कहते हैं, सेमी-ऑटोमैटिक।',
       'हर बार ट्रिगर दबाओ, {एक गोली}… इसे कहते हैं {सेमी-ऑटोमैटिक}।',
       'One trigger pull, {one shot}… that is {semi-automatic}.')
e.line('आज़ाद ने क़सम खाई थी, कभी ज़िंदा नहीं पकड़े जाएँगे... और वो, आख़िर तक आज़ाद रहे।',
       'आज़ाद की क़सम थी: {कभी ज़िंदा नहीं पकड़े जाएँगे}… और वो {आख़िर तक आज़ाद} रहे।',
       'Azad vowed {never to be taken alive}… and he {stayed free to the end}.')
e.line('और फ़िल्मों वाला साइलेंसर... क्या सच में, आवाज़ गायब करता है? कल शाम साढ़े सात बजे।',
       'और फ़िल्मों वाला {साइलेंसर}… क्या सच में आवाज़ {गायब} करता है? कल शाम 7:30 बजे।',
       'And the movie {silencer}… does it really {erase} the sound? Tomorrow, 7:30 PM.')

# ---------- timeline ----------
e.set('museum', 'op', 0).set('caseA', 'rot', 0, pivot=[456, 269])
# hook: the outline draws itself
e.draw(0.05, ['slideP', 'frameP'], 1.0)
e.qmark(1.2, 'l1@0.6', 480, 160, size=90)
e.label('l1@0.6', 'l1.end', 480, 232, 'बमतुल बुख़ारा', '“BAMTUL BUKHARA”', color='ora')
# l2: the museum
e.anim('museum', 'op', 'l2@0.05', 1, 0.4).sfx('whoosh', 'l2@0.05')
e.label('l2@0.25', 'l2.end', 480, 170, 'इलाहाबाद संग्रहालय', 'ALLAHABAD MUSEUM · PRAYAGRAJ')
# l3: identity
e.label('l3@0.1', 'l3.end', 360, 232, 'कोल्ट · 1903', 'COLT MODEL 1903 · USA')
e.label('l3@0.55', 'l3.end', 762, 269, '.32 बोर', '.32 ACP', side='right', color='ora')
# l4: Browning, eight rounds in the grip
e.label('l4@0.03', 'l4@0.42', 560, 232, 'जॉन ब्राउनिंग', 'DESIGNER · JOHN M. BROWNING')
e.cam('l4@0.42', 330, 440, 1.35, 0.45)
e.hot('l4@0.55', 'l4.end', 'magRest')
e.label('l4@0.55', 'l4.end', 360, 450, '8 गोलियाँ', '8-ROUND MAGAZINE', side='right', color='ora')
# l5: fire, blowback, eject
e.cam('l5', 500, 320, 1.1, 0.4)
e.flash('l5@0.2', 762, 269, 60, 0.3).muzzle('l5@0.21', 762, 269, size=0.6)
e.anim('slideA', 'tx', 'l5@0.22', -120, 0.08).anim('caseA', 'tx', 'l5@0.22', -40, 0.08)
e.anim('caseA', 'ty', 'l5@0.32', -230, 0.4, 'out').anim('caseA', 'tx', 'l5@0.32', 60, 0.4).anim('caseA', 'rot', 'l5@0.32', 220, 0.4)
e.anim('caseA', 'op', 'l5@0.6', 0, 0.12)
e.hot('l5@0.24', 'l5.end', 'sprA')
e.label('l5@0.3', 'l5@0.7', 300, 232, 'स्लाइड पीछे', 'SLIDE BLOWS BACK', color='red')
e.label('l5@0.6', 'l5.end', 560, 232, 'खोखा बाहर', 'EMPTY CASE OUT', color='red')
# l6: spring returns, feeds
e.label('l6@0.05', 'l6@0.5', 590, 330, 'स्प्रिंग', 'RECOIL SPRING', side='bottom')
e.anim('slideA', 'tx', 'l6@0.12', 0, 0.22)
e.anim('rndA', 'ty', 'l6@0.14', -81, 0.18).anim('rndA', 'tx', 'l6@0.18', 154, 0.18)
e.anim('magRest', 'ty', 'l6@0.3', -24, 0.15)
e.label('l6@0.5', 'l6.end', 470, 269, 'नई गोली अंदर', 'NEXT ROUND CHAMBERED', side='bottom', color='green')
# l7 - l8
e.stamp('l7', 'l7.end', 'सेमी-ऑटोमैटिक', 'हर ट्रिगर = एक गोली', 'SEMI-AUTOMATIC · SELF-LOADING', bigSize=110)
e.card('l8', 'l8.end', 'चंद्रशेखर आज़ाद', [
    {'icon': 'n', 'n': '1', 'text': 'जन्म · भाबरा, मध्य प्रदेश', 'tag': '23 JUL 1906', 'at': 'l8@0.12'},
    {'icon': 'n', 'n': '2', 'text': 'बलिदान · इलाहाबाद', 'tag': '27 FEB 1931', 'at': 'l8@0.42'},
    {'icon': 'ok', 'text': 'आख़िर तक आज़ाद', 'at': 'l8@0.72', 'win': True}])
# l9
e.cam('l9', 480, 390, 1.12, 0.45)
e.endcard('l9@0.4', 'साइलेंसर का सच')
e.write()
