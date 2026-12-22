// Render an episode: stills, cover, sound-effect events or the full video (frames piped to ffmpeg).
// Usage: node render.js <episode.json> <out_dir> <mode>
//   mode: video | cover | events | stills:0.5,3.2,10
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const { spawn } = require('child_process');
const { loadEpisode, openPage } = require('./page');

const [epPath, outDir, mode] = process.argv.slice(2);
const MODE_RE = /^(video|cover|events|stills:\d{1,3}(\.\d{1,3})?(,\d{1,3}(\.\d{1,3})?){0,49})$/;

(async () => {
  if (!MODE_RE.test(mode || '')) throw new Error('usage: node render.js <episode.json> <out_dir> video|cover|events|stills:0.5,3.2');
  const { ep, tm } = loadEpisode(epPath, outDir);
  const browser = await chromium.launch();
  try {
    const page = await openPage(browser, ep, tm);
    if (mode === 'events') {
      fs.writeFileSync(path.join(outDir, 'events.json'), JSON.stringify(await page.evaluate(() => window.HX.events()), null, 1));
    } else if (mode === 'cover') {
      await page.evaluate(() => window.HX.cover());
      await page.screenshot({ path: path.join(outDir, 'cover.jpg'), type: 'jpeg', quality: 93 });
    } else if (mode.startsWith('stills:')) {
      for (const s of mode.slice(7).split(',')) {
        const t = Math.min(parseFloat(s), tm.duration);
        await page.evaluate((x) => window.HX.render(x), t);
        await page.screenshot({ path: path.join(outDir, `still_${t.toFixed(2)}.png`) });
      }
    } else {
      const fps = 30, N = Math.ceil(tm.duration * fps);
      const ff = spawn('ffmpeg', ['-y', '-hide_banner', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-',
        // ffmpeg 7.1+ keeps the JPEG full colour range unless told otherwise; phones and Instagram expect the standard (tv) range
        '-vf', 'scale=out_range=tv', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', String(fps), path.join(outDir, 'video_noaudio.mp4')]);
      ff.stderr.on('data', (d) => process.stderr.write(d));
      const done = new Promise((res, rej) => { ff.on('error', rej); ff.on('close', (c) => (c === 0 ? res() : rej(new Error('ffmpeg exited with ' + c)))); });
      const t0 = Date.now();
      for (let f = 0; f < N; f++) {
        await page.evaluate((t) => window.HX.render(t), f / fps);
        const buf = await page.screenshot({ type: 'jpeg', quality: 92 });
        if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once('drain', r));
        if (f % 300 === 0) console.log(`frame ${f}/${N} ${((Date.now() - t0) / 1000).toFixed(0)}s`);
      }
      ff.stdin.end();
      await done;
      console.log('frames done', N, ((Date.now() - t0) / 1000).toFixed(0) + 's');
    }
  } finally {
    await browser.close();
  }
})().catch((e) => { console.error(e.message || e); process.exit(1); });
