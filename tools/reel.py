"""Make a 10-second MCQ Reel for @rozkitaiyari: question, 5-second countdown, answer.

Usage:
  python3 -I tools/reel.py --fonts DIR --spec reel.json --out reel.mp4 [--preview preview.png]

reel.json (all text is plain text; it is escaped before it goes into the page):
  {
    "kind": "quant",
    "date_en": "6 Dec 2026", "date_hi": "6 दिसंबर 2026",
    "hook_hi": "25% ज़्यादा, तो कितना कम?", "hook_en": "25% more, so how much less?",
    "topic_hi": "प्रतिशत", "topic_en": "Percentage",
    "question_en": "...", "question_hi": "...",
    "options": ["25%", "22.5%", "20%", "15%"],
    "answer": "C",
    "answer_note_en": "x/(100+x) × 100 = 25/125 × 100 = 20%", "answer_note_hi": "1/4 ज़्यादा = 1/5 कम"
  }
"kind" is optional: "quant" (the default) for the Quant Reel, whose solution is in the 1 PM post,
"gk" for the GK Reel, whose answer is in the 8 AM current-affairs post, or "reasoning" for the
Reasoning Reel, whose full answer is in the 8 PM post.
"hook_hi" (at most 32 characters) and "hook_en" (at most 36) are the big first-frame line: a short,
specific teaser of the question, never an invented statistic or a promise the Reel does not keep.
The answer note is the payoff at the end: for "quant" a shortcut trick, for "gk" a bonus fact
that is not already in the question, and for "reasoning" the trap: which wrong option it is and
why it is wrong. The Reel labels it and promises it during the countdown.
Viewers get only 5 seconds, so keep the question as short as you can.

Timeline (30 fps, 1080 x 1920): the hook, question and options are on screen from the first
frame; 0.5–5.5 s countdown 5 → 1 with a soft tick each second; 5.5–10 s the right option
turns green and the answer and its trick, bonus fact or trap show, with a short chime. Audio is
generated here (no music, nothing copyrighted).
Beside the countdown, lines ask viewers to comment their answer and tell them what comes at the
end; once the answer shows, the answer card asks whether they got it right.
Output: H.264 (yuv420p, CRF 20, preset veryfast) + AAC 48 kHz, faststart, exactly 10 s.

Exit status 1 with the problems printed if the text overflows, a box is too narrow for its
text, or the brand fonts (with their Devanagari part) did not load. Shorten the text and run
again; do not shrink the fonts.
"""
import argparse
import asyncio
import hashlib
import html
import json
import math
import pathlib
import shutil
import struct
import subprocess
import sys
import tempfile
import wave

from playwright.async_api import async_playwright

CHROME = "/usr/bin/google-chrome"
W, H, FPS, SECONDS = 1080, 1920, 30, 10
HOOK, COUNT = 0.5, 5.0
REVEAL = HOOK + COUNT
FONT_FILES = (("baloo", (600, 700, 800)), ("mukta", (400, 600, 700)))
FIELDS = ["date_en", "date_hi", "hook_hi", "hook_en", "topic_hi", "topic_en", "question_en",
          "question_hi", "options", "answer", "answer_note_en", "answer_note_hi"]
LIMITS = {"hook_hi": 32, "hook_en": 36, "question_en": 140, "question_hi": 140,
          "answer_note_en": 60, "answer_note_hi": 60}
# Fixed text by kind of Reel (trusted HTML, not from the spec): the line above the Follow
# button, the promise shown during the countdown, and the label on the payoff at the end.
MORE = {
    "quant": 'पूरा हल आज की पोस्ट में <span lang="en">· Full solution in today\'s post</span>',
    "gk": 'पूरी खबर आज सुबह 8 बजे की पोस्ट में <span lang="en">· Details in today\'s 8 AM post</span>',
    "reasoning": 'पूरा हल आज रात 8 बजे की पोस्ट में <span lang="en">· Full answer in today\'s 8 PM post</span>',
}
LOOP = {
    "quant": 'अंत में शॉर्टकट <span lang="en">· Shortcut at the end</span>',
    "gk": 'अंत में बोनस तथ्य <span lang="en">· Bonus fact at the end</span>',
    "reasoning": 'अंत में ट्रैप का राज़ <span lang="en">· Trap explained at the end</span>',
}
LABEL = {"quant": "ट्रिक", "gk": "बोनस तथ्य", "reasoning": "ट्रैप"}

