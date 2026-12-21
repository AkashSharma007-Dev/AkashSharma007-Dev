// List every subtitle chunk of an episode with its start time, and flag any that wrap to two lines.
// Usage: node subcheck.js <episode.json> <out_dir>      (needs <out_dir>/timings.json from voice.py)
const { chromium } = require('playwright');
const { loadEpisode, openPage } = require('./page');

const [epPath, outDir] = process.argv.slice(2);
(async () => {
  const { ep, tm } = loadEpisode(epPath, outDir);
  const browser = await chromium.launch();
  try {
    const page = await openPage(browser, ep, tm);
    const rows = await page.evaluate((d) => {
      const out = []; let last = '';
      for (let t = 0; t < d; t += 0.05) {
        window.HX.render(t);
        const box = document.querySelector('#sub');
        const txt = box.textContent.trim();
        if (txt && txt !== last) { out.push({ t, txt, h: box.offsetHeight }); last = txt; }
      }
      return out;
    }, tm.duration);
    const one = Math.min(...rows.map((r) => r.h));
    let bad = 0;
    for (const r of rows) { const two = r.h > one * 1.5; bad += two; console.log(`${r.t.toFixed(2).padStart(6)}  ${two ? 'TWO LINES ' : ''}${r.txt}`); }
    console.log(bad ? `${bad} chunk(s) wrap to two lines` : 'all chunks fit on one line');
    if (bad) process.exitCode = 3;
  } finally {
    await browser.close();
  }
})().catch((e) => { console.error(e.message || e); process.exit(1); });
