"""EP10 · Dreyse needle gun (breech-loading, Königgrätz 1866). Writes ep10.json + ep10.svg."""
from epkit import Ep, rect, circ, ell, line, path, text, group, stroke, spring_h

e = Ep(10, era='1866',
       hook={'kicker': 'पुरानी बंदूक में नामुमकिन…', 'title': 'लेटकर फ़ायर?'},
       cover={'kicker': '1866 · प्रशिया की चाल', 'title': 'लेटकर फ़ायर?', 'pill': 'सुई वाली बंदूक · Needle Gun'},
       compactKicker='1866 · EP 10', compact='सुई वाली बंदूक',
       frameTag='X-RAY · DREYSE NEEDLE GUN', frameTag2='1866',
       cam0={'x': 470, 'y': 318, 's': 1.22}, coverT=0.62)

# ---------- Zone A: standing musketeer vs prone rifleman ----------
F = stroke(7)
e.s(line(40, 470, 900, 470, 'dimline'),
    text(270, 545, 'MUZZLE-LOADER · STAND'), text(680, 545, 'BREECH-LOADER · PRONE'),
    group('stand',
          rect(212, 118, 36, 30, 'p', rx=3), circ(230, 168, 22),
          path('M230,190 L230,330', None, style=F),
          path('M230,330 L206,468 M230,330 L256,468', None, style=F),
          path('M230,214 L283,262 M230,226 L283,330', None, style=F),
          rect(282, 148, 10, 300, 'wood'),
          path('M276,396 L298,396 L303,468 L271,468 Z', 'wood')),
    group('rod', rect(284.5, 36, 5, 124, 'p'), circ(287, 34, 6)),
    group('prone',
          path('M720,416 Q740,392 760,416', None, style=stroke(5)), path('M740,398 L740,382', None, style=stroke(5)),
          circ(740, 420, 21),
          path('M720,437 L590,452', None, style=F),
          path('M590,452 L516,460 L470,466 M590,452 L522,470 L480,470', None, style=F),
          path('M716,438 L762,438 M708,442 L732,460 L792,437', None, style=stroke(6)),
          path('M720,428 L784,424 L788,440 L722,446 Z', 'wood'),
          path('M784,430 L880,426', None, style=stroke(6))))

# ---------- Zone B: Dreyse bolt action, cutaway ----------
e.s(text(1740, 214, 'DREYSE NEEDLE GUN · M1841 · CUTAWAY'),
    path('M1440,300 L1300,318 L1180,360 L1180,424 L1320,384 L1440,350 Z', 'wood'),
    line(1440, 290, 1576, 290, 'p'), line(1576, 290, 1700, 290, 'pf'), line(1440, 350, 1700, 350, 'p'),
    line(1440, 290, 1440, 350, 'p'),
    rect(1700, 296, 360, 48, 'p', rx=3), line(1700, 320, 2060, 320, 'pf'),
    path('M1490,350 Q1490,402 1530,404 Q1566,402 1566,350', 'pd'), path('M1522,350 Q1517,372 1530,390', 'p'),
    group('bolt',
          rect(1446, 298, 120, 44, 'p', rx=6),
          line(1500, 298, 1500, 254, 'p', style='stroke-width:6'), circ(1500, 246, 11),
          spring_h(1452, 1498, 320, 9, 5),
          group('needle', line(1430, 320, 1572, 320, None, id='needleLine', style='stroke:#e9f6ff;stroke-width:3.5;stroke-linecap:round'))),
    group('cart',
          rect(1576, 300, 124, 40, 'paper', rx=6),
          rect(1580, 304, 66, 32, 'powder', rx=3),
          rect(1646, 302, 24, 36, 'p', rx=3, style='fill:rgba(92,214,255,.18)'),
          circ(1651, 320, 5, 'copper'),
          ell(1684, 320, 20, 15, 'lead')))

# ---------- voice ----------
e.line('पुरानी बंदूक को, लेटे-लेटे भरना, लगभग नामुमकिन था!',
       'पुरानी बंदूक को {लेटे-लेटे} भरना लगभग {नामुमकिन} था!',
       'Loading a musket {lying down} was almost {impossible}!')
