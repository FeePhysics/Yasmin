// แปลง practice_2(.html|_key.html) เป็น PDF และตรวจว่ามีส่วนล้นกรอบไหม
const {chromium} = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [f, out] of [['practice_2', process.argv[2]], ['practice_2_key', process.argv[3]]]) {
    const p = await b.newPage();
    await p.goto('file://' + process.cwd() + `/${f}.html`);
    await p.waitForSelector('body[data-done]');
    const bad = await p.evaluate(() => {
      const r = [];
      document.querySelectorAll('.pg').forEach((pg, i) => {
        if (pg.scrollHeight > pg.clientHeight + 1) r.push(`หน้า ${i + 1} สูงเกิน`);
        const ft = pg.querySelector('.ft'), lim = ft ? ft.getBoundingClientRect().top : pg.getBoundingClientRect().bottom;
        pg.querySelectorAll('.it,.ag,.kl,.sign').forEach(e => { if (e.getBoundingClientRect().bottom > lim + 1) r.push(`หน้า ${i + 1} ${e.className} ${e.dataset.n || ''} ทับท้ายหน้า`); });
      });
      document.querySelectorAll('.it').forEach(e => {
        const sp = e.querySelector('.sp'); const h = sp.getBoundingClientRect().height * 25.4 / 96;
        if (h < 12) r.push(`ข้อ ${e.dataset.n} ช่องวิธีคิด ${h.toFixed(1)} มม.`);
        e.querySelectorAll('.tx *').forEach(x => { if (x.scrollWidth > x.clientWidth + 1 && getComputedStyle(x).overflow !== 'visible') r.push(`ข้อ ${e.dataset.n} กว้างเกิน`); });
        if (e.scrollWidth > e.clientWidth + 1) r.push(`ข้อ ${e.dataset.n} กว้างเกิน`);
      });
      return r;
    });
    console.log(f, bad.length ? bad.join(' | ') : '✓ ไม่มีส่วนล้นกรอบ');
    await p.pdf({path: out, width: '210mm', height: '297mm', printBackground: true});
    await p.close();
  }
  await b.close();
})();
