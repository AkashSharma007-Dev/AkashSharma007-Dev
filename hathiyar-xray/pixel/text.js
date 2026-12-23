// Turn Hindi (or any) text into 1-bit pixel masks, because Python cannot shape Devanagari on Windows.
// Usage: node pixel/text.js <in.json> <out.json>
//   in:  {"id": {"text": "...", "font": "800 16px Mukta"}, ...}     (px = art pixels, 270 across the reel)
//   out: {"id": {"w": .., "h": .., "base": .., "rows": ["0110..", ...]}}
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const { pathToFileURL } = require('url');

const [inPath, outPath] = process.argv.slice(2);
(async () => {
  if (!inPath || !outPath) throw new Error('usage: node pixel/text.js <in.json> <out.json>');
  const jobs = JSON.parse(fs.readFileSync(inPath, 'utf8'));
  const root = path.resolve(__dirname, '..');
  const allowed = [pathToFileURL(path.join(root, 'pixel')).href + '/', pathToFileURL(path.join(root, 'fonts')).href + '/'];
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage();
    await page.route('**/*', (r) => (allowed.some((a) => r.request().url().startsWith(a)) ? r.continue() : r.abort()));
    await page.goto(pathToFileURL(path.join(__dirname, 'text.html')).href);
    const res = await page.evaluate(async (list) => {
      const S = 8, out = {};
      for (const [id, j] of Object.entries(list)) {
        await document.fonts.load(j.font, j.text);
        const c = document.getElementById('c'), x = c.getContext('2d', { willReadFrequently: true });
        x.font = j.font;
        const m = x.measureText(j.text);
        const l = Math.ceil(m.actualBoundingBoxLeft) + 1, a = Math.ceil(m.actualBoundingBoxAscent) + 1;
        const w = l + Math.ceil(m.actualBoundingBoxRight) + 1, h = a + Math.ceil(m.actualBoundingBoxDescent) + 1;
        c.width = w * S; c.height = h * S;
        x.font = j.font; x.scale(S, S); x.fillText(j.text, l, a);
        const d = x.getImageData(0, 0, w * S, h * S).data, cut = (j.cut || 0.5) * S * S * 255, rows = [];
        for (let py = 0; py < h; py++) {
          let row = '';
          for (let px = 0; px < w; px++) {
            let s = 0;
            for (let yy = 0; yy < S; yy++) for (let xx = 0; xx < S; xx++) s += d[((py * S + yy) * w * S + px * S + xx) * 4 + 3];
            row += s >= cut ? '1' : '0';
          }
          rows.push(row);
        }
        out[id] = { w, h, base: a, rows };
      }
      return out;
    }, jobs);
    fs.writeFileSync(outPath, JSON.stringify(res));
    console.log(Object.keys(res).length + ' texts');
  } finally {
    await browser.close();
  }
})().catch((e) => { console.error(e.message); process.exit(1); });