e.line('गोली आगे से ठूँसनी पड़ती थी... यानी, दुश्मन के सामने, खड़े होकर।',
       'गोली {आगे से} ठूँसनी पड़ती थी… यानी दुश्मन के सामने {खड़े होकर}।',
       'The bullet went in {from the front}… so you reloaded {standing up}, facing the enemy.')
e.line('फिर जर्मनी के, योहान ड्राइज़ ने, बंदूक को पीछे से खोल दिया।',
       'फिर प्रशिया (जर्मनी) के {योहान ड्राइज़} ने बंदूक को {पीछे से} खोल दिया।',
       'Then Prussia\'s {Johann Dreyse} opened the gun {from the back}.')
e.line('बोल्ट पीछे, कारतूस अंदर, बोल्ट बंद... वो भी लेटे-लेटे!',
       'बोल्ट पीछे, कारतूस अंदर, बोल्ट बंद… वो भी {लेटे-लेटे}!',
       'Bolt back, cartridge in, bolt shut… all {while lying down}!')
e.line('ट्रिगर दबाते ही, एक लंबी सुई, बारूद को चीरकर, गोली के पीछे की टोपी पर वार करती है।',
       'ट्रिगर दबाते ही एक {लंबी सुई} बारूद को चीरकर गोली के पीछे की {टोपी} पर वार करती है।',
       'Pull the trigger: a {long needle} pierces the powder and strikes the {primer} behind the bullet.')
e.line('इसीलिए नाम पड़ा, सुई वाली बंदूक... नीडल गन।',
       'इसीलिए नाम पड़ा {सुई वाली बंदूक}… Needle Gun.',
       'Hence the name: the {Needle Gun}.')
e.line('अठारह सौ छियासठ की लड़ाई: ऑस्ट्रिया खड़े होकर, मिनट में दो गोलियाँ... प्रशिया लेटकर, पाँच तक!',
       '1866 की लड़ाई: ऑस्ट्रिया खड़े होकर ~2 गोली/मिनट… प्रशिया लेटकर {5 तक}!',
       '1866: Austria, standing, about 2 shots a minute… Prussia, lying down, {up to 5}!')
e.line('प्रशिया जीता, और जल्द ही, हर बड़ी फ़ौज ने, पीछे से भरने वाली बंदूक अपना ली।',
       'प्रशिया जीता… और जल्द ही हर बड़ी फ़ौज ने {पीछे से भरने वाली} बंदूक अपना ली।',
       'Prussia won… and soon every major army switched to {breech-loaders}.')
e.line('पर कागज़ का कारतूस, पीछे से गैस लीक करता था... इलाज, पीतल का खोखा... कल शाम साढ़े सात बजे।',
       'पर कागज़ का कारतूस पीछे से {गैस लीक} करता था… इलाज: {पीतल का खोखा}… कल शाम 7:30 बजे।',
       'But the paper cartridge {leaked gas} out the back… the fix: {a brass case}… tomorrow, 7:30 PM.')

# ---------- timeline ----------
e.set('cart', 'ty', -150).set('cart', 'op', 0)
# hook: the standing man rams, the prone man can't
for t0 in (0.12, 0.8):
    e.anim('rod', 'ty', t0, 100, 0.22, 'in').sfx('hit', t0 + 0.22).anim('rod', 'ty', t0 + 0.38, 0, 0.25)
e.qmark(0.2, 'l1.end', 655, 370, size=86, ring=104, rx=655, ry=416)
e.label('l1@0.15', 'l1.end', 236, 150, 'खड़े होकर ही', 'STAND TO RELOAD')
# l2: exposed
for k, t0 in enumerate((0.1, 0.5)):
    e.anim('rod', 'ty', f'l2@{t0}', 100, 0.2, 'in').anim('rod', 'ty', f'l2@{t0 + 0.12}', 0, 0.2)
