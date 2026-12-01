const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.cwd()+'/'+(process.argv[3]||'answer_sheet.html'));await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:process.argv[2],width:'210mm',height:'297mm',printBackground:true,preferCSSPageSize:true});await b.close()})()
