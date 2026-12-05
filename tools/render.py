"""Render Roz Ki Taiyari post slides (HTML fragments) to Instagram-ready JPEGs.

Usage:
  python3 -I tools/render.py --fonts DIR --out DIR [--sheet FILE] slide.html [slide.html ...]

Each input file holds ONE slide: a single root <div> with inline styles,
1080 px wide and 1350 px tall (1080 x 1080 for the profile picture), copied
from tools/templates/. The script wraps the slide with the brand fonts
(Baloo 2, Mukta) from local Fontsource packages (see tools/get_fonts.sh),
renders it in headless Chrome with every request other than file:// blocked,
checks it, and writes <name>.jpg (quality 92, 4:4:4, no metadata) to --out.
--sheet also writes a contact sheet of all slides for a visual check.

Exit status 1, with each problem printed, if any slide:
  - holds a script, an event handler, a javascript: or remote URL, or a link,
  - is not 1080 px wide and 1350 or 1080 px tall,
  - has content that overflows the slide or is cut off inside a box,
  - did not load Baloo 2 and Mukta (including their Devanagari subset when
    the slide has Hindi text).
Fix the slide by shortening its text (never by shrinking the template's
font sizes or padding) and render again.
"""
import argparse
import asyncio
import hashlib
import io
import json
import pathlib
import re
import sys

from PIL import Image
from playwright.async_api import async_playwright

CHROME = "/usr/bin/google-chrome"
FONT_FILES = (("baloo", (600, 700, 800)), ("mukta", (400, 600, 700)))
FORBIDDEN = [
    (re.compile(r"<\s*script", re.I), "a <script> tag"),
    (re.compile(r"<[^>]*\son[a-z]+\s*=", re.I), "an on* event handler"),
    (re.compile(r"javascript\s*:", re.I), "a javascript: URL"),
    (re.compile(r"(?:https?:)?//[a-z0-9.-]+\.[a-z]{2,}", re.I), "a remote URL"),
    (re.compile(r"<\s*(?:link|iframe|object|embed|base|meta|img)\b", re.I), "a <link>, <iframe>, <object>, <embed>, <base>, <meta> or <img> tag"),
    (re.compile(r"@import|url\s*\(", re.I), "a CSS import or url()"),
]

CHECK_JS = r"""
() => {
  const problems = [];
  const kids = Array.from(document.body.children);
  if (kids.length !== 1) problems.push('the file must hold exactly one root element, found ' + kids.length);
  const root = kids[0];
  if (!root) return {w: 0, h: 0, problems, fonts: [], deva: false};
  const r = root.getBoundingClientRect();
  const label = el => '<' + el.tagName.toLowerCase() + '> "' + (el.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 50) + '"';
  if (root.scrollHeight > root.clientHeight + 1)
    problems.push('content is ' + (root.scrollHeight - root.clientHeight) + ' px too tall for the slide');
  if (root.scrollWidth > root.clientWidth + 1)
    problems.push('content is ' + (root.scrollWidth - root.clientWidth) + ' px too wide for the slide');
  for (const el of root.querySelectorAll('*')) {
    const b = el.getBoundingClientRect();
    if (b.width === 0 && b.height === 0) continue;
    if (b.bottom > r.bottom + 0.5 || b.right > r.right + 0.5 || b.left < r.left - 0.5 || b.top < r.top - 0.5)
      problems.push(label(el) + ' sticks out of the slide');
    // Content wider than its own box spills over a neighbour or is cut off.
    // (Height is checked on the whole slide only: the tall Devanagari glyphs
    // of Baloo 2 and Mukta overhang their line boxes by design.)
    if (el.clientWidth > 0 && el.scrollWidth > el.clientWidth + 1)
      problems.push(label(el) + ' is ' + (el.scrollWidth - el.clientWidth) + ' px wider than its box');
  }
  const loaded = Array.from(document.fonts).filter(f => f.status === 'loaded');
  const fam = f => f.family.replace(/["']/g, '');
  const isDeva = f => /U\+0?900/i.test(f.unicodeRange);
  const fonts = Array.from(new Set(loaded.map(f => fam(f) + ' ' + f.weight + (isDeva(f) ? ' devanagari' : ''))));
  // Every piece of text must be set in a brand font that actually loaded,
  // including the Devanagari subset wherever the text is Hindi.
  const used = new Map();
  const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  while (walker.nextNode()) {
    const t = walker.currentNode.nodeValue;
    if (!t.trim()) continue;
    const el = walker.currentNode.parentElement;
    const family = getComputedStyle(el).fontFamily.split(',')[0].trim().replace(/["']/g, '');
    used.set(family, used.get(family) || /[ऀ-ॿ]/.test(t));
  }
  for (const [want, needDeva] of used) {
    if (want !== 'Baloo 2' && want !== 'Mukta') problems.push('text is set in ' + want + '; use only Baloo 2 or Mukta');
    else if (!loaded.some(f => fam(f) === want)) problems.push('font ' + want + ' did not load');
    else if (needDeva && !loaded.some(f => fam(f) === want && isDeva(f)))
      problems.push('the Devanagari part of ' + want + ' did not load');
  }
  return {w: Math.round(r.width), h: Math.round(r.height), problems: Array.from(new Set(problems)).slice(0, 15), fonts};
}
"""


