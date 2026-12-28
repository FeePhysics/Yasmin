// retutor_deck.html → PDF + ตรวจส่วนล้นกรอบ
const {chromium} = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + process.cwd() + '/retutor_deck.html'); await p.waitForSelector('body[data-done]', {timeout: 120000});
  const bad = await p.evaluate(() => {
    const r = [];
    document.querySelectorAll('.sl').forEach((s, i) => {
      if (s.scrollHeight > s.clientHeight + 1 || s.scrollWidth > s.clientWidth + 1) r.push(`สไลด์ ${i + 1} ล้น`);
      const ft = s.querySelector('.ft').getBoundingClientRect().top;
      s.querySelectorAll('.qb,.sb,.toc').forEach(e => { if (e.getBoundingClientRect().bottom > ft - 1) r.push(`สไลด์ ${i + 1} ทับท้าย`); });
      s.querySelectorAll('.ss').forEach(e => { if (e.scrollHeight > e.clientHeight + 1) r.push(`สไลด์ ${i + 1} ขั้นตอนล้น`); });
      s.querySelectorAll('.wa').forEach(e => { if (e.getBoundingClientRect().height < 38 * 3.78) r.push(`สไลด์ ${i + 1} ที่เขียน ${(e.getBoundingClientRect().height / 3.78).toFixed(0)} มม.`); });
      s.querySelectorAll('.qx').forEach(e => { if (e.scrollWidth > e.clientWidth + 1) r.push(`สไลด์ ${i + 1} โจทย์กว้างเกิน`); });
    });
    return r;
  });
  console.log(bad.length ? bad.join('\n') : '✓ ไม่มีส่วนล้นกรอบ');
  await p.pdf({path: process.argv[2], width: '297mm', height: '210mm', printBackground: true});
  await b.close();
})();
