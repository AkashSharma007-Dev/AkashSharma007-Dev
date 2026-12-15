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
"kind" is optional: "quant" (the default) for a Quant question, "reasoning" for a Reasoning
question or "gk" for a GK question. It sets only the label on the payoff at the end and the
line that promises it during the countdown. The answer note is that payoff: for "quant" a
shortcut trick, for "reasoning" the trap (which wrong option it is and why it is wrong), and
for "gk" a bonus fact that is not already in the question.
"hook_hi" (at most 32 characters) and "hook_en" (at most 36) are the big first-frame line: a short,
specific teaser of the question, never an invented statistic or a promise the Reel does not keep.
Viewers get only 5 seconds, so keep the question as short as you can.

Look: the "notebook" theme in tools/README.md (ruled paper, blue-ink text, red-pen accents,
yellow highlighter). Everything that matters stays inside Instagram's safe area for Reels: 250 px
clear at the top, 420 px at the bottom (caption) and 96 px at each side (buttons).

Timeline (30 fps, 1080 x 1920): the hook, question and options are on screen from the first
frame while a red-pen line draws under the hook; 0.5–5.5 s countdown 5 → 1 with a soft tick
each second; 5.5–10 s the right option turns yellow with a tick, the others fade, and the
answer card shows the trick, trap or bonus fact, with a short chime. Audio is generated here
(no music, nothing copyrighted). The frame at 1 s (use it as the cover) shows the whole question.
The Reel never asks viewers to comment, like, share, save, tag or follow: its fixed lines only
say when the next question comes.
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
# Fixed text by kind of Reel (trusted HTML, not from the spec): the promise shown during the
# countdown and the label on the payoff at the end.
LOOP = {
    "quant": 'अंत में शॉर्टकट <span lang="en">· Shortcut at the end</span>',
    "gk": 'अंत में बोनस तथ्य <span lang="en">· Bonus fact at the end</span>',
    "reasoning": 'अंत में ट्रैप का राज़ <span lang="en">· The trap, at the end</span>',
}
LABEL = {"quant": "ट्रिक", "gk": "बोनस तथ्य", "reasoning": "ट्रैप"}