PAGE = """<!doctype html><html lang="hi"><head><meta charset="utf-8">{links}<style>
html,body{{margin:0;background:#FFF8EC}}
#r{{width:1080px;height:1920px;box-sizing:border-box;padding:200px 72px 320px;background:#FFF8EC;color:#2A2F45;font-family:'Mukta',sans-serif;display:flex;flex-direction:column;gap:30px;overflow:hidden}}
.top{{display:flex;align-items:center;justify-content:space-between;gap:24px}}
.brand{{display:flex;align-items:center;gap:16px}}
.mark{{width:72px;height:72px;flex:0 0 72px;border-radius:50%;background:#1F2A6B;border:6px solid #F28C28;box-sizing:border-box;display:flex;align-items:center;justify-content:center;color:#FFF8EC;font-family:'Baloo 2',sans-serif;font-weight:800;font-size:36px;line-height:1}}
.bname{{font-family:'Baloo 2',sans-serif;font-weight:800;font-size:36px;line-height:1.1;color:#1F2A6B}}
.chip{{background:#FFE3C4;color:#7A3304;border-radius:999px;padding:8px 24px;font-weight:700;font-size:28px;line-height:1.2}}
h1{{margin:0;display:flex;flex-direction:column;gap:4px;font-family:'Baloo 2',sans-serif;transform-origin:left center}}
h1 .hi{{font-weight:800;font-size:66px;line-height:1.15;color:#1F2A6B}}
h1 .en{{font-weight:700;font-size:40px;line-height:1.15;color:#A84C0A}}
.chips{{display:flex;flex-wrap:wrap;gap:14px}}
.chip.c10{{background:#1F2A6B;color:#FFF8EC}}
.q{{background:#FFFFFF;border:3px solid #EADFCB;border-radius:34px;padding:32px 36px;display:flex;flex-direction:column;gap:14px}}
.q .en{{margin:0;font-weight:700;font-size:40px;line-height:1.3;color:#1F2A6B}}
.q .hi{{margin:0;font-size:36px;line-height:1.38}}
.opts{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px}}
.opt{{background:#FFFFFF;border:3px solid #EADFCB;border-radius:28px;padding:22px 26px;display:flex;align-items:center;gap:20px}}
.opt .l{{width:72px;height:72px;flex:0 0 72px;border-radius:50%;background:#1F2A6B;color:#FFF8EC;display:flex;align-items:center;justify-content:center;font-family:'Baloo 2',sans-serif;font-weight:800;font-size:36px;line-height:1}}
.opt .v{{font-family:'Baloo 2',sans-serif;font-weight:800;font-size:58px;line-height:1.1;color:#1F2A6B}}
.opt.right{{background:#16794A;border-color:#16794A}}
.opt.right .l{{background:#FFFFFF;color:#16794A}}
.opt.right .v{{color:#FFFFFF}}
.opt.dim{{opacity:.35}}
.k-gk .opt .v,.k-reasoning .opt .v{{font-size:42px;line-height:1.15}}
.timer{{display:flex;align-items:center;gap:30px}}
.num{{width:190px;height:190px;flex:0 0 190px;border-radius:50%;background:#1F2A6B;color:#FFF8EC;display:flex;align-items:center;justify-content:center;font-family:'Baloo 2',sans-serif;font-weight:800;font-size:110px;line-height:1}}
.tcol{{flex:1;min-width:0;display:flex;flex-direction:column;gap:18px}}
.ask{{display:flex;flex-direction:column;gap:2px;font-weight:700;color:#A84C0A}}
.ask .a1{{font-size:38px;line-height:1.25}}
.ask .a2{{font-size:30px;line-height:1.25}}
.ask .a3{{font-size:28px;line-height:1.25;color:#1F2A6B}}
.bar{{height:34px;border-radius:999px;background:#EADFCB;overflow:hidden}}
.fill{{height:100%;width:100%;border-radius:999px;background:#F28C28}}
.ans{{display:none;background:#16794A;color:#FFFFFF;border-radius:34px;padding:18px 32px;flex-direction:column;gap:6px}}
.ans .big{{font-family:'Baloo 2',sans-serif;font-weight:800;font-size:56px;line-height:1.15}}
.ans .note{{font-weight:700;font-size:34px;line-height:1.3}}
.ans .lab{{color:#FFE3C4}}
.ans .tell{{font-weight:600;font-size:28px;line-height:1.3;color:#D9F2E4}}
.cta{{margin-top:auto;display:flex;align-items:center;justify-content:space-between;gap:24px}}
.cta .h{{font-size:30px;line-height:1.2;font-weight:600;color:#5A5F73}}
.cta .f{{flex:none;white-space:nowrap;background:#F28C28;color:#1F2A6B;border-radius:999px;padding:14px 30px;font-weight:700;font-size:32px;line-height:1.2}}
</style></head><body><div id="r" class="k-{kind}">
<div class="top"><div class="brand"><div class="mark" aria-hidden="true">र</div><div class="bname">रोज़ की तैयारी</div></div>
<div class="chip"><span lang="en">{date_en}</span> · {date_hi}</div></div>
<h1 id="hook"><span class="hi">{hook_hi}</span><span class="en" lang="en">{hook_en}</span></h1>
<div class="chips"><span class="chip c10">{count_label} सेकंड चैलेंज</span><span class="chip">{topic_hi} <span lang="en">· {topic_en}</span></span></div>
<div class="q"><p class="en" lang="en">{question_en}</p><p class="hi">{question_hi}</p></div>
<div class="opts" lang="en">{options}</div>
<div class="timer" id="timer"><div class="num" id="num" lang="en">{count_label}</div>
<div class="tcol"><div class="ask"><span class="a1">कमेंट में अपना उत्तर लिखें</span><span class="a2" lang="en">Comment your answer: A, B, C or D</span><span class="a3">{loop}</span></div>
<div class="bar"><div class="fill" id="fill"></div></div></div></div>
<div class="ans" id="ans"><div class="big">उत्तर: ({answer}) {answer_value} <span lang="en" style="font-size:40px">· Answer</span></div>
<div class="note"><span class="lab">{label}:</span> <span lang="en">{answer_note_en}</span> · {answer_note_hi}</div>
<div class="tell">सही था? कमेंट में बताएं <span lang="en">· Got it right? Tell us below</span></div></div>
<div class="cta"><span class="h">{more}</span>
<span class="f" lang="en">Follow @rozkitaiyari</span></div>
</div>
<script>
function setT(t) {{
  const HOOK = {hook}, COUNT = {count}, REVEAL = HOOK + COUNT;
  const num = document.getElementById('num'), fill = document.getElementById('fill');
  const timer = document.getElementById('timer'), ans = document.getElementById('ans');
  const opts = document.querySelectorAll('.opt');
  const punch = Math.max(0, 1 - t / 0.35);
  document.getElementById('hook').style.transform = 'scale(' + (1 + 0.05 * punch).toFixed(4) + ')';
  if (t < REVEAL) {{
    const left = t < HOOK ? COUNT : Math.max(0, COUNT - (t - HOOK));
    num.textContent = String(Math.min(COUNT, Math.ceil(left - 1e-9)) || 1);
    fill.style.width = (100 * left / COUNT).toFixed(3) + '%';
    timer.style.display = 'flex'; ans.style.display = 'none';
    opts.forEach(o => o.classList.remove('right', 'dim'));
  }} else {{
    timer.style.display = 'none'; ans.style.display = 'flex';
    opts.forEach(o => o.classList.add(o.dataset.right === '1' ? 'right' : 'dim'));
  }}
}}
</script></body></html>"""

