#!/usr/bin/env node
// 자막 애니메이션 프레임 렌더러 (투명 PNG 시퀀스)
// node studio/textfx.js <jobs.json> : [{ "out": "dir", "lines": [...], "pos": "top" }, ...]
// 각 out 폴더에 0001.png ... 생성 (애니메이션 끝까지만, 이후는 reel.py가 마지막 프레임 유지)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  await page.goto('file://' + path.join(__dirname, 'templates', 'textfx.html'));
  for (const j of jobs) {
    fs.mkdirSync(j.out, { recursive: true });
    const endMs = await page.evaluate(([l, p, st]) => window.setText(l, p, st), [j.lines, j.pos, j.still]);
    const n = Math.max(1, Math.ceil(endMs / 1000 * 30) + 1);
    for (let f = 0; f < n; f++) {
      await page.evaluate(ms => window.seek(ms), Math.min(f / 30 * 1000, endMs));
      await page.screenshot({ path: path.join(j.out, String(f + 1).padStart(4, '0') + '.png'), omitBackground: true });
    }
  }
  await browser.close();
})();
