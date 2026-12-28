// letter.html / goal.html → PDF (A4 แนวนอน 2 ใบต่อแผ่น) + ตรวจว่าการ์ดไม่ล้น
const {chromium} = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [f, out] of [['letter', 'จดหมายถึงครู_ซิกม่า.pdf'], ['goal', 'การ์ดเป้าหมายของฉัน_ซิกม่า.pdf']]) {
    const p = await b.newPage(); await p.goto('file://' + process.cwd() + `/${f}.html`); await p.waitForSelector('body[data-done]');
    const bad = await p.evaluate(() => [...document.querySelectorAll('.card')].filter(c => c.scrollHeight > c.clientHeight + 1).length);
    console.log(f, bad ? `ล้น ${bad} ใบ` : '✓');
    await p.pdf({path: out, width: '297mm', height: '210mm', printBackground: true}); await p.close();
  }
  await b.close();
})();
