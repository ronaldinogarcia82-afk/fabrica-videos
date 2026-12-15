// Graba la plantilla animada cuadro por cuadro (24 fps, 1080x1920) y la convierte en MP4 sin audio.
// Uso: node motor/grabar.js <guion_con_tiempos.json> <salida.mp4> [--fps 24] [--muestra]
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');

(async () => {
  const [, , entrada, salida, ...resto] = process.argv;
  if (!entrada || !salida) { console.log('Uso: node motor/grabar.js guion.json salida.mp4'); process.exit(1); }
  const fps = Number(resto[resto.indexOf('--fps') + 1]) || 24;
  const guion = JSON.parse(fs.readFileSync(entrada, 'utf8'));
  const total = guion.total;
  const nFrames = Math.ceil(total * fps);

  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(__dirname, 'plantilla.html'));
  await page.evaluate(g => window.cargar(g), guion);

  const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', String(fps), salida],
    { stdio: ['pipe', 'inherit', 'inherit'] });

  const t0 = Date.now();
  for (let f = 0; f < nFrames; f++) {
    await page.evaluate(t => window.render(t), f / fps);
    const buf = await page.screenshot({ type: 'jpeg', quality: 92 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (f % (fps * 5) === 0) process.stdout.write(`[grabar] ${(f / fps).toFixed(0)}s/${total.toFixed(0)}s\n`);
  }
  ff.stdin.end();
  await new Promise((res, rej) => ff.on('close', c => (c === 0 ? res() : rej(new Error('ffmpeg ' + c)))));
  await browser.close();
  console.log(`[grabar] listo ${salida} (${nFrames} cuadros en ${((Date.now() - t0) / 1000).toFixed(0)}s)`);
})().catch(e => { console.error(e); process.exit(1); });