PAGE = """<!doctype html><html lang="hi"><head><meta charset="utf-8">{links}<style>
html,body{{margin:0;background:#FFFDF6}}
#r{{width:1080px;height:1920px;box-sizing:border-box;padding:250px 96px 420px;background-color:#FFFDF6;background-image:repeating-linear-gradient(180deg,rgba(0,0,0,0) 0px,rgba(0,0,0,0) 58px,#E3ECF7 58px,#E3ECF7 60px),linear-gradient(90deg,rgba(0,0,0,0) 60px,#F3B9B5 60px,#F3B9B5 64px,rgba(0,0,0,0) 64px);color:#1E2A44;font-family:'Mukta',sans-serif;display:flex;flex-direction:column;gap:26px;overflow:hidden}}
.top{{display:flex;align-items:center;justify-content:space-between;gap:24px}}
.brand{{display:flex;align-items:center;gap:16px}}
.mark{{width:68px;height:68px;flex:0 0 68px;border-radius:50%;background:#F28C28;display:flex;align-items:center;justify-content:center;color:#1E2A44;font-family:'Baloo 2',sans-serif;font-weight:800;font-size:36px;line-height:1}}
.bname{{font-family:'Baloo 2',sans-serif;font-weight:800;font-size:34px;line-height:1.1;color:#1E2A44}}
.chip{{border:3px solid #D3DDEA;color:#1E2A44;border-radius:999px;padding:6px 22px;font-weight:700;font-size:28px;line-height:1.2}}
.chip.date{{border-color:#C2352B;color:#C2352B}}
.chip.c5{{background:#FFE45C;border-color:#FFE45C;color:#1E2A44}}
#hook{{display:flex;flex-direction:column;gap:10px;transform-origin:left center}}
h1{{margin:0;display:flex;flex-direction:column;gap:2px;font-family:'Baloo 2',sans-serif}}
h1 .hi{{font-weight:800;font-size:66px;line-height:1.12;color:#1E2A44}}
h1 .en{{font-weight:700;font-size:40px;line-height:1.15;color:#C2352B}}
.uline{{height:10px;width:0;border-radius:999px;background:#C2352B}}
.chips{{display:flex;flex-wrap:wrap;gap:14px}}
.q{{background:#FFFFFF;border:3px dashed #D3DDEA;border-radius:32px;padding:28px 34px;display:flex;flex-direction:column;gap:12px}}
.q .en{{margin:0;font-weight:700;font-size:40px;line-height:1.28;color:#1E2A44}}
.q .hi{{margin:0;font-size:36px;line-height:1.36;color:#3B4A66}}
.opts{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}}
.opt{{background:#FFFFFF;border:3px solid #D3DDEA;border-radius:28px;padding:20px 24px;display:flex;align-items:center;gap:18px}}
.opt .l{{width:68px;height:68px;flex:0 0 68px;border-radius:50%;border:4px solid #C2352B;box-sizing:border-box;color:#C2352B;display:flex;align-items:center;justify-content:center;font-family:'Baloo 2',sans-serif;font-weight:800;font-size:34px;line-height:1}}
.opt .v{{min-width:0;font-family:'Baloo 2',sans-serif;font-weight:800;font-size:56px;line-height:1.1;color:#1E2A44}}
.opt .tick{{display:none;flex:0 0 auto;margin-left:auto;margin-right:8px;width:18px;height:36px;border-right:9px solid #1E2A44;border-bottom:9px solid #1E2A44;transform:translateY(-5px) rotate(45deg)}}
.opt.right{{background:#FFE45C;border-color:#FFE45C}}
.opt.right .l{{background:#1E2A44;border-color:#1E2A44;color:#FFE45C}}
.opt.right .v{{color:#1E2A44}}
.opt.right .tick{{display:block}}
.opt.dim{{opacity:.3}}
.k-gk .opt .v,.k-reasoning .opt .v{{font-size:42px;line-height:1.15}}
.timer{{display:flex;align-items:center;gap:28px}}
.num{{width:176px;height:176px;flex:0 0 176px;border-radius:50%;border:8px solid #C2352B;box-sizing:border-box;color:#C2352B;display:flex;align-items:center;justify-content:center;font-family:'Baloo 2',sans-serif;font-weight:800;font-size:104px;line-height:1}}
.tcol{{flex:1;min-width:0;display:flex;flex-direction:column;gap:16px}}
.ask{{display:flex;flex-direction:column;gap:2px;font-weight:700}}
.ask .a1{{font-family:'Baloo 2',sans-serif;font-weight:800;font-size:44px;line-height:1.15;color:#1E2A44}}
.ask .a2{{font-size:30px;line-height:1.25;color:#3B4A66}}
.ask .a3{{font-size:28px;line-height:1.25;color:#C2352B}}
.bar{{height:28px;border-radius:999px;background:rgba(30,42,68,.10);overflow:hidden}}
.fill{{height:100%;width:100%;border-radius:999px;background:#C2352B}}
.ans{{display:none;background:#FFE45C;color:#1E2A44;border-radius:32px;padding:20px 32px;flex-direction:column;gap:6px;transform-origin:center top}}
.ans .big{{font-family:'Baloo 2',sans-serif;font-weight:800;font-size:56px;line-height:1.15}}
.ans .aen{{font-size:40px}}
.ans .note{{font-weight:700;font-size:34px;line-height:1.3}}
.ans .lab{{color:#A12A1F}}
.series{{margin-top:auto;text-align:center;font-size:30px;line-height:1.25;font-weight:600;color:#6B7A93}}
.series .s2{{display:none;color:#C2352B}}
</style></head><body><div id="r" class="k-{kind}">
<div class="top"><div class="brand"><div class="mark" aria-hidden="true">र</div><div class="bname">रोज़ की तैयारी</div></div>
<div class="chip date"><span lang="en">{date_en}</span> · {date_hi}</div></div>
<div id="hook"><h1><span class="hi">{hook_hi}</span><span class="en" lang="en">{hook_en}</span></h1><div class="uline" id="uline"></div></div>
<div class="chips"><span class="chip c5">{count_label} सेकंड चैलेंज</span><span class="chip">{topic_hi} <span lang="en">· {topic_en}</span></span></div>
<div class="q"><p class="en" lang="en">{question_en}</p><p class="hi">{question_hi}</p></div>
<div class="opts" lang="en">{options}</div>
<div class="timer" id="timer"><div class="num" id="num" lang="en">{count_label}</div>
<div class="tcol"><div class="ask"><span class="a1">जल्दी सोचिए!</span><span class="a2" lang="en">Think fast: the clock is running</span><span class="a3">{loop}</span></div>
<div class="bar"><div class="fill" id="fill"></div></div></div></div>
<div class="ans" id="ans"><div class="big">उत्तर: ({answer}) {answer_value} <span lang="en" class="aen">· Answer</span></div>
<div class="note"><span class="lab">{label}:</span> <span lang="en">{answer_note_en}</span> · {answer_note_hi}</div></div>
<div class="series"><span class="s1" id="s1">रोज़ शाम 6 बजे नया सवाल <span lang="en">· A new question every day at 6 PM</span></span><span class="s2" id="s2">कल शाम 6 बजे अगला सवाल <span lang="en">· Next question tomorrow at 6 PM</span></span></div>
</div>
<script>
function setT(t) {{
  const HOOK = {hook}, COUNT = {count}, REVEAL = HOOK + COUNT;
  const ease = p => 1 - Math.pow(1 - Math.min(1, Math.max(0, p)), 3);
  const num = document.getElementById('num'), fill = document.getElementById('fill');
  const timer = document.getElementById('timer'), ans = document.getElementById('ans');
  const s1 = document.getElementById('s1'), s2 = document.getElementById('s2');
  const opts = document.querySelectorAll('.opt');
  const punch = Math.max(0, 1 - t / 0.35);
  document.getElementById('hook').style.transform = 'scale(' + (1 + 0.05 * punch).toFixed(4) + ')';
  document.getElementById('uline').style.width = (220 * ease(t / 0.45)).toFixed(1) + 'px';
  if (t < REVEAL) {{
    const left = t < HOOK ? COUNT : Math.max(0, COUNT - (t - HOOK));
    const since = t < HOOK ? 1 : (t - HOOK) % 1;
    num.textContent = String(Math.min(COUNT, Math.ceil(left - 1e-9)) || 1);
    num.style.transform = 'scale(' + (1 + 0.12 * Math.max(0, 1 - since / 0.2)).toFixed(4) + ')';
    fill.style.width = (100 * left / COUNT).toFixed(3) + '%';
    timer.style.display = 'flex'; ans.style.display = 'none';
    s1.style.display = 'inline'; s2.style.display = 'none';
    opts.forEach(o => {{ o.classList.remove('right', 'dim'); o.style.transform = ''; }});
  }} else {{
    const p = ease((t - REVEAL) / 0.3);
    timer.style.display = 'none'; ans.style.display = 'flex';
    ans.style.opacity = p.toFixed(3);
    ans.style.transform = 'scale(' + (0.94 + 0.06 * p).toFixed(4) + ')';
    s1.style.display = 'none'; s2.style.display = 'inline';
    opts.forEach(o => {{
      const right = o.dataset.right === '1';
      o.classList.add(right ? 'right' : 'dim');
      o.style.transform = right ? 'scale(' + (1 + 0.06 * (1 - p)).toFixed(4) + ')' : '';
    }});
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
        f'<span class="v">{html.escape(str(o))}</span><span class="tick" aria-hidden="true"></span></div>'
        for i, (L, o) in enumerate(zip("ABCD", spec["options"])))
    kind = spec.get("kind", "quant")
    return PAGE.format(links=links, options=opts, answer_value=html.escape(str(spec["options"][idx])),
                       kind=kind, loop=LOOP[kind], label=LABEL[kind],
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
    if not isinstance(kind, str) or kind not in LOOP:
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