e.focus('l2@0.3', 'l2.end', 240, 300, 150, 'निशाने पर!', 'EXPOSED TO FIRE', color='red')
for k, (t0, y0, y1) in enumerate(((0.52, 250, 240), (0.64, 330, 330), (0.76, 190, 196))):
    e.travel(f'l2@{t0}', [[960, y0], [300, y1]], dur=0.28, r=7, ease='lin')
# l3: the breech-loader
e.cam('l3', 1640, 320, 1.3, 0.5).sfx('whoosh', 'l3')
e.label('l3@0.3', 'l3.end', 1500, 250, 'बोल्ट', 'BOLT')
e.label('l3@0.55', 'l3.end', 1580, 350, 'पीछे से खुलती है', 'BREECH-LOADING', side='bottom', color='green')
# l4: open, load, close
e.anim('bolt', 'tx', 'l4@0.04', -130, 0.3).sfx('click', 'l4@0.04')
e.anim('cart', 'op', 'l4@0.3', 1, 0.08).anim('cart', 'ty', 'l4@0.3', 0, 0.28, 'out').sfx('hit', ['l4@0.3', 0.28])
e.label('l4@0.42', 'l4@0.72', 1640, 300, 'कागज़ का कारतूस', 'PAPER CARTRIDGE', color='ora')
e.anim('bolt', 'tx', 'l4@0.6', 0, 0.25).sfx('click', ['l4@0.6', 0.25])
e.cam('l4@0.78', 640, 400, 1.3, 0.35)
e.label('l4@0.84', 'l4.end', 740, 420, 'लेटे-लेटे ✓', 'WHILE LYING DOWN', color='green')
# l5: needle through the powder to the primer
e.cam('l5', 1640, 320, 1.7, 0.45).sfx('whoosh', 'l5')
e.label('l5@0.12', 'l5@0.6', 1505, 320, 'सुई', 'NEEDLE')
e.hot('l5@0.3', 'l5@0.75', 'needleLine')
e.anim('needle', 'tx', 'l5@0.4', 74, 0.2, 'in')
e.focus('l5@0.6', 'l5@0.84', 1651, 320, 16, 'टोपी', 'PRIMER')
e.flash('l5@0.62', 1651, 320, 60, 0.4)
e.flash('l5@0.7', 1612, 320, 110, 0.5)
e.cam('l5@0.74', 1760, 320, 1.0, 0.25)
e.muzzle('l5@0.86', 2060, 320, size=1.1)
e.anim('needle', 'tx', 'l6', 0, 0.2)
# l6 - l7: name, then the battle
e.stamp('l6', 'l6.end', 'सुई वाली बंदूक', 'नीडल गन · प्रशिया की फ़ौज', 'DREYSE · ADOPTED 1841', bigSize=120)
e.card('l7', 'l7.end', '1866 · कोनिग्ग्रेट्ज़ की लड़ाई', [
    {'icon': 'x', 'text': 'ऑस्ट्रिया · खड़े होकर', 'tag': '~2/MIN', 'at': 'l7@0.3'},
    {'icon': 'ok', 'text': 'प्रशिया · लेटकर', 'tag': '≈5/MIN', 'at': 'l7@0.64', 'win': True}])
# l8: breech-loaders everywhere
e.cam('l8', 480, 318, 1.15, 0.5)
e.anim('stand', 'op', 'l8@0.1', 0.3, 0.4).anim('rod', 'op', 'l8@0.1', 0.3, 0.4)
e.label('l8@0.2', 'l8.end', 740, 420, 'पीछे से भरने वाली', 'BREECH-LOADER', color='green')
# l9: the gas leak, then the teaser
e.cam('l9', 1590, 310, 1.45, 0.5)
for t0 in (0.12, 0.3):
    e.sparks(f'l9@{t0}', 1574, 296, n=16, spread=[235, 305], speed=[50, 130], life=0.8, g=-150, w=4)
e.flash('l9@0.12', 1574, 296, 36, 0.35)
e.label('l9@0.16', 'l9@0.55', 1574, 296, 'गैस लीक', 'GAS LEAK', color='red')
e.endcard('l9@0.55', 'पीतल का खोखा')
e.write()
