#!/usr/bin/env node
// 카드뉴스 렌더러: content/*.json → out/<파일명>/01.png, 02.png ... (1080×1350)
// 사용법: node studio/render.js studio/content/sample_place.json [출력폴더]
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

(async () => {
  const input = process.argv[2];
  if (!input) { console.error('사용법: node studio/render.js <content.json> [outDir]'); process.exit(1); }
  const jsonPath = path.resolve(input);
  const deck = JSON.parse(fs.readFileSync(jsonPath, 'utf8'));
  const outDir = path.resolve(process.argv[3] || path.join(__dirname, 'out', path.basename(input, '.json')));
  fs.mkdirSync(outDir, { recursive: true });

  // 이미지 경로는 JSON 파일 기준 상대경로 → file:// 절대경로로 변환
  for (const s of deck.slides) {
    if (s.pip && s.pip.img && !/^(https?|file|data):/.test(s.pip.img)) s.pip.img = 'file://' + path.resolve(path.dirname(jsonPath), s.pip.img);
    if (s.shots) s.shots = s.shots.map(x => x && !/^(https?|file|data):/.test(x) ? 'file://' + path.resolve(path.dirname(jsonPath), x) : x);
    if (s.clips) { s.image = 'VIDEO'; continue; }  // 영상 배경 장은 글자 레이어만 투명 PNG로
    if (s.image && !/^(https?|file|data):/.test(s.image)) {
      s.image = 'file://' + path.resolve(path.dirname(jsonPath), s.image);
    }
  }

  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(__dirname, 'templates', deck.template || 'carousel.html'));
  const n = await page.evaluate(d => window.renderDeck(d), deck);
  await page.evaluate(() => { document.body.style.background = 'transparent'; });
  await page.waitForLoadState('networkidle');

  const slides = await page.$$('section.slide');
  for (let i = 0; i < n; i++) {
    const file = path.join(outDir, String(i + 1).padStart(2, '0') + '.png');
    await slides[i].screenshot({ path: file, omitBackground: true });
  }
  if (deck.caption) fs.writeFileSync(path.join(outDir, 'caption.txt'), deck.caption);
  await browser.close();
  console.log(`✔ ${n}장 → ${outDir}`);
})();
