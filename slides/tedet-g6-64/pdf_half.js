const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.cwd()+'/sheet_half_2.html');await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:'sheet_half_2.pdf',width:'210mm',height:'297mm',printBackground:true});await b.close()})()