CHECK_JS = r"""
() => {
  const problems = [];
  const root = document.getElementById('r');
  const label = el => '<' + el.tagName.toLowerCase() + '> "' + (el.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 50) + '"';
  if (root.scrollHeight > root.clientHeight + 1) problems.push('content is ' + (root.scrollHeight - root.clientHeight) + ' px too tall');
  for (const el of root.querySelectorAll('*')) {
    if (el.offsetParent === null) continue;
    if (el.clientWidth > 0 && el.scrollWidth > el.clientWidth + 1) problems.push(label(el) + ' is ' + (el.scrollWidth - el.clientWidth) + ' px wider than its box');
  }
  const loaded = Array.from(document.fonts).filter(f => f.status === 'loaded');
  const fam = f => f.family.replace(/["']/g, '');
  for (const want of ['Baloo 2', 'Mukta']) {
    if (!loaded.some(f => fam(f) === want)) problems.push('font ' + want + ' did not load');
    else if (!loaded.some(f => fam(f) === want && /U\+0?900/i.test(f.unicodeRange))) problems.push('the Devanagari part of ' + want + ' did not load');
  }
  return Array.from(new Set(problems));
}
"""


def build_page(spec, fonts):
    links = "".join(
        f'<link rel="stylesheet" href="{(fonts / fam / "package" / f"{w}.css").as_uri()}">'
        for fam, ws in FONT_FILES for w in ws)
    e = {k: html.escape(str(spec[k])) for k in FIELDS if k != "options"}
    idx = "ABCD".index(spec["answer"])
    opts = "".join(
        f'<div class="opt" data-right="{1 if i == idx else 0}"><span class="l">{L}</span>'
        f'<span class="v">{html.escape(str(o))}</span></div>'
        for i, (L, o) in enumerate(zip("ABCD", spec["options"])))
    return PAGE.format(links=links, options=opts, answer_value=html.escape(str(spec["options"][idx])),
                       kind=spec.get("kind", "quant"), more=MORE[spec.get("kind", "quant")],
                       loop=LOOP[spec.get("kind", "quant")], label=LABEL[spec.get("kind", "quant")],
                       hook=HOOK, count=COUNT, count_label=int(COUNT), **e)


