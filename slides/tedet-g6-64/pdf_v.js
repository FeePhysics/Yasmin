const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.cwd()+'/deck_v.html');await p.waitForSelector('body[data-done]',{timeout:180000});




await p.pdf({path:'deck_v.pdf',width:'297mm',height:'210mm',printBackground:true,preferCSSPageSize:true,outline:true});
await b.close()})()
