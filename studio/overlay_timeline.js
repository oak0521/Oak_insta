#!/usr/bin/env node
// 타임라인 오버레이 렌더러: node studio/overlay_timeline.js <cfg.json> <outDir> <초> [fps=30]
// templates/timeline.html 의 render(t)를 프레임마다 호출해 투명 PNG(0001.png~) 저장. 같은 상태는 이전 PNG 복사.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const [cfgP, out, durS, fpsS] = process.argv.slice(2);
  const cfg = JSON.parse(fs.readFileSync(cfgP, 'utf8')), fps = +(fpsS || 30), n = Math.round(+durS * fps);
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.join(__dirname, 'templates', process.env.TIMELINE_TPL || 'timeline.html'));
  await p.evaluate(c => { window.CFG = c; }, cfg);
  let last = null, lastFile = null;
  for (let f = 0; f < n; f++) {
    const html = await p.evaluate(t => { window.render(t); return document.getElementById('root').innerHTML; }, f / fps);
    if (f === 0) await p.evaluate(() => document.fonts.ready);
    const file = path.join(out, String(f + 1).padStart(4, '0') + '.png');
    if (html === last) fs.copyFileSync(lastFile, file);
    else { await p.screenshot({ path: file, omitBackground: true }); last = html; lastFile = file; }
  }
  await b.close();
})();
