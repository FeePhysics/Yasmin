// ถ่ายภาพตัวอย่างการ์ด v_A … v_F และตรวจว่าไม่ล้น
const {chromium} = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 562, height: 794}, deviceScaleFactor: 2});
  for (const k of 'ABCDEF') {
    await p.goto('file://' + process.cwd() + `/v_${k}.html`); await p.waitForSelector('body[data-done]');
    const o = await p.evaluate(() => { const c = document.querySelector('.card'); return c.scrollHeight - c.clientHeight; });
    console.log(k, o > 1 ? `ล้น ${o}px` : '✓');
    await p.screenshot({path: `samples/v_${k}.png`, clip: {x: 0, y: 0, width: 562, height: 794}});
  }
  await b.close();
})();
