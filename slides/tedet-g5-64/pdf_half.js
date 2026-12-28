const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.cwd()+'/sheet_half_p5_1.html');await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:'กระดาษคำตอบ_ครึ่งA4_ทดสอบหลังติว_ป5_ชุดที่1.pdf',width:'210mm',height:'297mm',printBackground:true});await b.close()})()
