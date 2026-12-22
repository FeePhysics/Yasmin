const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1123,height:794},deviceScaleFactor:2});
await p.goto('file://'+process.cwd()+'/poster.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.screenshot({path:'poster.png'});
await p.pdf({path:'poster.pdf',width:'297mm',height:'210mm',printBackground:true});await b.close()})()
