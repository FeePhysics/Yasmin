const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const f of ['post_t6_2','post_t6_2_key']){const p=await b.newPage();
await p.goto('file://'+process.cwd()+`/${f}.html`);await p.waitForSelector('body[data-done]',{timeout:120000});
console.log(f,'pages',await p.evaluate(()=>document.body.dataset.pages),'overflow',await p.evaluate(()=>document.body.dataset.over||''));
await p.pdf({path:`${f}.pdf`,width:'210mm',height:'297mm',printBackground:true});await p.close();}
await b.close()})()
