#!/usr/bin/env node
// 모션그래픽 HTML → mp4 (1080×1920, 30fps, 무음)
// node studio/motion.js <templates/xxx.html> <out.mp4> [초]   템플릿은 window.seek(ms), window.DURATION 제공
// 확인용: [초] 대신 "frames:1.5,6,10" 을 주면 해당 시점 PNG만 out 경로 옆에 저장
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), os = require('os'), { execFileSync } = require('child_process');
(async () => {
  const [tpl, out, arg] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.resolve(tpl));
  await p.evaluate(() => document.fonts.ready);
  if (arg && arg.startsWith('frames:')) {
    for (const s of arg.slice(7).split(',')) {
      await p.evaluate(ms => window.seek(ms), +s * 1000);
      await p.screenshot({ path: out.replace(/\.\w+$/, '') + `_${s}.png` });
    }
    await b.close(); return;
  }
  const dur = +(arg || await p.evaluate(() => window.DURATION));
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'motion-'));
  const n = Math.round(dur * 30);
  for (let f = 0; f < n; f++) {
    await p.evaluate(ms => window.seek(ms), f / 30 * 1000);
    await p.screenshot({ path: path.join(dir, String(f).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 92 });
  }
  await b.close();
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', '30', '-i', path.join(dir, '%05d.jpg'),
    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'medium', '-movflags', '+faststart', out]);
  fs.rmSync(dir, { recursive: true, force: true });
  console.log('✔', out, `${dur}s`);
})();
