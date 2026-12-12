const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const j of ['1','2','1_15']){const p=await b.newPage();
await p.goto('file://'+process.cwd()+`/exam_t5_${j}.html`);await p.waitForSelector('body[data-done]',{timeout:120000});
console.log('set',j,'pages',await p.evaluate(()=>document.body.dataset.pages),'overflow',await p.evaluate(()=>document.body.dataset.over));
await p.pdf({path:`exam_t5_${j}.pdf`,width:'210mm',height:'297mm',printBackground:true});await p.close();}
await b.close()})()
