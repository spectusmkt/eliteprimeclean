// Renders reels/*.html frame by frame (30 fps) and encodes MP4 (H.264 + AAC) with the music in reels.json.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const FPS = 30;
(async () => {
  const root = path.resolve(__dirname, '..');
  const meta = JSON.parse(fs.readFileSync(path.join(root, 'reels', 'reels.json')));
  const only = process.argv[2];
  const tmp = process.env.FRAMES_DIR || path.join(require('os').tmpdir(), 'epc-frames');
  fs.mkdirSync(path.join(root, 'out', 'reels'), { recursive: true });
  const b = await chromium.launch();
  for (const name of Object.keys(meta).filter(n => !only || n.startsWith(only))) {
    const { duration, music, music_start } = meta[name];
    const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
    await p.goto('file://' + path.join(root, 'reels', name + '.html'), { waitUntil: 'networkidle' });
    await p.evaluate(async () => { await document.fonts.ready; await Promise.all([...document.images].map(i => i.decode().catch(() => {}))); });
    await p.evaluate(() => document.getAnimations().forEach(a => a.pause()));
    const dir = path.join(tmp, name); fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
    const frames = Math.round(duration * FPS);
    const el = await p.$('.reel');
    for (let f = 0; f < frames; f++) {
      const t = f * 1000 / FPS;
      await p.evaluate(t => document.getAnimations().forEach(a => { a.currentTime = t; }), t);
      await el.screenshot({ path: path.join(dir, String(f).padStart(4, '0') + '.jpg'), type: 'jpeg', quality: 92 });
    }
    // poster (frame at 1.5 s) for the feed cover
    await p.evaluate(t => document.getAnimations().forEach(a => { a.currentTime = t; }), 1800);
    await el.screenshot({ path: path.join(root, 'out', 'reels', name + '-cover.jpg'), type: 'jpeg', quality: 92 });
    await p.close();
    const out = path.join(root, 'out', 'reels', name + '.mp4');
    const fadeOut = Math.max(0, duration - 2);
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(dir, '%04d.jpg'),
      '-ss', String(music_start), '-i', path.join(root, 'music', music),
      '-filter:a', `afade=t=in:st=0:d=0.4,afade=t=out:st=${fadeOut}:d=2,loudnorm=I=-16:TP=-1.5:LRA=11`, '-ar', '48000',
      '-map', '0:v', '-map', '1:a', '-t', String(duration),
      '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'medium', '-profile:v', 'high', '-movflags', '+faststart',
      '-c:a', 'aac', '-b:a', '192k', out]);
    fs.rmSync(dir, { recursive: true, force: true });
    console.log(name, frames, 'frames ->', path.basename(out));
  }
  await b.close();
})();
