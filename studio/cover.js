#!/usr/bin/env node
// 릴스 커버 렌더: node studio/cover.js <cfg.json> <out.jpg>
// cfg: {bg: 절대경로, label, title(HTML, <b>=노랑), chip?}  → templates/cover.html (1080x1920, 그리드 3:4 안전영역)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
(async () => {
  const [cfgP, out] = process.argv.slice(2); const c = JSON.parse(fs.readFileSync(cfgP, 'utf8')); const tpl = c.template || 'cover.html';
  c.bg = 'file://' + path.resolve(c.bg);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.join(__dirname, 'templates', tpl));
  await p.evaluate(c => window.render(c), c); await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: out, type: 'jpeg', quality: 95 }); await b.close();
})();