def validate(spec):
    if not isinstance(spec, dict):
        return ["the spec must be a JSON object"]
    problems = [f"missing field: {k}" for k in FIELDS if k not in spec]
    if problems:
        return problems
    if not (isinstance(spec["options"], list) and len(spec["options"]) == 4):
        problems.append("options must be a list of exactly 4 items")
    if spec["answer"] not in ("A", "B", "C", "D"):
        problems.append("answer must be A, B, C or D")
    kind = spec.get("kind", "quant")
    if not isinstance(kind, str) or kind not in MORE:
        problems.append("kind must be quant, gk or reasoning")
    for k, n in LIMITS.items():
        if len(str(spec[k])) > n:
            problems.append(f"{k} is {len(str(spec[k]))} characters; keep it under {n}")
    return problems


async def only_local(route):
    if route.request.url.startswith("file://"):
        await route.continue_()
    else:
        await route.abort()


async def render_frames(page_file, frames_dir, preview):
    async with async_playwright() as p:
        browser = await p.chromium.launch(executable_path=CHROME, args=["--no-sandbox"])
        try:
            ctx = await browser.new_context(viewport={"width": W, "height": H}, device_scale_factor=1)
            page = await ctx.new_page()
            await page.route("**/*", only_local)
            await page.goto(page_file.as_uri(), wait_until="load")
            await page.evaluate("document.fonts.ready.then(() => true)")
            await page.wait_for_timeout(300)
            problems = []
            for t in (0.0, REVEAL + 0.5):
                await page.evaluate(f"setT({t})")
                problems += await page.evaluate(CHECK_JS)
            if problems:
                return sorted(set(problems))
            total = FPS * SECONDS
            for i in range(total):
                await page.evaluate(f"setT({i / FPS})")
                await page.screenshot(path=str(frames_dir / f"{i:04d}.png"), clip={"x": 0, "y": 0, "width": W, "height": H})
            if preview:
                shutil.copyfile(frames_dir / f"{int(FPS * (HOOK + COUNT / 2)):04d}.png", preview)
                shutil.copyfile(frames_dir / f"{total - 1:04d}.png", preview.with_name(preview.stem + "-answer.png"))
            await ctx.close()
            return []
        finally:
            await browser.close()


