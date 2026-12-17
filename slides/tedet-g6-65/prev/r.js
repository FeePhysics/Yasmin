const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+__dirname+'/choose.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.pdf({path:process.argv[2],width:'297mm',height:'210mm',printBackground:true});await b.close()})()
