const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const k of ['A','B','C']){const p=await b.newPage();await p.goto('file://'+process.cwd()+`/style_${k}.html`);
await p.evaluate(()=>document.fonts.ready);await p.pdf({path:`style_${k}.pdf`,width:'210mm',height:'297mm',printBackground:true});await p.close();}
await b.close()})()
