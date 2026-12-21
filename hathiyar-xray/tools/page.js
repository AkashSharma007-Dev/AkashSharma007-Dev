// Shared by render.js and subcheck.js: load and check an episode, then open the engine page offline.
const fs = require('fs');
const path = require('path');
const { pathToFileURL } = require('url');

const ROOT = path.resolve(__dirname, '..');
const MAX_SECONDS = 180;

function readJson(p) {
  return JSON.parse(fs.readFileSync(p, 'utf8'));
}

function loadEpisode(epPath, outDir) {
  if (!epPath || !outDir) throw new Error('usage: <episode.json> <out_dir> ...');
  const ep = readJson(epPath);
  if (!ep || typeof ep !== 'object' || !Array.isArray(ep.lines) || !Array.isArray(ep.actions)) {
    throw new Error('episode JSON needs "lines" and "actions" arrays');
  }
  // The diagram must be a plain .svg file name next to the episode JSON (no folders, no "..").
  if (typeof ep.svg !== 'string' || !/^[A-Za-z0-9_-]+\.svg$/.test(ep.svg)) {
    throw new Error('"svg" must be a file name like ep09.svg, in the same folder as the episode JSON');
  }
  ep.svgMarkup = fs.readFileSync(path.join(path.dirname(path.resolve(epPath)), ep.svg), 'utf8');
  const tm = readJson(path.join(outDir, 'timings.json'));
  if (!(Number.isFinite(tm.duration) && tm.duration > 0 && tm.duration <= MAX_SECONDS)) {
    throw new Error(`timings.json: duration must be a number of seconds between 0 and ${MAX_SECONDS}`);
  }
  return { ep, tm };
}

// Only the engine's own files may load; everything else (any network address) is refused.
const ALLOWED = [pathToFileURL(path.join(ROOT, 'engine')).href + '/', pathToFileURL(path.join(ROOT, 'fonts')).href + '/'];

async function openPage(browser, ep, tm) {
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.route('**/*', (route) => {
    const url = route.request().url();
    return ALLOWED.some((a) => url.startsWith(a)) ? route.continue() : route.abort();
  });
  page.on('console', (m) => console.log('PAGE:', m.text()));
  page.on('pageerror', (e) => { console.error('PAGEERROR:', e.message); process.exitCode = 2; });
  await page.addInitScript(([e, t]) => { window.EP = e; window.TM = t; }, [ep, tm]);
  await page.goto(pathToFileURL(path.join(ROOT, 'engine', 'template.html')).href);
  await page.evaluate(async () => {
    const faces = ['800 60px Baloo2', '600 40px Mukta', '700 40px Mukta', '800 40px Mukta', '600 30px Rajdhani', '700 30px Rajdhani', '600 20px JBMono', '700 20px JBMono'];
    await Promise.all(faces.map((f) => document.fonts.load(f, 'अआक?1Aa')));
    await document.fonts.ready;
  });
  if (!(await page.evaluate(() => typeof window.HX === 'object'))) throw new Error('engine did not load');
  await page.evaluate(() => window.HX.init());
  return page;
}

module.exports = { loadEpisode, openPage, MAX_SECONDS };
