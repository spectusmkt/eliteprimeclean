// Renders every <section class="slide"> of posts/*.html to out/posts/<post>/NN.png (1080x1350)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const root = path.resolve(__dirname, '..');
  const only = process.argv[2];
  const files = fs.readdirSync(path.join(root, 'posts')).filter(f => f.endsWith('.html') && (!only || f.startsWith(only))).sort();
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: Number(process.env.SCALE || 1) });
  for (const f of files) {
    await p.goto('file://' + path.join(root, 'posts', f), { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    const name = f.replace('.html', ''); const dir = path.join(root, 'out', process.env.SCALE > 1 ? 'posts-hd' : 'posts', name);
    fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
    const slides = await p.$$('section.slide');
    for (let i = 0; i < slides.length; i++) {
      const file = slides.length === 1 ? path.join(dir, name + '.png') : path.join(dir, String(i + 1).padStart(2, '0') + '.png');
      await slides[i].screenshot({ path: file });
    }
    console.log(name, slides.length, 'slide(s)');
  }
  await b.close();
})();
