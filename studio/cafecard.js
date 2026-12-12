#!/usr/bin/env node
// 카페 카드 렌더: node studio/cafecard.js <cfg.json> <out.jpg>
// cfg.template: 'cafecard2.html'(2026-12-12 v2 레퍼 디자인) 또는 기본 cafecard.html
// cfg: {photo, no:"02/06", where:"남양주 오남 · <b>노원에서 30분</b>", name, line, badges:[{x,t?}], credit:"@계정", src, draft?}
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
(async () => {
  const [cfgP, out] = process.argv.slice(2); const c = JSON.parse(fs.readFileSync(cfgP, 'utf8'));
  c.photo = 'file://' + path.resolve(path.dirname(cfgP), c.photo);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.join(__dirname, 'templates', c.template || 'cafecard.html'));
  await p.evaluate(c => window.render(c), c); await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: out, type: 'jpeg', quality: 93 }); await b.close();
})();
