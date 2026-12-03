// Render index.html to a 1080x1920 30fps MP4 with synthesized sound effects.
// Usage: node render.js [output.mp4] [--data data-file.js] [--no-sfx] [--preview]
const { chromium } = require('playwright');
const { spawn, execFileSync } = require('child_process');
const fs = require('fs');
const os = require('os');
const path = require('path');

(async () => {
  const out = process.argv[2] && !process.argv[2].startsWith('--') ? process.argv[2] : 'horoscope.mp4';
  const preview = process.argv.includes('--preview');
  const sfx = !process.argv.includes('--no-sfx');
  const FPS = 30;
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  const di = process.argv.indexOf('--data'); // node render.js out.mp4 --data examples/xxx.js
  if (di > 0) await page.addInitScript({ path: path.resolve(process.argv[di + 1]) });
  await page.goto('file://' + path.resolve(__dirname, 'index.html') + '?capture');
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(500);
  const total = await page.evaluate(() => window.TOTAL);

  if (preview) { // a few stills for checking layout
    for (const t of [1.5, 4.5, 8.5, 12.0, total - 1]) {
      await page.evaluate(t => render(t), t);
      await page.screenshot({ path: `preview_${t.toFixed(1)}.jpg`, type: 'jpeg', quality: 80 });
    }
    await browser.close(); return;
  }

  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'horo-'));
  const silent = sfx ? path.join(tmp, 'video.mp4') : out;
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-i', '-',
    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-preset', 'medium', '-crf', '20', '-movflags', '+faststart', silent],
    { stdio: ['pipe', 'inherit', 'inherit'] });
  const frames = Math.ceil(total * FPS);
  for (let f = 0; f < frames; f++) {
    await page.evaluate(t => render(t), f / FPS);
    const buf = await page.screenshot({ type: 'jpeg', quality: 92 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (f % 300 === 0) console.log(`frame ${f}/${frames}`);
  }
  ff.stdin.end();
  await new Promise(r => ff.on('close', r));
  const events = await page.evaluate(() => window.SFX_EVENTS || []);
  await browser.close();

  if (sfx) {
    const ev = path.join(tmp, 'events.json'), wav = path.join(tmp, 'sfx.wav');
    fs.writeFileSync(ev, JSON.stringify(events));
    execFileSync('python3', ['-I', path.join(__dirname, 'sfx.py'), ev, String(total), wav], { stdio: 'inherit' });
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', silent, '-i', wav, '-map', '0:v', '-map', '1:a',
      '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], { stdio: 'inherit' });
  }
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log('done ->', out);
})();