def wrap(fragment: str, fonts: pathlib.Path) -> str:
    links = "".join(
        f'<link rel="stylesheet" href="{(fonts / family / "package" / f"{w}.css").as_uri()}">'
        for family, weights in FONT_FILES
        for w in weights
    )
    return (
        '<!doctype html><html lang="hi"><head><meta charset="utf-8">'
        + links
        + "<style>html,body{margin:0;background:#FFF8EC}</style></head><body>"
        + fragment.strip()
        + "</body></html>"
    )


async def only_local(route):
    if route.request.url.startswith("file://"):
        await route.continue_()
    else:
        await route.abort()


async def render_all(slides, fonts, out_dir, tmp_dir):
    results = []
    async with async_playwright() as p:
        browser = await p.chromium.launch(executable_path=CHROME, args=["--no-sandbox"])
        try:
            for slide in slides:
                text = slide.read_text(encoding="utf-8")
                problems = [f"contains {why}" for rx, why in FORBIDDEN if rx.search(text)]
                result = {"slide": slide.name, "problems": problems}
                results.append(result)
                if problems:
                    continue
                page_file = tmp_dir / (slide.stem + ".render.html")
                page_file.write_text(wrap(text, fonts), encoding="utf-8")
                ctx = await browser.new_context(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
                try:
                    page = await ctx.new_page()
                    await page.route("**/*", only_local)
                    await page.goto(page_file.as_uri(), wait_until="load")
                    await page.evaluate("document.fonts.ready.then(() => true)")
                    await page.wait_for_timeout(300)
                    check = await page.evaluate(CHECK_JS)
                    problems.extend(check["problems"])
                    w, h = check["w"], check["h"]
                    if w != 1080 or h not in (1350, 1080):
                        problems.append(f"slide is {w} x {h} px; it must be 1080 x 1350 (or 1080 x 1080)")
                    result.update(size=[w, h], fonts=check["fonts"])
                    if problems:
                        continue
                    png = await page.screenshot(clip={"x": 0, "y": 0, "width": w, "height": h})
                finally:
                    await ctx.close()
                img = Image.open(io.BytesIO(png)).convert("RGB")
                buf = io.BytesIO()
                img.save(buf, "JPEG", quality=92, subsampling=0, optimize=True)
                data = buf.getvalue()
                out = out_dir / (slide.stem + ".jpg")
                out.write_bytes(data)
                result.update(jpg=str(out), bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
        finally:
            await browser.close()
    return results


def contact_sheet(paths, sheet):
    tw, th, gap, cols = 270, 338, 10, 5
    rows = (len(paths) + cols - 1) // cols
    canvas = Image.new("RGB", (cols * tw + (cols + 1) * gap, rows * th + (rows + 1) * gap), (200, 200, 200))
    for i, path in enumerate(paths):
        im = Image.open(path).convert("RGB")
        im.thumbnail((tw, th))
        canvas.paste(im, (gap + (i % cols) * (tw + gap), gap + (i // cols) * (th + gap)))
    canvas.save(sheet)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--fonts", required=True, type=pathlib.Path, help="folder made by tools/get_fonts.sh")
    ap.add_argument("--out", required=True, type=pathlib.Path, help="folder for the JPEGs")
    ap.add_argument("--sheet", type=pathlib.Path, help="optional contact-sheet PNG to write")
    ap.add_argument("slides", nargs="+", type=pathlib.Path)
    args = ap.parse_args()

    fonts = args.fonts.resolve()
    missing = [f"{family}/package/{w}.css" for family, ws in FONT_FILES for w in ws if not (fonts / family / "package" / f"{w}.css").is_file()]
    if missing:
        print(json.dumps({"error": "fonts missing; run tools/get_fonts.sh", "missing": missing}))
        return 1
    slides = [s.resolve() for s in args.slides]
    for s in slides:
        if not s.is_file() or s.suffix.lower() != ".html":
            print(json.dumps({"error": f"not an .html file: {s}"}))
            return 1
    if len({s.stem for s in slides}) != len(slides):
        print(json.dumps({"error": "two slides share a file name; each output name must be unique"}))
        return 1
    out_dir = args.out.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    tmp_dir = out_dir / ".render_tmp"
    tmp_dir.mkdir(exist_ok=True)
    try:
        results = asyncio.run(render_all(slides, fonts, out_dir, tmp_dir))
    finally:
        for f in tmp_dir.glob("*.render.html"):
            f.unlink()
        tmp_dir.rmdir()
    for r in results:
        print(json.dumps(r, ensure_ascii=False))
    bad = [r for r in results if r["problems"]]
    if args.sheet and not bad:
        contact_sheet([r["jpg"] for r in results], args.sheet)
    print(json.dumps({"ok": not bad, "slides": len(results), "failed": [r["slide"] for r in bad]}))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
