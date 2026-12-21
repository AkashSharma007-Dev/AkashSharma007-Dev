# Bilingual (English + Hindi) captions for EP05-EP09, written to final/EPxx_caption.txt
from pathlib import Path

SERIES = "बारूद से बुलेट तक · Gunpowder to Bullet · EP {ep}/30"

CAPTIONS = {
"05": dict(
en_hook="Battle of Plassey, 1757: British muskets were fired by a stone 🔥 How a flintlock gun works, explained in Hindi with English subtitles.",
hi_hook="प्लासी, 1757: अंग्रेज़ों की बंदूकें एक पत्थर से चलती थीं।",
en="Pull the trigger and the flint in the hammer strikes a steel plate. The sparks light a pinch of gunpowder in the pan, and the flame shoots through a tiny touch-hole into the barrel. No burning rope, no clockwork key, just a cheap stone. For about 200 years the flintlock armed the world's big armies. Its weak spot: rain soaked the powder. The fix was a tiny cap… tomorrow, 7:30 PM IST.",
hi="ट्रिगर दबाओ, तो हथौड़े में लगा चकमक पत्थर (flint) स्टील की प्लेट से टकराता है। चिंगारी पैन में रखे चुटकी भर बारूद को जलाती है, और आग एक छोटे से छेद से नली में पहुँचती है: धमाका! ना जलती रस्सी, ना चाबी, बस एक सस्ता पत्थर। करीब 200 साल तक यही फ्लिंटलॉक दुनिया की बड़ी फ़ौजों का हथियार रही। बस बारिश में बारूद भीग जाता था। इसका इलाज निकला एक टिकली में… कल शाम 7:30 बजे।",
tags="#flintlock #battleofplassey #indianhistory #militaryhistory #historyfacts"),
"06": dict(
en_hook="Diwali toy-gun caps and real guns run on the same idea 💥 How the percussion cap changed guns, explained in Hindi with English subtitles.",
hi_hook="दिवाली वाली टिकली और असली बंदूक: दोनों एक ही आइडिया पर चलती हैं।",
en="It began with Rev. Alexander Forsyth, a Scottish priest who hunted ducks. The story goes that ducks saw the flintlock's flash and flew off before the shot. In 1807 he patented a lock that dropped the stone for a compound that explodes on impact, not by fire. Later that compound was packed into a tiny copper cap: the percussion cap. The hammer hits the cap and the fire goes straight in. No open pan, no loose powder, so it worked far better in rain. But bullets still didn't fly straight… the answer is a spinning top, tomorrow 7:30 PM IST.",
hi="शुरुआत हुई स्कॉटलैंड के एक पादरी (Rev. A. J. Forsyth) से, जो बत्तखों का शिकार करते थे। कहते हैं, चकमक की चमक देखते ही बत्तखें गोली से पहले उड़ जाती थीं। 1807 में उन्होंने पत्थर की जगह ऐसा मसाला लगाया जो आग से नहीं, चोट से फटता है। बाद में यही मसाला तांबे की छोटी सी टोपी (percussion cap) में भरा जाने लगा, और बनी टोपीदार बंदूक। हथौड़ा टोपी पर पड़ा, और आग सीधी अंदर। ना खुला पैन, ना बाहर पड़ा बारूद, इसलिए बारिश में कहीं ज़्यादा भरोसेमंद। पर गोली अब भी सीधी नहीं जाती थी। जवाब एक लट्टू में है… कल शाम 7:30 बजे।",
tags="#percussioncap #militaryhistory #historyfacts #sciencefacts #factsinhindi"),
"07": dict(
en_hook="Why is a rifle called a rifle? The answer is inside the barrel 🌀 How rifling works, explained in Hindi with English subtitles.",
hi_hook="बंदूक को \"राइफ़ल\" क्यों कहते हैं? जवाब नली के अंदर है।",
en="Old musket barrels were smooth inside, so the ball bounced off the walls on its way out, and beyond about 100 metres a hit was pure luck. Then spiral grooves were cut inside the barrel: rifling. Gripped by the grooves, the bullet spins like a top, and a spinning bullet keeps its line. Those grooves gave the gun its name: RIFLE. The catch: ramming a tight bullet down the barrel was very slow, and you reloaded after every shot. A boy carved the fix in wood… tomorrow, 7:30 PM IST.",
hi="पुरानी मस्केट की नली अंदर से चिकनी थी, इसलिए गोली दीवारों से टकराती हुई निकलती थी, और 100 मीटर के बाद निशाना किस्मत के भरोसे था। फिर नली के अंदर घुमावदार लकीरें काटी गईं: राइफ़लिंग। इनमें फँसकर गोली लट्टू की तरह घूमती है, और घूमती गोली अपनी सीध नहीं छोड़ती। इन्हीं लकीरों (rifling) से नाम पड़ा राइफ़ल। दिक्कत ये थी कि कसी हुई गोली को नली में ठूँसना बहुत धीमा था, और हर गोली के बाद फिर से भरो। इसका हल एक लड़के ने लकड़ी से तराशा… कल शाम 7:30 बजे।",
tags="#rifling #rifle #militaryhistory #physicsfacts #factsinhindi"),
"08": dict(
en_hook="The revolver that changed the world began as a wooden model 🔄 Samuel Colt's revolver story, explained in Hindi with English subtitles.",
hi_hook="दुनिया बदलने वाला रिवॉल्वर, शुरू हुआ लकड़ी के एक मॉडल से।",
en="1830: on the brig Corvo, sailing to Calcutta, 16-year-old Samuel Colt carved a wooden model of a pistol with a turning cylinder. They say the idea came from the ship's wheel, which turns and then locks. Cock the hammer and the cylinder turns, bringing the next round in line with the barrel. Behind each chamber sat the same copper cap from EP 06. Patented in the US in 1836, it put 5-6 shots in one hand. But in India, a cartridge sparked 1857… tomorrow, 7:30 PM IST.",
hi="1830 में कलकत्ता जाते जहाज़ (brig Corvo) पर 16 साल के Samuel Colt ने घूमने वाले सिलेंडर वाली पिस्तौल का लकड़ी का मॉडल तराशा। कहते हैं आइडिया जहाज़ के पहिये से आया, जो घूमकर एक जगह लॉक हो जाता है। हथौड़ा पीछे खींचो तो सिलेंडर खुद घूमकर अगली गोली नली के सामने ले आता है। हर खाने के पीछे वही तांबे की टोपी लगती थी (EP 06 वाली)। 1836 में पेटेंट मिला, और अब एक हाथ में 5-6 गोलियाँ थीं। पर भारत में एक कारतूस 1857 की चिंगारी बन गया… कल शाम 7:30 बजे।",
tags="#revolver #samuelcolt #militaryhistory #historyfacts #inventions"),
"09": dict(
en_hook="1857 Revolt: why sepoys refused to bite the Enfield cartridge 🔥 Mangal Pandey and the greased cartridge, explained in Hindi with English subtitles.",
hi_hook="1857: सिपाहियों से कहा गया, कारतूस को दाँत से काटो।",
en="The new Enfield (Pattern 1853) rifle used a paper cartridge with powder and bullet inside. Tear it with your teeth, pour the powder, ram the bullet. To help the bullet slide, the cartridge was greased. Then word spread that the grease was cow and pig fat, and for Hindu and Muslim sepoys alike it became a matter of faith. 29 March 1857: Mangal Pandey rose up at Barrackpore. 10 May: the revolt broke out at Meerut and spread. The causes of 1857 were many, but the spark was one cartridge. Next episode: guns loaded from the back.\n\n📚 UPSC / SSC Modern History: the immediate cause of the Revolt of 1857.",
hi="नई Enfield (Pattern 1853) राइफ़ल का कारतूस कागज़ का था: अंदर बारूद और गोली। सिरा दाँत से फाड़ो, बारूद नली में डालो, फिर गोली ठूँस दो। गोली आसानी से सरके, इसलिए कारतूस पर चर्बी लगी होती थी। फिर बात फैली कि ये चर्बी गाय और सूअर की है, और हिंदू व मुसलमान, दोनों सिपाहियों के लिए ये धर्म का सवाल बन गया। 29 मार्च 1857 को बैरकपुर में मंगल पांडे उठ खड़े हुए, और 10 मई को मेरठ से आग फैल गई। 1857 की वजहें कई थीं, पर चिंगारी बना एक कारतूस। अगला एपिसोड: पीछे से भरने वाली बंदूक।",
tags="#mangalpandey #1857revolt #indianhistory #modernhistory #upsc"),
}

def caption(ep):
    c = CAPTIONS[ep]
    return "\n".join([c["en_hook"], c["hi_hook"], "", c["en"], "", c["hi"], "", SERIES.format(ep=ep), "", c["tags"]]) + "\n"

if __name__ == "__main__":
    import re, sys
    out = Path(sys.argv[1])
    bait = re.compile(r"\b(comment|tag a|share this|save this|like if|follow for)\b", re.I)
    for ep in CAPTIONS:
        t = caption(ep)
        tags = re.findall(r"(?<!\S)#\w+", t)
        assert len(t) <= 2200, (ep, len(t))
        assert len(tags) <= 5 and len(set(tags)) == len(tags), (ep, tags)
        assert not bait.search(t), (ep, bait.search(t))
        (out / f"EP{ep}_caption.txt").write_text(t, encoding="utf-8")
        print(f"EP{ep}: {len(t)} chars, {len(tags)} hashtags, first 125: {t[:125]!r}")