def make_audio(path, rate=48000):
    n = rate * SECONDS
    buf = [0.0] * n

    def tone(start, dur, freq, amp):
        s = int(start * rate)
        for i in range(int(dur * rate)):
            if s + i >= n:
                break
            env = min(1.0, i / (0.004 * rate)) * math.exp(-i / (dur * rate / 4))
            buf[s + i] += amp * env * math.sin(2 * math.pi * freq * i / rate)

    tone(0.02, 0.09, 880, 0.12)
    tone(0.11, 0.12, 1320, 0.12)
    for k in range(int(COUNT)):
        tone(HOOK + k, 0.06, 1250 if k < COUNT - 3 else 1500, 0.16)
    tone(REVEAL, 0.5, 660, 0.18)
    tone(REVEAL + 0.12, 0.6, 990, 0.16)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(b"".join(struct.pack("<h", int(max(-1.0, min(1.0, v)) * 32767)) for v in buf))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--fonts", required=True, type=pathlib.Path)
    ap.add_argument("--spec", required=True, type=pathlib.Path)
    ap.add_argument("--out", required=True, type=pathlib.Path)
    ap.add_argument("--preview", type=pathlib.Path, help="optional PNG of a countdown frame (+ '-answer' frame)")
    args = ap.parse_args()
    spec = json.loads(args.spec.read_text(encoding="utf-8"))
    problems = validate(spec)
    fonts = args.fonts.resolve()
    problems += [f"font file missing: {fam}/package/{w}.css" for fam, ws in FONT_FILES for w in ws
                 if not (fonts / fam / "package" / f"{w}.css").is_file()]
    if problems:
        print(json.dumps({"ok": False, "problems": problems}, ensure_ascii=False))
        return 1
    with tempfile.TemporaryDirectory(prefix="reel-") as tmp:
        tmp = pathlib.Path(tmp)
        page_file = tmp / "reel.html"
        page_file.write_text(build_page(spec, fonts), encoding="utf-8")
        frames = tmp / "frames"
        frames.mkdir()
        problems = asyncio.run(render_frames(page_file, frames, args.preview))
        if problems:
            print(json.dumps({"ok": False, "problems": problems}, ensure_ascii=False))
            return 1
        make_audio(tmp / "audio.wav")
        args.out.parent.mkdir(parents=True, exist_ok=True)
        cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-framerate", str(FPS),
               "-i", str(frames / "%04d.png"), "-i", str(tmp / "audio.wav"),
               "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
               "-r", str(FPS), "-c:a", "aac", "-b:a", "128k", "-ar", "48000",
               "-t", str(SECONDS), "-movflags", "+faststart", str(args.out)]
        subprocess.run(cmd, check=True)
    data = args.out.read_bytes()
    probe = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_name,width,height,r_frame_rate,sample_rate",
                            "-of", "json", str(args.out)], capture_output=True, text=True, check=True)
    print(json.dumps({"ok": True, "out": str(args.out), "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(),
                      "probe": json.loads(probe.stdout)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
